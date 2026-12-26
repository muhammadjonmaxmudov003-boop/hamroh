import asyncio
from playwright.async_api import async_playwright
U="file://"+__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__),"..","index.html"))
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    pg=await b.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True);pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U);await pg.wait_for_timeout(500)
    await pg.click("[data-go2=legal]");await pg.wait_for_timeout(200);r={'legal_noUser':await pg.evaluate("document.querySelector('.view.on').id")}
    await pg.screenshot(path="/tmp/legal.png",full_page=True)
    await pg.click("#v-legal [data-go2=back]");r['back']=await pg.evaluate("document.querySelector('.view.on').id")
    await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']");await pg.click("[data-cty='7']");await pg.click("[data-ob=cnext]");await pg.click("[data-ob=no]")
    r['after_onb']=await pg.evaluate("document.querySelector('.view.on').id")
    await pg.evaluate("location.replace('#home')");await pg.wait_for_timeout(150);r['to']=await pg.evaluate("document.querySelector('.view.on').id")
    await pg.click("#nextCard .btn");await pg.wait_for_timeout(200);r['next_to']=await pg.evaluate("document.querySelector('.view.on').id");r['lbl2']=await pg.is_visible("#matchBack")
    await pg.click("#matchBack");r['back2']=await pg.evaluate("document.querySelector('.view.on').id")
    await pg.evaluate("location.hash='#ai'");await pg.wait_for_timeout(200);await pg.click("#aiFaq>summary");await pg.locator("#aiQs button").nth(2).click();await pg.wait_for_timeout(200)
    r['srcl']=await pg.locator("#aiMsgs .srcl").last.get_attribute("href")
    await pg.evaluate("location.hash='#prof'");await pg.wait_for_timeout(200)
    await pg.click("#resetBtn");r['ask']=await pg.is_visible("#resetAsk");await pg.click("#resetNo");r['user_kept']=await pg.evaluate("!!JSON.parse(localStorage.getItem('hamroh.v2')).user")
    await pg.screenshot(path="/tmp/prof2.png",full_page=True)
    await pg.context.set_offline(True);await pg.evaluate("window.dispatchEvent(new Event('offline'))");await pg.wait_for_timeout(200);r['off']=await pg.is_visible("#offBar")
    await pg.context.set_offline(False);await pg.evaluate("window.dispatchEvent(new Event('online'))");await pg.wait_for_timeout(200);r['on']=await pg.is_hidden("#offBar")
    await pg.click("#resetBtn");await pg.click("#resetYes");await pg.wait_for_timeout(200);r['reset']=await pg.evaluate("document.querySelector('.view.on').id")
    print(r,errs);await b.close()
asyncio.run(run())
