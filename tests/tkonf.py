"""Konferensiya boʻlimi: python tests/tkonf.py [rasmlar papkasi]"""
import json,os,sys
from playwright.sync_api import sync_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
OUT=sys.argv[1] if len(sys.argv)>1 else None
NOW="2026-12-25T12:00:00"
MISS="""()=>{const o=[];const w=document.createTreeWalker(document.querySelector('#v-trip'),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const v=n.nodeValue.trim();if(/[A-Za-z]ʻ|\\b(va|uchun|bilan|kerak|yoki|kun|yil)\\b/.test(v)&&!/[А-Яа-я]/.test(v))o.push(v)}return o}"""
with sync_playwright() as p:
  b=p.chromium.launch()
  for lang,w in (("uz",390),("ru",320),("en",1366)):
    errs=[];c=b.new_context(viewport={"width":w,"height":800},reduced_motion="reduce",accept_downloads=True);pg=c.new_page();pg.clock.set_fixed_time(NOW)
    pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto(U);pg.evaluate("l=>localStorage.setItem('hamroh.lang',l)",lang);pg.reload()
    conf=lambda:json.loads(pg.evaluate("localStorage.getItem('hamroh.v2')")).get("conf",[])
    pg.fill("#oName","Ali");pg.click("[data-ob=name]");pg.click("[data-purp=conf]")
    # kirishda aynan uchta boʻlim, roʻyxat esa boʻlim ichida
    assert pg.eval_on_selector_all("#v-trip .choice","e=>e.map(x=>x.dataset.id)")==["full","part","self"] and pg.locator(".cfc").count()==0
    ids=lambda:pg.eval_on_selector_all(".cfc [data-cf=add]","e=>e.map(b=>b.dataset.id)")
    seen=[]
    for k,want in (("full",["ygs27","iafesl27","stgallen27","icann90","oyw27"]),("part",["escas27","hlf27","worldmun27","pycon27"]),("self",["acl27","egu27","hnmun27","hpair27","ecosoc27","liysf27"])):
      pg.click(f".choice[data-id={k}]");assert ids()==want,ids()
      assert pg.locator("#tripBody .mctl").count()==0                  # filtr yoʻq, faqat boʻlimlar
      if lang!="uz": assert not pg.evaluate(MISS),pg.evaluate(MISS)
      assert not pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
      if OUT and k=="full": pg.screenshot(path=f"{OUT}/sec_{lang}.png")
      if k=="part": pg.go_back()                                      # telefonning «orqaga» tugmasi ham uch boʻlimga qaytaradi
      else: pg.click("[data-go2=back] >> visible=true")
      pg.wait_for_selector("#v-trip.on .choice")
    assert pg.locator("[data-trip^=cf]").count()==0                   # umumiy «Qadamlar» roʻyxati yoʻq
    # eski versiyada qoʻyilgan belgi birinchi konferensiyaga oʻtadi
    pg.evaluate("localStorage.setItem('hamroh.v2',JSON.stringify({nm:'Ali',trip:{cf0:true},conf:[]}))");pg.reload()
    pg.click("[data-ttab=conf]")
    pg.click(".choice[data-id=part]");pg.click("[data-cf=add][data-id=escas27]");assert conf()[0]["ck"]=={"0":1}
    assert pg.locator("[data-cf=add][data-id=escas27]").is_disabled();pg.click("[data-go2=back] >> visible=true")
    pg.check("[data-cfck='1']");assert conf()[0]["ck"]=={"0":1,"1":1}
    with pg.expect_download() as d: pg.click("[data-cf=ics]")
    assert "20261230" in open(d.value.path()).read()
    # oʻzi qoʻshish: tekshiruvlar va xavfsiz chiqarish
    pg.click("[data-cf=new]");sub="#cfForm [type=submit]"
    pg.click(sub);assert pg.inner_text("#cfErr")
    pg.fill("[name=n]","<img src=x onerror=alert(1)> Forum");pg.select_option("[name=t]","youth");pg.select_option("[name=c]","DE");pg.select_option("[name=fk]","full")
    pg.fill("[name=s]","2027-05-10");pg.fill("[name=e]","2027-05-09");pg.click(sub);assert pg.inner_text("#cfErr")
    pg.fill("[name=e]","2027-05-12");pg.fill("[name=dl]","2027-06-01");pg.click(sub);assert pg.inner_text("#cfErr")
    pg.fill("[name=dl]","2027-01-20");pg.fill("[name=u]","example.org");pg.click(sub)
    assert len(conf())==2 and conf()[1]["u"]=="https://example.org" and pg.locator("#v-trip img").count()==0
    pg.click("[data-cf=edit]");pg.fill("[name=n]","Forum 2");pg.click(sub);assert conf()[1]["n"]=="Forum 2" and conf()[1]["fk"]=="full" and len(conf())==2 and "Fully funded" in pg.locator("#v-trip .ac").first.inner_text() and "Partially funded" in pg.locator("#v-trip .ac").last.inner_text()
    if lang!="uz": assert not pg.evaluate(MISS),pg.evaluate(MISS)
    assert not pg.evaluate("document.documentElement.scrollWidth>innerWidth+1"),"gorizontal surilish "+lang
    if OUT: pg.screenshot(path=f"{OUT}/konf_{lang}.png",full_page=True)
    # ilova qayta ochilganda konferensiyalar koʻrinadi
    pg.goto("about:blank");pg.goto(U);assert pg.locator("#v-trip.on .ac").count()==2
    pg.locator("[data-cf=open]").last.click();pg.click("[data-cf=del]");pg.click("[data-cf=delno]");pg.click("[data-cf=del]");pg.click("[data-cf=delyes]");assert len(conf())==1
    pg.click("[data-ttab=wt]");assert pg.locator(".cfc").count()==0 and pg.locator("[data-trip=wt0]").count()==1
    # oʻqish yoʻli bor foydalanuvchi: bosh sahifadagi tugma
    pg.click("#tripStudy");pg.click("[data-mode=study]");pg.select_option("#oCty","7");pg.select_option("#oUni",index=1);pg.click("[data-sl=ba]");pg.click("[data-ob=study]")
    pg.click("#tripBtn [data-tt=conf]");assert pg.locator("#v-trip.on .choice").count()==3 and len(conf())==1
    # bosh sahifa: faqat yoʻliga qoʻshgani koʻrinadi, bosilsa shu konferensiya ochiladi
    pg.click("[data-go2=back] >> visible=true");assert pg.locator("#v-home.on").count()==1
    assert pg.locator("#confCard .cfh").count()==1 and "Forum 2" in pg.inner_text("#confCard") and "ESCAS" not in pg.inner_text("#v-home")
    assert not pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
    if OUT: pg.locator("#confCard").scroll_into_view_if_needed();pg.screenshot(path=f"{OUT}/home_{lang}.png")
    pg.click("#confCard .cfh");assert pg.locator("#v-trip.on [data-cf=open][aria-expanded=true]").count()==1
    # yoʻlidan olib tashlansa — bosh sahifadan ham yoʻqoladi
    pg.click("[data-cf=del]");pg.click("[data-cf=delyes]");pg.evaluate("location.hash='#home'");pg.wait_for_selector("#v-home.on");assert pg.locator("#confCard").is_hidden()
    pg.click("#tripBtn [data-tt=conf]")
    # muddat oʻtgach
    pg.clock.set_fixed_time("2027-05-01T12:00:00");pg.reload();pg.evaluate("location.hash='#trip'");pg.click("[data-ttab=conf]");assert pg.locator(".choice .pill").all_inner_texts()==["1","0","7"]   # yordam muddati oʻtganlar — Self-funded
    assert not errs,errs;c.close();print(lang,"OK")
  b.close()
