from kirish import yol
import asyncio,os
from playwright.async_api import async_playwright
here=os.path.dirname(os.path.abspath(__file__))
U="file://"+(os.path.join(here,"hamroh","index.html") if os.path.exists(os.path.join(here,"hamroh","index.html")) else os.path.abspath(os.path.join(here,"..","index.html")))
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];R={}
    pg=await b.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
    pg.on("pageerror",lambda e:errs.append(str(e)))
    view=lambda: pg.evaluate("document.querySelector('.view.on')?document.querySelector('.view.on').id:location.href")
    async def back(w=250):
      await pg.evaluate("history.back()");await pg.wait_for_timeout(w)
    await pg.goto("about:blank");await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.reload()
    await pg.click("[data-ob=name]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']");await yol(pg)
    for _ in range(5): await back(120)
    R["onb_place_back"]=await pg.evaluate("!!document.querySelector('#oDc')") if await pg.locator("#oDc").count() else True
    await back();R["onb_lvl_back"]=await pg.evaluate("!!document.querySelector('[data-lv]')")
    await back();R["onb_mode_back"]=await pg.evaluate("!!document.querySelector('[data-mode]')")
    await back();R["onb_name_back"]=await pg.evaluate("!!document.querySelector('.wel')")
    await pg.click("[data-ob=name]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']");await yol(pg);await pg.click("[data-cty='21']");await pg.click("[data-cty='7']");await pg.click("[data-ob=cnext]");await pg.click("[data-ob=yes]")
    cards=pg.locator("#v-onb .card")
    for k in range(await cards.count()):
      if await pg.locator("#v-onb [data-pk]").count(): await pg.locator("#v-onb [data-pk]").nth(k).click()
      for j in range(2): await cards.nth(k).locator("input").nth(j).check()
    await pg.click("[data-ob=pick]");await pg.wait_for_timeout(200)
    R["after_onb"]=await view()
    await pg.click(".tabs [data-v=apps]");await pg.click("#v-apps [data-go2=grants]");R["grants_from_apps"]=await view();await pg.click(".tabs [data-v=ai]")
    await back();R["tab_to_home"]=await view()
    await pg.click(".tabs [data-v=apps]");await pg.click("#addUni");await pg.wait_for_timeout(150);R["unis"]=await view()
    await pg.evaluate("document.querySelector('#uList .uc').click()");await pg.wait_for_timeout(150);R["sheet_open"]=await pg.evaluate("!document.getElementById('uSheet').hidden")
    await pg.evaluate("document.querySelector('#usBody [data-gid]')&&document.querySelector('#usBody [data-gid]').click()");await pg.wait_for_timeout(150)
    R["grant_over_uni"]=await pg.evaluate("[!document.getElementById('gSheet').hidden,!document.getElementById('uSheet').hidden]")
    await back();R["back_closes_grant"]=await pg.evaluate("[!document.getElementById('gSheet').hidden,!document.getElementById('uSheet').hidden]")
    await back();R["back_closes_uni"]=await pg.evaluate("[!document.getElementById('uSheet').hidden]");R["still_unis"]=await view()
    await back();R["unis_to_apps"]=await view()
    await back();R["apps_to_home"]=await view()
    # step sheet + mentor
    await pg.evaluate("document.querySelector('.go-b').click()");await pg.wait_for_timeout(150)
    await pg.evaluate("document.querySelector('#stSheet [data-mid]')&&document.querySelector('#stSheet [data-mid]').click()");await pg.wait_for_timeout(120)
    R["mentor_open"]=await pg.evaluate("!!document.querySelector('#stSheet [data-st=mback]')")
    await back();R["mentor_back"]=await pg.evaluate("[!document.getElementById('stSheet').hidden,!!document.querySelector('#stSheet [data-st=mback]')]")
    await back();R["step_closed"]=await pg.evaluate("document.getElementById('stSheet').hidden")
    # profile from avatar, then legal
    await pg.click("#meBtn");await pg.wait_for_timeout(100);await pg.click("#v-prof [data-go2=legal]");await pg.wait_for_timeout(100)
    await back();R["legal_to_prof"]=await view();await back();R["prof_to_home"]=await view()
    R["tabs"]=await pg.evaluate("[...document.querySelectorAll('.tabs button')].filter(e=>e.offsetParent).map(e=>e.dataset.v)")
    # root: first back -> toast, still app
    await back(300);R["root1"]=[await view(),await pg.evaluate("!document.getElementById('gToast').hidden&&document.getElementById('gToast').textContent")]
    await pg.wait_for_timeout(2300)
    await back(300);R["root_after_wait"]=[await view(),await pg.evaluate("document.getElementById('gToast').textContent")]
    # second quick press -> exit (leaves the app page)
    try:
      await pg.evaluate("history.back()")
    except Exception as e: pass
    await pg.wait_for_timeout(800)
    R["exit_url"]=pg.url
    # reload behaviour: open app again (reload) and check back still in-app
    await pg.goto(U+"#grants");await pg.wait_for_timeout(300);R["deep_link"]=await view()
    await back();R["deep_back_home"]=await view()
    await pg.reload();await pg.wait_for_timeout(300);R["reload_view"]=await view()
    await back(300);R["after_reload_back"]=[await view(),await pg.evaluate("document.getElementById('gToast').textContent")]
    # in-app back buttons
    await pg.wait_for_timeout(2300);await pg.click("[data-mailgo=home]") if await pg.locator("#mailCard:not([hidden]) [data-mailgo=home]").count() else await pg.click(".tabs [data-v=apps]")
    await b.close();print(R);print("ERR",errs)
asyncio.run(run())
