# mashhur bitiruvchilar: ism yonida nimasi bilan tanilgani yoziladi (tarmoq javobi soxta)
import asyncio,json,pathlib
from playwright.async_api import async_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1];URL=(ROOT/"index.html").as_uri()
P=[("Q1","Tu Youyou","Chinese pharmaceutical chemist and malariologist (born 1930)",[],["Nobel Prize in Physiology or Medicine"],[]),
   ("Q2","Li Keqiang","7th Premier of China (2013–2023)",["politician","economist"],[],["Premier of the People's Republic of China"]),
   ("Q3","Ding Liren","Chinese chess grandmaster (born 1992)",["chess player"],[],[]),
   ("Q4","Mulatu Teshome","President of Ethiopia from 2013 to 2018",["diplomat","politician"],[],["President of Ethiopia"]),
   ("Q5","Liu Gang","Chinese dissident",[],[],[])]
def row(**k):return {a:{"value":b,**({"xml:lang":"en"} if a=="pDescription" else {})} for a,b in k.items()}
async def run():
    bad=[]
    def ck(n,c):
        if not c:bad.append(n)
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":390,"height":844});err=[]
        pg.on("pageerror",lambda e:err.append(str(e)))
        async def wd(route):
            q=route.request.url
            if "COUNT" in q:r=[{"n":{"value":"1852"}}]
            elif "P106" in q:r=[{"p":{"value":"http://www.wikidata.org/entity/"+i},"t":{"value":t},"vLabel":{"value":v}} for i,_,_,o,a,s in P for t,l in (("o",o),("a",a),("p",s)) for v in l]
            else:r=[row(p="http://www.wikidata.org/entity/"+i,pLabel=n,pDescription=d) for i,n,d,*_ in P]
            await route.fulfill(json={"results":{"bindings":r}},headers={"access-control-allow-origin":"*"})
        async def wp(route):
            u=route.request.url
            if "list=search" in u:j={"query":{"search":[{"title":"Peking University"}]}}
            elif "pageprops" in u:j={"query":{"pages":[{"pageprops":{"wikibase_item":"Q16952"}}]}}
            else:j={"query":{"pages":[]}}
            await route.fulfill(json=j,headers={"access-control-allow-origin":"*"})
        await pg.route("**/query.wikidata.org/**",wd);await pg.route("**/*.wikipedia.org/**",wp)
        await pg.goto(URL);await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]")
        await pg.click("[data-mode=plan]");await pg.wait_for_timeout(200)
        # rasmiy roʻyxati yoʻq universitet (oxirgilaridan biri); tarmoq javobi soxta, shuning uchun qaysi biri muhim emas
        await pg.evaluate("openSheet(400)");await pg.wait_for_selector(".alum li",timeout=8000)
        t={x.split("\n")[0]:x.split("\n")[-1] for x in await pg.locator(".alum li").all_inner_texts()}
        print(json.dumps(t,ensure_ascii=False))
        ck("Tu","tibbiyot boʻyicha Nobel mukofoti sohibi" in t["Tu Youyou"].lower() or "Tibbiyot boʻyicha Nobel mukofoti sohibi" in t["Tu Youyou"])
        ck("Tu kasb","kimyogar" in t["Tu Youyou"])
        ck("Li","Xitoy bosh vaziri" in t["Li Keqiang"] and "iqtisodchi" in t["Li Keqiang"])
        ck("Ding",t["Ding Liren"]=="Shaxmat grossmeysteri")
        ck("Mulatu",t["Mulatu Teshome"].startswith("Efiopiya prezidenti"))
        ck("maʼlumot yoʻq boʻlsa faqat ism",t["Liu Gang"]=="Liu Gang")
        await pg.screenshot(path="/tmp/alumni.png")
        await b.close()
    print("BAD",bad);print("ERR",err)
    return 1 if bad or err else 0
raise SystemExit(asyncio.run(run()))
