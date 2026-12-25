import asyncio,pathlib,json,random,re
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parent.parent;U=(R/'index.html').as_uri()
Q=json.load(open(R/'tests/savollar3.json'))
def typo(s,seed,n):
    r=random.Random(seed);w=s.split(' ')
    idx=[i for i,x in enumerate(w) if len(re.sub(r'\W','',x))>=5]
    r.shuffle(idx)
    for i in idx[:n]:
        x=w[i];L=len(re.sub(r'\W+$','',x));p=r.randrange(1,L-1);k=r.randrange(4)
        if k==0: x=x[:p]+x[p+1:]            # harf tushib qolgan
        elif k==1: x=x[:p]+x[p+1]+x[p]+x[p+2:]  # oʻrni almashgan
        elif k==2: x=x[:p]+x[p]+x[p:]       # ikkilangan
        else:
            sub={'о':'а','а':'о','е':'и','и':'е','e':'a','a':'e','i':'y','o':'a','s':'z','c':'k'}
            x=x[:p]+sub.get(x[p],x[p-1])+x[p+1:]
        w[i]=x
    return ' '.join(w)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for col,L in ((0,'en'),(1,'ru')):
      pg=await b.new_page();await pg.goto(U);await pg.evaluate(f"localStorage.clear();localStorage.setItem('hamroh.lang','{L}')");await pg.goto(U)
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=study]");await pg.select_option("#oCty","21");await pg.click("[data-sl=ba]");await pg.click("[data-ob=study]")
      for n in (1,2):
        clean=[q[col] for q in Q];bad=[typo(q,f"{L}{n}{i}",n) for i,q in enumerate(clean)]
        res=await pg.evaluate("([a,b])=>a.map((q,i)=>{const x=answer(q),y=answer(b[i]);return [x.t===y.t,!!y.send||!!(y.c&&y.c.length)]})",[clean,bad])
        ok=sum(r[0] for r in res);none=sum((not r[0]) and r[1] for r in res)
        print(L,f"{n} xato: togri {ok}/{len(Q)}, javobsiz {none}, notogri {len(Q)-ok-none}")
        if '-v' in __import__('sys').argv:
          for i,r in enumerate(res):
            if not r[0]: print('   ',('NONE' if r[1] else 'BAD '),bad[i])
    await b.close()
asyncio.run(main())
