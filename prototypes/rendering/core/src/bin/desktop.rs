#[cfg(not(target_arch = "wasm32"))]
mod native {
    use genesis_render_core::{FrameOutcome, Renderer};
    use std::{sync::Arc, time::Instant};
    use winit::{
        application::ApplicationHandler,
        event::{ElementState, MouseButton, MouseScrollDelta, WindowEvent},
        event_loop::{ActiveEventLoop, EventLoop},
        window::{Window, WindowId},
    };
    struct App {
        window: Option<Arc<Window>>,
        renderer: Option<Renderer>,
        start: Instant,
        frames: u32,
        smoke: bool,
        yaw: f32,
        pitch: f32,
        distance: f32,
        dragging: bool,
        last: Option<(f64, f64)>,
        failed: bool,
    }
    impl ApplicationHandler for App {
        fn resumed(&mut self, event_loop: &ActiveEventLoop) {
            if self.window.is_some() {
                return;
            }
            let window = Arc::new(
                event_loop
                    .create_window(
                        Window::default_attributes().with_title("Genesis native wgpu feasibility"),
                    )
                    .unwrap(),
            );
            let size = window.inner_size();
            let instance = wgpu::Instance::new(wgpu::InstanceDescriptor {
                backends: wgpu::Backends::DX12 | wgpu::Backends::VULKAN,
                ..wgpu::InstanceDescriptor::new_without_display_handle()
            });
            let surface = instance.create_surface(window.clone()).unwrap();
            match pollster::block_on(Renderer::new(
                instance,
                surface,
                size.width,
                size.height,
                128,
                128,
            )) {
                Ok(r) => {
                    println!("{}", r.info());
                    self.renderer = Some(r);
                    self.window = Some(window.clone());
                    window.request_redraw();
                }
                Err(e) => {
                    eprintln!("{e}");
                    self.failed = true;
                    event_loop.exit();
                }
            }
        }
        fn window_event(&mut self, e: &ActiveEventLoop, _: WindowId, event: WindowEvent) {
            match event {
                WindowEvent::CloseRequested => e.exit(),
                WindowEvent::Resized(s) => {
                    if let Some(r) = &mut self.renderer {
                        r.resize(s.width, s.height);
                    }
                }
                WindowEvent::MouseInput {
                    state,
                    button: MouseButton::Left,
                    ..
                } => {
                    self.dragging = state == ElementState::Pressed;
                }
                WindowEvent::CursorMoved { position, .. } => {
                    if self.dragging {
                        if let Some((x, y)) = self.last {
                            self.yaw += (position.x - x) as f32 * 0.005;
                            self.pitch =
                                ((position.y - y) as f32 * 0.005 + self.pitch).clamp(-1.4, 1.4);
                        }
                    }
                    self.last = Some((position.x, position.y));
                }
                WindowEvent::MouseWheel { delta, .. } => {
                    let d = match delta {
                        MouseScrollDelta::LineDelta(_, y) => -y,
                        MouseScrollDelta::PixelDelta(p) => -p.y as f32 * 0.01,
                    };
                    self.distance = (self.distance + d).clamp(7.0, 24.0);
                }
                WindowEvent::RedrawRequested => {
                    let window = self.window.as_ref().unwrap();
                    let s = window.inner_size();
                    if s.width > 0 && s.height > 0 {
                        let outcome = match self.renderer.as_mut().unwrap().frame(
                            self.start.elapsed().as_secs_f32(),
                            s.width as f32 / s.height as f32,
                            self.yaw,
                            self.pitch,
                            self.distance,
                        ) {
                            Ok(outcome) => outcome,
                            Err(error) => {
                                eprintln!("{error}");
                                self.failed = true;
                                e.exit();
                                return;
                            }
                        };
                        if outcome.submitted() {
                            self.frames += 1;
                        }
                        if outcome == FrameOutcome::SurfaceLost {
                            eprintln!(
                                "surface lost; restart the desktop probe to recreate the surface"
                            );
                            self.failed = true;
                            e.exit();
                            return;
                        }
                    }
                    if self.smoke && self.frames >= 60 {
                        println!(
                            "{{\"status\":\"PASS\",\"submitted_frames\":{},\"displayed_frames\":null,\"benchmark\":false}}",
                            self.frames
                        );
                        e.exit();
                    } else {
                        window.request_redraw();
                    }
                }
                _ => {}
            }
        }
    }
    pub fn run() {
        let mut app = App {
            window: None,
            renderer: None,
            start: Instant::now(),
            frames: 0,
            smoke: std::env::args().any(|x| x == "--smoke"),
            yaw: 0.3,
            pitch: 0.45,
            distance: 11.0,
            dragging: false,
            last: None,
            failed: false,
        };
        EventLoop::new().unwrap().run_app(&mut app).unwrap();
        if app.failed {
            std::process::exit(1);
        }
    }
}
fn main() {
    #[cfg(not(target_arch = "wasm32"))]
    native::run();
}
