// Package-free Chrome CDP regression; local desktop evidence, never iOS acceptance.
import {spawn} from 'node:child_process';import {readFile,mkdir,writeFile} from 'node:fs/promises';import path from 'node:path';
const [chrome,base,output]=process.argv.slice(2);if(!chrome||!base||!output)throw Error('chrome, loopback base URL, output required');
if(!/^http:\/\/127\.0\.0\.1:\d+\/$/.test(base))throw Error('Loopback test server required');
await mkdir(output,{recursive:true});const profile=path.join(output,'private-chrome-profile-'+Date.now());
const child=spawn(chrome,['--headless=new','--remote-debugging-port=0','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'about:blank'],{stdio:'ignore',windowsHide:true});
const rows=[];const sleep=ms=>new Promise(r=>setTimeout(r,ms));let ws,inspector;const runtimeErrors=[];
try{
 let port;for(let i=0;i<150;i++){try{port=(await readFile(path.join(profile,'DevToolsActivePort'),'utf8')).split('\n')[0];break;}catch{await sleep(100);}}
 if(!port)throw Error('Chrome debugging endpoint unavailable');
 const version=await(await fetch('http://127.0.0.1:'+port+'/json/version')).json();ws=new WebSocket(version.webSocketDebuggerUrl);await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject;});
 let counter=0;const pending=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==='Runtime.consoleAPICalled'&&m.params.type==='error')runtimeErrors.push(m.params.args.map(a=>a.description??a.value).join(' '));if(m.method==='Network.loadingFailed')runtimeErrors.push('Network '+m.params.errorText);if(m.method==='Runtime.exceptionThrown')runtimeErrors.push(m.params.exceptionDetails.exception?.description??m.params.exceptionDetails.text);if(m.id&&pending.has(m.id)){const p=pending.get(m.id);pending.delete(m.id);clearTimeout(p.timer);m.error?p.reject(Error(m.error.message)):p.resolve(m.result);}};
 function send(method,params={},sessionId){return new Promise((resolve,reject)=>{const id=++counter;const timer=setTimeout(()=>{pending.delete(id);reject(Error('CDP timeout: '+method));},20000);pending.set(id,{resolve,reject,timer});ws.send(JSON.stringify({id,method,params,...(sessionId?{sessionId}:{})}));});}
 const target=await send('Target.createTarget',{url:'about:blank'}),attached=await send('Target.attachToTarget',{targetId:target.targetId,flatten:true});const session=attached.sessionId;
 const call=(m,p={})=>send(m,p,session);
 await call('Runtime.enable');await call('Page.enable');await call('Network.enable');
 async function evaluate(expression){const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.text+': '+r.exceptionDetails.exception?.description);return r.result.value;}
 inspector=evaluate;
 async function until(expression,timeout=20000){const start=Date.now();while(Date.now()-start<timeout){const v=await evaluate(expression);if(v)return v;await sleep(100);}throw Error('Timed out: '+expression);}
 async function navigate(route){const old=await evaluate('performance.timeOrigin');await call('Page.navigate',{url:base+route});await until('performance.timeOrigin!=='+old+' && document.readyState==="complete" && location.href==='+JSON.stringify(base+route));}
 async function reload(){const old=await evaluate('performance.timeOrigin');await call('Page.reload');await until('performance.timeOrigin!=='+old+' && document.readyState==="complete"');}
 function record(id,observed){rows.push({id,status:'PASS',observed});console.log(id,'PASS',JSON.stringify(observed));}
 for(const mode of ['js','wasm']){
  await navigate('poc/?mode='+mode);
  await until('window.probe?.status==="FAIL" || (window.probe?.frames?.submitted_frames??0)>10');
  const probe=await evaluate('window.probe');if(probe.status==='FAIL'||!(probe.frames.submitted_frames>10)||mode==='wasm'&&!probe.wasm_called)throw Error(mode+': '+JSON.stringify(probe));
  record(mode+'-actual-submissions',{submitted:probe.frames.submitted_frames,wasm_called:probe.wasm_called??false});
  await call('Emulation.setDeviceMetricsOverride',{width:900,height:700,deviceScaleFactor:1,mobile:false});await until('document.querySelector("canvas").width===900');record(mode+'-resize',await evaluate('[document.querySelector("canvas").width,document.querySelector("canvas").height]'));
  const oldRun=await evaluate('window.probe.run_id');await evaluate('document.querySelectorAll("button")[0].click()');await until('window.probe?.run_id!=='+JSON.stringify(oldRun)+' && (window.probe?.frames?.submitted_frames??0)>10');
  await evaluate('document.querySelectorAll("button")[document.querySelectorAll("button").length-1].click()');await until('document.querySelector("[role=status]").textContent.includes("FAIL")');record(mode+'-loss-visible',true);
  await reload();await until('(window.probe?.frames?.submitted_frames??0)>10');record(mode+'-reload-recovery',true);
 }
 for(const failure of ['unavailable-gpu','adapter','fetch'])for(const mode of ['js','wasm']){
  await navigate('poc/?mode='+mode+'&testFailure='+failure);await until('window.probe?.status==="FAIL"');
  const info=await evaluate('({error:window.probe.error,frames:window.probe.frames})');if(info.frames.submitted_frames!==0)throw Error('Injected failure submitted frames');record(mode+'-negative-'+failure,info);
 }
 await navigate('pwa/?mode=js');await until('(window.probe?.frames?.submitted_frames??0)>10');await until('navigator.serviceWorker.controller!==null');await evaluate('navigator.serviceWorker.ready.then(()=>true)');record('pwa-online-submissions',true);
 await call('Network.emulateNetworkConditions',{offline:true,latency:0,downloadThroughput:0,uploadThroughput:0});await reload();await until('(window.probe?.frames?.submitted_frames??0)>10');record('pwa-offline-shell-and-js-scene',true);
 await navigate('pwa/?mode=wasm');await until('(window.probe?.frames?.submitted_frames??0)>10 && window.probe.wasm_called===true');record('pwa-offline-wasm-scene',true);
 await call('Network.emulateNetworkConditions',{offline:false,latency:0,downloadThroughput:0,uploadThroughput:0});
 const cleared=await evaluate('(async()=>{for(const r of await navigator.serviceWorker.getRegistrations())if(new URL(r.scope).pathname==="/pwa/")await r.unregister();for(const n of await caches.keys())if(n.startsWith("genesis01d-"))await caches.delete(n);return (await caches.keys()).filter(n=>n.startsWith("genesis01d-")).length===0;})()');if(!cleared)throw Error('PWA cache cleanup failed');record('pwa-cache-unregister',true);
 await send('Browser.close');
}catch(error){rows.push({id:'desktop-regression-error',status:'FAIL',error:String(error),runtime_errors:runtimeErrors,observed:inspector?await inspector('({url:location.href,html:document.documentElement.outerHTML.slice(0,1500),probe:window.probe,status:document.querySelector("[role=status]")?.textContent,body:document.body.innerText.slice(0,1800)})').catch(e=>String(e)):null});process.exitCode=1;}
finally{if(ws)ws.close();child.kill();await writeFile(path.join(output,'desktop-cdp.json'),JSON.stringify({environment:'Windows Chrome headless, desktop only; not Safari/PWA iOS acceptance',recorded_utc:new Date().toISOString(),checks:rows},null,2));for(const row of rows)console.log(row.id,row.status,JSON.stringify(row.observed??row.error));}
