import os
import asyncio
from playwright.async_api import async_playwright
U="file://"+__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__),"..","index.html"))+""
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for w,cty in ((320,"9"),(390,"9"),(1366,"21")):
      pg=await b.new_page(viewport={"width":w,"height":800},has_touch=w<800,is_mobile=w<800);pg.on("pageerror",lambda e:errs.append(str(e)))
      tap=(lambda s: pg.tap(s)) if w<800 else (lambda s: pg.click(s))
      await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U)
      await pg.fill("#oName","Ali");await tap("[data-ob=name]");await tap("[data-mode=plan]");await tap("[data-lv=sch]");await tap("[data-gr=\'11\']")
      if cty=="9": await tap("[data-ob=allc]")
      await tap(f"[data-cty='{cty}']");await tap("[data-ob=cnext]");await tap("[data-ob=no]")
      await pg.evaluate("location.hash='#home'");await pg.wait_for_timeout(200)
      # open last stage (arrival)
      n=await pg.locator("[data-stg]").count();await pg.locator("[data-stg]").nth(n-1).click();await pg.wait_for_timeout(150)
      r={}
      r['ov_home']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
      if w==320: await pg.screenshot(path=f"/tmp/s_home320.png",full_page=True)
      await pg.locator(".stg.open [data-sinfo]").first.click();await pg.wait_for_timeout(200)
      r['open']=await pg.is_visible("#stSheet");r['title']=await pg.inner_text("#stBody h2 >> nth=0")
      await pg.locator("[data-dck]").first.check() if await pg.locator("[data-dck]").count() else None
      r['foot']=await pg.inner_text(".stfoot")
      if w in(320,390): await pg.screenshot(path=f"/tmp/s_step{w}.png",full_page=False)
      await pg.click("[data-st=tom]");await pg.wait_for_timeout(400)
      await pg.select_option("[data-st=sort]","cheap");r['first_cheap']=await pg.inner_text(".mc .price >> nth=0")
      await pg.click("[data-st=ver]");r['ver']=await pg.locator(".mc").count()
      await pg.click("[data-st=free]");r['verfree']=await pg.locator(".mc").count()
      await pg.click("[data-st=free]");await pg.click("[data-st=ver]")
      if w==390: await pg.locator("#stMent").screenshot(path=f"/tmp/s_ment390.png")
      await pg.locator(".mc").first.click();await pg.wait_for_timeout(150)
      r['prof']=(await pg.inner_text("#stBody"))[:80].replace("\n"," | ")
      if w==390: await pg.screenshot(path=f"/tmp/s_prof390.png")
      await pg.click("[data-st=mreq]");r['toast']=await pg.is_visible("#gToast")
      await pg.click("[data-st=mback]");await pg.click("[data-st=done]");await pg.wait_for_timeout(300)
      r['closed']=await pg.is_hidden("#stSheet")
      r['checked']=await pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('hamroh.v2')).done).length")
      # back button closes
      await pg.locator(".stg.open [data-sinfo]").nth(1).click();await pg.go_back();await pg.wait_for_timeout(300);r['back']=await pg.is_hidden("#stSheet")
      r['ov']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
      print(w,r);await pg.close()
    print("ERR",errs);await b.close()
asyncio.run(run())
