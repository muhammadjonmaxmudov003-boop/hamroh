import os
import asyncio,sys
from playwright.async_api import async_playwright
U="file://"+__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__),"..","index.html"))+""
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for w,hgt,lang,cty in ((1440,900,"uz","7"),(390,844,"uz","7"),(1440,900,"ru","7")):
      mob=w<800
      pg=await b.new_page(viewport={"width":w,"height":hgt},is_mobile=mob,has_touch=mob);pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(U);await pg.evaluate(f"localStorage.clear();localStorage.setItem('hamroh.lang','{lang}')");await pg.goto(U)
      if w==1440 and lang=="uz": await pg.screenshot(path=f"/tmp/d_onb.png")
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']")
      if w==390: await pg.screenshot(path=f"/tmp/m_cty.png")
      await pg.click(f"[data-cty='{cty}']");await pg.click("[data-ob=cnext]");await pg.click("[data-ob=no]")
      await pg.evaluate("location.hash='#home'");await pg.wait_for_timeout(300)
      sub=await pg.inner_text("#helloSub");print(w,lang,'sub:',sub)
      await pg.screenshot(path=f"/tmp/d_home_{w}_{lang}.png",full_page=(w<800))
      for v in ("ai","comm","docs","unis","grants","apps"):
        await pg.evaluate(f"location.hash='#{v}'");await pg.wait_for_timeout(250)
        ov=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
        if ov: print('OVERFLOW',w,v)
        if w==1440 and lang=="uz": await pg.screenshot(path=f"/tmp/d_{v}.png")
      await pg.evaluate("location.hash='#ai'");await pg.wait_for_timeout(200)
      print(' ai:',(await pg.inner_text("#aiQs")).replace("\n"," | "),'||',(await pg.inner_text("#aiMsgs"))[:90].replace("\n"," "))
      await pg.click("#aiFaq>summary");await pg.locator("#aiQs button").nth(2).click();await pg.wait_for_timeout(200)
      print(' ans:',(await pg.inner_text("#aiMsgs")).split("\n")[-2][:200])
      await pg.evaluate("location.hash='#comm'");await pg.wait_for_timeout(200);print(' comm:',await pg.inner_text("#commSub"),'|',(await pg.inner_text("#grpMsgs"))[:60])
      tabs=await pg.evaluate("[...document.querySelectorAll('#tabs button')].filter(b=>b.offsetParent).map(b=>b.textContent.trim()+':'+Math.round(b.getBoundingClientRect().width)+'x'+Math.round(b.getBoundingClientRect().height))");print(' tabs',tabs)
      if mob:
        await pg.evaluate("location.hash='#home'");await pg.wait_for_timeout(200)
        n=await pg.locator("[data-stg]").count();await pg.locator("[data-stg]").nth(0).click();await pg.wait_for_timeout(200)
        sz=await pg.evaluate("[...document.querySelectorAll('.stg.open input[data-step], .stg.open .na-b, .stg.open .go-b')].slice(0,3).map(e=>{const r=e.getBoundingClientRect();return e.className+e.tagName+':'+Math.round(r.width)+'x'+Math.round(r.height)})");print(' sizes',sz)
        await pg.screenshot(path=f"/tmp/m_steps.png")
      await pg.close()
    print("ERR",errs);await b.close()
asyncio.run(run())
