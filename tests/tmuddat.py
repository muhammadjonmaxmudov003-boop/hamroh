# Admission dates (status-dependent, filled from data/muddat.js) and documents inside the application.
import asyncio,datetime,os,json
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
NOW=datetime.datetime(2026,12,26,10,0)
def app(uni,uid,st=0,**k):return dict(uni=uni,uid=uid,prog="",st=st,dl="",fee="",portal="",note="",**k)
MIT=app("Massachusetts Institute of Technology (MIT)",0)
def state(apps,edu="s11",mj="ee",mode="plan",cc=0):
    return dict(user=dict(name="Ali",surname="Valiyev",cc=cc,mode=mode),prof=dict(cur="sch",home=57,edu=edu,gs="100",gv="86",et="ielts",es="6",mj=mj),apps=apps)
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();fails=[]
        for w,h,lang,theme in ((320,640,"uz","light"),(390,844,"ru","dark"),(1366,768,"en","light")):
            pg=await b.new_page(viewport={"width":w,"height":h},color_scheme=theme);errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.clock.set_fixed_time(NOW);await pg.goto(U)
            def ck(name,ok):
                if not ok:fails.append(f"{w} {lang}: {name}")
            async def load(s):
                await pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[s,lang])
                await pg.reload();await pg.wait_for_timeout(350);await pg.evaluate("show('apps')");await pg.wait_for_timeout(350)
            S=lambda:pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
            async def wide(name):
                ck("no sideways scroll "+name,await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            apps=[MIT,app("Stanford University",2),app("Imperial College London",1),app("Politecnico di Torino",206,cc=21)]
            await load(state(apps))
            s=await S()
            ck("dates filled "+str([a["dl"] for a in s["apps"]]),s["apps"][0]["dl"]=="2027-01-04" and s["apps"][1]["dl"]=="2027-01-05" and s["apps"][3]["dl"]=="")
            await pg.click("[data-aopen='0']");await pg.wait_for_timeout(250)
            box=pg.locator("#appList .dlb")
            t=await box.first.inner_text();ck("box shows days and source "+t,"9" in t and "04.01.2027" in t and await box.first.locator("a[href^='https://mitadmissions.org']").count()==1)
            ck("colour soon",await box.first.get_attribute("class")=="dlb soon")
            ck("date field filled",await pg.input_value("#appList [data-dl='0']")=="2027-01-04")
            await wide("card");await pg.locator("#appList .ac").first.screenshot(path=f"/tmp/m_card_{w}.png")
            # own date is kept, clearing returns the official one
            ck("date shown once",await pg.locator("#appList [data-dl='0']").is_hidden());await pg.click("#appList [data-own='0']");await pg.fill("#appList [data-dl='0']","2027-01-02");await pg.wait_for_timeout(250)
            ck("own date shown with official",await box.count()==2 and "02.01.2027" in await box.first.inner_text())
            await pg.reload();await pg.wait_for_timeout(350);s=await S();ck("own date survives reload",s["apps"][0]["dl"]=="2027-01-02")
            await pg.evaluate("show('apps')");await pg.wait_for_timeout(250);await pg.click("[data-aopen='0']")
            await pg.fill("#appList [data-dl='0']","");await pg.wait_for_timeout(250);s=await S();ck("cleared returns official",s["apps"][0]["dl"]=="2027-01-04")
            # every status changes the design
            for st,field,boxes in ((1,0,1),(2,0,1),(3,0,0),(4,0,1),(5,0,1),(6,0,0)):
                await pg.select_option("#appList [data-st='0']",str(st));await pg.wait_for_timeout(250)
                ck(f"st{st} deadline field",await pg.locator("#appList [data-dl]").count()==field)
                ck(f"st{st} boxes {await box.count()}",await box.count()==boxes)
                ck(f"st{st} fee row",await pg.locator("#appList [data-fee]").count()==(0 if st==6 else 1))
                if st==3:
                    await pg.fill("#appList [data-xd='0']","2027-01-10");await pg.wait_for_timeout(250)
                    ck("exam date box",await box.count()==1 and "10.01.2027" in await box.inner_text() and (await S())["apps"][0]["dl"]=="2027-01-04")
                await wide(f"st{st}")
            await pg.select_option("#appList [data-st='0']","0");await pg.wait_for_timeout(250)
            keys_=await pg.locator("#appList .dwhy").evaluate_all("l=>l.map(x=>x.dataset.why)")
            ck("no document twice "+str(keys_),len(keys_)==len(set(keys_)))
            if lang!="uz":
                txt=await pg.inner_text("#appList .ac:has(.areq)")
                ck("card translated",not any(k in txt for k in ("soʻralsa","ixtiyoriy","Hujjatlar","Bajarildi","Yuklash","Hozir qilinadigan","Qabul muddati","Ariza muddati")))
            # no data: says so, nothing invented
            await pg.click("[data-aopen='3']");await pg.wait_for_timeout(250)
            ck("no-data box",await pg.locator("#appList .dlb.none").count()==1 and await pg.input_value("#appList [data-dl='3']")=="")
            # documents are inside the application, each with a reason
            ck("docs tab hidden",not await pg.locator(".tabs [data-v=docs]").is_visible())
            rows=pg.locator("#appList .dln:has(.dwhy)");n=await rows.count();ck(f"doc rows with ! {n}",n>=8)
            ck("country documents",await pg.locator("#appList .dwhy[data-why=CIMEA]").count()==1 and await pg.locator("#appList .dwhy[data-why=Apostil]").count()==1)
            ck("if-asked group folded",await pg.locator("#appList details.dopt").count()==1 and await pg.locator("#appList details.dopt[open]").count()==0)
            await pg.click("#appList details.dopt>summary")
            seen=0
            for k in ["Pasport","Diplom","Baholar","TilSertifikat","Apostil","Tarjima","CIMEA","Foto"]:
                await pg.click(f"#appList .dwhy[data-why={k}]");await pg.wait_for_timeout(150)
                t=await pg.inner_text("#infoBody");seen+=len(t)>60 and "undefined" not in t
                if k=="Pasport":
                    await pg.wait_for_timeout(2000);await pg.screenshot(path=f"/tmp/m_why_{w}.png")
                    if lang!="uz":ck("why translated "+t[:200],"Kimligingizni" not in t and "Nega kerak" not in t and "Qanday tayyorlanadi" not in t)
                    await pg.go_back();await pg.wait_for_timeout(300)
                else: await pg.keyboard.press("Escape")
                ck("why closes "+k,not await pg.locator("#infoSheet").is_visible())
            ck(f"all reasons {seen}",seen==8)
            ck("card stays open",await pg.locator("#appList .areq").count()==1)
            # ordered to-do list follows the status
            await pg.click("#appList [data-aopen='3']");await pg.wait_for_timeout(100);await pg.click("#appList [data-aopen='3']");await pg.wait_for_timeout(250)
            keys=lambda:pg.locator("#appList .task").evaluate_all("l=>l.map(x=>x.dataset.k)")
            ck("preparing list "+str(await keys()),await keys()==["req","docs","rec","cv","mot","portal","fee","sent"])
            ck("letters not repeated in documents",await pg.locator("#appList .dwhy[data-why=CV], #appList .dwhy[data-why=Tavsiyanoma], #appList .dwhy[data-why^=MX_]").count()==0)
            ck("one current step",await pg.locator("#appList .task.now").count()==1)
            await wide("tasks");await pg.locator("#appList .tasks").screenshot(path=f"/tmp/m_tasks_{w}.png")
            async def guide(k):
                await pg.click(f"#appList .task[data-k={k}] .tt");await pg.wait_for_timeout(200)
                t=await pg.inner_text("#infoBody");ck(f"guide {k}",len(t)>120 and not any(x in t for x in ("undefined","{uni}","{field}","{date}","{name}","NaN","[object")))
                return t
            t=await guide("rec");ck("rec has field focus and message",await pg.locator("#infoSheet .tmsg").count()==1 and "Politecnico di Torino" in t)
            if lang!="uz": ck("guide translated "+t[:300],"Qilish tartibi" not in t and "Assalomu" not in t and "Elektr va" not in t and "Maslahat" not in t)
            await pg.wait_for_timeout(1800);await pg.screenshot(path=f"/tmp/m_guide_{w}.png");await wide("guide")
            await pg.click("#tkCopy");await pg.wait_for_timeout(1200);ck("copy answers",len(await pg.inner_text("#tkCopied"))>3)
            await pg.go_back();await pg.wait_for_timeout(300);ck("back closes guide only",not await pg.locator("#infoSheet").is_visible() and await pg.locator("#appList .areq").count()==1)
            for k in ["req","docs","cv","mot","portal","fee","sent"]:
                await guide(k);await pg.keyboard.press("Escape")
            await pg.click("#appList .task[data-k=req] [data-ckb]");await pg.wait_for_timeout(200)
            ck("marked done",await pg.locator("#appList .task[data-k=req].done").count()==1)
            await pg.click("#appList .task[data-k=rec] [data-ckb]");await pg.wait_for_timeout(200)
            ck("letter done without file",await pg.locator("#appList .task[data-k=rec].done").count()==1)
            for st,want in ((1,"mail check grant talk money backup"),(2,"check grant talk money backup"),(3,"read prep send"),(4,"cond meet proof dep home"),(5,"confirm dep letter home visa insur"),(6,"why other improve")):
                await pg.select_option("#appList [data-st='3']",str(st));await pg.wait_for_timeout(250)
                ck(f"st{st} list "+str(await keys()),await keys()==want.split()+["docs"])
                ck(f"st{st} documents folded",await pg.locator("#appList .task.docs").count()==1 and await pg.locator("#appList .dpanel").count()==0)
                for k in want.split():
                    await guide(k);await pg.keyboard.press("Escape")
                await wide(f"tasks st{st}")
            await pg.select_option("#appList [data-st='3']","0");await pg.wait_for_timeout(250)
            # upload from inside the application
            async with pg.expect_file_chooser() as fc:
                await pg.locator("#appList .dln:has([data-why=Pasport]) button:not(.dwhy)").click()
            await (await fc.value).set_files(files=[dict(name="pasport.pdf",mimeType="application/pdf",buffer=b"%PDF-1.4 test")])
            await pg.wait_for_timeout(500);await pg.screenshot(path=f"/tmp/m_up_{w}.png")
            ck("upload window opens",await pg.locator(".sheet:visible, .ov:visible, dialog[open]").count()>=1 or bool((await S()).get("docf")))
            # non-application documents live under the list
            await load({**state([app("Politecnico di Torino",206,st=5,cc=21)],edu="s11",cc=21),"chosen":0})
            await pg.wait_for_timeout(300)
            ex=pg.locator("#appDocsBox .dgrp")
            titles=await ex.evaluate_all("l=>l.map(x=>x.dataset.g)")
            ck("extra groups "+str(titles),"app" not in titles and "visa" in titles)
            await ex.first.locator("summary").first.click();await pg.wait_for_timeout(200);await wide("extra docs")
            await pg.locator("#appDocsBox").screenshot(path=f"/tmp/m_extra_{w}.png")
            await load(state([]));ck("no apps: documents still reachable",await pg.locator("#appDocsBox .dgrp[data-g=app]").count()==1)
            # studying already: keeps the documents tab
            await load(state([],mode="study",cc=21));ck("study mode keeps docs tab",await pg.locator(".tabs [data-v=docs]").is_visible())
            await pg.evaluate("show('docs')");await pg.wait_for_timeout(300);ck("study docs listed",await pg.locator("#docList .dwhy").count()>0)
            # old links to the documents screen land inside the applications
            await load(state([MIT]));await pg.evaluate("show('home')");await pg.evaluate("show('docs')");await pg.wait_for_timeout(300)
            ck("docs link goes to applications",await pg.locator("#v-apps.on").count()==1 and await pg.locator("#appList .dwhy").count()>0)
            # master's and PhD: own list, own documents, own advice
            for edu,lv,uni,uid,cc in (("ba","M","Politecnico di Milano",86,21),("ma","D","KAIST",64,10)):
                await load(state([app(uni,uid,cc=cc)],edu=edu,cc=cc));await pg.click("[data-aopen='0']");await pg.wait_for_timeout(250)
                k=await pg.locator("#appList .task").evaluate_all("l=>l.map(x=>x.dataset.k)")
                want="req docs rec cv mot portal fee sent".split() if lv=="M" else "req sup docs rec cv mot rp portal fee sent".split()
                ck(f"{lv} list {k}",k==want)
                ck(f"{lv} letters required",await pg.locator("#appList .task[data-k=rec] small, #appList .task[data-k=cv] small").count()==0)
                box=await pg.inner_text("#appList .dlb")
                if lv=="M": ck("M date "+box,"25.02.2027" in box and await pg.input_value("#appList [data-dl='0']")=="2027-02-25")
                else: ck("D not announced "+box,await pg.input_value("#appList [data-dl='0']")=="" and await pg.locator("#appList .dlb.none a").count()==1)
                docs=await pg.locator("#appList .dwhy").evaluate_all("l=>l.map(x=>x.dataset.why)")
                ck(f"{lv} documents {docs}",len(docs)==len(set(docs)) and "SAT" not in docs and (("BakDiplom" in docs)==(lv=="D")))
                for key in want:
                    await pg.click(f"#appList .task[data-k={key}] .tt");await pg.wait_for_timeout(120)
                    g=await pg.inner_text("#infoBody");ck(f"{lv} guide {key}",len(g)>120 and not any(x in g for x in ("undefined","{","}","NaN","[object")))
                    if key=="rec":
                        msg=await pg.inner_text("#infoSheet .tmsg");word={"uz":{"M":"magistratura","D":"doktorantura"},"ru":{"M":"магистратура","D":"аспирантура"},"en":{"M":"master","D":"PhD"}}[lang][lv]
                        ck(f"{lv} message {msg[:120]}",word in msg)
                        await pg.wait_for_timeout(1500);await pg.screenshot(path=f"/tmp/m_{lv}_{w}.png")
                    if key=="sup": ck("professor email",await pg.locator("#infoSheet .tmsg").count()==1)
                    if lang!="uz": ck(f"{lv} {key} translated",not any(x in g for x in ("Qilish tartibi","Nimaga eʼtibor","Maslahat","Hurmatli","Odatda")))
                    await pg.keyboard.press("Escape")
                ck(f"{lv} no sideways scroll",await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            # university window shows the official date
            await load(state([MIT]));await pg.evaluate("openSheet(24)");await pg.wait_for_timeout(600)
            t=await pg.locator("#uSheet .dlb").inner_text();ck("TUM opens later "+t,"15.05.2027" in t)
            await wide("university window")
            ck("page errors "+str(errs),not errs)
            await pg.close()
        await b.close()
    print("FAIL",fails) if fails else print("OK")
    assert not fails
asyncio.run(run())
