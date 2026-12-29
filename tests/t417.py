import asyncio,os,sys,json
from playwright.async_api import async_playwright
here=os.path.dirname(os.path.abspath(__file__))
U="file://"+(os.path.join(here,"hamroh","index.html") if os.path.exists(os.path.join(here,"hamroh","index.html")) else os.path.abspath(os.path.join(here,"..","index.html")))
bad=[]
def ck(n,c,x=""):
  print("ok " if c else "XX ",n,x if not c else "")
  if not c: bad.append(n)
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    pg=await b.new_page(viewport={"width":360,"height":760},is_mobile=True,has_touch=True)
    pg.on("pageerror",lambda e:errs.append(str(e)))
    st=lambda: pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
    go=lambda v: pg.evaluate(f"show('{v}')")
    tx=lambda s: pg.evaluate("s=>[...document.querySelectorAll(s)].map(x=>x.innerText).join(' | ')",s)
    async def begin(mode="plan"):
      await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U)
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click(f"[data-mode={mode}]")
    async def onb(lv,sub,ccs,know=None):
      await begin();await pg.click(f"[data-lv={lv}]")
      if sub: await pg.click(sub)
      for c in ccs: await pg.click(f"[data-cty='{c}']")
      await pg.click("[data-ob=cnext]")
      if know: await pg.click(f"[data-ob={know}]")
      await pg.wait_for_timeout(100)
    async def lvl(lv,sub,root="#matchForm"):
      await pg.click(root+" [data-lve='1']");await pg.click(f"{root} [data-lv={lv}]")
      if sub: await pg.click(root+" "+sub)
      await pg.wait_for_timeout(80)
    # 1 matritsa
    M=[("sch","[data-gr='8']","sch",0),("sch","[data-gr='11']","s11",0),("sch","[data-gr='12']","s11",0),("ba","[data-gl=next]","ba",0),("ba","[data-gl=ex]","s12",1),("ba","[data-gl=re]","s12",0),("ma","[data-gl=next]","ma",0),("ma","[data-gl=ex]","ba",1),("ma","[data-gl=re]","ba",0),("phd",None,"ma",1)]
    for lv,sub,edu,ex in M:
      await onb(lv,sub,("7",));
      if await pg.locator("[data-ob=no]").count(): await pg.click("[data-ob=no]")
      s=await st();ck(f"{lv} {sub}",s["prof"]["edu"]==edu and (s["user"].get("goal")=="ex")==bool(ex),s["prof"])
      await go("match");f=await tx("#matchForm");ck("  daraja qayta soʻralmaydi","Hozir qayerda" not in f and await pg.locator("#matchForm [data-lv]").count()==0,f)
      await go("major");await pg.click("#mjForm [data-mk=know] [data-mv=n]");f=await tx("#mjForm");ck("  major: kimsiz yoʻq","Siz kimsiz" not in f and ("Qaysi fanlarni" in f)==(lv=="sch"),f[:100])
      if lv!="sch":
        await go("ex");ck("  ex: filtr yoʻq",await pg.locator("#exTop [data-xv]").count()==0)
      await go("grants");l=await pg.evaluate("document.querySelector('#gLv').value");ck("  grant=me",l=="me",l)
    # 2 belgilar koʻchmaydi
    await onb("sch","[data-gr='11']",("7",),"no");await go("home")
    n=pg.locator("[data-stg='0']");await n.first.click()  # bosqichlar endi yopiq turadi
    t0=await pg.evaluate("[...document.querySelectorAll('.stg.open .st')].map(x=>x.innerText.split('\\n')[0])")
    await pg.evaluate("(()=>{const l=[...document.querySelectorAll('.stg.open .st')].find(x=>/12 yillik/.test(x.innerText));l.querySelector('input').click()})()")
    await pg.evaluate("(()=>{const l=[...document.querySelectorAll('.stg.open .st')].find(x=>/apostil/.test(x.innerText));l.querySelector('[data-sinfo]').click()})()");await pg.click("#stSheet [data-st=done]")
    chk=lambda: pg.evaluate("[...document.querySelectorAll('.stg .st input:checked')].map(x=>x.closest('.st').innerText.split('\\n')[0])")
    ck("2 ta belgi",len(await chk())==2,await chk())
    await go("match");await lvl("ma","[data-gl=next]");await go("home")
    c=await chk();ck("PhD ga oʻtganda faqat apostil",len(c)==1 and "apostil" in c[0],c)
    await go("match");await lvl("ma","[data-gl=ex]");await go("home");ck("almashinuv: toza",len(await chk())==0,await chk())
    await go("match");await lvl("ma","[data-gl=next]");await go("home");c=await chk();ck("qaytganda saqlangan",len(c)==1,c)
    # 3 9-sinf: 8-sinf bosqichi yoʻq, yoʻnalish qadami bor
    await onb("sch","[data-gr='9']",("7",));await pg.locator("[data-stg]",has_text="9-sinf").first.click();h=await tx("#stages");ck("9-sinf","8-sinf" not in h and "9-sinf" in h and "Yoʻnalishingizni tanlang" in h,h[:200])
    # 4 ballar
    await onb("sch","[data-gr='11']",("0",),"no")
    for et,v,exp in (("ielts","75","oraligʻida"),("ielts","7",""),("toefl","5","≈ IELTS 7.0"),("toefl","100","≈ IELTS 7.0"),("toefl","130","0–120"),("det","300","oraligʻida")):
      await pg.click(f"#matchForm [data-val={et}]");await pg.fill("#mfEs",v);await pg.wait_for_timeout(30);t=await tx("#mfEh");ck(f"{et} {v}",exp in t and (exp!="" or t==""),t)
    await pg.evaluate("document.querySelector('#mfMore').open=true");await pg.fill("#mfSat","2000");ck("SAT",("400" in await tx("#mfSh")))
    # 5 keyingi qadam
    await onb("ba","[data-gl=next]",("21",),"yes");await pg.locator("#v-onb input").nth(0).check();await pg.click("[data-ob=pick]")
    for v,exp in ((1,"Javobni kuting"),(3,"Imtihon"),(6,"Yangi universitet"),(5,"Taklifingiz bor")):
      await go("apps")
      if not await pg.locator("#appList select[data-st]").count(): await pg.click("#appList [data-aopen]")
      await pg.select_option("#appList select[data-st]",str(v));await go("home");t=await tx("#nextCard");ck(f"holat {v}",exp in t,t)
    # 6 tanlangan universitet holati qaytsa
    await go("apps");await pg.click("[data-choose]");await pg.click("[data-ok='1']");ck("chosen",(await st())["chosen"]==0)
    await pg.select_option("#appList select[data-st]","2");ck("chosen bekor",(await st())["chosen"] is None)
    # 7 yoʻnalish -> soha
    await go("major");await pg.click("#mjForm [data-mk=know] [data-mv=n]");await pg.select_option("#mjPrev","cs");await pg.click("[data-mjpick=cs]");await go("match")
    ck("soha soʻralmaydi","Qaysi soha" not in await tx("#matchItBody") and await pg.locator("#matchIt").is_visible())
    await pg.evaluate("document.querySelector('#matchIt').open=true");t=await tx("#matchItBody");ck("faqat magistratura","bakalavr ·" not in t,t[:200])
    n0=len((await st())["apps"]);
    # 8 got/study
    await begin("got");await pg.select_option("#oCty","7");await pg.select_option("#oUni",index=1);await pg.click("[data-ob=got]");ck("daraja shart","Darajani" in await tx("#oErr"))
    await pg.click("[data-sl=ma]");await pg.click("[data-ob=got]");s=await st();ck("got",s["prof"]["edu"]=="ba" and s["apps"][0].get("uid") is not None,s["apps"])
    t=await tx("#nextCard");print("   got next:",t.replace("\n"," / "));await go("docs");ck("got diplom","Bakalavr diplomi" in await tx("#v-docs"))
    await begin("study");await pg.select_option("#oCty","21");await pg.select_option("#oUni",index=1);await pg.click("[data-sl=phd]");await pg.click("[data-ob=study]");await go("ex");t=await tx("#exTop");ck("study ex","PhD" in t,t);await go("prof");ck("prof",("PhD" in await tx("#scCard")))
    # 9 reset: eski filtr qolmaydi
    await go("grants");await pg.select_option("#gLv","S");await go("prof");await pg.click("#resetBtn");await pg.click("#resetYes")
    await pg.fill("#oName","Vali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=ba]");await pg.click("[data-gl=next]");await pg.click("[data-cty='10']");await pg.click("[data-ob=cnext]");await pg.click("[data-ob=no]");await go("grants")
    ck("reset filtr",await pg.evaluate("document.querySelector('#gLv').value")=="me")
    # 10 eski maʼlumot (v4.16)
    for e,x in (({"edu":"s11"},"11-sinf"),({"edu":"ba"},"magistratura"),({"edu":"sch","gr":"9"},"9-sinf"),({"edu":""},"Hozir qayerda")):
      s=await st();s["prof"].pop("cur",None);s["prof"].pop("goal",None);s["prof"].pop("gr",None);s["prof"].update(e)
      await pg.evaluate("s=>localStorage.setItem('hamroh.v2',s)",json.dumps(s));await pg.reload();await go("match");t=await tx("#matchForm");ck(f"eski {e}",x in t,t[:150])
    # 11 v4.18: dastur → muddat → topshirish
    await onb("ba","[data-gl=next]",("7","21"),"no");await pg.evaluate("document.querySelector('#v-match')&&0")
    await pg.fill("#mfGv","4.6");await pg.click("#matchForm [data-val=ielts]");await pg.fill("#mfEs","6.5");await pg.wait_for_timeout(400)
    await pg.evaluate("[...document.querySelectorAll('.mu')].find(x=>/Italiya/.test(x.innerText)).querySelector('[data-uadd2]').click()")
    await go("home");ck("yoʻl roʻyxat davlatida",(await st())["user"]["cc"]==21);t=await tx("#nextCard");ck("dastur","Dasturni tanlang" in t,t)
    await pg.click("#nextCard [data-go]");await pg.fill("#appList [data-prog]","AI, MSc");await pg.dispatch_event("#appList [data-prog]","change")
    await go("home");t=await tx("#nextCard");ck("muddat",("muddatini kiriting" in t) or ("Arizalaringizni topshiring" in t and bool((await st())["apps"][0].get("dla"))),t)
    await pg.click("#nextCard [data-go]");(await pg.click("#appList [data-own]") if await pg.locator("#appList [data-own]").count() else None);await pg.fill("#appList input[type=date]","2027-03-01");await go("home");t=await tx("#nextCard");ck("topshirish","Arizalaringizni topshiring" in t,t)
    await pg.evaluate("document.querySelector('[data-ccsw=\\'7\\']')&&document.querySelector('[data-ccsw=\\'7\\']').click()");await pg.locator("[data-stg]").first.click();t=await tx("#stages");ck("Studienkolleg yoʻq","Studienkolleg" not in t and "baholanishini" in t,t[:200])
    await go("comm");await pg.click("[data-seg=ppl]");t=await tx("#v-comm");ck("namuna mentor","★" not in t,t[:200])
    await go("home");i=await pg.evaluate("[...document.querySelectorAll('.stg.lock button[data-stg]')].map(x=>x.dataset.stg)[0]");await pg.click(f"[data-stg='{i}']")
    ck("viza oldindan koʻrinadi",await pg.locator(".stg.lock.open .st").count()>0 and await pg.locator(".stg.lock.open .st input:not([disabled])").count()==0)
    await onb("sch","[data-gr='9']",("7",));await go("major");await pg.click("[data-mk=know] [data-mv=n]")
    for x in ("math","phys","inf","bio"): await pg.click(f"[data-mk=subj] [data-mv={x}]")
    ck("3 tagacha",len((await st())["mjf"]["subj"])==3)
    print("BAD",bad);print("ERR",errs);await b.close()
asyncio.run(run())
