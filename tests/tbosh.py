# Desktop layout must not have holes: open every card on every screen and look for empty cells.
import asyncio,datetime,os,json
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
NOW=datetime.datetime(2026,12,26,12,0)
def app(uni,uid,st=0,**k):return dict(uni=uni,uid=uid,prog="",st=st,dl="",fee="",portal="",note="",**k)
APPS=[app("Politecnico di Milano",86),app("KAIST",64),app("Technical University of Munich",24),app("Stanford University",2),app("Imperial College London",1)]
def state(apps,mode="plan",edu="ba",**k):
    return dict(user=dict(name="Ali",sur="Valiyev",cc=21,ccs=[21,10],mode=mode),prof=dict(cur="ma",home=57,edu=edu,gs="100",gv="86",et="ielts",es="6.5",mj="ee"),apps=apps,**k)
# every item of a multi-column block: is there a hole under it, or an empty column beside it?
HOLES='''()=>{const out=[],v=document.querySelector('.view.on');if(!v)return out;
 // pastga yopishib turadigan panel (sticky) oʻz joyida oʻlchanadi, aks holda soxta boʻshliq chiqadi
 const st=[...v.querySelectorAll('*')].filter(e=>getComputedStyle(e).position==='sticky');for(const e of st)e.style.position='static';
 for(const g of [v,...v.querySelectorAll('*')]){const cs=getComputedStyle(g);if(cs.display!=='grid'||!g.offsetParent&&g!==v)continue;
  if(cs.gridTemplateColumns.split(' ').length<2)continue;
  const it=[...g.children].map(e=>[e,e.getBoundingClientRect()]).filter(x=>x[1].height>16&&x[1].width>60&&getComputedStyle(x[0]).position!=='fixed');
  if(it.length<2)continue;const full=Math.max(...it.map(x=>x[1].width));
  for(const [e,r] of it){const side=(a,b)=>a.left<b.right-4&&a.right>b.left+4,name=(e.id||e.className)+'';
   const below=it.filter(x=>x[0]!==e&&x[1].top>=r.bottom-4&&side(x[1],r)).map(x=>x[1].top-r.bottom);
   if(below.length&&Math.min(...below)>48)out.push((g.id||g.className)+' hole '+Math.round(Math.min(...below))+'px under '+name);
   if(r.width<full*0.7&&!it.some(x=>x[0]!==e&&x[1].top<r.bottom-4&&x[1].bottom>r.top+4))out.push((g.id||g.className)+' empty column beside '+name)}}
 for(const e of st)e.style.position='';
 return [...new Set(out)]}'''
VIEWS=["home","apps","docs","grants","ai","prof","match","unis","ex","major","partner","mail","trip"]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();bad={};ERR=[]
        for w,h in ((1366,768),(1024,700)):
            pg=await b.new_page(viewport={"width":w,"height":h});pg.on("pageerror",lambda e:ERR.append(str(e)))
            await pg.clock.set_fixed_time(NOW);await pg.goto(U)
            for label,s in (("five apps",state(APPS,grants=["elyurt"])),("one app",state(APPS[:1])),("no apps",state([])),("studying",state([],mode="study"))):
                await pg.evaluate("s=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s))}",s);await pg.reload();await pg.wait_for_timeout(400)
                async def look(where):
                    await pg.wait_for_timeout(120)
                    for x in await pg.evaluate(HOLES): bad.setdefault(x,f"{w} {label} {where}")
                for view in VIEWS:
                    await pg.evaluate("v=>show(v)",view);await pg.wait_for_timeout(200)
                    tabs=await pg.locator("#docSeg button").count() if view=="docs" else 1
                    for t in range(tabs):
                        if view=="docs": await pg.locator("#docSeg button").nth(t).click()
                        await look(f"{view}{t}")
                        if view=="home":
                            ws=await pg.evaluate("['homeScene','nextCard','pathCard','tripBtn'].map(i=>document.getElementById(i)).filter(e=>e&&e.offsetParent).map(e=>Math.round(e.getBoundingClientRect().width))")
                            if ws and (min(ws)<600 or max(ws)-min(ws)>40): bad.setdefault("home blocks have different widths",f"{w} {label} {ws}")
                        # open the expandable things one at a time
                        sel=".view.on summary, .view.on .ach[aria-expanded=false]"
                        for i in range(min(await pg.locator(sel).count(),14)):
                            el=pg.locator(sel).nth(i)
                            if not await el.is_visible(): continue
                            try: await el.click(position={"x":60,"y":10},timeout=2000)
                            except Exception: continue
                            if await pg.locator(".sheet:visible").count(): await pg.keyboard.press("Escape");continue
                            await look(f"{view}{t} open {i}")
                            if view=="docs" and tabs and await pg.locator("#docSeg button").count(): pass
            await pg.close()
        # help screen: the questions live inside one FAQ panel
        pg=await b.new_page(viewport={"width":390,"height":844});pg.on("pageerror",lambda e:ERR.append(str(e)));await pg.goto(U)
        for lang in ("uz","ru","en"):
            await pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[state(APPS),lang]);await pg.reload();await pg.wait_for_timeout(400)
            await pg.evaluate("show('ai')");await pg.wait_for_timeout(300)
            def ck(n,ok):
                if not ok: bad.setdefault("faq "+n,lang)
            ck("closed at first",await pg.locator("#aiFaq[open]").count()==0 and not await pg.locator("#aiQs button").first.is_visible())
            await pg.click("#aiFaq>summary");await pg.wait_for_timeout(150)
            ck("questions inside",await pg.locator("#aiFaq #aiQs button").count()>=3 and await pg.locator("#aiFaq #aiCcs button").count()>=2)
            ck("nothing cut off",await pg.evaluate("[...document.querySelectorAll('#aiQs button')].every(b=>{const r=b.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&b.scrollWidth<=b.clientWidth+1})"))
            await pg.screenshot(path=f"/tmp/faq_{lang}.png")
            q=await pg.locator("#aiQs button").first.inner_text();await pg.locator("#aiQs button").first.click();await pg.wait_for_timeout(300)
            ck("answer shown, panel closed",await pg.locator("#aiFaq[open]").count()==0 and await pg.locator("#aiMsgs .mine").count()==1)
        await b.close();print("BAD",[f"{k} [{v}]" for k,v in bad.items()]);print("ERR",ERR)
asyncio.run(run())
