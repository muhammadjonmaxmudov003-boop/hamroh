# Profile photo: add, shrink, show in the header, survive reload, remove.
import asyncio,io,os,json,base64,struct,zlib
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
def png(w,h):
    raw=b"".join(b"\x00"+b"".join(bytes(((x*255)//w,(y*255)//h,120)) for x in range(w)) for y in range(h))
    c=lambda t,d:struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d))
    return b"\x89PNG\r\n\x1a\n"+c(b"IHDR",struct.pack(">IIBBBBB",w,h,8,2,0,0,0))+c(b"IDAT",zlib.compress(raw))+c(b"IEND",b"")
ST=dict(user=dict(name="Ali",surname="Valiyev",cc=7,mode="plan"),prof=dict(home=57,edu="s11"),apps=[])
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();fails=[]
        for w,h,lang,theme in ((320,640,"uz","light"),(390,844,"ru","dark"),(1366,768,"en","light")):
            pg=await b.new_page(viewport={"width":w,"height":h},color_scheme=theme);errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
            def ck(name,ok):
                if not ok:fails.append(f"{w} {lang}: {name}")
            S=lambda:pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
            await pg.goto(U);await pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[ST,lang])
            await pg.reload();await pg.wait_for_timeout(400);await pg.click("#meBtn");await pg.wait_for_timeout(300)
            ck("initials first",await pg.inner_text("#profAv")!="" and not await pg.locator("#phDel").is_visible())
            async with pg.expect_file_chooser() as fc: await pg.click("#phAdd")
            await (await fc.value).set_files(files=[dict(name="a.png",mimeType="image/png",buffer=png(900,600))]);await pg.wait_for_timeout(900)
            ph=(await S()).get("photo","");ck("stored small jpeg %d"%len(ph),ph.startswith("data:image/jpeg") and len(ph)<60000)
            side=await pg.evaluate("p=>new Promise(r=>{const i=new Image();i.onload=()=>r([i.width,i.height]);i.src=p})",ph);ck(f"square 256 {side}",side==[256,256])
            ck("shown in profile and header",await pg.locator("#profAv.ph").count()==1 and await pg.locator("#meBtn.ph").count()==1)
            if lang!="uz":
                t=await pg.inner_text("#v-prof");ck("translated",not any(k in t for k in ("Rasm ","Rasmni")))
            await pg.screenshot(path=f"/tmp/r_{w}.png")
            ck("no sideways scroll",await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            await pg.reload();await pg.wait_for_timeout(500);ck("survives reload",await pg.locator("#meBtn.ph").count()==1)
            await pg.click("#meBtn");await pg.wait_for_timeout(300)
            async with pg.expect_file_chooser() as fc: await pg.click("#profAv")
            await (await fc.value).set_files(files=[dict(name="x.png",mimeType="image/png",buffer=b"not a picture")]);await pg.wait_for_timeout(700)
            ck("bad file keeps old photo",(await S()).get("photo")==ph)
            await pg.click("#phDel");await pg.wait_for_timeout(300)
            ck("removed",not (await S()).get("photo") and await pg.locator(".ph").count()==0 and await pg.inner_text("#meBtn")!="")
            ck("page errors "+str([e for e in errs]),not errs)
            await pg.close()
        await b.close()
    print("FAIL",fails) if fails else print("OK")
    assert not fails
asyncio.run(run())
