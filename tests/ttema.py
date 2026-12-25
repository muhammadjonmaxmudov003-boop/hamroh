import json,pathlib,sys
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent
url=(ROOT/"index.html").as_uri()
with sync_playwright() as p:
    b=p.chromium.launch()
    for lang,word in [("uz","Tungi"),("ru","Ночной"),("en","Night")]:
        ctx=b.new_context(viewport={"width":360,"height":740},color_scheme="light")
        pg=ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.goto(url);pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[dict(user=dict(name="Ali",surname="Valiyev",cc=7,mode="plan"),prof=dict(cur="sch",home=57)),lang]);pg.reload();pg.wait_for_timeout(600)
        bg=lambda:pg.evaluate("getComputedStyle(document.body).backgroundColor")
        vis=lambda:pg.evaluate("[...document.querySelectorAll('[data-thv]')].map(x=>x.classList.contains('on'))")
        light=bg();assert vis()==[True,False,False],vis()
        pg.evaluate("show('prof')");pg.wait_for_timeout(400)
        assert pg.locator('[data-thv=dark]').inner_text()==word,pg.locator('[data-thv=dark]').inner_text()
        pg.locator('[data-thv=dark]').click();dark=bg();assert dark!=light,(light,dark);assert vis()==[False,False,True]
        pg.reload();pg.wait_for_timeout(600);assert bg()==dark,"choice lost after reload";assert vis()==[False,False,True]
        pg.evaluate("show('prof')");pg.wait_for_timeout(400)
        if lang=="uz":pg.screenshot(path="/tmp/tema_dark.png")
        assert pg.evaluate("document.documentElement.scrollWidth")<=360,"sideways overflow"
        pg.locator('[data-thv=light]').click();assert bg()==light
        if lang=="uz":pg.screenshot(path="/tmp/tema_light.png")
        pg.emulate_media(color_scheme="dark");assert bg()==light,"day mode must ignore the phone setting"
        pg.locator('[data-thv=auto]').click();assert bg()==dark,"auto must follow the phone"
        assert not errs,errs;ctx.close()
    b.close()
print("theme: ok")
