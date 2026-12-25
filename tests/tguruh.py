# University list: with several chosen countries it is grouped under country names, with a tab per country.
import asyncio,json,os
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();fails=[]
        for w,h,lang in ((320,640,"uz"),(390,844,"ru"),(1366,768,"en")):
            pg=await b.new_page(viewport={"width":w,"height":h});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
            st=dict(user=dict(name="Ali",surname="Valiyev",cc=7,ccs=[7,21,10],mode="plan"),prof=dict(cur="ba",home=57))
            await pg.goto(U);await pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[st,lang])
            await pg.reload();await pg.wait_for_timeout(300);await pg.evaluate("show('unis')");await pg.wait_for_timeout(300)
            def ck(n,ok):
                if not ok:fails.append(f"{w} {lang}: {n}")
            cs=st["user"]["ccs"]
            heads=await pg.locator("#uList .ugh span").all_inner_texts()
            ck(f"countries {cs} heads {heads}",len(cs)==3 and len(heads)==3)
            ck("6 cards a group",await pg.locator("#uList .uc").count()==18)
            ck("4 tabs",await pg.locator("#uTabs button").count()==4)
            await pg.click("#uList [data-top]");await pg.wait_for_timeout(200)
            ck("group button opens the country",await pg.locator("#uList .ugh").count()==0 and await pg.locator("#uList .uc").count()==30)
            await pg.click("#uTabs [data-c='10']");await pg.wait_for_timeout(200)
            name=await pg.locator("#uTabs [data-c='10']").inner_text()
            cards=await pg.locator("#uList .uc > div:nth-child(2) > .mut").all_inner_texts()
            ck(f"tab filters {name}",cards and all(x.strip().endswith(name) for x in cards))
            await pg.click("#uTabs [data-c='-2']");await pg.wait_for_timeout(200)
            ck("back to all",await pg.locator("#uList .ugh").count()==3)
            await pg.fill("#uQ","zzzzz");await pg.wait_for_timeout(400)
            ck("empty search",await pg.locator("#uList .empty").count()==1)
            await pg.fill("#uQ","");await pg.wait_for_timeout(400)
            await pg.select_option("#uCtySel","-1");await pg.wait_for_timeout(300)
            ck("all countries: no tabs",await pg.locator("#uTabs").is_hidden() and await pg.locator("#uList .ugh").count()==0)
            await pg.select_option("#uCtySel","-2");await pg.wait_for_timeout(300)
            ck("no sideways scroll",await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            if lang!="uz":
                t=await pg.inner_text("#uTabs")+" "+" ".join(await pg.locator("#uList .ugh span").all_inner_texts())
                ck("translated "+t,"Hammasi" not in t and "Germaniya" not in t)
            await pg.screenshot(path=f"/tmp/guruh_{w}.png")
            ck("page errors "+str(errs),not errs)
            await pg.close()
        await b.close()
    print("FAIL",fails) if fails else print("OK")
    assert not fails
asyncio.run(run())
