//! Shared disposable GPU pipelines/mesh; adapters own surfaces and lifecycle.
use std::sync::{Arc, Mutex};
use wgpu::util::DeviceExt;
const SHADER: &str = include_str!("../../shared/scene.wgsl");
/// A queue submission is not proof that a frame was displayed by the compositor.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
#[repr(u32)]
pub enum FrameOutcome {
    Submitted = 1,
    SubmittedReconfigured = 2,
    SkippedTimeout = 3,
    SkippedOccluded = 4,
    Reconfigured = 5,
    SkippedZeroSize = 6,
    SurfaceLost = 7,
}
impl FrameOutcome {
    pub fn submitted(self) -> bool {
        matches!(self, Self::Submitted | Self::SubmittedReconfigured)
    }
}
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Acquisition {
    Success,
    Suboptimal,
    Timeout,
    Occluded,
    Outdated,
    Lost,
}
#[derive(Debug, PartialEq, Eq)]
pub struct FramePlan {
    pub outcome: FrameOutcome,
    pub reconfigure_after_release: bool,
}
pub fn plan_frame(acquisition: Acquisition) -> FramePlan {
    use Acquisition::*;
    FramePlan {
        outcome: match acquisition {
            Success => FrameOutcome::Submitted,
            Suboptimal => FrameOutcome::SubmittedReconfigured,
            Timeout => FrameOutcome::SkippedTimeout,
            Occluded => FrameOutcome::SkippedOccluded,
            Outdated => FrameOutcome::Reconfigured,
            Lost => FrameOutcome::SurfaceLost,
        },
        reconfigure_after_release: matches!(acquisition, Suboptimal | Outdated),
    }
}
pub fn sphere(lon: u32, lat: u32) -> (Vec<[f32; 6]>, Vec<u32>) {
    let mut vertices = Vec::new();
    let mut indices = Vec::new();
    for j in 0..=lat {
        for i in 0..=lon {
            let p = j as f32 * std::f32::consts::PI / lat as f32;
            let a = i as f32 * std::f32::consts::TAU / lon as f32;
            let (x, y, z) = (p.sin() * a.cos(), p.cos(), p.sin() * a.sin());
            vertices.push([x, y, z, x, y, z]);
        }
    }
    for j in 0..lat {
        for i in 0..lon {
            let a = j * (lon + 1) + i;
            let b = a + lon + 1;
            indices.extend_from_slice(&[a, b, a + 1, a + 1, b, b + 1]);
        }
    }
    (vertices, indices)
}
pub struct Renderer {
    surface: wgpu::Surface<'static>,
    device: wgpu::Device,
    queue: wgpu::Queue,
    config: wgpu::SurfaceConfiguration,
    pipeline: wgpu::RenderPipeline,
    lines: wgpu::RenderPipeline,
    bind: wgpu::BindGroup,
    line_bind: wgpu::BindGroup,
    vertex: wgpu::Buffer,
    index: wgpu::Buffer,
    uniform: wgpu::Buffer,
    depth: wgpu::Texture,
    count: u32,
    info: String,
    error: Arc<Mutex<Option<String>>>,
    drawable: bool,
}
impl Renderer {
    pub async fn new(
        instance: wgpu::Instance,
        surface: wgpu::Surface<'static>,
        width: u32,
        height: u32,
        lon: u32,
        lat: u32,
    ) -> Result<Self, String> {
        if ![(64, 32), (128, 128), (192, 128)].contains(&(lon, lat)) {
            return Err("unsupported mesh preset".into());
        }
        let adapter = instance
            .request_adapter(&wgpu::RequestAdapterOptions {
                compatible_surface: Some(&surface),
                force_fallback_adapter: false,
                power_preference: wgpu::PowerPreference::HighPerformance,
                ..Default::default()
            })
            .await
            .map_err(|e| e.to_string())?;
        let adapter_info = adapter.get_info();
        let info = format!(
            "{{\"backend\":\"{:?}\",\"device_type\":\"{:?}\",\"triangles_per_body\":{},\"features\":\"{:?}\",\"max_texture_dimension_2d\":{}}}",
            adapter_info.backend,
            adapter_info.device_type,
            lon * lat * 2, adapter.features(), adapter.limits().max_texture_dimension_2d
        );
        let (device, queue) = adapter
            .request_device(&wgpu::DeviceDescriptor::default())
            .await
            .map_err(|e| e.to_string())?;
        let error = Arc::new(Mutex::new(None));
        let lost = error.clone();
        device.set_device_lost_callback(move |reason, message| {
            *lost.lock().unwrap() = Some(format!(
                "device lost: {reason:?}; {message}; reload to recover"
            ));
        });
        let uncaptured = error.clone();
        device.on_uncaptured_error(Arc::new(move |e: wgpu::Error| {
            *uncaptured.lock().unwrap() = Some(e.to_string());
        }));
        let mut config = surface
            .get_default_config(&adapter, width.max(1), height.max(1))
            .ok_or("no compatible surface")?;
        // Match JS preferred non-sRGB attachment where supported.
        let caps = surface.get_capabilities(&adapter);
        if let Some(format) = caps.formats.iter().find(|f| !f.is_srgb()) {
            config.format = *format;
        }
        config.present_mode = wgpu::PresentMode::Fifo;
        surface.configure(&device, &config);
        let module = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("shared WGSL"),
            source: wgpu::ShaderSource::Wgsl(SHADER.into()),
        });
        let attributes = wgpu::vertex_attr_array![0=>Float32x3,1=>Float32x3];
        let layout = Some(wgpu::VertexBufferLayout {
            array_stride: 24,
            step_mode: wgpu::VertexStepMode::Vertex,
            attributes: &attributes,
        });
        let create = |line: bool| {
            device.create_render_pipeline(&wgpu::RenderPipelineDescriptor {
                label: Some(if line { "orbits" } else { "bodies" }),
                layout: None,
                vertex: wgpu::VertexState {
                    module: &module,
                    entry_point: Some(if line { "vs_orbit" } else { "vs_main" }),
                    compilation_options: Default::default(),
                    buffers: if line {
                        &[]
                    } else {
                        std::slice::from_ref(&layout)
                    },
                },
                fragment: Some(wgpu::FragmentState {
                    module: &module,
                    entry_point: Some(if line { "fs_orbit" } else { "fs_main" }),
                    compilation_options: Default::default(),
                    targets: &[Some(config.format.into())],
                }),
                primitive: wgpu::PrimitiveState {
                    topology: if line {
                        wgpu::PrimitiveTopology::LineList
                    } else {
                        wgpu::PrimitiveTopology::TriangleList
                    },
                    ..Default::default()
                },
                depth_stencil: Some(wgpu::DepthStencilState {
                    format: wgpu::TextureFormat::Depth24Plus,
                    depth_write_enabled: Some(!line),
                    depth_compare: Some(if line {
                        wgpu::CompareFunction::LessEqual
                    } else {
                        wgpu::CompareFunction::Less
                    }),
                    stencil: Default::default(),
                    bias: Default::default(),
                }),
                multisample: Default::default(),
                multiview_mask: None,
                cache: None,
            })
        };
        let pipeline = create(false);
        let lines = create(true);
        let uniform = device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("scene"),
            size: 32,
            usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });
        let binding = |p: &wgpu::RenderPipeline| {
            device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: None,
                layout: &p.get_bind_group_layout(0),
                entries: &[wgpu::BindGroupEntry {
                    binding: 0,
                    resource: uniform.as_entire_binding(),
                }],
            })
        };
        let bind = binding(&pipeline);
        let line_bind = binding(&lines);
        let (vertices, indices) = sphere(lon, lat);
        let vertex = device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: None,
            contents: bytemuck::cast_slice(&vertices),
            usage: wgpu::BufferUsages::VERTEX,
        });
        let index = device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: None,
            contents: bytemuck::cast_slice(&indices),
            usage: wgpu::BufferUsages::INDEX,
        });
        let depth = Self::depth(&device, &config);
        Ok(Self {
            surface,
            device,
            queue,
            config,
            pipeline,
            lines,
            bind,
            line_bind,
            vertex,
            index,
            uniform,
            depth,
            count: indices.len() as u32,
            info,
            error,
            drawable: width > 0 && height > 0,
        })
    }
    fn depth(device: &wgpu::Device, config: &wgpu::SurfaceConfiguration) -> wgpu::Texture {
        device.create_texture(&wgpu::TextureDescriptor {
            label: None,
            size: wgpu::Extent3d {
                width: config.width,
                height: config.height,
                depth_or_array_layers: 1,
            },
            mip_level_count: 1,
            sample_count: 1,
            dimension: wgpu::TextureDimension::D2,
            format: wgpu::TextureFormat::Depth24Plus,
            usage: wgpu::TextureUsages::RENDER_ATTACHMENT,
            view_formats: &[],
        })
    }
    pub fn resize(&mut self, width: u32, height: u32) {
        self.drawable = width > 0 && height > 0;
        if width == 0 || height == 0 {
            return;
        }
        self.config.width = width;
        self.config.height = height;
        self.surface.configure(&self.device, &self.config);
        self.depth = Self::depth(&self.device, &self.config);
    }
    pub fn info(&self) -> String {
        self.info.clone()
    }
    pub fn lose(&self) {
        *self.error.lock().unwrap() = Some("simulated device loss; reload to recover".into());
        self.device.destroy();
    }
    pub fn frame(
        &mut self,
        time: f32,
        aspect: f32,
        yaw: f32,
        pitch: f32,
        distance: f32,
    ) -> Result<FrameOutcome, String> {
        if let Some(error) = self.error.lock().unwrap().clone() {
            return Err(error);
        }
        if !self.drawable {
            return Ok(FrameOutcome::SkippedZeroSize);
        }
        let (frame, acquisition) = match self.surface.get_current_texture() {
            wgpu::CurrentSurfaceTexture::Success(frame) => (Some(frame), Acquisition::Success),
            wgpu::CurrentSurfaceTexture::Suboptimal(frame) => {
                (Some(frame), Acquisition::Suboptimal)
            }
            wgpu::CurrentSurfaceTexture::Timeout => (None, Acquisition::Timeout),
            wgpu::CurrentSurfaceTexture::Occluded => (None, Acquisition::Occluded),
            wgpu::CurrentSurfaceTexture::Outdated => (None, Acquisition::Outdated),
            wgpu::CurrentSurfaceTexture::Lost => (None, Acquisition::Lost),
            other => return Err(format!("surface acquisition failure: {other:?}")),
        };
        let plan = plan_frame(acquisition);
        let Some(frame) = frame else {
            if plan.reconfigure_after_release {
                self.surface.configure(&self.device, &self.config);
            }
            return Ok(plan.outcome);
        };
        self.queue.write_buffer(
            &self.uniform,
            0,
            bytemuck::cast_slice(&[aspect, yaw, pitch, distance, time, 42.0, 0.0, 0.0]),
        );
        let view = frame.texture.create_view(&Default::default());
        let depth = self.depth.create_view(&Default::default());
        let mut encoder = self.device.create_command_encoder(&Default::default());
        {
            let mut pass = encoder.begin_render_pass(&wgpu::RenderPassDescriptor {
                label: None,
                color_attachments: &[Some(wgpu::RenderPassColorAttachment {
                    view: &view,
                    resolve_target: None,
                    depth_slice: None,
                    ops: wgpu::Operations {
                        load: wgpu::LoadOp::Clear(wgpu::Color {
                            r: 0.004,
                            g: 0.009,
                            b: 0.025,
                            a: 1.0,
                        }),
                        store: wgpu::StoreOp::Store,
                    },
                })],
                depth_stencil_attachment: Some(wgpu::RenderPassDepthStencilAttachment {
                    view: &depth,
                    depth_ops: Some(wgpu::Operations {
                        load: wgpu::LoadOp::Clear(1.0),
                        store: wgpu::StoreOp::Store,
                    }),
                    stencil_ops: None,
                }),
                timestamp_writes: None,
                occlusion_query_set: None,
                multiview_mask: None,
            });
            pass.set_pipeline(&self.pipeline);
            pass.set_bind_group(0, &self.bind, &[]);
            pass.set_vertex_buffer(0, self.vertex.slice(..));
            pass.set_index_buffer(self.index.slice(..), wgpu::IndexFormat::Uint32);
            pass.draw_indexed(0..self.count, 0, 0..8);
            pass.set_pipeline(&self.lines);
            pass.set_bind_group(0, &self.line_bind, &[]);
            pass.draw(0..512, 0..7);
        }
        self.queue.submit([encoder.finish()]);
        drop(view);
        self.queue.present(frame);
        // present consumes the acquired SurfaceTexture; configure must come afterwards.
        if plan.reconfigure_after_release {
            self.surface.configure(&self.device, &self.config);
        }
        Ok(plan.outcome)
    }
}

#[cfg(target_arch = "wasm32")]
mod browser {
    use super::*;
    use wasm_bindgen::prelude::*;
    #[wasm_bindgen]
    pub struct BrowserRenderer(Renderer);
    #[wasm_bindgen]
    impl BrowserRenderer {
        pub fn frame(&mut self, t: f32, a: f32, y: f32, p: f32, d: f32) -> Result<u32, JsValue> {
            self.0
                .frame(t, a, y, p, d)
                .map(|outcome| outcome as u32)
                .map_err(|e| JsValue::from_str(&e))
        }
        pub fn resize(&mut self, w: u32, h: u32) {
            self.0.resize(w, h);
        }
        pub fn info(&self) -> String {
            self.0.info()
        }
        pub fn lose(&self) {
            self.0.lose();
        }
    }
    #[wasm_bindgen]
    pub async fn create_renderer(
        canvas: web_sys::HtmlCanvasElement,
        lon: u32,
        lat: u32,
    ) -> Result<BrowserRenderer, JsValue> {
        let (w, h) = (canvas.width(), canvas.height());
        let instance = wgpu::Instance::new(wgpu::InstanceDescriptor {
            backends: wgpu::Backends::BROWSER_WEBGPU,
            ..wgpu::InstanceDescriptor::new_without_display_handle()
        });
        let surface = instance
            .create_surface(wgpu::SurfaceTarget::Canvas(canvas))
            .map_err(|e| JsValue::from_str(&e.to_string()))?;
        Renderer::new(instance, surface, w, h, lon, lat)
            .await
            .map(BrowserRenderer)
            .map_err(|e| JsValue::from_str(&e))
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn acquisition_outcomes_do_not_count_skips_as_submissions() {
        use Acquisition::*;
        let inputs = [Success, Suboptimal, Timeout, Occluded, Outdated, Lost];
        let plans: Vec<_> = inputs.into_iter().map(plan_frame).collect();
        assert_eq!(plans.iter().filter(|p| p.outcome.submitted()).count(), 2);
        assert_eq!(
            plans
                .iter()
                .map(|p| p.reconfigure_after_release)
                .collect::<Vec<_>>(),
            vec![false, true, false, false, true, false]
        );
        assert_eq!(plans[2].outcome, FrameOutcome::SkippedTimeout);
        assert_eq!(plans[3].outcome, FrameOutcome::SkippedOccluded);
        assert_eq!(plans[5].outcome, FrameOutcome::SurfaceLost);
        assert!(!FrameOutcome::SkippedZeroSize.submitted());
    }
    #[test]
    fn mesh_counts_indices_and_normals() {
        let (v, i) = sphere(128, 128);
        assert_eq!(i.len(), 32768 * 3);
        assert_eq!(v.len(), 129 * 129);
        assert!(i.iter().all(|n| (*n as usize) < v.len()));
        assert!(v
            .iter()
            .all(|p| (p[0] * p[0] + p[1] * p[1] + p[2] * p[2] - 1.0).abs() < 1e-5));
    }
}
