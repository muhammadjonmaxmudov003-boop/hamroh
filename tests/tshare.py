# Ulashilgan xat: serverga yuborilmaydi, keshda qolmaydi, ekrandan chiqqach qaytmaydi.
# Yakuniy kartochka uch tilda tarjima qilingan.
import asyncio,functools,http.server,os,threading
from playwright.async_api import async_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
seen=[]
class H(http.server.SimpleHTTPRequestHandler):
  def do_GET(self): seen.append(self.path);super().do_GET()
  def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=ROOT))
threading.Thread(target=srv.serve_forever,daemon=True).start()
U=f"http://127.0.0.1:{srv.server_port}/"
CACHED="caches.keys().then(ks=>Promise.all(ks.map(k=>caches.open(k).then(c=>c.keys())))).then(a=>a.flat().map(q=>q.url))"
async def enter(pg,lang):
  await pg.goto(U);await pg.evaluate(f"localStorage.clear();localStorage.setItem('hamroh.lang','{lang}')");await pg.goto(U)
  await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr='11']")
  await pg.click("[data-cty='21']");await pg.click("[data-ob=cnext]");await pg.click("[data-ob=no]")
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    pg=await b.new_page(viewport={"width":390,"height":860});pg.on("pageerror",lambda e:errs.append(str(e)))
    await enter(pg,"uz")
    await pg.evaluate("navigator.serviceWorker.ready.then(()=>1)");await pg.wait_for_function("navigator.serviceWorker.controller")
    await pg.goto(U+"?st=Offer&sx=SECRETWORD%20you%20have%20been%20admitted%20to%20the%20programme.")
    await pg.wait_for_function("document.querySelector('#mTx').value.includes('SECRETWORD')")
    assert await pg.is_visible("#v-mail")
    await pg.wait_for_timeout(500)
    assert not [x for x in seen if "SECRETWORD" in x],"xat serverga yuborildi"
    urls=await pg.evaluate(CACHED);assert urls and not [x for x in urls if "SECRETWORD" in x],"xat keshda qoldi"
    await pg.click("#tabs [data-v=home]");await pg.evaluate("location.hash='#mail'");await pg.wait_for_function("document.querySelector('#v-mail.on')")
    assert await pg.input_value("#mTx")=="","xat qaytib keldi"
    for lang,title,plan,study in (("uz","Hammasi joyida!","Hujjatlar →","Almashinuv →"),("ru","Всё готово!","Документы →","Обмен →"),("en","All set!","Documents →","Exchange →")):
      for mode in ("plan","study"):
        await enter(pg,lang)
        await pg.evaluate("""m=>{const s=JSON.parse(localStorage.getItem('hamroh.v2'));s.user.mode=m;s.prof.edu=s.prof.cur='ba';
          if(m==='study')s.user.uni='Politecnico di Milano';else{s.apps=[{uni:'Politecnico di Milano',uid:0,st:5,dl:null,ck:{}}];s.chosen=0}
          for(let i=0;i<20;i++)for(let j=0;j<40;j++)s.done[i+'-'+j]=true;localStorage.setItem('hamroh.v2',JSON.stringify(s))}""",mode)
        await pg.goto("about:blank");await pg.goto(U+"#home");await pg.wait_for_timeout(200)
        btn=pg.locator("#nextCard button");assert await btn.is_visible(),"yakuniy tugma koʻrinmaydi"
        assert (await btn.inner_text()).strip()==(plan if mode=="plan" else study),(lang,mode,await btn.inner_text())
        if mode=="study": assert title in await pg.inner_text("#nextCard"),(lang,title)
        await btn.click();assert await pg.is_visible("#v-docs" if mode=="plan" else "#v-ex")
    print("ERR",errs);assert not errs;await b.close()
asyncio.run(run());print("tshare OK")
