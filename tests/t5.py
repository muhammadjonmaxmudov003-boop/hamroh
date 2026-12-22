import os
import asyncio
from playwright.async_api import async_playwright
URL=""+__import__("pathlib").Path(__file__).resolve().parent.parent.joinpath("index.html").as_uri()+""
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(); errs=[]; D=p.devices
    def dev(n):
      d=dict(D[n]); d.pop("default_browser_type",None); return d
    targets=[("android_small",dev("Galaxy S9+")|{"viewport":{"width":360,"height":740}}),("iphone_se",dev("iPhone SE")),("iphone_15",dev("iPhone 15 Pro Max")),("laptop",{"viewport":{"width":1366,"height":800}}),("tiny320",{"viewport":{"width":320,"height":640},"is_mobile":True,"has_touch":True}),("android_dark",dev("Pixel 7")|{"color_scheme":"dark"})]
    for name,opt in targets:
      ctx=await b.new_context(**opt,reduced_motion="reduce"); pg=await ctx.new_page()
      pg.on("pageerror",lambda e,n=name:errs.append(n+": "+str(e))); pg.on("console",lambda m,n=name:errs.append(n+" console: "+m.text) if m.type=="error" and "fonts.g" not in m.text else None)
      tap=(lambda s: pg.tap(s)) if opt.get("has_touch") else (lambda s: pg.click(s))
      vis=lambda: pg.evaluate("document.querySelector('.view.on').id")
      ov=lambda: pg.evaluate("document.documentElement.scrollWidth>window.innerWidth+1")
      res={}
      await pg.goto(URL)
      await pg.fill("#oName","Muhammadjon"); await tap("[data-ob=name]"); await tap("[data-mode=plan]");await tap("[data-lv=sch]");await tap("[data-gr=\'11\']")
      await tap("[data-cty='10']");await tap("[data-ob=cnext]"); await tap("[data-ob=no]")
      await pg.evaluate("location.replace('#home')"); await pg.wait_for_timeout(150); res['home']=await vis()
      res['homeGrants']=(await pg.inner_text("#grantCard")).replace("\n"," | ")[:160]
      if name in("android_small","laptop"): await pg.screenshot(path=f"screenshots/g_{name}_home.png",full_page=True)
      # tab overflow check
      res['tabs_fit']=await pg.evaluate("[...document.querySelectorAll('.tabs button')].every(b=>b.scrollWidth<=b.clientWidth+1)")
      await tap(".tabs [data-v=grants]"); res['v']=await vis(); res['count']=await pg.inner_text("#gCount")
      await pg.select_option("#gLv","S"); res['school']=await pg.inner_text("#gCount")
      await pg.select_option("#gLv","M"); await pg.select_option("#gCty","Janubiy Koreya"); res['krM']=await pg.inner_text("#gCount")
      await tap("#gOpen"); res['open']=await pg.inner_text("#gCount")
      if await pg.is_visible("#gClear"): await tap("#gClear")
      else: await tap("#gOpen"); await pg.select_option("#gLv",""); await pg.select_option("#gCty","")
      res['all']=await pg.inner_text("#gCount")
      if name in("android_small","laptop","android_dark","tiny320"): await pg.screenshot(path=f"screenshots/g_{name}_list.png",full_page=True)
      res['ov_list']=await ov()
      await tap("[data-gid=gks] h3"); res['sheet']=await pg.is_visible("#gSheet")
      if name in("android_small","iphone_15","android_dark","tiny320"): await pg.screenshot(path=f"screenshots/g_{name}_sheet.png")
      await tap("[data-gsave=gks]"); await pg.go_back(); await pg.wait_for_timeout(200); res['closed_back']=await pg.is_hidden("#gSheet"); res['view_back']=await vis()
      res['mine']=(await pg.inner_text("#gMine")).replace("\n"," | ")[:80]
      # from uni sheet
      await tap(".tabs [data-v=apps]"); await tap("#toUnis"); await tap(".uc h3 >> nth=0")
      res['uniGrants']=(await pg.inner_text("#usBody .card >> nth=1")).replace("\n"," | ")[:200]
      await tap("#usBody [data-gid=koica]"); res['both']=[await pg.is_visible("#gSheet"),await pg.is_visible("#uSheet")]
      await pg.go_back(); await pg.wait_for_timeout(200); res['after1back']=[await pg.is_visible("#gSheet"),await pg.is_visible("#uSheet")]
      await pg.go_back(); await pg.wait_for_timeout(200); res['after2back']=[await pg.is_visible("#gSheet"),await pg.is_visible("#uSheet"),await vis()]
      res['ov_end']=await ov()
      print(name,res)
      await ctx.close()
    print("ERRORS:",errs); await b.close()
asyncio.run(run())
