import asyncio,sys,os
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"hamroh","index.html")) if os.path.exists("hamroh/index.html") else "file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for w,lang in ((390,"uz"),(1440,"uz"),(360,"ru")):
      mob=w<800
      pg=await b.new_page(viewport={"width":w,"height":860},is_mobile=mob,has_touch=mob);pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(U);await pg.evaluate(f"localStorage.clear();localStorage.setItem('hamroh.lang','{lang}')");await pg.goto(U)
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']")
      r={'btn_disabled':await pg.is_disabled("[data-ob=cnext]")}
      for c in ("21","7","10"): await pg.click(f"[data-cty='{c}']")
      await pg.click("[data-ob=allc]");await pg.click("[data-cty='6']");await pg.fill("#oCq","Ispan");await pg.wait_for_timeout(100)
      r['other_found']=await pg.locator("#oOther [data-cty]").count()
      await pg.locator("#oOther [data-cty]").first.click()
      r['sel']=await pg.inner_text("[data-ob=cnext]")
      if w==390: await pg.screenshot(path="/tmp/m_cty.png",full_page=True)
      await pg.click("[data-ob=cnext]");await pg.click("[data-ob=yes]")
      r['pick_groups']=await pg.locator("#v-onb h3").count()
      boxes=pg.locator("#v-onb input[type=checkbox]")
      # pick 2 from each group (first two of each card)
      cards=pg.locator("#v-onb .card")
      for k in range(await cards.count()):
        if await pg.locator("#v-onb [data-pk]").count(): await pg.locator("#v-onb [data-pk]").nth(k).click()
        for j in range(2): await cards.nth(k).locator("input").nth(j).check()
      await pg.click("[data-ob=pick]");await pg.wait_for_timeout(200)
      r['hello']=await pg.inner_text("#helloSub");r['sw']=await pg.locator("[data-ccsw]").count()
      if await pg.locator("[data-ccsw='7']").count():
        await pg.click("[data-ccsw='7']");await pg.wait_for_timeout(150);r['path_de']=await pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2')).user.cc")
      if w==390: await pg.screenshot(path="/tmp/m_home_multi.png",full_page=True)
      await pg.evaluate("location.hash='#apps'");await pg.wait_for_timeout(200)
      r['n_apps']=await pg.locator("#appList .ac").count();r['meta']=await pg.inner_text("#appMeta")
      r['chips']=await pg.locator("#appFilt button").count()
      # set deadlines via state edit then rerender
      await pg.locator("#appList .ach").nth(3).click();await pg.wait_for_timeout(100)
      await pg.locator("#appList input[type=date]").first.fill("2027-01-05");await pg.wait_for_timeout(100)
      r['first_after_sort']=await pg.locator("#appList .ach b").first.inner_text()
      await pg.click("#appList [data-ckb$='|portal']");await pg.click("#appList [data-ckb$='|sent']");await pg.wait_for_timeout(100)
      r['prog']=await pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('hamroh.v2'));return s.apps.filter(a=>a.ck&&a.ck.portal).map(a=>a.uni+':'+a.st)})()")
      await pg.locator("#appList [data-fee]").fill("30");await pg.locator("#appList [data-fee]").dispatch_event("change");await pg.wait_for_timeout(100)
      r['meta2']=await pg.inner_text("#appMeta")
      if w==390: await pg.screenshot(path="/tmp/m_apps.png",full_page=True)
      if w==1440: await pg.screenshot(path="/tmp/d_apps.png",full_page=True)
      await pg.click("#appFilt [data-af='10']");r['kr_only']=await pg.locator("#appList .ac").count()
      await pg.click("#appFilt [data-af='all']")
      await pg.select_option("[data-asort]","cc");r['sort_cc']=await pg.locator("#appList .ach .mi > .mut").first.inner_text()
      # offer in Germany -> choose
      idx=await pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2')).apps.findIndex(a=>a.uid!=null)")
      de=await pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('hamroh.v2'));return s.apps.map(a=>a.uni)})()")
      # set a German app status to offer via its select
      n=await pg.locator("#appList .ac").count()
      for k in range(n):
        t=await pg.locator("#appList .ach .mi > .mut").nth(k).inner_text()
        if t.startswith("Germaniya") or t.startswith("Германия"):
          await pg.locator("#appList .ach").nth(k).click();await pg.wait_for_timeout(100)
          await pg.locator("#appList select[data-st]").select_option("5");break
      await pg.wait_for_timeout(150)
      await pg.locator("#offerCard [data-choose]").first.click();await pg.click("[data-ok='1']");await pg.wait_for_timeout(150)
      st=await pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2')).user");r['chosen_cc']=st['cc']
      await pg.evaluate("location.hash='#home'");await pg.wait_for_timeout(200)
      r['sw_after']=await pg.locator("[data-ccsw]").count();r['stage_titles']=(await pg.inner_text("#stages"))[:120].replace("\n"," | ")
      ov=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1");r['ov']=ov
      print(w,lang,r)
      await pg.close()
    print("ERR",errs);await b.close()
asyncio.run(run())
