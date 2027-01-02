# Yangi kirish yoʻli: har savol bir marta, javoblar keyingi qadamni belgilaydi, profildan bitta javob oʻzgaradi.
import asyncio,json,os
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,lang,theme in ((320,"ru","dark"),(390,"uz","light"),(1366,"en","light")):
            pg=await b.new_page(viewport={"width":w,"height":800},color_scheme=theme);errs=[];pg.on("pageerror",lambda e:errs.append(str(e)));pg.set_default_timeout(8000)
            C=pg.click;st=lambda:pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
            async def fit(n):
                assert await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),f"{w}: {n} yonga suriladi"
                small=await pg.evaluate("[...document.querySelectorAll('#v-onb button')].filter(e=>e.offsetParent&&!e.closest('.lang')&&!e.closest('p')&&e.getBoundingClientRect().height<43.5).map(e=>e.outerHTML.slice(0,90))")
                assert not small,(w,n,small)
            async def boot():
                await pg.goto(U);await pg.evaluate("l=>{localStorage.clear();localStorage.setItem('hamroh.lang',l)}",lang);await pg.goto(U)
            await boot();assert await pg.locator("#v-onb input").count()==0,"ism soʻralmasin"
            await fit("kirish");await C("[data-ob=name]");await fit("maqsad");assert await pg.locator("[data-mode]").count()==4 and await pg.locator("[data-purp]").count()==2
            # maktab oʻquvchisi: yoʻnalishni bilmasa yordam beriladi
            await C("[data-mode=plan]");await C("[data-lv=sch]");await C("[data-gr='11']");await fit("joy")
            assert await pg.input_value("#oDc")=="UZ" if await pg.locator("#oDc").count() else True
            await C("[data-ob=next]");await C("[data-ok=n]");await C("[data-oz='subj|math']");await C("[data-oz='intr|tech']");await fit("yordam")
            await C("[data-omj=cs]");await pg.fill("#oGv","4.6");await C("[data-oe='ielts|6.5']");await C("[data-ol=ru]")
            await C("[data-olm]");n=await pg.locator("#oLl [data-olc]:visible").count();await pg.fill("#oLq",{"uz":"Nemis","ru":"Немец","en":"German"}[lang]);await pg.wait_for_timeout(150)
            m=await pg.locator("#oLl [data-olc]:visible").count();assert 0<m<n,(n,m);await fit("baho")
            await C("[data-ob=next]");await fit("mablagʻ");await C("[data-obud='1']")
            await C("[data-opri=cost]");await C("[data-opri='*']");await fit("istak");assert await pg.locator("[data-opri][aria-pressed=true], [data-opri].on").count()>=6
            await C("[data-ob=next]");assert await pg.locator(".wl li").count()>=6 and await pg.is_disabled("[data-ob=cnext]");await fit("davlat")
            await C("[data-cty='21']");await C("[data-ob=cnext]");await C("[data-ob=no]");s=(await st())["prof"]
            assert (s["mj"],s["gv"],s["et"],s["es"],str(s["bud"]))==("cs","4.6","ielts","6.5","1") and "ru" in s["ol"] and len(s["pri"])>=6,s
            # mablagʻ kam: birinchi qadam grantlar; koʻrilgach universitet
            await pg.evaluate("show('home')");assert await pg.locator("#nextCard [data-go2=grants], #nextCard [data-go=grants]").count()==1,await pg.inner_html("#nextCard")
            await pg.evaluate("show('grants')");await pg.evaluate("show('home')");assert await pg.locator("#nextCard [data-go2=grants], #nextCard [data-go=grants]").count()==0
            # bitta javobni oʻzgartirish qolganini soʻramaydi
            await C("#meBtn");await C("[data-askq=bud]");await C("[data-obud='3']");await pg.wait_for_timeout(250)
            if not await pg.locator("#v-prof.on").count(): await C("[data-ob=next]")
            assert await pg.locator("#v-prof.on").count()==1 and str((await st())["prof"]["bud"])=="3" and (await st())["prof"]["mj"]=="cs"
            await pg.fill("#pfN","Ali");await pg.press("#pfN","Tab");assert (await st())["user"]["name"]=="Ali"
            # qaytadan boshlash toza holatdan
            await C("#resetBtn");await C("#resetYes");await C("[data-ob=name]");assert await pg.locator("[data-mode]").count()==4
            # bakalavr: «yoʻnalishni bilasizmi» deb soʻralmaydi
            await C("[data-mode=plan]");await C("[data-lv=ba]");await C("[data-gl=next]");await C("[data-ob=next]");assert await pg.locator("[data-ok]").count()==0 and await pg.locator("#oFq").count()==1
            n=await pg.locator("#oFl [data-omj]:visible").count() if await pg.locator("#oFl [data-omj]:visible").count() else (await pg.focus("#oFq"),await pg.wait_for_timeout(150),await pg.locator("#oFl [data-omj]:visible").count())[2]
            await pg.fill("#oFq",{"uz":"huq","ru":"прав","en":"law"}[lang]);await pg.wait_for_timeout(150);m=await pg.locator("#oFl [data-omj]:visible").count();assert n>=20 and 0<m<n,(n,m)
            assert not errs,errs;await pg.close()
        await b.close();print("OK")
asyncio.run(run())
