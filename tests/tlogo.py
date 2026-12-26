# universitet logolari va «ustiga bosilsa maʼlumot» (tarmoq javoblari soxta)
import asyncio,json,pathlib,base64,re,urllib.parse
from playwright.async_api import async_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1];URL=(ROOT/"index.html").as_uri()
PNG=base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")
async def run():
    bad=[];errs=[]
    def ck(n,c):
        if not c:bad.append(n)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,h,lang,theme in ((390,844,"uz","light"),(320,640,"ru","dark"),(1366,768,"en","light")):
            pg=await b.new_page(viewport={"width":w,"height":h},color_scheme=theme);pg.on("pageerror",lambda e:errs.append(str(e)))
            calls=[]
            async def wp(route):
                u=urllib.parse.unquote(route.request.url)
                if "pageimages|pageprops" in u:
                    t=re.search(r"titles=(.*)$",u).group(1).split("|");calls.append(len(t))
                    pages=[{"title":x,"pageimage":"Logo_x.svg","thumbnail":{"source":"https://upload.wikimedia.org/x.png"},"pageprops":{"wikibase_item":"Q%d"%(100+k)}} for k,x in enumerate(t)]
                    await route.fulfill(json={"query":{"pages":pages}},headers={"access-control-allow-origin":"*"})
                else:await route.fulfill(json={"query":{"pages":[],"search":[]}},headers={"access-control-allow-origin":"*"})
            async def wd(route):await route.fulfill(json={"results":{"bindings":[]}},headers={"access-control-allow-origin":"*"})
            async def img(route):await route.fulfill(body=PNG,content_type="image/png")
            await pg.route("**/*.wikipedia.org/**",wp);await pg.route("**/query.wikidata.org/**",wd)
            await pg.route("**/upload.wikimedia.org/**",img);await pg.route("**/commons.wikimedia.org/**",img)
            def W(n):return f"{w} {lang}: {n}"
            sheet=pg.locator("#uSheet")
            async def shut():
                await pg.click("#usClose");await pg.wait_for_timeout(250)
            await pg.goto(URL)
            await pg.evaluate("l=>{localStorage.clear();localStorage.setItem('hamroh.lang',l)}",lang);await pg.reload();await pg.wait_for_timeout(300)
            await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]")
            await pg.click("[data-lv=bak]") if await pg.locator("[data-lv=bak]").count() else None
            state=dict(user=dict(name="Ali",surname="Valiyev",cc=21,ccs=[21],mode="plan"),prof=dict(cur="sch",home=57,edu="s11",gs="100",gv="86",et="ielts",es="6",mj="ee"),
                apps=[dict(uni="Politecnico di Torino",uid=None,prog="",st=0,dl="",fee="",portal="",note=""),dict(uni="Mening maktabim",prog="",st=0,dl="",fee="",portal="",note="")])
            uid=None
            await pg.evaluate("s=>localStorage.setItem('hamroh.v2',JSON.stringify(s))",state);await pg.reload();await pg.wait_for_timeout(400)
            # universitetlar roʻyxati
            await pg.evaluate("show('unis')");await pg.wait_for_timeout(1200)
            ck(W("list logos"),await pg.locator("#uList .ulogo.has img").count()>=2)
            ck(W("batched"),bool(calls) and max(calls)<=40)
            await pg.screenshot(path=f"/tmp/lg_unis_{w}.png")
            await pg.locator("#uList .uc .ulogo").first.click();await pg.wait_for_timeout(500)
            ck(W("list logo opens info"),await sheet.is_visible());ck(W("big logo"),await sheet.locator(".ulogo.big").count()==1)
            await pg.wait_for_timeout(700);await pg.screenshot(path=f"/tmp/lg_sheet_{w}.png");await shut()
            # arizalar
            await pg.evaluate("show('apps')");await pg.wait_for_timeout(900)
            ac=pg.locator("#appList .ac")
            torino=ac.filter(has_text="Politecnico di Torino");other=ac.filter(has_text="Mening maktabim")
            ck(W("app logo"),await torino.locator(".ach .ulogo.has img").count()==1)
            ck(W("custom uni keeps code"),await other.locator(".ach .cc").count()==1 and await other.locator("[data-info]").count()==0)
            was=await torino.locator(".ach").get_attribute("aria-expanded")
            await torino.locator(".ach [data-info]:not(.ulogo)").click();await pg.wait_for_timeout(500)
            ck(W("app name opens info"),await sheet.is_visible());await shut()
            await torino.locator(".ach .ulogo").click();await pg.wait_for_timeout(500)
            ck(W("app logo opens info"),await sheet.is_visible());await shut()
            ck(W("info does not toggle card"),await torino.locator(".ach").get_attribute("aria-expanded")==was)
            await pg.screenshot(path=f"/tmp/lg_apps_{w}.png")
            await torino.locator(".ach .ameta").click();await pg.wait_for_timeout(300)
            ck(W("rest of header still toggles"),await torino.locator(".ach").get_attribute("aria-expanded")!=was and not await sheet.is_visible())
            # mos universitetlar: kartaning oʻzi maʼlumot ochadi, ichidagi tugma esa oʻz ishini qiladi
            await pg.evaluate("show('match')");await pg.wait_for_timeout(900)
            mu=pg.locator("#matchList .mu:visible").first
            if await mu.count():
                ck(W("match logo"),await mu.locator(".ulogo.has img").count()==1)
                await mu.locator("h3").click();await pg.wait_for_timeout(500);ck(W("match card opens info"),await sheet.is_visible());await shut()
                btn=mu.locator("[data-uadd2]")
                if await btn.count():
                    await btn.click();await pg.wait_for_timeout(400);ck(W("match add button does not open info"),not await sheet.is_visible())
                await pg.screenshot(path=f"/tmp/lg_match_{w}.png")
            else:bad.append(W("no match cards"))
            await pg.evaluate("show('apps')");await pg.wait_for_timeout(500)
            ck(W("no sideways scroll"),await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            # kirishdagi tanlash roʻyxati
            await pg.evaluate("l=>{localStorage.clear();localStorage.setItem('hamroh.lang',l)}",lang);await pg.reload();await pg.wait_for_timeout(300)
            await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]")
            await pg.click("[data-lv=sch]");await pg.click("[data-gr='11']");await pg.click("[data-cty='21']");await pg.click("[data-ob=cnext]");await pg.click("[data-ob=yes]");await pg.wait_for_timeout(900)
            row=pg.locator("#v-onb .chk:visible").first
            await row.locator(".ui-i").click();await pg.wait_for_timeout(500)
            ck(W("pick info opens"),await sheet.is_visible());await shut()
            ck(W("pick info does not tick"),not await row.locator("input").is_checked())
            await row.locator("span").nth(1).click();ck(W("pick name still ticks"),await row.locator("input").is_checked())
            await pg.wait_for_timeout(300);ck(W("pick logo"),await row.locator(".ulogo.has img").count()==1)
            await pg.screenshot(path=f"/tmp/lg_pick_{w}.png")
            await pg.close()
        await b.close()
    print("BAD",bad);print("ERR",errs[:4])
    return 1 if bad or errs else 0
raise SystemExit(asyncio.run(run()))
