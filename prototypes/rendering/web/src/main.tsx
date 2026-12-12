import React,{useEffect,useRef,useState} from 'react';
import {createRoot} from 'react-dom/client';
import shader from '../../shared/scene.wgsl?raw';
import {presets,sphere,summarize,newFrameCounters,recordFrame} from './scene.mjs';
import './style.css';
import {validateCommand,createLog,capabilitySnapshot,createStartupTrace} from './mobile-diagnostics.mjs';

type RustRenderer={frame:(time:number,aspect:number,yaw:number,pitch:number,distance:number)=>number;resize:(w:number,h:number)=>void;free:()=>void;info:()=>string;lose:()=>void};
declare global {interface Window {probe:Record<string,unknown>}}
function App(){
 const canvas=useRef<HTMLCanvasElement>(null),[status,setStatus]=useState('Starting'),[quality,setQuality]=useState('medium');
 const [live,setLive]=useState('Waiting for frame samples'),[scale,setScale]=useState(1),[cycle,setCycle]=useState(0),[diagnosticText,setDiagnosticText]=useState('');
 const resetRef=useRef(()=>{}),snapshotRef=useRef(()=>({}));
 const mode=new URLSearchParams(location.search).get('mode')==='wasm'?'wasm':'js';
 const data=useRef<Record<string,unknown>>({}),exportRef=useRef(()=>{}),lossRef=useRef(()=>{});
 useEffect(()=>{
  let stopped=false,frameId=0,device:GPUDevice|undefined,rust:RustRenderer|undefined;
  const log=createLog(),runId=globalThis.crypto?.randomUUID?.()??('untrusted-'+Date.now().toString(36)),failure=new URLSearchParams(location.search).get('testFailure');
  const buildId=document.querySelector('meta[name="genesis-build-id"]')?.getAttribute('content')??'UNAVAILABLE';
  const startup=createStartupTrace({runId,buildId,mode});let firstSubmitted=false;
  data.current={status:'STARTING',run_id:runId,injected_failure:failure??null,...capabilitySnapshot()};window.probe=data.current;
  const note=(event:string,detail='')=>{log.add(event,detail);setDiagnosticText(JSON.stringify({capabilities:capabilitySnapshot(),build_id:buildId,log:log.entries},null,2));};
  note('build',buildId); // Identity travels with the versioned HTML, not a stale cached JSON fetch.
  setLive('Waiting for first GPU submission');
  const phase=(name:string,label:string)=>{startup.mark(name);data.current.startup_phase=name;note('startup',name);setStatus(label);};
  const startupTimer=setTimeout(()=>{if(!stopped&&!firstSubmitted&&data.current.status!=='FAIL'){note('slow-startup',startup.snapshot().phase);setStatus('Still initializing '+startup.snapshot().phase+'; export diagnostics before reload');}},15000);
  const leaving=()=>startup.leave('pagehide');window.addEventListener('pagehide',leaving);
  const pageError=(e:ErrorEvent)=>note('page-error',e.message);
  const rejection=(e:PromiseRejectionEvent)=>note('rejection',String(e.reason));
  window.addEventListener('error',pageError);window.addEventListener('unhandledrejection',rejection);
  const c=canvas.current!,camera={yaw:0.3,pitch:0.45,distance:11},pointers=new Map<number,[number,number]>();
  const frames=newFrameCounters();data.current.frames=frames;
  let oldPinch=0,inputAt:number|null=null; const inputProxies:number[]=[];let interrupted=false;
  const size=()=>{const dpr=Math.min(devicePixelRatio,2);const w=Math.max(1,Math.round(c.clientWidth*dpr*scale)),h=Math.max(1,Math.round(c.clientHeight*dpr*scale));if(frames.callbacks>0&&(c.width!==w||c.height!==h)){interrupted=true;log.add('resize','measurement interrupted');}c.width=w;c.height=h;rust?.resize(c.width,c.height);};
  const resize=new ResizeObserver(size);resize.observe(c);size();
  const down=(e:PointerEvent)=>{c.setPointerCapture(e.pointerId);pointers.set(e.pointerId,[e.clientX,e.clientY]);inputAt=performance.now();};
  const move=(e:PointerEvent)=>{const old=pointers.get(e.pointerId);if(!old)return;pointers.set(e.pointerId,[e.clientX,e.clientY]);
   if(pointers.size===1){camera.yaw+=(e.clientX-old[0])*.005;camera.pitch=Math.max(-1.4,Math.min(1.4,camera.pitch+(e.clientY-old[1])*.005));}
   else {const [a,b]=[...pointers.values()];const d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(oldPinch)camera.distance=Math.max(7,Math.min(24,camera.distance*oldPinch/d));oldPinch=d;}inputAt=performance.now();};
  const up=(e:PointerEvent)=>{pointers.delete(e.pointerId);oldPinch=0;};
  const wheel=(e:WheelEvent)=>{e.preventDefault();camera.distance=Math.max(7,Math.min(24,camera.distance+e.deltaY*.01));inputAt=performance.now();};
  c.addEventListener('pointerdown',down);c.addEventListener('pointermove',move);c.addEventListener('pointerup',up);c.addEventListener('pointercancel',up);c.addEventListener('wheel',wheel,{passive:false});
  let last=0,lastUi=0;const recent:number[]=[],intervals:number[]=[],early:number[]=[],late:number[]=[];let visibleStart=performance.now(),hiddenAt=0,hiddenMs=0;
  const visibility=()=>{last=0;interrupted=true;log.add('visibility',document.visibilityState);if(document.hidden){hiddenAt=performance.now();setStatus('Paused in background');}else {hiddenMs+=performance.now()-hiddenAt;setStatus('Rendering resumed; restart for uninterrupted benchmark');}};
  document.addEventListener('visibilitychange',visibility);
  const fail=(error:unknown)=>{if(!stopped){interrupted=true;clearTimeout(startupTimer);startup.fail(String(error));cancelAnimationFrame(frameId);note('failure',String(error));setStatus(`FAIL: ${String(error)}`);data.current.status='FAIL';data.current.error=String(error);}};
  const exportResults=()=>{const activeMs=performance.now()-visibleStart-hiddenMs;
   const report={...data.current,...capabilitySnapshot(),schema_version:1,run_id:runId,exported_utc:new Date().toISOString(),build_id:buildId,startup:startup.snapshot(),diagnostic_log:log.entries,render_scale:scale,quality,mode,seed:42,bodies:8,resolution:[c.width,c.height],dpr:devicePixelRatio,
    texture_sizes:[{name:'depth',width:c.width,height:c.height,format:'depth24plus'}],
    warmup_s:30,measurement_s:Math.max(0,Math.min(300,(activeMs-30000)/1000)),required_measurement_s:300,
    benchmark_status:interrupted?'INVALID_INTERRUPTED':activeMs>=330000?'RECORDED_REQUIRES_DEVICE_REVIEW':'NOT RUN',
    cadence:summarize(intervals),early:summarize(early),late:summarize(late),
    metric_source:'requestAnimationFrame cadence; not GPU timestamps or touch-to-photon',
    input_to_next_callback_ms:inputProxies,memory_bytes:null,memory_source:null,thermal_trend:null,
    device_model:null,os_version:null,power_conditions:null,build_type:import.meta.env?.PROD?'production':'development'};
   return report;};
  snapshotRef.current=exportResults;resetRef.current=()=>setCycle(v=>v+1);
  const saveResults=()=>{const report=exportResults();
   const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(report,null,2)],{type:'application/json'}));a.download=`genesis-${mode}-${quality}-${runId}.json`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),10000);};
  exportRef.current=saveResults;window.probe=data.current;
  async function start(){
   if(!isSecureContext)throw Error('Secure context required; use localhost or trusted HTTPS');
   note('capabilities',JSON.stringify(capabilitySnapshot()));
   if(failure==='unavailable-gpu')throw Error('Injected WebGPU unavailable; no fallback');
   if(failure==='fetch'){const response=await fetch('/poc/intentionally-missing.wasm');if(!response.ok)throw Error('Injected asset fetch failure');}
   if(!navigator.gpu)throw Error('WebGPU unavailable; no fallback');
   let render:(t:number)=>number;
   const [lon,lat]=presets[quality as keyof typeof presets];
   data.current={...data.current,status:'STARTING',secure_context:isSecureContext,mode,frames,triangles_per_body:lon*lat*2,total_triangles:lon*lat*2*8,orbit_line_segments:7*256};window.probe=data.current;
   if(mode==='wasm'){
    if(failure==='adapter')throw Error('Injected adapter request failure before WASM creation');
    phase('wasm-module-start','Loading Rust/WASM module');const wasm=await import('./wasm/genesis_render_core.js');if(stopped)return;phase('wasm-module-ready','WASM module loaded');phase('wasm-init-start','Initializing WebAssembly');await wasm.default();if(stopped)return;phase('wasm-init-ready','WebAssembly initialized');phase('renderer-start','Creating WebGPU renderer/pipelines');
    rust=await wasm.create_renderer(c,lon,lat);if(stopped){rust?.free();return;}
    phase('renderer-ready','Renderer ready; waiting for first submission');data.current.adapter=JSON.parse(rust!.info());data.current.wasm_called=true;
    render=(t)=>rust!.frame(t,c.width/c.height,camera.yaw,camera.pitch,camera.distance);
    lossRef.current=()=>{rust!.lose();data.current.status='FAIL';setStatus('FAIL: simulated device loss; reload to recover');};
   }else{
    if(failure==='adapter')throw Error('Injected adapter request failure');
    phase('adapter-start','Requesting WebGPU adapter');const adapter=await navigator.gpu.requestAdapter({powerPreference:'high-performance'});if(!adapter)throw Error('No GPU adapter');
    phase('adapter-ready','WebGPU adapter ready');data.current.adapter={vendor:adapter.info?.vendor??null,architecture:adapter.info?.architecture??null,description:adapter.info?.description??null,backend:'not exposed by browser'};
    data.current.features=[...adapter.features];data.current.limits={maxTextureDimension2D:adapter.limits.maxTextureDimension2D,maxBufferSize:adapter.limits.maxBufferSize};
    phase('device-start','Requesting WebGPU device');device=await adapter.requestDevice();if(stopped){device.destroy();return;}phase('device-ready','WebGPU device ready');phase('renderer-start','Creating shader/pipelines');
    device.lost.then(info=>{if(!stopped)fail(`device lost: ${info.reason}; ${info.message}; reload to recover`);});device.addEventListener('uncapturederror',e=>fail(e.error.message));
    const context=c.getContext('webgpu') as GPUCanvasContext|null;if(!context)throw Error('No WebGPU canvas');
    const format=navigator.gpu.getPreferredCanvasFormat();context.configure({device,format,alphaMode:'opaque'});
    const mesh=sphere(lon,lat);const vb=device.createBuffer({size:mesh.vertices.byteLength,usage:GPUBufferUsage.VERTEX|GPUBufferUsage.COPY_DST});
    const ib=device.createBuffer({size:mesh.indices.byteLength,usage:GPUBufferUsage.INDEX|GPUBufferUsage.COPY_DST});
    device.queue.writeBuffer(vb,0,mesh.vertices);device.queue.writeBuffer(ib,0,mesh.indices);
    const uniform=device.createBuffer({size:32,usage:GPUBufferUsage.UNIFORM|GPUBufferUsage.COPY_DST});
    const module=device.createShaderModule({code:shader});const info=await module.getCompilationInfo();
    if(info.messages.some(x=>x.type==='error'))throw Error(info.messages.map(x=>x.message).join(';'));
    const pipeline=device.createRenderPipeline({layout:'auto',vertex:{module,entryPoint:'vs_main',buffers:[{arrayStride:24,attributes:[{shaderLocation:0,format:'float32x3',offset:0},{shaderLocation:1,format:'float32x3',offset:12}]}]},fragment:{module,entryPoint:'fs_main',targets:[{format}]},primitive:{topology:'triangle-list'},depthStencil:{format:'depth24plus',depthWriteEnabled:true,depthCompare:'less'}});
    const lines=device.createRenderPipeline({layout:'auto',vertex:{module,entryPoint:'vs_orbit'},fragment:{module,entryPoint:'fs_orbit',targets:[{format}]},primitive:{topology:'line-list'},depthStencil:{format:'depth24plus',depthWriteEnabled:false,depthCompare:'less-equal'}});
    const bind=(p:GPURenderPipeline)=>device!.createBindGroup({layout:p.getBindGroupLayout(0),entries:[{binding:0,resource:{buffer:uniform}}]});const bg=bind(pipeline),lb=bind(lines);
    let depth:GPUTexture|undefined,dw=0,dh=0;
    render=t=>{if(dw!==c.width||dh!==c.height){depth?.destroy();depth=device!.createTexture({size:[c.width,c.height],format:'depth24plus',usage:GPUTextureUsage.RENDER_ATTACHMENT});dw=c.width;dh=c.height;}
     device!.queue.writeBuffer(uniform,0,new Float32Array([c.width/c.height,camera.yaw,camera.pitch,camera.distance,t,42,0,0]));
     const encoder=device!.createCommandEncoder(),pass=encoder.beginRenderPass({colorAttachments:[{view:context.getCurrentTexture().createView(),clearValue:{r:.004,g:.009,b:.025,a:1},loadOp:'clear',storeOp:'store'}],depthStencilAttachment:{view:depth!.createView(),depthClearValue:1,depthLoadOp:'clear',depthStoreOp:'store'}});
     pass.setPipeline(pipeline);pass.setBindGroup(0,bg);pass.setVertexBuffer(0,vb);pass.setIndexBuffer(ib,'uint32');pass.drawIndexed(mesh.indices.length,8);
     pass.setPipeline(lines);pass.setBindGroup(0,lb);pass.draw(512,7);pass.end();device!.queue.submit([encoder.finish()]);return 1;};
    lossRef.current=()=>device!.destroy();
   }
   if(mode==='js')phase('renderer-ready','Renderer ready; waiting for first submission');
   visibleStart=performance.now();setStatus('Rendering — drag, pinch or scroll; 30 s warmup + 300 s measurement');data.current.status='RUNNING';
   const tick=(now:number)=>{if(stopped)return;try{if(!document.hidden){const outcome=render((now-visibleStart)/1000);recordFrame(frames,outcome);if(!firstSubmitted&&(outcome===1||outcome===2)){firstSubmitted=true;clearTimeout(startupTimer);startup.mark('first-submission');data.current.startup_phase='first-submission';note('startup','first-submission');}if(outcome===7)throw Error('surface lost; reload to recreate the surface');const age=now-visibleStart-hiddenMs;
     if(last){recent.push(now-last);if(recent.length>120)recent.shift();}if(now-lastUi>1000){const s=summarize(recent);if(s)setLive(`${s.median_fps.toFixed(1)} FPS · p95 ${s.p95_frame_ms.toFixed(1)} ms (rAF cadence)`);lastUi=now;}
     if(last&&age>=30000&&age<=330000&&intervals.length<60000){const dt=now-last;intervals.push(dt);if(age<90000)early.push(dt);if(age>=270000)late.push(dt);}
     if(inputAt!==null){if(inputProxies.length===256)inputProxies.shift();inputProxies.push(performance.now()-inputAt);inputAt=null;}last=now;}
     frameId=requestAnimationFrame(tick);}catch(e){fail(e);}};frameId=requestAnimationFrame(tick);
  }
  const bridge=(raw:string,origin:string)=>{const m=validateCommand(raw,origin,location.origin);if(!m)return false;if(m.command==='mode'){location.search='?mode='+m.value;}else if(m.command==='quality'){setQuality(m.value);}else if(m.command==='reset'){resetRef.current();}else {const payload={v:1,kind:'diagnostics',id:m.id,report:exportResults()};const encoded=JSON.stringify(payload);if(encoded.length<=32768)(window as any).ReactNativeWebView?.postMessage(encoded);else (window as any).ReactNativeWebView?.postMessage(JSON.stringify({v:1,kind:'diagnostics',id:m.id,report:{status:'EXPORT_TOO_LARGE',full_report_required:true,build_id:buildId,run_id:runId,error:'Use in-page Export JSON for the complete report'}}));}return true;};
  (window as any).GenesisBridge={receive:bridge};
  start().catch(fail);
  return()=>{stopped=true;clearTimeout(startupTimer);startup.leave('component-dispose');window.removeEventListener('pagehide',leaving);cancelAnimationFrame(frameId);resize.disconnect();device?.destroy();rust?.free();window.removeEventListener('error',pageError);window.removeEventListener('unhandledrejection',rejection);delete (window as any).GenesisBridge;document.removeEventListener('visibilitychange',visibility);c.removeEventListener('pointerdown',down);c.removeEventListener('pointermove',move);c.removeEventListener('pointerup',up);c.removeEventListener('pointercancel',up);c.removeEventListener('wheel',wheel);};
 },[quality,mode,scale,cycle]);
 return <><header><h1>Genesis · platform feasibility</h1><p>Illustrative scene · no scientific simulation</p><nav><a href="?mode=js">JS WebGPU</a><a href="?mode=wasm">Rust/WASM wgpu</a><select aria-label="Quality" value={quality} onChange={e=>setQuality(e.target.value)}>{Object.keys(presets).map(x=><option key={x}>{x}</option>)}</select><select aria-label="Pixel scale" value={scale} onChange={e=>setScale(Number(e.target.value))}><option value={1}>100% pixels</option><option value={.75}>75% pixels</option><option value={.5}>50% pixels</option></select><button onClick={()=>resetRef.current()}>Reset measurement</button><button onClick={()=>exportRef.current()}>Export JSON</button><button onClick={()=>navigator.clipboard?.writeText(JSON.stringify(snapshotRef.current(),null,2)).catch(()=>setStatus('Copy unavailable; use Export JSON'))}>Copy JSON</button><button onClick={()=>location.reload()}>Reload/recover</button><button onClick={()=>lossRef.current()}>Simulate device loss</button></nav><p role="status">{status}</p><p>{live}</p><details><summary>Device diagnostics / log</summary><pre>{diagnosticText}</pre></details></header><canvas ref={canvas} aria-label="Procedural planet and seven orbiting bodies"/></>;
}
createRoot(document.getElementById('root')!).render(<App/>);
