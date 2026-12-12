const bar=document.createElement('aside');bar.style='position:fixed;bottom:0;z-index:3;background:#071321;color:white;padding:6px;max-width:100vw';document.body.append(bar);
const status=document.createElement('span');status.textContent='PWA cache: waiting ';bar.append(status);
function button(label,action){const b=document.createElement('button');b.textContent=label;b.onclick=action;bar.append(b);}
if('serviceWorker' in navigator){navigator.serviceWorker.register('/pwa/sw.js',{scope:'/pwa/'}).then(async reg=>{await navigator.serviceWorker.ready;status.textContent='PWA cache ready; ';
button('Apply available update',()=>{if(reg.waiting)reg.waiting.postMessage({kind:'ACTIVATE'});else status.textContent+='no waiting update; ';});reg.update();}).catch(e=>status.textContent='cache FAIL '+e.message);
let reloading=false;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(!reloading){reloading=true;location.reload();}});
button('Unregister / clear PWA cache',async()=>{for(const reg of await navigator.serviceWorker.getRegistrations())if(new URL(reg.scope).pathname==='/pwa/')await reg.unregister();for(const n of await caches.keys())if(n.startsWith('genesis01d-'))await caches.delete(n);status.textContent='Cache removed. Close all PWA windows; reopen online to install again.';});}
