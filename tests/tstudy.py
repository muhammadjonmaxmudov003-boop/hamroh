import os
import asyncio
from playwright.async_api import async_playwright
U="file://"+__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__),"..","index.html"))+""
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for cty in ("7","21","10","9","0"):
      pg=await b.new_page(viewport={"width":390,"height":844});pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U)
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=study]");await pg.select_option("#oCty",cty);await pg.select_option("#oUni",index=1);await pg.click("[data-sl=ba]");await pg.click("[data-ob=study]")
      await pg.wait_for_timeout(200)
      gc=(await pg.inner_text("#grantCard")).replace("\n"," | ")[:160] if await pg.is_visible("#grantCard") else "HIDDEN"
      await pg.evaluate("location.hash='#grants'");await pg.wait_for_timeout(200)
      names=await pg.evaluate("[...document.querySelectorAll('#gList .gc h3')].map(x=>x.textContent)")
      await pg.click("#gAll");n_all=await pg.locator("#gList .gc").count()
      print(cty,'|',gc,'\n   ',names,'all=',n_all)
      if cty=="7": 
        await pg.click("#gAll");await pg.screenshot(path=f"/tmp/s_gstudy.png")
      await pg.close()
    print("ERR",errs);await b.close()
asyncio.run(run())
