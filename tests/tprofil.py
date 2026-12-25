# Profile: privacy is an expandable menu with icons; on wide screens the two columns have no row gaps.
import pathlib
from playwright.sync_api import sync_playwright
url=(pathlib.Path(__file__).resolve().parent.parent/"index.html").as_uri()
STATE=dict(user=dict(name="Ali",surname="Valiyev",cc=7,ccs=[7,21,10],mode="plan"),prof=dict(cur="sch",home=57))
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,lang,scheme in [(320,640,"uz","light"),(390,844,"ru","dark"),(1366,768,"uz","dark"),(1440,900,"en","light")]:
        ctx=b.new_context(viewport={"width":w,"height":h},color_scheme=scheme);pg=ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.goto(url);pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[STATE,lang]);pg.reload();pg.wait_for_timeout(500)
        pg.evaluate("show('prof')");pg.wait_for_timeout(500)
        opened=lambda:pg.evaluate("document.getElementById('privMore').open")
        assert not opened() and not pg.locator("#privBox input").first.is_visible(),"menu must start closed"
        pg.screenshot(path=f"/tmp/prof_{w}.png")
        pg.locator("#privMore summary").click();assert opened() and pg.locator("#privBox input").first.is_visible()
        assert pg.locator("#privBox h3.pi").count()==3
        for sel in ["#ccCard h2","#scCard h2",".p-lang",".p-theme","#privBox .p-eye","#privBox .p-msg","#privBox .p-user"]:
            img=pg.evaluate("s=>getComputedStyle(document.querySelector('#v-prof '+s),'::before').backgroundImage",sel);assert img.startswith('url("data:image/svg'),(sel,img)
        pg.locator("#privBox input[value=all]").click();assert opened(),"menu closed after saving"
        assert pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2')).priv.dm")=="all"
        pg.screenshot(path=f"/tmp/prof_{w}_open.png",full_page=True)
        assert pg.evaluate("document.documentElement.scrollWidth")<=w,"sideways overflow"
        if w>=1024:
            for col in (0,1):
                boxes=pg.evaluate("i=>[...document.querySelectorAll('#v-prof .pcol')[i].children].filter(x=>x.offsetHeight).map(x=>{const r=x.getBoundingClientRect();return [r.top,r.bottom,r.left]})",col)
                gaps=[round(n[0]-a[1]) for a,n in zip(boxes,boxes[1:])];assert gaps and max(gaps)<=20,("gap",col,gaps)
            tops=pg.evaluate("[...document.querySelectorAll('#v-prof .pcol')].map(c=>{const r=c.getBoundingClientRect();return [r.left,r.top]})")
            assert tops[0][0]<tops[1][0] and abs(tops[0][1]-tops[1][1])<2,("columns",tops)
        pg.locator("#privMore summary").click();assert not opened()
        assert not errs,errs;ctx.close()
    b.close()
print("profile: ok")
