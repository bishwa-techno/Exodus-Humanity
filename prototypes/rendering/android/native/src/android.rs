//! JNI boundary: bounded event commands, one render owner, no per-frame JS/Java data.
use crate::metrics::Metrics;
use genesis_render_core::Renderer;
use jni::{
    objects::{JClass, JObject},
    sys::{jboolean, jfloat, jint, jlong, jstring},
    JNIEnv,
};
use raw_window_handle::{
    AndroidDisplayHandle, AndroidNdkWindowHandle, DisplayHandle, HandleError, HasDisplayHandle,
    HasWindowHandle, RawDisplayHandle, RawWindowHandle, WindowHandle,
};
use serde_json::{json, Value};
use std::{
    collections::HashMap,
    panic::{catch_unwind, AssertUnwindSafe},
    ptr::NonNull,
    sync::{
        atomic::{AtomicBool, AtomicI64, AtomicUsize, Ordering},
        mpsc::{self, Receiver, SyncSender},
        Arc, Mutex, OnceLock,
    },
    thread::{self, JoinHandle},
    time::{Duration, Instant},
};

static WINDOWS: AtomicUsize = AtomicUsize::new(0);
static NEXT: AtomicI64 = AtomicI64::new(1);
static ENGINES: OnceLock<Mutex<HashMap<i64, Engine>>> = OnceLock::new();
fn engines() -> &'static Mutex<HashMap<i64, Engine>> {
    ENGINES.get_or_init(|| Mutex::new(HashMap::new()))
}
struct NativeWindow(NonNull<ndk_sys::ANativeWindow>);
// ANativeWindow has a retained native reference; only the render thread uses its surface.
// JNI passes this owner across threads, never a borrowed Java object or raw renderer pointer.
unsafe impl Send for NativeWindow {}
unsafe impl Sync for NativeWindow {}
impl Drop for NativeWindow {
    fn drop(&mut self) {
        unsafe {
            ndk_sys::ANativeWindow_release(self.0.as_ptr());
        }
        WINDOWS.fetch_sub(1, Ordering::SeqCst);
    }
}
impl HasWindowHandle for NativeWindow {
    fn window_handle(&self) -> Result<WindowHandle<'_>, HandleError> {
        let handle = AndroidNdkWindowHandle::new(self.0.cast());
        Ok(unsafe { WindowHandle::borrow_raw(RawWindowHandle::AndroidNdk(handle)) })
    }
}
impl HasDisplayHandle for NativeWindow {
    fn display_handle(&self) -> Result<DisplayHandle<'_>, HandleError> {
        Ok(unsafe {
            DisplayHandle::borrow_raw(RawDisplayHandle::Android(AndroidDisplayHandle::new()))
        })
    }
}
#[derive(Clone, Copy)]
struct Camera {
    yaw: f32,
    pitch: f32,
    distance: f32,
    pending: Option<Instant>,
}
impl Default for Camera {
    fn default() -> Self {
        Self {
            yaw: 0.3,
            pitch: 0.45,
            distance: 11.0,
            pending: None,
        }
    }
}
enum Action {
    Attach(Arc<NativeWindow>, u32, u32),
    Detach,
    Resize(u32, u32),
    Quality(u32),
    Reset,
    Pause(bool),
    Lose,
    Stop,
}
struct Command {
    action: Action,
    ack: SyncSender<Result<(), String>>,
}
struct Engine {
    commands: SyncSender<Command>,
    camera: Arc<Mutex<Camera>>,
    snapshot: Arc<Mutex<String>>,
    stop: Arc<AtomicBool>,
    thread: Option<JoinHandle<()>>,
}
impl Engine {
    fn command(&self, action: Action) -> Result<(), String> {
        let (tx, rx) = mpsc::sync_channel(1);
        self.commands
            .send(Command { action, ack: tx })
            .map_err(|_| "render owner is stopped".to_string())?;
        rx.recv_timeout(Duration::from_secs(8)).map_err(|_| {
            "render owner acknowledgement timed out; inspect device logs".to_string()
        })?
    }
}
fn create(window: Arc<NativeWindow>, w: u32, h: u32, quality: u32) -> Result<Renderer, String> {
    let (lon, lat) = match quality {
        0 => (64, 32),
        1 => (128, 128),
        2 => (192, 128),
        _ => return Err("invalid quality".into()),
    };
    let instance = wgpu::Instance::new(wgpu::InstanceDescriptor {
        backends: wgpu::Backends::VULKAN,
        ..wgpu::InstanceDescriptor::new_without_display_handle()
    });
    let surface = instance.create_surface(window).map_err(|e| e.to_string())?;
    let renderer = pollster::block_on(Renderer::new(instance, surface, w, h, lon, lat))?;
    let info: Value = serde_json::from_str(&renderer.info()).map_err(|e| e.to_string())?;
    if info["device_type"] == "Cpu" {
        return Err("CPU Vulkan adapter rejected; no fallback".into());
    }
    Ok(renderer)
}
fn worker(
    rx: Receiver<Command>,
    camera: Arc<Mutex<Camera>>,
    snapshot: Arc<Mutex<String>>,
    stop: Arc<AtomicBool>,
) {
    let mut renderer: Option<Renderer> = None;
    let mut window: Option<Arc<NativeWindow>> = None;
    let (mut width, mut height, mut quality) = (1, 1, 1);
    let mut paused = true;
    let mut metrics = Metrics::default();
    let mut start = Instant::now();
    let mut last = None;
    let mut status = "WAITING_FOR_SURFACE".to_string();
    let mut attaches = 0_u64;
    let mut detaches = 0_u64;
    let mut resizes = 0_u64;
    let mut pauses = 0_u64;
    let mut failures = 0_u64;
    let mut info = Value::Null;
    let mut surface_recreations = 0_u64;
    let mut published = Instant::now() - Duration::from_secs(1);
    loop {
        let begin = Instant::now();
        if let Ok(command) =
            rx.recv_timeout(Duration::from_millis(if paused || renderer.is_none() {
                50
            } else {
                1
            }))
        {
            let mut result = Ok(());
            match command.action {
                Action::Attach(next, w, h) => {
                    drop(renderer.take());
                    drop(window.take());
                    width = w;
                    height = h;
                    attaches += 1;
                    window = Some(next.clone());
                    last = None;
                    if metrics.callbacks > 0 {
                        metrics.interrupted = true;
                    }
                    match create(next, w, h, quality) {
                        Ok(r) => {
                            info = serde_json::from_str(&r.info()).unwrap_or(Value::Null);
                            renderer = Some(r);
                            status = "READY".into();
                        }
                        Err(e) => {
                            failures += 1;
                            status = e.clone();
                            result = Err(e);
                        }
                    }
                }
                Action::Detach => {
                    drop(renderer.take());
                    drop(window.take());
                    detaches += 1;
                    last = None;
                    metrics.interrupted = true;
                    status = "SURFACE_DETACHED".into();
                }
                Action::Resize(w, h) => {
                    if (width, height) != (w, h) {
                        resizes += 1;
                        if metrics.callbacks > 0 {
                            metrics.interrupted = true;
                        }
                    }
                    width = w;
                    height = h;
                    if let Some(r) = &mut renderer {
                        r.resize(w, h);
                    }
                    last = None;
                }
                Action::Quality(q) => {
                    if q > 2 {
                        result = Err("invalid quality".into());
                    } else {
                        quality = q;
                        drop(renderer.take());
                        last = None;
                        metrics.interrupted = true;
                        if let Some(w) = &window {
                            match create(w.clone(), width, height, quality) {
                                Ok(r) => {
                                    info = serde_json::from_str(&r.info()).unwrap_or(Value::Null);
                                    renderer = Some(r);
                                    status = "READY".into();
                                }
                                Err(e) => {
                                    status = e.clone();
                                    failures += 1;
                                    result = Err(e);
                                }
                            }
                        }
                    }
                }
                Action::Reset => {
                    metrics = Metrics::default();
                    start = Instant::now();
                    last = None;
                }
                Action::Pause(value) => {
                    paused = value;
                    pauses += 1;
                    last = None;
                    if metrics.callbacks > 0 {
                        metrics.interrupted = true;
                    }
                    status = if paused { "PAUSED" } else { "READY" }.into();
                }
                Action::Lose => {
                    if let Some(r) = &renderer {
                        r.lose();
                    }
                    metrics.interrupted = true;
                }
                Action::Stop => {
                    drop(renderer.take());
                    drop(window.take());
                    let _ = command.ack.send(Ok(()));
                    break;
                }
            }
            let _ = command.ack.send(result);
        }
        if stop.load(Ordering::SeqCst) {
            break;
        }
        let mut surface_lost = false;
        if !paused {
            if let Some(r) = &mut renderer {
                let now = Instant::now();
                let mut cam = camera.lock().unwrap();
                if let Some(input) = cam.pending.take() {
                    metrics.input_proxy(now.duration_since(input).as_secs_f64() * 1000.0);
                }
                let c = *cam;
                drop(cam);
                let dt = last.map(|t: Instant| now.duration_since(t).as_secs_f64() * 1000.0);
                last = Some(now);
                match r.frame(
                    start.elapsed().as_secs_f32(),
                    width.max(1) as f32 / height.max(1) as f32,
                    c.yaw,
                    c.pitch,
                    c.distance,
                ) {
                    Ok(outcome) => {
                        let _ = metrics.record(outcome as u32, start.elapsed().as_secs_f64(), dt);
                        surface_lost = outcome == genesis_render_core::FrameOutcome::SurfaceLost;
                    }
                    Err(error) => {
                        failures += 1;
                        status = error;
                        paused = true;
                        metrics.interrupted = true;
                    }
                }
            }
        }
        if surface_lost {
            metrics.interrupted = true;
            last = None;
            drop(renderer.take());
            if let Some(owner) = &window {
                match create(owner.clone(), width, height, quality) {
                    Ok(next) => {
                        info = serde_json::from_str(&next.info()).unwrap_or(Value::Null);
                        renderer = Some(next);
                        surface_recreations += 1;
                        status = "READY".into();
                    }
                    Err(error) => {
                        failures += 1;
                        status = error;
                        paused = true;
                    }
                }
            }
        }
        if published.elapsed() >= Duration::from_millis(250) {
            let mut value = metrics.report(start.elapsed().as_secs_f64());
            value["status"] = json!(status);
            value["adapter"] = info.clone();
            value["resolution"] = json!([width, height]);
            value["quality"] = json!(quality);
            value["seed"] = json!(42);
            value["bodies"] = json!(8);
            value["lifecycle"] = json!({"attach":attaches,"detach":detaches,"resize":resizes,"surface_recreations":surface_recreations,"pause_transitions":pauses,"failures":failures,"live_native_windows":WINDOWS.load(Ordering::SeqCst)});
            value["triangles_per_body"] = json!(match quality {
                0 => 4096,
                1 => 32768,
                _ => 49152,
            });
            value["texture_sizes"] =
                json!([{"format":"depth24plus","width":width,"height":height}]);
            value["frame_pacing"]=json!("native loop ~16.667ms minimum start interval plus Vulkan FIFO; no displayed-frame claim");
            *snapshot.lock().unwrap() = value.to_string();
            published = Instant::now();
        }
        if !paused {
            let remaining = Duration::from_micros(16_667).saturating_sub(begin.elapsed());
            if !remaining.is_zero() {
                thread::sleep(remaining);
            }
        }
    }
    // Explicit order: release GPU surface/owner before releasing the retained ANativeWindow.
    drop(renderer.take());
    drop(window.take());
}
fn protect<T: Default>(
    env: &mut JNIEnv<'_>,
    operation: impl FnOnce(&mut JNIEnv<'_>) -> Result<T, String>,
) -> T {
    match catch_unwind(AssertUnwindSafe(|| operation(env))) {
        Ok(Ok(value)) => value,
        Ok(Err(error)) => {
            let _ = env.throw_new("java/lang/IllegalStateException", error);
            T::default()
        }
        Err(_) => {
            let _ = env.throw_new(
                "java/lang/IllegalStateException",
                "native panic contained; recreate probe",
            );
            T::default()
        }
    }
}
fn control(handle: jlong, action: Action) -> Result<jboolean, String> {
    let map = engines().lock().unwrap();
    let e = map.get(&handle).ok_or("stale native handle")?;
    e.command(action)?;
    Ok(1)
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_start(
    mut env: JNIEnv,
    _class: JClass,
) -> jlong {
    protect(&mut env, |_| {
        let (tx, rx) = mpsc::sync_channel(32);
        let camera = Arc::new(Mutex::new(Camera::default()));
        let snapshot = Arc::new(Mutex::new("{\"status\":\"STARTING\"}".into()));
        let stop = Arc::new(AtomicBool::new(false));
        let (c, s, end) = (camera.clone(), snapshot.clone(), stop.clone());
        let thread = thread::spawn(move || {
            let copy = s.clone();
            if catch_unwind(AssertUnwindSafe(|| worker(rx, c, s, end))).is_err() {
                *copy.lock().unwrap() =
                    "{\"status\":\"FAIL: native render owner panicked\"}".into();
            }
        });
        let handle = NEXT.fetch_add(1, Ordering::SeqCst);
        engines().lock().unwrap().insert(
            handle,
            Engine {
                commands: tx,
                camera,
                snapshot,
                stop,
                thread: Some(thread),
            },
        );
        Ok(handle)
    })
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_attach(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
    surface: JObject,
    w: jint,
    h: jint,
) -> jboolean {
    protect(&mut env, |env| {
        if w < 0 || h < 0 {
            return Err("negative surface size".into());
        }
        let ptr = unsafe {
            ndk_sys::ANativeWindow_fromSurface(
                env.get_native_interface().cast(),
                surface.as_raw().cast(),
            )
        };
        let ptr = NonNull::new(ptr).ok_or("ANativeWindow_fromSurface failed")?;
        WINDOWS.fetch_add(1, Ordering::SeqCst);
        control(
            handle,
            Action::Attach(Arc::new(NativeWindow(ptr)), w as u32, h as u32),
        )
    })
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_detach(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
) -> jboolean {
    protect(&mut env, |_| control(handle, Action::Detach))
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_resize(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
    w: jint,
    h: jint,
) -> jboolean {
    protect(&mut env, |_| {
        if w < 0 || h < 0 {
            return Err("negative surface size".into());
        }
        control(handle, Action::Resize(w as u32, h as u32))
    })
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_quality(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
    q: jint,
) -> jboolean {
    protect(&mut env, |_| {
        if !(0..=2).contains(&q) {
            return Err("invalid quality".into());
        }
        control(handle, Action::Quality(q as u32))
    })
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_pause(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
    pause: jboolean,
) -> jboolean {
    protect(&mut env, |_| control(handle, Action::Pause(pause != 0)))
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_reset(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
) -> jboolean {
    protect(&mut env, |_| control(handle, Action::Reset))
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_lose(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
) -> jboolean {
    protect(&mut env, |_| control(handle, Action::Lose))
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_camera(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
    y: jfloat,
    p: jfloat,
    d: jfloat,
) -> jboolean {
    protect(&mut env, |_| {
        if !y.is_finite() || !p.is_finite() || !d.is_finite() {
            return Err("non-finite camera".into());
        }
        let map = engines().lock().unwrap();
        let e = map.get(&handle).ok_or("stale native handle")?;
        *e.camera.lock().unwrap() = Camera {
            yaw: y,
            pitch: p.clamp(-1.4, 1.4),
            distance: d.clamp(7.0, 24.0),
            pending: Some(Instant::now()),
        };
        Ok(1)
    })
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_stats(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
) -> jstring {
    protect(&mut env, |env| {
        let map = engines().lock().unwrap();
        let e = map.get(&handle).ok_or("stale native handle")?;
        let text = e.snapshot.lock().unwrap().clone();
        env.new_string(text)
            .map(|s| s.into_raw())
            .map_err(|e| e.to_string())
    })
}
#[no_mangle]
pub extern "system" fn Java_org_exodus_genesisprobe_NativeBridge_stop(
    mut env: JNIEnv,
    _class: JClass,
    handle: jlong,
) -> jboolean {
    protect(&mut env, |_| {
        let mut engine = engines()
            .lock()
            .unwrap()
            .remove(&handle)
            .ok_or("stale native handle")?;
        let result = engine.command(Action::Stop);
        engine.stop.store(true, Ordering::SeqCst);
        if let Some(thread) = engine.thread.take() {
            thread
                .join()
                .map_err(|_| "render owner join failed".to_string())?;
        }
        result?;
        Ok(1)
    })
}
