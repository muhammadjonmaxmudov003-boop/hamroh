import os
import asyncio
from playwright.async_api import async_playwright
U=""+__import__("pathlib").Path(__file__).resolve().parent.parent.joinpath("index.html").as_uri()+""
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(); e=[]; pg.on("pageerror",lambda x:e.append(str(x)))
    await pg.goto(U); await pg.evaluate("localStorage.clear()"); await pg.goto(U)
    await pg.click("[data-lang=en]"); await pg.wait_for_load_state(); await pg.wait_for_timeout(300)
    print(await pg.inner_text("#v-onb h1"))
    await pg.fill("#oName","Ali"); await pg.click("[data-ob=name]");await pg.click("[data-purp=study]"); await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']"); await pg.click("[data-cty='10']");await pg.click("[data-ob=cnext]"); await pg.click("[data-ob=no]")
    await pg.evaluate("location.hash='#prof'"); await pg.wait_for_timeout(200)
    await pg.click("#v-prof [data-lang=ru]"); await pg.wait_for_timeout(600)
    print(await pg.evaluate("location.hash"), await pg.inner_text("#v-prof h1"))
    await pg.click("#v-prof [data-lang=uz]"); await pg.wait_for_timeout(600); print(await pg.inner_text("#v-prof h1"))
    await pg.evaluate("location.hash='#ai'"); await pg.click("#v-prof [data-lang=en]") if False else None
    print(e); await b.close()
asyncio.run(run())
