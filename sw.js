/* 새 판이 있으면 새 판을, 인터넷이 없으면 저장해 둔 판을 연다 */
const V='hoegwi-47d926fa11', F=['./','manifest.webmanifest','fonts/jua.woff2','fonts/noto-400.woff2','fonts/noto-500.woff2','fonts/noto-700.woff2','icons/icon-192.png','icons/icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('hoegwi-')&&n!==V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(e.request.mode==='navigate'){
    e.respondWith((async()=>{const c=await caches.open(V);
      try{const r=await Promise.race([fetch(e.request),new Promise((_,x)=>setTimeout(()=>x(new Error('slow')),4000))]);if(r.ok)await c.put('./',r.clone());return r}
      catch{return await c.match('./')||fetch(e.request)}})());return}
  e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)));
});
