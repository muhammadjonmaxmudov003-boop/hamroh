# Field search (type letters, pick one) and the tappable status badge with a plain explanation.
import asyncio,os
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
ST=dict(user=dict(name="Ali",surname="Valiyev",cc=7,mode="plan"),prof=dict(cur="sch",home=57,edu="s11",gs="100",gv="86",et="ielts",es="6"))
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();fails=[]
        for w,h,lang,theme in ((320,640,"uz","light"),(390,844,"ru","dark"),(1366,768,"en","light")):
            pg=await b.new_page(viewport={"width":w,"height":h},color_scheme=theme);errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto(U);await pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[ST,lang])
            await pg.reload();await pg.wait_for_timeout(400)
            def ck(name,ok):
                if not ok:fails.append(f"{w} {lang}: {name}")
            await pg.evaluate("show('major')");await pg.click("#mjForm [data-mk=know] [data-mv=y]")
            vis=lambda:pg.evaluate("[...document.querySelectorAll('#mjForm [data-mk=mj] button')].filter(x=>!x.hidden).sort((a,b)=>(a.style.order||0)-(b.style.order||0)).map(x=>x.dataset.mv)")
            async def q(t):
                await pg.fill("#mjQ",t);return await vis()
            ck("all 25 before typing",len(await vis())==25)
            for text,first in (("d","cs"),("das","cs"),("dasturchi","cs"),("tibb","med"),("Huquq","law"),("oʻqit","edu"),("oqituv","edu"),("архит","arch"),("econom","econ"),("ai","ai")):
                r=await q(text);ck(f"search {text!r} -> {r[:4]}",first in r)
            r=await q("iqti");ck(f"name match first {r[:3]}",r[0]=="econ")
            ck("letter by letter narrows",len(await q("t"))>len(await q("tur"))>=1 and (await q("turiz"))==["tour"])
            ck("nothing found hint",await q("zzzz")==[] and await pg.locator("#mjNo").is_visible())
            ck("cleared: all back",len(await q(""))==25 and not await pg.locator("#mjNo").is_visible())
            await q("shifokor");await pg.locator("#mjQ").press("Enter");await pg.wait_for_timeout(700)
            s=await pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
            ck("enter picks the match "+str(s["prof"].get("mj")),s["prof"]["mj"]=="med")
            await q("psix");await pg.click("#mjForm [data-mk=mj] [data-mv=psy]");await pg.wait_for_timeout(700)
            s=await pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
            ck("tap picks the match",s["prof"]["mj"]=="psy" and await pg.locator("#mjForm [data-mv=psy].on").count()==1)
            await q("diz");await pg.screenshot(path=f"/tmp/q_search_{w}.png")
            ck("no sideways scroll (major)",await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            # status badge
            await pg.evaluate("show('match')");await pg.wait_for_timeout(500)
            warn=pg.locator("#v-match .fitq.p-warn").first
            ck("a yellow badge exists",await warn.count()==1)
            x=pg.locator("#infoSheet .fitx")
            await warn.scroll_into_view_if_needed();await warn.click();await pg.wait_for_timeout(300)
            ck("opens",await x.is_visible())
            ck("only the explanation is open",await pg.locator(".sheet:visible").count()==1)
            t=await x.inner_text();ck("has explanation",len(t)>200 and "undefined" not in t and "NaN" not in t and "null" not in t)
            if lang!="uz":
                all_=await pg.inner_text("#infoSheet")
                ck("translated "+all_[:80],"ball kerak" not in all_ and "Orqaga" not in all_ and "Tushunarli" not in all_ and "Sariq" not in all_ and "Tuzatsa" not in all_)
            await pg.wait_for_timeout(2500);await pg.screenshot(path=f"/tmp/q_why_{w}.png")
            ck("no sideways scroll (match)",await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            await pg.locator("#infoSheet button[data-ix=close]").last.click();ck("button closes",not await x.is_visible())
            await warn.click();await pg.keyboard.press("Escape");ck("escape closes",not await x.is_visible())
            await warn.click();await pg.wait_for_timeout(200);await pg.go_back();await pg.wait_for_timeout(400)
            ck("back closes only the window",not await x.is_visible() and await pg.locator("#v-match.on").count()==1)
            # the same badge inside the university window opens on top of it
            await pg.evaluate("openSheet(+document.querySelector('#v-match .fitq').dataset.ui)");await pg.wait_for_timeout(600)
            inner=pg.locator("#uSheet .fitq")
            ck("badge in university window",await inner.count()==1)
            await inner.scroll_into_view_if_needed();await inner.click();await pg.wait_for_timeout(300)
            ck("opens above the window",await pg.evaluate("!!document.elementFromPoint(innerWidth/2,innerHeight/2).closest('#infoSheet')"))
            await pg.go_back();await pg.wait_for_timeout(400)
            ck("back returns to the university",not await x.is_visible() and await pg.locator("#uSheet").is_visible())
            ck("page behind stays locked",await pg.evaluate("document.body.style.overflow")=="hidden")
            await pg.evaluate("closeSheet()");await pg.wait_for_timeout(300)
            # every colour has a text
            # the same badge inside the university window opens on top of it
            await pg.evaluate("openSheet(+document.querySelector('#v-match .fitq').dataset.ui)");await pg.wait_for_timeout(600)
            inner=pg.locator("#uSheet .fitq")
            ck("badge in university window",await inner.count()==1)
            await inner.scroll_into_view_if_needed();await inner.click();await pg.wait_for_timeout(300)
            ck("opens above the window",await pg.evaluate("!!document.elementFromPoint(innerWidth/2,innerHeight/2).closest('#infoSheet')"))
            await pg.go_back();await pg.wait_for_timeout(400)
            ck("back returns to the university",not await x.is_visible() and await pg.locator("#uSheet").is_visible())
            ck("page behind stays locked",await pg.evaluate("document.body.style.overflow")=="hidden")
            await pg.evaluate("closeSheet()");await pg.wait_for_timeout(300)
            # every colour has a text
            seen={}
            for st in (dict(gv="86",es="6"),dict(gv="55",es="3"),dict(gv="99",es="8.5"),dict(gv="",es="",et="none"),dict(gv="86",es="",et="none"),dict(edu="ba",gv="99",es="8.5"),dict(edu="ba",gv="90",es="")):
                await pg.evaluate("s=>{const d=JSON.parse(localStorage.getItem('hamroh.v2'));Object.assign(d.prof,s);localStorage.setItem('hamroh.v2',JSON.stringify(d))}",{**ST["prof"],**st})
                await pg.reload();await pg.wait_for_timeout(400);await pg.evaluate("show('match')");await pg.wait_for_timeout(500)
                for c in ("p-ok","p-warn","p-mute","p-bad"):
                    q_=pg.locator(f"#v-match .fitq.{c}").first
                    if await q_.count():
                        await q_.evaluate("e=>e.click()");t=await x.inner_text()
                        ck(f"{c} text {t[:60]}",len(t)>80 and not any(k in t for k in ("undefined","NaN","null","[object")))
                        seen[c]=1;await pg.keyboard.press("Escape")
            print(w,lang,"colours checked:",sorted(seen));ck("all four colours "+str(sorted(seen)),len(seen)==4)
            ck("page errors "+str(errs),not errs)
            await pg.close()
        await b.close()
    print("FAIL",fails) if fails else print("OK")
    assert not fails
asyncio.run(run())
