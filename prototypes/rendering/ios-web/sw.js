const CACHE=__CACHE__,ASSETS=__ASSETS__;
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS))));
self.addEventListener('message',e=>{if(e.data?.kind==='ACTIVATE')self.skipWaiting();});
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const n of await caches.keys())if(n.startsWith('genesis01d-')&&n!==CACHE)await caches.delete(n);await self.clients.claim();})()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(u.origin!==self.location.origin||e.request.method!=='GET')return;
if(e.request.mode==='navigate'&&u.pathname.startsWith('/pwa/')){e.respondWith(fetch(e.request).catch(()=>caches.match('/pwa/index.html')));return;}
if(ASSETS.includes(u.pathname))e.respondWith(caches.open(CACHE).then(async c=>(await c.match(e.request,{ignoreSearch:true}))||fetch(e.request)));});
