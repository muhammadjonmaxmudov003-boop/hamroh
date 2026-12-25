# Field choice: first ask whether the student already has a field; the quiz is only for those who do not.
import asyncio,json,os
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
BASE=dict(user=dict(name="Ali",surname="Valiyev",cc=7,mode="plan"),prof=dict(cur="sch",home=57))
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();fails=[]
        for w,h,lang in ((320,640,"uz"),(390,844,"ru"),(1366,768,"en")):
            pg=await b.new_page(viewport={"width":w,"height":h});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(U);await pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[BASE,lang])
            await pg.reload();await pg.wait_for_timeout(300)
            async def major():
                await pg.evaluate("show('major')");await pg.wait_for_timeout(200)
            n=lambda s:pg.locator(s).count()
            st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
            def ck(name,ok):
                if not ok:fails.append(f"{w} {lang}: {name}")
            await major()
            ck("first only one question",await n("#mjForm .chips")==1 and await n("#mjForm [data-mk=know]")==1 and await n("#mjRes .card")==0)
            await pg.click("#mjForm [data-mk=know] [data-mv=y]")
            ck("yes: 25 fields, no quiz",await n("#mjForm [data-mk=mj] button")==25 and await n("#mjForm [data-mk=subj]")==0)
            await pg.click("#mjForm [data-mk=mj] [data-mv=med]");await pg.wait_for_timeout(700)
            s=await st()
            ck("field saved",s["prof"]["mj"]=="med" and s["prof"]["field"]=="3")
            ck("one card with next button",await n("#mjRes .card")==1 and await pg.locator("#mjRes [data-mjgo]").is_visible())
            await pg.reload();await pg.wait_for_timeout(300);await major()
            ck("remembered",await n("#mjForm [data-mv=med].on")==1 and await n("#mjRes .card")==1)
            await pg.click("#mjForm [data-mk=know] [data-mv=n]")
            ck("no: quiz appears",await n("#mjForm [data-mk=subj] button")>0)
            await pg.click("#mjForm [data-mk=subj] [data-mv=math]");await pg.click("#mjForm [data-mk=intr] [data-mv=tech]")
            ck("quiz gives results",await n("#mjRes [data-mjpick]")>0)
            await pg.click("#mjRes [data-mjpick]")
            s=await st();ck("quiz pick saved, stays in quiz",s["mjf"]["know"]=="n" and s["prof"]["mj"]!="med" and await n("#mjForm [data-mk=subj]")==1)
            await pg.click("#mjRes [data-mjgo]");await pg.wait_for_timeout(300)
            ck("goes to universities",await n("#v-match.on")==1)
            await major()
            ck("no sideways scroll",await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            if lang!="uz":
                txt=await pg.inner_text("#v-major")
                ck("translated: "+txt[:80],"Yoʻnalish" not in txt and "tanlaganman" not in txt and "Qaysi fanlarni" not in txt)
            ck("page errors "+str(errs),not errs)
            await pg.close()
        await b.close()
    print("FAIL",fails) if fails else print("OK")
    assert not fails
asyncio.run(run())
