// Bounded diagnostic/bridge helpers. No per-frame native bridge traffic.
export function validateCommand(raw, origin, expectedOrigin){
 if(origin!==expectedOrigin||typeof raw!=='string'||raw.length>2048)return null;
 let m;try{m=JSON.parse(raw);}catch{return null;}
 if(m?.v!==1||m.kind!=='command'||typeof m.id!=='string'||m.id.length>64)return null;
 if(m.command==='mode'&&!['js','wasm'].includes(m.value))return null;
 if(m.command==='quality'&&!['low','medium','high'].includes(m.value))return null;
 if(!['mode','quality','reset','diagnostics'].includes(m.command))return null;
 return m;
}
export function cleanMessage(value){return String(value).replace(/https?:\/\/[^\s/]+/g,'<test-origin>').slice(0,512);}
export function createLog(){const entries=[];return {entries,add:(event,detail='')=>{if(entries.length===64)entries.shift();entries.push({elapsed_ms:Math.round(performance.now()),event,detail:cleanMessage(detail)});}};}
export function capabilitySnapshot(){return {secure_context:globalThis.isSecureContext===true,webgpu_available:!!globalThis.navigator?.gpu,
 document_path:['/poc/','/pwa/'].includes(globalThis.location?.pathname)?globalThis.location.pathname:'other',
 display_mode_standalone:globalThis.matchMedia?.('(display-mode: standalone)').matches===true,navigator_standalone:globalThis.navigator?.standalone??null,
 user_agent:globalThis.navigator?.userAgent??null,standalone:globalThis.matchMedia?.('(display-mode: standalone)').matches===true||globalThis.navigator?.standalone===true,
 host:globalThis.ReactNativeWebView?'expo-webview':globalThis.location?.pathname.startsWith('/pwa/')?'home-screen-candidate':'browser',
 online:globalThis.navigator?.onLine??null,visibility:globalThis.document?.visibilityState??null};}

const STARTUP_KEY='genesis01d-startup-attempts';
const PHASES=new Set(['document','wasm-module-start','wasm-module-ready','wasm-init-start','wasm-init-ready','renderer-start','renderer-ready','adapter-start','adapter-ready','device-start','device-ready','first-submission']);
export function createStartupTrace({runId,buildId,mode,storage,now=()=>performance.now()}){
 let store=storage;try{if(store===undefined)store=globalThis.sessionStorage;}catch{store=null;}
 const started=now(),timings={},current={run_id:runId,build_id:buildId,mode,phase:'document',status:'STARTING',elapsed_ms:0},previous=[];
 try{const parsed=JSON.parse(store?.getItem(STARTUP_KEY)??'[]');if(Array.isArray(parsed))for(const r of parsed.slice(-7)){
  if(!r||typeof r.run_id!=='string'||!['js','wasm'].includes(r.mode))continue;
  previous.push({run_id:r.run_id.slice(0,64),build_id:String(r.build_id??'').slice(0,64),mode:r.mode,phase:PHASES.has(r.phase)?r.phase:'document',status:['STARTING','RUNNING','FAIL'].includes(r.status)?r.status:'STARTING',elapsed_ms:Number.isFinite(r.elapsed_ms)?Math.max(0,Math.min(r.elapsed_ms,86400000)):0,end_reason:['pagehide','component-dispose'].includes(r.end_reason)?r.end_reason:null,error:r.error?cleanMessage(r.error):null});
 }}catch{}
 function save(){current.elapsed_ms=Math.round(now()-started);try{store?.setItem(STARTUP_KEY,JSON.stringify([...previous,current].slice(-8)));}catch{}}
 function mark(name){if(!PHASES.has(name))throw Error('Unknown startup phase');current.phase=name;timings[name]=Math.round(now()-started);if(name==='first-submission')current.status='RUNNING';save();}
 mark('document');
 return {mark,fail:error=>{current.status='FAIL';current.error=cleanMessage(error);save();},leave:reason=>{current.end_reason=reason==='pagehide'?'pagehide':'component-dispose';save();},snapshot:()=>({phase:current.phase,status:current.status,timing_ms:{...timings},previous_attempts:previous.map(r=>({...r})),history_scope:'at most7 previous attempts in this tab/origin sessionStorage; local only; no per-frame writes'})};
}
