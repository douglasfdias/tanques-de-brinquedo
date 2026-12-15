// Tanques de Brinquedo: sempre tenta a versão nova da internet; sem internet, usa a última guardada.
const CACHE='tanques-v1';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  if(new URL(r.url).pathname.endsWith('version.json'))return; // aviso de versão nova: sempre da internet
  e.respondWith(fetch(r,{cache:'no-store'}).then(res=>{if(res.ok||res.type==='opaque'){const c=res.clone();caches.open(CACHE).then(k=>k.put(r,c))}return res}).catch(()=>caches.match(r)));
});
