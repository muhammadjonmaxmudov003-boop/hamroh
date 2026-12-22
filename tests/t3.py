import asyncio, datetime
from playwright.async_api import async_playwright
import os
URL="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(); errs=[]
    D=p.devices
    def dev(n):
      d=dict(D[n]); d.pop("default_browser_type",None); return d
    targets=[("android_small",dev("Galaxy S9+") | {"viewport":{"width":360,"height":740}}),("android_pixel",dev("Pixel 7")),
             ("iphone_se",dev("iPhone SE")),("iphone_15",dev("iPhone 15 Pro Max")),("laptop",{"viewport":{"width":1366,"height":800}}),
             ("tiny320",{"viewport":{"width":320,"height":640},"is_mobile":True,"has_touch":True}),("android_dark",dev("Pixel 7")|{"color_scheme":"dark"})]
    dl=(datetime.date.today()+datetime.timedelta(days=10)).isoformat()
    for name,opt in targets:
      ctx=await b.new_context(**opt,reduced_motion="reduce"); pg=await ctx.new_page()
      pg.on("pageerror",lambda e,n=name:errs.append(n+": "+str(e))); pg.on("console",lambda m,n=name:errs.append(n+" console: "+m.text) if m.type=="error" and "fonts.g" not in m.text else None)
      tap=(lambda s: pg.tap(s)) if opt.get("has_touch") else (lambda s: pg.click(s))
      vis=lambda: pg.evaluate("document.querySelector('.view.on').id")
      ov=lambda: pg.evaluate("document.documentElement.scrollWidth>window.innerWidth+1")
      await pg.goto(URL)
      if name in("android_small","iphone_15","laptop","android_dark"): await pg.screenshot(path=f"/tmp/s_{name}_welcome.png")
      # partner from welcome (no login)
      await tap("[data-ob=partner]"); assert await vis()=="v-partner"
      await tap("#pForm button[type=submit]"); e1=await pg.inner_text("#pErr")
      await pg.fill("#pName","Test markaz"); await tap("[data-pt='1']"); await pg.fill("#pMsg","IELTS kurslari"); await tap("#pForm button[type=submit]")
      await pg.wait_for_timeout(1000); toast=await pg.inner_text("#pToast"); tg=await pg.get_attribute("#pToast a","href")
      tel=await pg.get_attribute("a[href^='tel:']","href")
      if name in("android_small","laptop","android_dark"): await pg.screenshot(path=f"/tmp/s_{name}_partner.png",full_page=True)
      o_partner=await ov()
      await tap("#partBack"); assert await vis()=="v-onb"
      # flow
      await tap("[data-ob=name]"); e2=await pg.inner_text("#oErr")
      await pg.fill("#oName","Muhammadjon"); await tap("[data-ob=name]")  # surname optional
      await tap("[data-mode=plan]");await tap("[data-lv=sch]");await tap("[data-gr=\'11\']"); await tap("[data-ob=allc]"); w=str(await pg.locator("[data-cty]").count())
      await tap("[data-cty='21']");await tap("[data-ob=cnext]"); await tap("[data-ob=no]")
      await tap("#matchForm [data-lve='1']");await tap("#matchForm [data-lv=ba]");await tap("#matchForm [data-gl=next]"); await pg.fill("#mfGv","4.5"); await tap("#matchForm [data-k=et] [data-val=ielts]"); await pg.fill("#mfEs","6"); await pg.wait_for_timeout(300)
      await pg.evaluate("document.getElementById('matchIt').open=true"); await tap("#matchIt [data-k=field] [data-val='0']")
      n=await pg.locator("[data-add]").count()
      for i in range(n): await pg.locator("[data-add]").nth(i).click()
      if name in("android_small","iphone_15"): await pg.screenshot(path=f"/tmp/s_{name}_match.png",full_page=True)
      o_match=await ov()
      await tap("#matchDone"); apps=await pg.locator(".ac").count()
      await tap("[data-aopen='0']"); await pg.fill("[data-dl='0']",dl); await pg.dispatch_event("[data-dl='0']","change")
      await tap("[data-mail='0']"); await tap("#mSample"); an=(await pg.inner_text("#mOut h3"))[:60]
      await tap("[data-mst=ask]"); await tap("[data-mst='1']"); await tap("#mailBack"); await tap("[data-aopen='1']"); await pg.select_option("[data-st='1']","5")
      await tap("[data-choose='1']"); await tap("[data-ok='1']")
      if name in("android_small","laptop","android_dark"): await pg.screenshot(path=f"/tmp/s_{name}_apps.png",full_page=True)
      o_apps=await ov()
      await tap(".tabs [data-v=home]")
      dlv=await pg.is_visible("#dlCard")
      await tap("#nextCard [data-go]"); await pg.check("[data-step='0-1']")
      await tap("details.gl summary >> nth=0")
      nxt=(await pg.inner_text("#nextCard")).replace("\n"," | ")
      if name in("android_small","iphone_15","laptop","android_dark"): await pg.screenshot(path=f"/tmp/s_{name}_home.png",full_page=True)
      o_home=await ov()
      await tap(".tabs [data-v=home]"); await tap("#aiCard [data-go=ai]"); await tap("#aiQs button >> nth=0"); await pg.fill("#aiForm input","ob-havo?"); await tap("#aiForm button")
      await tap(".tabs [data-v=docs]")
      async with pg.expect_file_chooser() as fc: await tap("[data-up=Pasport]")
      f=await fc.value; await f.set_files({"name":"IMG_2026.HEIC","mimeType":"image/heic","buffer":b"x"}); fn=await pg.inner_text("#docList .fn")
      await tap(".tabs [data-v=comm]"); await pg.fill("#c-grp input","Salom"); await tap("#c-grp button[type=submit]")
      await tap("[data-seg=ppl]"); await tap("[data-dm] >> nth=0"); who=await pg.inner_text("#dmName"); await tap("#dmReport")
      blocked=who not in await pg.inner_text("#pplWrap")
      if name=="android_small": await pg.screenshot(path=f"/tmp/s_{name}_comm.png",full_page=True)
      o_comm=await ov()
      await tap("#meBtn"); await tap("#toPartner"); pv=await vis(); await tap("#partBack"); pv2=await vis()
      # tab bar not covering last content
      await tap("#profBack"); await pg.reload(); rv=await vis()
      print(f"{name}: errs_ok={e1!=''}/{e2!=''} wait='{w}' toast_ok={'Telegram' in toast} tg={tg} tel={tel} apps={apps} an='{an}' dlcard={dlv} next='{nxt[:70]}' file={fn} blocked={blocked} partner_from_prof={pv}->{pv2} reload={rv} overflow={[o_partner,o_match,o_apps,o_home,o_comm]}")
      await ctx.close()
    print("ERRORS:",errs); await b.close()
asyncio.run(run())
