// Tanques de Brinquedo: tenta a versão nova da internet; sem internet (ou internet lenta), usa a última guardada.
const CACHE='tanques-v2';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(
  caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())
));
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  if(new URL(r.url).pathname.endsWith('version.json'))return; // aviso de versão nova: sempre da internet
  const nav=r.mode==='navigate';
  const key=nav?'index.html':r;               // toda abertura do app usa a mesma página guardada
  let net=fetch(nav?r.url:r,{cache:'no-store'}).then(res=>{
    if(res.ok||res.type==='opaque'){const c=res.clone();caches.open(CACHE).then(k=>k.put(key,c))}
    return res;
  });
  if(nav)net=Promise.race([net,new Promise((_,rej)=>setTimeout(rej,4000))]); // internet lenta: não deixa o app em branco
  e.respondWith(net.catch(()=>caches.match(key).then(c=>c||(nav?caches.match('./'):undefined)||Response.error())));
});
