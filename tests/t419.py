import asyncio,json,os
from playwright.async_api import async_playwright
here=os.path.dirname(os.path.abspath(__file__))
U="file://"+(os.path.join(here,"hamroh","index.html") if os.path.exists(os.path.join(here,"hamroh","index.html")) else os.path.abspath(os.path.join(here,"..","index.html")))
bad=[]
def ck(n,c,x=""):
  print("ok " if c else "XX ",n,x if not c else "")
  if not c:bad.append(n)
def st(mode="plan",cur="ma",goal="next",edu="ma",apps=[],cc=7,ccs=[7,21],uni="",home=None,es="6.5",**k):
    p=dict(edu=edu,field="2",lang="",gs="5",gv="4.6",et="ielts" if es else "",es=es,sat="",lt="",ll="",loc={},cur=cur,gr="",goal=goal,mj="ee");
    if home is not None:p["home"]=home
    u=dict(name="Aziz",sur="Karimov",mode=mode,uni=uni,fac="",cc=cc,ccs=ccs,country="Germaniya")
    if goal=="ex" and mode=="plan":u["goal"]="ex"
    s=dict(user=u,apps=apps,chosen=None,done={},na={},docs={},grp=[],dm={},chat=[],prof=p,mentor=0,wait={},blocked=[]);s.update(k);return s
TUM=dict(uni="Technical University of Munich",uid=24,prog="Dastur keyin tanlanadi",st=0,dl="")
MIL=dict(uni="Politecnico di Milano",uid=86,prog="Dastur keyin tanlanadi",st=0,dl="")
PNG=bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360f8cfc0f01f0005000201a5f645400000000049454e44ae426082")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for w,h in((360,640),(390,844),(1366,768)):
      c=await b.new_context(viewport=dict(width=w,height=h),permissions=["clipboard-read","clipboard-write"]);pg=await c.new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
      S=lambda:pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
      tx=lambda s:pg.evaluate("s=>[...document.querySelectorAll(s)].map(x=>x.innerText).join(' | ')",s)
      async def go(s,v):
        # file:// da yuklama koʻp boʻlsa Chromium yozuvni yoʻqotib qoʻyadi (ilova oʻchirmaydi; http da kuzatilmadi) — qayta urinamiz
        for _ in range(8):
          await pg.goto(U);await pg.evaluate("s=>localStorage.setItem('hamroh.v2',s)",json.dumps(s));await pg.goto(U+"#"+v);await pg.reload();await pg.wait_for_timeout(250)
          if await pg.evaluate("!!localStorage.getItem('hamroh.v2')"):break
      inv=lambda s:pg.evaluate("s=>{const e=document.querySelector(s);if(!e)return 0;const r=e.getBoundingClientRect(),t=document.querySelector('#tabs'),y=t.hidden||innerWidth>=1024?innerHeight:t.getBoundingClientRect().top;return r.height>0&&r.top>=0&&r.bottom<=y+1&&document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===e}",s)
      # 1-2: keraksiz kartalar yoʻq
      await go(st(apps=[TUM]),"home");ck(f"{w} xat kartasi yoʻq",await pg.locator("#v-home [data-mailgo]").count()==0)
      await pg.evaluate("show('apps')");ck("arizalar: xat va kashf yoʻq",await pg.locator("#v-apps [data-mailgo],#toUnis,#v-apps [data-mail]").count()==0 and await pg.locator("#addUni").count()==1)
      # 6: tugma doim koʻrinadi
      await pg.evaluate("show('match')");await pg.wait_for_timeout(100)
      for y in(0,800,3000,99999):
        await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(60);ck(f"tugma koʻrinadi y={y}",await inv("#matchDone"))
      await pg.evaluate("scrollTo(0,600)");y0=await pg.evaluate("scrollY")
      await pg.locator("[data-uadd2][aria-pressed=false]").nth(2).click();ck("soni yangilandi","(2)" in await tx("#matchDone"),await tx("#matchDone"))
      # 5: universitet shartlari
      await pg.evaluate("openSheet(24)");t=await tx("#usBody");ck("TUM PhD: professor majburiy","Professor (ilmiy rahbar)" in t and "Majburiy" in t and "tum.de" in t);ck("oshirish 3 ta",await pg.locator(".chn li").count()==3)
      await pg.click("#usBody [data-pm]");await pg.wait_for_timeout(150);cl=await pg.evaluate("navigator.clipboard.readText()");ck("professorga xat","Dear Professor" in cl and "Technical University of Munich" in cl)
      await pg.click("#usBody [data-ps='24|2']");ck("rozi holati saqlandi",(await S())["sup"]["24"]==2);ck("harakat oʻzgardi","Professor toping" not in await tx(".chn"))
      await pg.evaluate("closeSheet()");await pg.click("#matchDone");ck("arizalarga oʻtdi",await pg.evaluate("document.querySelector('.view.on').id.slice(2)")=="apps")
      # daraja boʻyicha farq
      for cur,edu,must,no in(("ba","ba","Magistratura uchun shartlar","Professor (ilmiy"),("sch","s11","Bakalavr uchun shartlar","Professor (ilmiy")):
        await go(st(cur=cur,edu=edu,apps=[TUM]),"match");await pg.evaluate("openSheet(24)");t=await tx("#usBody");ck(f"{edu} shartlari",must in t and no not in t)
      # 4: hujjat yuklash
      await go(st(apps=[TUM,MIL]),"apps");await pg.click("[data-aopen='0']");ck("kvadrat belgi yoʻq",await pg.locator("#v-apps input[type=checkbox]").count()==0)
      # hujjatlar alohida boʻlimda: arizada faqat nomlari va havola
      await pg.click("#appList .dgo");await pg.wait_for_timeout(200);ck("boʻlimga oʻtdi",await pg.evaluate("document.querySelector('.view.on').id.slice(2)")=="docs")
      await pg.click("#docSeg [data-dtab=gen]")
      async with pg.expect_file_chooser() as fc:await pg.click("#docList [data-up=Pasport]")
      await (await fc.value).set_files({"name":"scan 1.png","mimeType":"image/png","buffer":PNG});await pg.wait_for_selector("#dSheet:not([hidden]) [data-dok]")
      ck("tasdiqdan oldin tayyor emas","Pasport" not in (await S())["docs"])
      await pg.keyboard.press("Escape");await pg.wait_for_timeout(100);ck("Tasdiqlash kutmoqda","Tasdiqlash" in await tx("#docList"))
      await pg.click("#docList [data-dv=Pasport]");await pg.click("[data-dok=Pasport]");await pg.wait_for_timeout(100)
      s=await S();ck("nomlandi",s["docs"].get("Pasport")=="Karimov_Aziz_Pasport.png",s["docs"])
      await pg.click("#docSeg [data-dtab=fold]");await pg.wait_for_timeout(100);ck("ikkinchi arizada ham bor",await pg.locator("#docList .dfold .pill",has_text="1/").count()==2)
      await pg.reload();await pg.evaluate("show('docs')");await pg.click("#docSeg [data-dtab=gen]");await pg.evaluate("document.querySelectorAll('#docList details').forEach(d=>d.open=true)");ck("Hujjatlarda","Karimov_Aziz_Pasport.png" in await tx("#docList"))
      await pg.click("#docSeg [data-dtab=uni]");await pg.wait_for_timeout(100)
      mx=set(await pg.evaluate("[...document.querySelectorAll('#docList [data-up^=MX_]')].map(e=>e.dataset.up)"))
      ck("motivatsion xat har univerga",len(mx)==2,mx)
      await pg.click("#docSeg [data-dtab=gen]");await pg.evaluate("document.querySelectorAll('#docList details').forEach(d=>d.open=true)")
      await pg.click("#docList [data-dv=Pasport]:visible");await pg.wait_for_selector(".dprev");ck("fayl qayta ochildi",await pg.evaluate("fetch(document.querySelector('.dprev').src).then(r=>r.blob()).then(b=>b.size)")==len(PNG))
      await pg.click("[data-dx]")
      await pg.wait_for_timeout(120);ck("oyna yopildi, sahifa qoldi",await pg.is_hidden("#dSheet") and await pg.evaluate("document.querySelector('.view.on').id.slice(2)")=="docs")
      await pg.evaluate("document.querySelectorAll('#docList details').forEach(d=>d.open=true)")
      await pg.click("#docList [data-dv=Pasport]:visible");await pg.wait_for_timeout(80);await pg.click("[data-ddel]");await pg.click("[data-ddel]");await pg.wait_for_timeout(80);ck("oʻchirildi","Pasport" not in (await S())["docs"])
      # notoʻgʻri fayl
      await pg.evaluate("document.querySelectorAll('#docList details').forEach(d=>d.open=true)")
      async with pg.expect_file_chooser() as fc:await pg.click("#docList [data-up=Pasport]:visible")
      await (await fc.value).set_files({"name":"a.exe","mimeType":"application/x-msdownload","buffer":b"x"});await pg.wait_for_timeout(80);ck("notoʻgʻri tur rad",await pg.is_hidden("#dSheet") and "Pasport" not in (await S()).get("docf",{}))
      # qadamda hujjat
      await go(st(apps=[TUM]),"home");
      if not await pg.locator(".std").count():await pg.click("[data-stg='0']")
      ck("qadamda yuklash",await pg.locator(".std [data-up]").count()>=1)
      # eski foydalanuvchi: fayl yoʻq
      await go(st(apps=[TUM],docs={"Pasport":"A_Pasport.pdf"}),"docs");await pg.evaluate("show('docs')");ck("eski yozuv: Fayl yoʻq","Fayl yoʻq" in await tx("#docList"))
      # 2-3: almashinuv
      await go(st(cur="phd",edu="ma",goal="ex"),"ex");ck("daraja qayta soʻralmaydi",await pg.locator("#exMe [data-lv]").count()==0 and "PhD" in await tx("#exMe"))
      n0=await pg.locator("#exRel .rl").count();i=await pg.evaluate("[...document.querySelectorAll('#xHome option')].find(o=>o.textContent.includes('TATU)')).value");await pg.select_option("#xHome",i)
      ck("hamkorlar chiqdi",n0==0 and "Kookmin" in await tx("#exRel") and "Talaba almashinuvi" in await tx("#exRel"));ck("saqlandi",(await S())["prof"]["home"]==i)
      for T in("E","D","P"):
        await pg.click(f"[data-xrt={T}]");ck("tur "+T,await pg.locator("#exRel .rl").count()>0)
      await pg.locator("#exRel [data-xm]").first.click();await pg.wait_for_timeout(120);cl=await pg.evaluate("navigator.clipboard.readText()");ck("koordinatorga xat","PhD talabasiman" in cl and "Elektr" in cl,cl)
      for i in range(56):
        await pg.select_option("#xHome",str(i));t=await tx("#exRel")
        if "undefined" in t or len(t)<60:ck(f"uni {i}",False,t)
      await pg.select_option("#xHome","x");ck("boshqa univer","bazamizda yoʻq" in await tx("#exRel"))
      await pg.click("[data-xeu=all]");await pg.click("[data-xem]");ck("Erasmus royxati",await pg.locator("#exEu .rl").count()==16)
      await go(st(mode="study",cur="ma",edu="ba",goal="ex",cc=21,ccs=[21],uni="Alma Mater Studiorum - Università di Bologna"),"ex");t=await tx("#exRel");ck("Bologna Overseas","Overseas" in t and "Erasmus+" in t and await pg.locator("#xHome").count()==0)
      await go(st(mode="study",cur="ma",edu="ba",goal="ex",cc=10,ccs=[10],uni="Boshqa universitet"),"ex");ck("boshqa univer — xatosiz",len(await tx("#exRel"))>40)
      # hammasi: ekranga sigʻadi, undefined yoʻq
      for v in("home","apps","docs","match","ex","unis"):
        await go(st(apps=[TUM,MIL],goal="next"),v);ck(f"{w} {v} sigʻadi",not await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1") and "undefined" not in await tx(".view.on"))
      for i in range(0,1000,37):
        await pg.evaluate(f"openSheet({i})");t=await tx("#usBody")
        if "undefined" in t or "NaN" in t or "null" in t:ck(f"sheet {i}",False)
      await c.close()
    print("BAD",bad);print("ERR",errs);await b.close()
    raise SystemExit(1 if bad or errs else 0)
asyncio.run(main())
