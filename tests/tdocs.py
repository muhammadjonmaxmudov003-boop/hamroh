# Documents section: general library, per-university extras, stage folders and ZIP.
import asyncio,datetime,os,io,json,zipfile
from playwright.async_api import async_playwright
U="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
NOW=datetime.datetime(2026,12,26,10,0)
def app(uni,uid,st=0,**k):return dict(uni=uni,uid=uid,prog="",st=st,dl="",fee="",portal="",note="",**k)
def state(apps,edu="ba",mode="plan",cc=21,**k):
    return dict(user=dict(name="Ali",sur="Valiyev",cc=cc,mode=mode),prof=dict(cur="sch",home=57,edu=edu,gs="100",gv="86",et="ielts",es="6",mj="ee"),apps=apps,**k)
APPS=[app("Politecnico di Milano",86),app("KAIST",64)]
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch();fails=[];ERR=[]
        for w,h,lang,theme in ((320,640,"ru","light"),(390,844,"uz","light"),(390,844,"en","dark"),(1366,768,"uz","light")):
            pg=await b.new_page(viewport={"width":w,"height":h},color_scheme=theme,accept_downloads=True);pg.on("pageerror",lambda e:ERR.append(str(e)))
            await pg.clock.set_fixed_time(NOW);await pg.goto(U)
            tag=f"{w}{lang}"
            def ck(name,ok):
                if not ok:fails.append(f"{tag}: {name}")
            async def load(s):
                await pg.evaluate("([s,l])=>{localStorage.clear();indexedDB.deleteDatabase('hamroh-docs');localStorage.setItem('hamroh.v2',JSON.stringify(s));localStorage.setItem('hamroh.lang',l)}",[s,lang])
                await pg.reload();await pg.wait_for_timeout(400)
            S=lambda:pg.evaluate("JSON.parse(localStorage.getItem('hamroh.v2'))")
            async def wide(n):
                ck("sideways scroll "+n,await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
            async def upload(sel,name):
                async with pg.expect_file_chooser() as fc: await pg.locator(sel).first.click()
                await (await fc.value).set_files(files=[dict(name=name,mimeType="application/pdf",buffer=b"%PDF-1.4 "+name.encode())])
                await pg.wait_for_selector("#dSheet [data-dok]");await pg.click("#dSheet [data-dok]");await pg.wait_for_timeout(200)
            await load(state(APPS))
            await pg.click(".tabs [data-v=docs]");await pg.wait_for_timeout(300)
            ck("three parts",await pg.locator("#docSeg button").count()==3)
            ck("general has no per-university letters",await pg.locator("#docList [data-why^=MX_]").count()==0 and await pg.locator("#docList [data-why=Pasport]").count()==1)
            await wide("general");await pg.screenshot(path=f"/tmp/d_gen_{tag}.png")
            await upload("#docList [data-up=Pasport]","p.pdf")
            ck("file named",(await S())["docs"].get("Pasport")=="Valiyev_Ali_Pasport.pdf")
            # universities
            await pg.click("#docSeg [data-dtab=uni]");await pg.wait_for_timeout(300)
            ck("one card per university",await pg.locator("#docList .duni").count()==2 and await pg.locator("#docList .duni[open]").count()==1)
            ck("own letter and ticked passport",await pg.locator("#docList .duni[open] .dln").count()==1 and await pg.locator("#docList .duni[open] .dchips li.ok").count()==1)
            await pg.fill("#docList .duni[open] .dadd input","Portfolio PDF");await pg.press("#docList .duni[open] .dadd input","Enter");await pg.wait_for_timeout(250)
            st=await S();ck("custom document saved",[x["n"] for x in st["apps"][0].get("xdocs",[])]==["Portfolio PDF"] and st["apps"][1].get("xdocs") is None)
            ck("custom row listed",await pg.locator("#docList .duni[open] .dln").count()==2)
            await pg.fill("#docList .duni[open] .dadd input","portfolio pdf");await pg.click("#docList .duni[open] .dadd button");await pg.wait_for_timeout(200)
            ck("no duplicates",len((await S())["apps"][0]["xdocs"])==1)
            await upload("#docList .duni[open] [data-up^=MX_]","m.pdf")
            await upload("#docList .duni[open] [data-up^=X_]","x.pdf")
            await wide("universities");await pg.screenshot(path=f"/tmp/d_uni_{tag}.png",full_page=True)
            await pg.locator("#docList .duni").nth(1).locator("summary h2").click();await pg.wait_for_timeout(200)
            ck("second opens",await pg.locator("#docList .duni[open]").count()==2)
            # folders
            await pg.click("#docSeg [data-dtab=fold]");await pg.wait_for_timeout(300)
            titles=await pg.locator("#docList .dfold h2").all_inner_texts()
            ck("a folder per application "+str(titles),len(titles)==2 and "Politecnico di Milano" in titles[0] and "KAIST" in titles[1])
            await wide("folders");await pg.screenshot(path=f"/tmp/d_fold_{tag}.png",full_page=True)
            async with pg.expect_download() as dl: await pg.click("#docList .dfold[open] .dzip")
            d=await dl.value;path=await d.path();z=zipfile.ZipFile(path);names=z.namelist()
            stage="Ariza" if lang=="uz" else "Application"
            ck("zip name "+d.suggested_filename,d.suggested_filename==f"Valiyev_1_{stage}_PolitecnicodiMilano.zip")
            ck("zip intact",z.testzip() is None and len(names)==3 and all(n.startswith(f"1_{stage}_PolitecnicodiMilano/") for n in names))
            ck("zip files "+str(names),sorted(n.split("/")[1] for n in names)==sorted(["Valiyev_Ali_Pasport.pdf","Valiyev_Ali_MotivatsionXat_PolitecnicodiMilano.pdf","Valiyev_Ali_PortfolioPDF.pdf"]))
            ck("zip content",z.read([n for n in names if "Pasport" in n][0])==b"%PDF-1.4 p.pdf")
            await pg.locator("#docList .dfold").nth(1).locator("summary h2").click();await pg.wait_for_timeout(200)
            ck("shared passport in second folder",await pg.locator("#docList .dfold").nth(1).locator(".dsec.ok").count()==1)
            # application: names and a link, nothing to upload there
            await pg.evaluate("show('apps')");await pg.wait_for_timeout(300);await pg.click("[data-aopen='0']");await pg.wait_for_timeout(300)
            row=pg.locator("#appList .task.docs")
            ck("names listed",await row.locator(".dchips li").count()>=5 and await row.locator("[data-up],[data-dv]").count()==0)
            ck("custom in names","Portfolio PDF" in await row.inner_text())
            await wide("application");await row.screenshot(path=f"/tmp/d_app_{tag}.png")
            await row.locator(".dgo").click();await pg.wait_for_timeout(350)
            ck("link goes to that university",await pg.locator("#v-docs.on").count()==1 and await pg.locator("#docList .duni[data-id=u0][open]").count()==1)
            # removing a custom document keeps the uploaded file
            await pg.click("#docList .duni[open] .xdel");await pg.wait_for_timeout(250)
            ck("removed from list",(await S())["apps"][0]["xdocs"]==[])
            await pg.click("#docSeg [data-dtab=gen]");await pg.wait_for_timeout(250)
            await pg.evaluate("document.querySelectorAll('#docList details').forEach(d=>d.open=true)")
            ck("file not lost","Portfolio PDF" in await pg.inner_text("#docList"))
            if lang!="uz":
                for tab in ("gen","uni","fold"):
                    await pg.click(f"#docSeg [data-dtab={tab}]");await pg.wait_for_timeout(300)
                    t=await pg.inner_text("#v-docs")
                    left=[x for x in ("Faqat shu","Qoʻshish","Yetishmayapti","Papkada","Umumiy","Hujjat","Yuklash","Bir marta","Aniq roʻyxat","tasdiqlangan") if x in t]
                    ck(f"translated {tab} {left}",not left)
            # a university outside the chosen country still has its papers in the general list
            await load(state([app("Politecnico di Torino",206,cc=21)],cc=0))
            await pg.click(".tabs [data-v=docs]");await pg.wait_for_timeout(300)
            ck("papers of every application are uploadable",await pg.locator("#docList [data-up=CIMEA]").count()==1 and await pg.locator("#docList [data-up=Apostil]").count()==1)
            # exchange of status: visa and grant folders appear
            await load(state([app("Politecnico di Torino",206,st=5)],chosen=0,grants=["elyurt"]))
            await pg.click(".tabs [data-v=docs]");await pg.wait_for_timeout(300);await pg.click("#docSeg [data-dtab=fold]");await pg.wait_for_timeout(250)
            ids=await pg.locator("#docList .dfold").evaluate_all("l=>l.map(x=>x.dataset.id)")
            ck("stage folders "+str(ids),ids==["fa0","fgelyurt","fvisa"])
            ck("empty folder cannot download",await pg.locator("#docList .dfold[open] .dzip").is_disabled())
            await load(state([],mode="study"));await pg.click(".tabs [data-v=docs]");await pg.wait_for_timeout(300)
            ck("study: two parts",await pg.locator("#docSeg button").count()==2)
            await pg.click("#docSeg [data-dtab=fold]");await pg.wait_for_timeout(200)
            ck("study: arrival folder",await pg.locator("#docList .dfold[data-id=farr]").count()==1)
            await pg.close()
        await b.close();print("BAD",fails);print("ERR",ERR)
asyncio.run(run())
