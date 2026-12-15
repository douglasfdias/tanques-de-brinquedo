// Tanques de Brinquedo: service worker mínimo. Não guarda nada e não mexe nas abertura do app:
// toda página e arquivo vêm direto da internet (o jogo precisa dela mesmo, pois o three.js vem de lá).
const CACHE='tanques-v2';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(
  caches.keys().then(ks=>Promise.all(ks.map(k=>caches.delete(k)))).then(()=>self.clients.claim())
));
self.addEventListener('fetch',()=>{}); // sem respondWith: o navegador cuida de tudo
