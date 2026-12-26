import asyncio,os,sys,json
from playwright.async_api import async_playwright
here=os.path.dirname(os.path.abspath(__file__))
U="file://"+(os.path.join(here,"hamroh","index.html") if os.path.exists(os.path.join(here,"hamroh","index.html")) else os.path.abspath(os.path.join(here,"..","index.html")))
SHOT=len(sys.argv)>1
KEYJ="'hamroh.v2'"
async def onb(pg,lv,ccs=("7",),gr=None,know=None):
  await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U)
  await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]")
  LX={"s11":("sch","[data-gr='11']"),"ma":("ma","[data-gl=next]"),"ex":("ba","[data-gl=ex]")}.get(lv,(lv,None));await pg.click(f"[data-lv={LX[0]}]")
  if LX[1]: await pg.click(LX[1])
  if gr: await pg.click(f"[data-gr='{gr}']")
  for c in ccs: await pg.click(f"[data-cty='{c}']")
  await pg.click("[data-ob=cnext]")
  if know: await pg.click(f"[data-ob={know}]")
  await pg.wait_for_timeout(150)
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    pg=await b.new_page(viewport={"width":360,"height":760},is_mobile=True,has_touch=True)
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    R={}
    # 1) PhD
    await onb(pg,"ma",("7",),know="no")
    R["phd_view"]=await pg.evaluate("document.querySelector('.view.on').id")
    R["phd_lvl"]=await pg.evaluate("JSON.parse(localStorage.getItem(KEYN)).prof.edu".replace("KEYN",KEYJ))
    await pg.evaluate("location.hash='#home'");await pg.wait_for_timeout(150)
    R["phd_steps"]=await pg.evaluate("[...document.querySelectorAll('.stg.open .st label>span:not(.dot2)')].map(s=>s.childNodes[0].textContent).slice(0,7)")
    await pg.evaluate("show('docs')");await pg.wait_for_timeout(100)
    R["phd_docs"]=await pg.evaluate("[...document.querySelectorAll('#appDocsBox .nm, #appList .dln .mi, #appList .task .tt')].map(x=>x.textContent)")
    if SHOT: await pg.screenshot(path="/tmp/s/p_phd_docs.png",full_page=True)
    # 2) Pupil grade 9
    await onb(pg,"sch",("0","7"),gr="9")
    R["pup_view"]=await pg.evaluate("document.querySelector('.view.on').id")
    R["pup_stages"]=await pg.evaluate("[...document.querySelectorAll('.stg>button')].map(b=>b.textContent.trim().slice(0,40))")
    R["pup_open"]=await pg.evaluate("(document.querySelector('.stg.open>button')||{}).textContent")
    R["pup_next"]=await pg.evaluate("document.querySelector('#nextCard h2').textContent")
    if SHOT: await pg.screenshot(path="/tmp/s/p_pupil_home.png",full_page=True)
    await pg.evaluate("show('docs')");await pg.wait_for_timeout(100)
    R["pup_docs"]=await pg.evaluate("[...document.querySelectorAll('#appDocsBox h2')].map(x=>x.textContent)")
    # major chooser
    await pg.evaluate("show('major')");await pg.wait_for_timeout(100)
    await pg.click("#mjForm [data-mk=know] [data-mv=n]")
    for s in ("math","inf"): await pg.click(f"#mjForm [data-mk=subj] [data-mv={s}]")
    await pg.click("#mjForm [data-mk=intr] [data-mv=tech]");await pg.click("#mjForm [data-mk=goals] [data-mv=pay]")
    R["mj_res"]=await pg.evaluate("[...document.querySelectorAll('#mjRes .mjc h3')].map(x=>x.textContent)")
    await pg.click("#mjRes [data-mjpick]")
    R["mj_sel"]=await pg.evaluate("JSON.parse(localStorage.getItem(KEYN)).prof.mj".replace("KEYN",KEYJ))
    if SHOT: await pg.screenshot(path="/tmp/s/p_major.png",full_page=True)
    await pg.evaluate("location.hash='#home'");await pg.wait_for_timeout(150)
    R["pup_after"]=await pg.evaluate("document.querySelector('#nextCard h2').textContent")
    # 3) Exchange
    await onb(pg,"ex",("7","11"))
    R["ex_view"]=await pg.evaluate("document.querySelector('.view.on').id")
    R["ex_stages"]=await pg.evaluate("[...document.querySelectorAll('.stg>button')].map(b=>b.textContent.trim().slice(0,30))")
    R["ex_grants"]=await pg.evaluate("[...document.querySelectorAll('#grantCard b')].map(x=>x.textContent)")
    await pg.evaluate("show('ex')");await pg.wait_for_timeout(100)
    R["ex_list"]=await pg.evaluate("[...document.querySelectorAll('#exList h3')].map(x=>x.textContent)")
    R["ex_listD"]=await pg.evaluate("[...document.querySelectorAll('#exList h3')].map(x=>x.textContent)")
    if SHOT: await pg.screenshot(path="/tmp/s/p_ex.png",full_page=True)
    await pg.click("#exList .xc");await pg.wait_for_timeout(100)
    R["ex_sheet"]=await pg.evaluate("!document.getElementById('gSheet').hidden")
    if SHOT: await pg.screenshot(path="/tmp/s/p_ex_sheet.png")
    await pg.evaluate("closeGrant()") if await pg.evaluate("typeof closeGrant")=="function" else None
    await pg.evaluate("show('docs')");await pg.wait_for_timeout(100)
    R["ex_docs"]=await pg.evaluate("[...document.querySelectorAll('#appDocsBox .nm, #appList .dln .mi, #appList .task .tt')].map(x=>x.textContent)")
    # 4) uni sheet stats
    await pg.evaluate("show('unis')");await pg.wait_for_timeout(100)
    await pg.evaluate("openSheet(0)");await pg.wait_for_timeout(100)
    R["uni_stats"]=await pg.evaluate("[...document.querySelectorAll('#usBody .kv')].map(x=>x.textContent)")
    if SHOT: await pg.screenshot(path="/tmp/s/p_uni.png")
    # 5) Bachelor normal path still OK
    await onb(pg,"s11",("21",),know="no")
    R["ba_view"]=await pg.evaluate("document.querySelector('.view.on').id")
    print(json.dumps(R,ensure_ascii=False,indent=0)[:4000])
    print("ERR",errs[:5])
    await b.close()
asyncio.run(run())
