const CACHE='edhellen-v3.1-20261228-fonts';
const FILES=['./','./index.html','./style.css','./app.js','./data.js','./manifest.json','./icon-192.png','./icon-512.png','./icon-maskable-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(url=>new Request(url,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('edhellen-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;e.respondWith(caches.open(CACHE).then(async c=>{if(r.mode==='navigate')return(await c.match('./index.html'))||fetch(r);let hit=await c.match(r,{ignoreSearch:true});if(hit)return hit;try{const resp=await fetch(r);if(resp.ok)await c.put(r,resp.clone());return resp}catch{return Response.error()}}))});
