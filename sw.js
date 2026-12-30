/* Hamroh service worker: onlayn bo'lsa doim yangi versiya, oflayn bo'lsa saqlangani */
const V="hamroh-v4.50";
const CORE=["./","./index.html","./data/muddat.js","./data/maslahat.js","./data/bot.js","./data/misol.js","./data/konferensiya.js","./js/konferensiya.js","./manifest.webmanifest","./icons/icon-192.png","./icons/icon-512.png","./icons/apple-touch-icon.png","./art/0.webp","./art/1.webp","./art/10.webp","./art/11.webp","./art/14.webp","./art/21.webp","./art/24.webp","./art/34.webp","./art/44.webp","./art/5.webp","./art/57.webp","./art/6.webp","./art/7.webp","./art/8.webp","./art/9.webp"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{
  const r=e.request;if(r.method!=="GET")return;
  const u=new URL(r.url);
  if(u.origin===location.origin){
    // tarmoq birinchi: yangilanish darhol keladi; internet yo'q bo'lsa — keshdan
    // ulashilgan xat matni manzilda keladi: serverga yuborilmaydi va keshga yozilmaydi
    const q=r.mode==="navigate"&&u.search?u.origin+u.pathname:r;
    e.respondWith(fetch(q,{cache:"no-cache"}).then(res=>{if(res.ok){const cp=res.clone();caches.open(V).then(c=>c.put(q,cp))}return res})
      .catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match("./index.html"))));
  }else if(/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){
    e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{const cp=res.clone();caches.open(V).then(c=>c.put(r,cp));return res})));
  }
});
