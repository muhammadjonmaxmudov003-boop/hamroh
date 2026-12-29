import asyncio
from playwright.async_api import async_playwright
U="file://"+__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__),"..","index.html"))
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for cc,qs in (("9",["VLS-TS qanday tasdiqlanadi?","ishlasam boʻladimi?","Eiffel granti","sugʻurta kerakmi","tibbiy sugurta","sugurta","ob-havo qanday"]),("7",["Sperrkonto nima","Anmeldung qachon","haftasiga necha soat ishlash mumkin"]),("21",["codice fiscale","DSU granti","permesso"])):
      pg=await b.new_page(viewport={"width":390,"height":844});pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U)
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=study]");await pg.select_option("#oCty",cc);await pg.select_option("#oUni",index=1);await pg.click("[data-sl=ba]");await pg.click("[data-ob=study]")
      await pg.evaluate("location.hash='#ai'");await pg.wait_for_timeout(200)
      for q in qs:
        await pg.fill("#aiForm input",q);await pg.click("#aiForm button");await pg.wait_for_timeout(100)
        t=await pg.evaluate("[...document.querySelectorAll('#aiMsgs .m')].pop().innerText")
        print(cc,q,'=>',t.replace("\n"," | ")[:170])
      await pg.close()
    print(errs);await b.close()
asyncio.run(run())
