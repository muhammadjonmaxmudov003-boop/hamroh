import os
import asyncio
from playwright.async_api import async_playwright
U=""+__import__("pathlib").Path(__file__).resolve().parent.parent.joinpath("index.html").as_uri()+""
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(); errs=[]
    for L in ("ru","en"):
      for w,h in ((320,640),(360,740),(390,844),(1366,800)):
        pg=await b.new_page(viewport={"width":w,"height":h},is_mobile=w<800,has_touch=w<800); pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(U); await pg.evaluate(f"localStorage.clear();localStorage.setItem('hamroh.lang','{L}')"); await pg.goto(U)
        if w==360: await pg.screenshot(path=f"screenshots/L_{L}_onb.png")
        await pg.fill("#oName","Ali"); await pg.click("[data-ob=name]");await pg.click("[data-purp=study]"); await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']"); await pg.click("[data-cty='21']");await pg.click("[data-ob=cnext]"); await pg.click("[data-ob=no]")
        await pg.evaluate("location.hash='#home'"); await pg.wait_for_timeout(150)
        fit=await pg.evaluate("[...document.querySelectorAll('.tabs button')].filter(b=>!b.hidden).map(b=>b.innerText.trim()+':'+(b.scrollWidth<=b.clientWidth+1))")
        ov=[]
        for v in ["home","apps","grants","ai","docs","comm","prof","unis","hamkorlik"]:
          await pg.evaluate(f"location.hash='#{v}'"); await pg.wait_for_timeout(120)
          if await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1"): ov.append(v)
          if w==360 and v in("home","grants","prof","apps"): await pg.screenshot(path=f"screenshots/L_{L}_{v}.png",full_page=True)
        print(L,w,fit if not all(x.endswith('True') for x in fit) else 'tabs ok','overflow:',ov)
        await pg.close()
    print(errs); await b.close()
asyncio.run(run())
