# University window: photo behind the name, map chooser, competition figures, notable alumni.
# Wikimedia is simulated here, so this checks the app's handling, not the live service.
import asyncio,base64,json,os,urllib.parse
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
PNG=base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkaPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")
def img(n):
    c=" abcdefgh"[n]
    return {"title":f"File:Imperial College building {c}.jpg","index":n,"imagerepository":"shared","imageinfo":[{"mime":"image/jpeg","width":2000,"height":1300,
      "thumburl":f"https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ab/Hall_{c}{c}.jpg/960px-Hall_{c}{c}.jpg","url":f"https://upload.wikimedia.org/wikipedia/commons/a/ab/Hall_{c}{c}.jpg",
      "descriptionurl":f"https://commons.wikimedia.org/wiki/File:Hall_{c}{c}.jpg","extmetadata":{"Artist":{"value":"Test Author"},"LicenseShortName":{"value":"CC BY-SA 4.0"}}}]}
async def wiki(route):
    u=route.request.url;q=dict(urllib.parse.parse_qsl(urllib.parse.urlparse(u).query));H={"Access-Control-Allow-Origin":"*"}
    if "query.wikidata.org" in u:
        b=[{"n":{"value":"1234"}}] if "COUNT" in q["query"] else [{"pLabel":{"value":"Alexander Fleming"},"pDescription":{"xml:lang":"en","value":"Scottish physician"}},{"pLabel":{"value":"Brian May"}},{"pLabel":{"value":"Q999"}}]
        return await route.fulfill(json={"results":{"bindings":b}},headers=H)
    if q.get("list")=="search":return await route.fulfill(json={"query":{"search":[{"title":"Imperial College London"}]}},headers=H)
    if q.get("prop")=="pageprops":return await route.fulfill(json={"query":{"pages":[{"pageprops":{"wikibase_item":"Q189022"}}]}},headers=H)
    return await route.fulfill(json={"query":{"pages":[img(n) for n in range(1,8)]}},headers=H)
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();fails=[]
        for w,h,lang,ua,sc in ((320,640,"uz",None,"light"),(390,844,"ru","Mozilla/5.0 (Linux; Android 14) Chrome/130 Mobile","light"),(1366,800,"en",None,"dark")):
            cx=await b.new_context(viewport={"width":w,"height":h},color_scheme=sc,service_workers="block",**({"user_agent":ua} if ua else {}))
            await cx.route("**/*",lambda r: wiki(r) if "/w/api.php" in r.request.url or "query.wikidata.org" in r.request.url else (r.fulfill(body=PNG,content_type="image/png") if "wikimedia.org/wikipedia" in r.request.url else (r.fulfill(body="ok",content_type="text/html") if r.request.url.startswith("https://www.google.com/maps") else r.continue_())))
            pg=await cx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
            st=dict(user=dict(name="Ali",surname="Valiyev",cc=7,ccs=[7,21,10,0,9,8,6,5,11,14],mode="plan"),prof=dict(cur="sch",home=57))
            await pg.goto(U);await pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[st,lang])
            await pg.reload();await pg.wait_for_timeout(300);await pg.evaluate("show('unis')");await pg.wait_for_timeout(300)
            def ck(n,ok):
                if not ok:fails.append(f"{w} {lang}: {n}")
            t=await pg.evaluate("(()=>{const t=document.getElementById('uTabs');const k=[...t.children];return {rows:new Set(k.map(x=>x.offsetTop)).size,sw:t.scrollWidth,cw:t.clientWidth,n:k.length}})()")
            if w<1024:
                ck(f"11 tabs in one row {t}",t["n"]==11 and t["rows"]==1 and t["sw"]>t["cw"])
                await pg.locator("#uTabs button").last.click();await pg.wait_for_timeout(200)
                ck("chosen tab stays in view",await pg.evaluate("(()=>{const t=document.getElementById('uTabs'),a=t.querySelector('.on').getBoundingClientRect(),r=t.getBoundingClientRect();return a.left>=r.left-1&&a.right<=r.right+1})()"))
                await pg.screenshot(path=f"/tmp/tabs_{w}.png")
            await pg.select_option("#uCtySel","-1");await pg.wait_for_timeout(200)
            await pg.fill("#uQ","Imperial College London");await pg.wait_for_timeout(500)
            await pg.locator("#uList .uc h3").first.click();await pg.wait_for_timeout(1500)
            ck("photo behind the name",await pg.locator("#uHead.ph img.uhbg").count()==1)
            ck("photo credit",await pg.locator("#uHead .uhcr").count()==1)
            ck("7 photos in gallery",await pg.locator("#uPh img").count()==7)
            comp=await pg.locator(".comp").inner_text()
            ck("competition figure "+comp[:80],("32 214" in comp) and ("20 023" in comp))
            al=await pg.locator("#uAl").inner_text()
            ck("alumni names and count "+al[:120],"Fleming" in al and "Brian May" in al and "1 234" in al and "Q999" not in al)
            await pg.screenshot(path=f"/tmp/uni_{w}.png")
            await pg.click("#uLoc .ulrow");ck("map choices",await pg.locator("#uLoc .mapopt a").count()==(5 if ua else 4))
            await pg.screenshot(path=f"/tmp/map_{w}.png")
            async with cx.expect_page() as np: await pg.click("#uLoc .mapopt [data-map=g]")
            tab=await np.value;ck("map opens in a new tab "+tab.url,"google.com/maps" in tab.url);await tab.close();await pg.wait_for_timeout(700)
            ck("choice saved, window stays",await pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2')).map")=="g" and await pg.locator("#uSheet").is_visible() and await pg.locator("#uLoc a.ulrow[data-map=g]").count()==1)
            if lang!="uz":
                txt=await pg.inner_text("#uLoc")+await pg.inner_text(".comp")+al
                ck("translated "+txt[:120],"joylashuvi" not in txt and "ariza" not in txt and "Boshqa xarita" not in txt)
            ck("no sideways scroll",await pg.evaluate("(()=>{const s=document.querySelector('#uSheet .sb');return s.scrollWidth<=s.clientWidth+1})()"))
            await pg.click("#usClose");await pg.wait_for_timeout(300)
            await pg.fill("#uQ","Stanford University");await pg.wait_for_timeout(500)
            await pg.locator("#uList .uc h3").first.click();await pg.wait_for_timeout(800)
            ck("US university: offer ratio","≈" in await pg.locator(".comp").inner_text())
            ck("page errors "+str(errs),not errs)
            await cx.close()
        await b.close()
    print("FAIL",fails) if fails else print("OK")
    assert not fails
asyncio.run(run())
