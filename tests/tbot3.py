import asyncio,pathlib,json,re
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parent.parent;U=(R/'index.html').as_uri()
Q=json.load(open(R/'tests/savollar3.json'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for i,L in ((0,'en'),(1,'ru')):
      pg=await b.new_page();await pg.goto(U);await pg.evaluate(f"localStorage.clear();localStorage.setItem('hamroh.lang','{L}')");await pg.goto(U)
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=study]");await pg.select_option("#oCty","21");await pg.click("[data-sl=ba]");await pg.click("[data-ob=study]")
      res=await pg.evaluate("qs=>qs.map(q=>{const a=answer(q);return [q,a.send?'NONE':(a.c&&a.c.length?'ASK':'OK'),a.t,window.HTR(a.t)]})",[q[i] for q in Q])
      print("=====",L)
      for q,k,t,h in res: print(k,'|',q,'|',h[:45])
    await b.close()
asyncio.run(main())
