/// <reference types="vite/client" />
// TS 7 includes WebGPU interfaces but omits these global constants/overload.
declare const GPUBufferUsage: { VERTEX:number; INDEX:number; UNIFORM:number; COPY_DST:number };
declare const GPUTextureUsage: { RENDER_ATTACHMENT:number };
