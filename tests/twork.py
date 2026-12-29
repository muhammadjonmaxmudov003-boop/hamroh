import os
import asyncio,sys
from playwright.async_api import async_playwright
U="file://"+__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__),"..","index.html"))+""
LANG=sys.argv[1] if len(sys.argv)>1 else "uz"
JS="""()=>{const o=new Set();const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const v=n.nodeValue.trim();if(!v||/[А-Яа-я]/.test(v)||!/[ʻʼ]|\\b(va|uchun|bilan|oling|kerak|yoki|soʻrang|faqat|boʻlsa|kun|soat)\\b/i.test(v))continue;if(n.parentElement.closest('[hidden],script,style'))continue;if(!n.parentElement.getClientRects().length)continue;const k=window.HKEY?HKEY(v):v;if(k)o.add(k)}return [...o]}"""
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();out=set();errs=[]
    for cc in ("21","7","9","1","10","8","0","11","5","44","14","24","34"):
      pg=await b.new_page(viewport={"width":390,"height":844});pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(U);await pg.evaluate(f"localStorage.clear();localStorage.setItem('hamroh.lang','{LANG}')");await pg.goto(U)
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=study]");await pg.select_option("#oCty",cc);await pg.select_option("#oUni",index=1);await pg.click("[data-sl=ba]");await pg.click("[data-ob=study]")
      await pg.wait_for_timeout(200)
      await pg.click("#workCard [data-work]");await pg.wait_for_timeout(200)
      if LANG!="uz":
        for x in await pg.evaluate(JS): out.add(x)
      if cc=="10" and LANG=="uz": await pg.screenshot(path=f"/tmp/s_work.png")
      await pg.click("[data-ix=close]");await pg.wait_for_timeout(200)
      vis=await pg.is_hidden("#infoSheet")
      if not vis: errs.append("sheet not closed "+cc)
      if cc=="21":
        await pg.click("#meBtn");await pg.wait_for_timeout(200)
        await pg.click("#privMore summary");await pg.click("[data-pv=vis]");await pg.click("input[data-pv=nm][value=anon]");await pg.click("input[data-pv=dm][value=none]")
        if LANG=="uz": await pg.screenshot(path=f"/tmp/s_priv.png",full_page=True)
        if LANG!="uz":
          for x in await pg.evaluate(JS): out.add(x)
        pv=await pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2')).priv");print('priv',pv)
        await pg.evaluate("location.hash='#comm'");await pg.wait_for_timeout(200)
        print('note',await pg.inner_text("#privNote"))
        await pg.fill("form[data-chat=grp] input","Salom");await pg.click("form[data-chat=grp] button");print('msg',(await pg.inner_text("#grpMsgs"))[:40].replace("\n","|"))
        if LANG!="uz":
          for x in await pg.evaluate(JS): out.add(x)
        await pg.click("#privNote [data-go2]");print('to prof',await pg.evaluate("document.querySelector('.view.on').id"))
      ov=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
      if ov: errs.append("overflow "+cc)
      await pg.close()
    print("\n".join(sorted(out)));print("ERR",errs);await b.close()
asyncio.run(run())
