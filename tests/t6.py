import os
import asyncio
from playwright.async_api import async_playwright
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(); errs=[]
    for w,h in ((360,740),(1366,800),(320,640)):
      pg=await b.new_page(viewport={"width":w,"height":h}); pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(""+__import__("pathlib").Path(__file__).resolve().parent.parent.joinpath("index.html").as_uri()+"")
      await pg.fill("#oName","A"); await pg.click("[data-ob=name]");await pg.click("[data-purp=study]"); await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']")
      if w==360: await pg.screenshot(path="screenshots/c360.png",full_page=True)
      await pg.click("[data-cty='7']");await pg.click("[data-ob=cnext]"); await pg.click("[data-ob=no]"); await pg.evaluate("location.replace('#unis')"); await pg.wait_for_timeout(150)
      r={}
      r['de']=await pg.inner_text("#uCount")
      await pg.select_option("#uCtySel","-1"); r['all']=await pg.inner_text("#uCount")
      await pg.select_option("#uBandSel","5"); r['band']=await pg.inner_text("#uCount")
      await pg.click("#uMore"); 
      if w==360: await pg.screenshot(path="screenshots/b360.png")
      await pg.fill("#uQ","ulugbek"); await pg.wait_for_timeout(350); r['uz']=await pg.inner_text("#uList .uc >> nth=0")
      await pg.click("#uList .uc h3 >> nth=0"); r['sheet']=(await pg.inner_text("#usBody"))[:250]
      if w==360: await pg.screenshot(path="screenshots/s360.png")
      await pg.click("#usClose"); await pg.fill("#uQ","debrecen"); await pg.wait_for_timeout(350); await pg.click("#uList .uc h3 >> nth=0")
      r['hu']='Stipendium' in await pg.inner_text("#usBody")
      r['ov']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
      print(w,r)
    print(errs); await b.close()
asyncio.run(run())
