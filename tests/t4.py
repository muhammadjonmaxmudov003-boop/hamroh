import asyncio, datetime
from playwright.async_api import async_playwright
URL="file:///home/claude/hamroh/index.html"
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
      # Germany planner, undecided -> explorer
      await pg.fill("#oName","Muhammadjon"); await tap("[data-ob=name]");await tap("[data-purp=study]"); await tap("[data-mode=plan]");await tap("[data-lv=sch]");await tap("[data-gr=\'11\']")
      if name in("android_small","laptop","android_dark"): await pg.screenshot(path=f"/home/claude/u_{name}_country.png",full_page=True)
      res['ov_country']=await ov()
      await tap("[data-cty='7']");await tap("[data-ob=cnext]"); await tap("[data-ob=no]"); await pg.evaluate("location.replace('#home')"); await pg.wait_for_timeout(150); await pg.evaluate("location.replace('#unis')"); await pg.wait_for_timeout(150); res['v1']=await vis()
      res['count_de']=await pg.inner_text("#uCount")
      await pg.select_option("#uBandSel","2"); res['band']=await pg.inner_text("#uCount")
      await tap("#uSort [data-s=t]"); first=await pg.inner_text("#uList .uc h3 >> nth=0"); res['sortT_first']=first
      await pg.select_option("#uCtySel","-1"); await pg.select_option("#uBandSel","0"); res['all']=await pg.inner_text("#uCount")
      await pg.fill("#uQ","bologna"); await pg.wait_for_timeout(350); res['search']=await pg.inner_text("#uList .uc h3 >> nth=0")
      await tap("[data-uadd] >> nth=0"); await tap(".uc h3 >> nth=0"); res['back_closes']=None; res['sheet']=await pg.is_visible("#uSheet")
      if name in("android_small","iphone_15","android_dark"): await pg.screenshot(path=f"/home/claude/u_{name}_sheet.png")
      await pg.go_back(); await pg.wait_for_timeout(200); res['closed']=await pg.is_hidden("#uSheet"); res['view_after_back']=await vis()
      await tap(".uc h3 >> nth=0"); await tap("#usClose"); await pg.wait_for_timeout(200); res['closed2']=await pg.is_hidden("#uSheet")
      await pg.fill("#uQ","zzzz"); await pg.wait_for_timeout(350); res['empty']=await pg.is_visible("#uClear"); await tap("#uClear")
      await pg.select_option("#uCtySel","10"); res['korea']=await pg.inner_text("#uCount")
      await pg.select_option("#uCtySel","7"); await tap("#uSort [data-s=qs]"); await tap("#uHelp"); res['help']=await pg.is_visible("#uHelpBox")
      for i in range(3): await pg.locator("[data-uadd]").nth(i).click()
      await tap("#uMore") if await pg.is_visible("#uMore") else None
      if name in("android_small","laptop","android_dark","iphone_15"): await pg.screenshot(path=f"/home/claude/u_{name}_unis.png",full_page=True)
      res['ov_unis']=await ov()
      await tap("#unisBack"); res['v2']=await vis()
      res['next']=(await pg.inner_text("#nextCard")).replace("\n"," | ")[:90]
      res['grant']=(await pg.inner_text("#grantCard")).replace("\n"," | ")[:80]
      stages=await pg.inner_text("#stages"); res['stages']=stages.count("\n")>0 and "Sperrkonto" in (await pg.content())
      if name in("android_small","laptop","android_dark"): await pg.screenshot(path=f"/home/claude/u_{name}_home.png",full_page=True)
      await tap(".tabs [data-v=apps]"); res['apps']=await pg.locator(".app-c").count()
      await tap("#addUni"); res['v3']=await vis(); await tap("#unisBack"); res['v4']=await vis()
      res['ov_home']=await ov()
      await tap(".tabs [data-v=home]"); await tap("#aiCard [data-go=ai]"); await tap("#aiQs button >> nth=0"); res['ai']=(await pg.inner_text("#aiMsgs")).split("\n")[-2][:40]
      # reset -> Korea got
      await tap("#meBtn"); await tap("#resetBtn"); await tap("#resetYes")
      await pg.fill("#oName","Ali"); await tap("[data-ob=name]");await tap("[data-purp=study]"); await tap("[data-mode=got]")
      await pg.select_option("#oCty","10"); n=await pg.locator("#oUni option").count(); await tap("[data-sl=ba]");await tap("[data-ob=got]")
      res['got_next']=(await pg.inner_text("#nextCard")).replace("\n"," | ")[:70]; res['got_unis']=n
      # reset -> Italy plan yes pick
      await tap("#meBtn"); await tap("#resetBtn"); await tap("#resetYes")
      await pg.fill("#oName","Ali"); await tap("[data-ob=name]");await tap("[data-purp=study]"); await tap("[data-mode=plan]");await tap("[data-lv=sch]");await tap("[data-gr=\'11\']"); await tap("[data-cty='21']");await tap("[data-ob=cnext]"); await tap("[data-ob=yes]")
      await pg.check("#v-onb input >> nth=0"); await pg.check("#v-onb input >> nth=1"); await tap("[data-ob=pick]")
      res['it_pick']=(await pg.inner_text("#helloSub"))
      await tap(".tabs [data-v=apps]"); await tap("#addUni"); res['it_tip']=await pg.is_visible("#toMatch")
      await tap("#toMatch"); res['match']=await vis()
      # study KZ
      await tap("#meBtn") if await pg.is_visible("#meBtn") else None
      await pg.goto(URL+"#prof"); await tap("#resetBtn"); await tap("#resetYes")
      await pg.fill("#oName","Ali"); await tap("[data-ob=name]");await tap("[data-purp=study]"); await tap("[data-mode=study]"); await pg.select_option("#oCty","34"); await tap("[data-sl=ba]");await tap("[data-ob=study]")
      res['study']=(await pg.inner_text("#nextCard")).replace("\n"," | ")[:70]
      print(name, res)
      await ctx.close()
    print("ERRORS:",errs); await b.close()
asyncio.run(run())
