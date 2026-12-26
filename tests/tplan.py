import asyncio,os,json
from playwright.async_api import async_playwright
here=os.path.dirname(os.path.abspath(__file__))
U="file://"+(os.path.join(here,"hamroh","index.html") if os.path.exists(os.path.join(here,"hamroh","index.html")) else os.path.abspath(os.path.join(here,"..","index.html")))
async def onb(pg,ccs,pick=2):
  await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U)
  await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']")
  for c in ccs: await pg.click(f"[data-cty='{c}']")
  await pg.click("[data-ob=cnext]");await pg.click("[data-ob=yes]")
  cards=pg.locator("#v-onb .card")
  for k in range(await cards.count()):
    if await pg.locator("#v-onb [data-pk]").count(): await pg.locator("#v-onb [data-pk]").nth(k).click()
    for j in range(pick): await cards.nth(k).locator("input").nth(j).check()
  await pg.click("[data-ob=pick]");await pg.wait_for_timeout(150)
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];R={}
    pg=await b.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
    pg.on("pageerror",lambda e:errs.append(str(e)))
    await onb(pg,("0","21"),2)   # USA + Italy
    st=lambda: pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
    # path USA? path is first selected (0)
    R["path"]=(await st())["user"]["cc"]
    txt=await pg.inner_text("#stages")
    R["sat_step_visible_bachelor_unknown"]="SAT" in txt
    # set master level via match form
    await pg.evaluate("location.hash='#match'");await pg.wait_for_timeout(150)
    await pg.click("#matchForm [data-lve='1']");await pg.click("#matchForm [data-lv=ba]");await pg.click("#matchForm [data-gl=next]");await pg.fill("#mfGv","4.2");await pg.click("#matchForm [data-k=et] [data-val=toefl]");await pg.fill("#mfEs","95");await pg.wait_for_timeout(400)
    R["toefl_hint"]=await pg.inner_text("#mfEh")
    R["groups"]=await pg.evaluate("[...document.querySelectorAll('#matchList .mgrp>h3')].map(e=>e.textContent)")
    R["chip_sample"]=await pg.evaluate("[...document.querySelectorAll('#matchList .mreq')].slice(0,2).map(e=>e.innerText.replace(/\\n/g,' | '))")
    await pg.evaluate("location.hash='#home'");await pg.wait_for_timeout(150)
    await pg.evaluate("document.querySelectorAll('[data-stg]')[0].click()") if False else None
    txt=await pg.inner_text("#stages")
    R["sat_hidden_master"]="Rejangizga kerak emas" in txt and "SAT/ACT — magistratura" in txt
    R["lang_line"]=[l for l in txt.split("\n") if "TOEFL" in l or "IELTS" in l][:3]
    # docs master: Tavsiyanoma, CV present; SAT absent
    await pg.evaluate("location.hash='#docs'");await pg.wait_for_timeout(150)
    dt=await pg.inner_text("#docList")
    R["docs_master"]=[("Tavsiyanomalar" in dt),("CV (rezyume)" in dt),("SAT natijasi" in dt),("CIMEA yoki DOV" in dt),("Bakalavr diplomi" in dt)]
    # add grant GKS? add DAAD (DE not selected) -> add El-yurt umidi
    await pg.evaluate("location.hash='#grants'");await pg.wait_for_timeout(150)
    R["grants_default"]=await pg.evaluate("document.getElementById('gCty').value")
    R["grants_count_my"]=await pg.inner_text("#gCount")
    await pg.select_option("#gCty","");await pg.wait_for_timeout(100);R["grants_count_all"]=await pg.inner_text("#gCount")
    await pg.evaluate("document.querySelector('[data-gid=elyurt]').click()");await pg.wait_for_timeout(120)
    await pg.click("[data-gsave=elyurt]");await pg.wait_for_timeout(100)
    await pg.click("#gsClose");await pg.wait_for_timeout(150)
    await pg.evaluate("location.hash='#docs'");await pg.wait_for_timeout(150)
    dt=await pg.inner_text("#docList")
    R["docs_grant_group"]="Grant uchun" in dt and "El-yurt umidi" in dt
    # unis default my countries
    await pg.evaluate("location.hash='#unis'");await pg.wait_for_timeout(150)
    R["unis_default"]=await pg.evaluate("document.getElementById('uCtySel').value")
    R["unis_count"]=await pg.inner_text("#uCount")
    # AI chips
    await pg.evaluate("location.hash='#ai'");await pg.wait_for_timeout(150)
    R["ai_chips"]=await pg.evaluate("[...document.querySelectorAll('#aiCcs button')].map(b=>b.textContent)")
    await pg.click("#aiFaq>summary");await pg.click("#aiCcs [data-aicc='21']");await pg.wait_for_timeout(100)
    R["ai_q_it"]=await pg.evaluate("[...document.querySelectorAll('#aiQs button')].map(b=>b.textContent)[0]")
    await pg.fill("#aiForm input","Germaniya vizasi uchun nima kerak?");await pg.press("#aiForm input","Enter");await pg.wait_for_timeout(150)
    R["ai_de_answer"]=(await pg.evaluate("[...document.querySelectorAll('#aiMsgs .m')].pop().innerText"))[:140]
    # comm multi
    await pg.evaluate("location.hash='#comm'");await pg.wait_for_timeout(150);await pg.click("[data-seg=ppl]");await pg.wait_for_timeout(100)
    R["comm_heads"]=await pg.evaluate("[...document.querySelectorAll('#pplWrap h2')].map(e=>e.textContent)")
    # profile: add Korea, remove Italy
    await pg.click("#meBtn");await pg.wait_for_timeout(100)
    await pg.click("[data-ccadd]");await pg.click("[data-ccp='10']");await pg.wait_for_timeout(100)
    R["ccs_after_add"]=(await st())["user"]["ccs"]
    await pg.click("[data-ccx='0']");await pg.wait_for_timeout(100)
    s=await st();R["ccs_after_rm"]=[s["user"]["ccs"],s["user"]["cc"]]
    # got-mode docs
    pg2=await b.new_page(viewport={"width":390,"height":844});pg2.on("pageerror",lambda e:errs.append(str(e)))
    await pg2.goto(U);await pg2.evaluate("localStorage.clear()");await pg2.goto(U)
    await pg2.fill("#oName","Ali");await pg2.click("[data-ob=name]");await pg2.click("[data-purp=study]");await pg2.click("[data-mode=got]");await pg2.select_option("#oCty","7");await pg2.click("[data-sl=ba]");await pg2.click("[data-ob=got]");await pg2.wait_for_timeout(150)
    await pg2.evaluate("location.hash='#docs'");await pg2.wait_for_timeout(150)
    dt=await pg2.inner_text("#docList");R["got_docs"]=[("Viza uchun" in dt),("Sperrkonto" in dt),("Germaniya vizasi" in dt)]
    # study-mode docs
    await pg2.evaluate("localStorage.clear()");await pg2.goto(U)
    await pg2.fill("#oName","Ali");await pg2.click("[data-ob=name]");await pg2.click("[data-purp=study]");await pg2.click("[data-mode=study]");await pg2.select_option("#oCty","21");await pg2.click("[data-sl=ba]");await pg2.click("[data-ob=study]");await pg2.wait_for_timeout(150)
    await pg2.evaluate("location.hash='#docs'");await pg2.wait_for_timeout(150)
    dt=await pg2.inner_text("#docList");R["study_docs"]=[("Kelgandan keyin" in dt),("Yashash ruxsatnomasi" in dt),("Soliq raqami" in dt),("Ariza uchun" in dt)]
    await b.close();print(json.dumps(R,ensure_ascii=False,indent=0));print("ERR",errs)
asyncio.run(run())
