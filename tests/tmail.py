import asyncio,sys,os
from playwright.async_api import async_playwright
import os
U="file://"+os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","index.html"))
CASES={
"cond_it":"Dear applicant, We are pleased to inform you that you have been admitted with conditional acceptance to the programme at Politecnico di Milano. Your admission is subject to submitting your IELTS certificate by 15 March 2027.",
"rej":"Dear Ali, Thank you for your application to the Technical University of Munich. Unfortunately, we regret to inform you that you have not been admitted. Kind regards",
"adm_de":"Sehr geehrte Frau, herzlichen Glückwunsch! Sie sind zugelassen. Der Zulassungsbescheid ist im Portal. Bitte immatrikulieren Sie sich bis 30.01.2027 und zahlen Sie den Semesterbeitrag.",
"emb_it":"Ambasciata d'Italia a Tashkent. Gentile richiedente, il suo appuntamento per il visto è il 12/02/2027 alle 10:00. Portare passaporto, fototessera e assicurazione sanitaria.",
"scam":"Congratulations! You have been admitted. To secure your place pay 500 USD via Western Union to our agent within 24 hours. Contact admission.office@gmail.com",
"docs":"Dear applicant, your application is incomplete. Please upload the missing documents: transcript of records, diploma with apostille and a copy of your passport AA1234567 before 2027-01-20.",
"unk":"Hello, this is our newsletter about campus life and upcoming events in spring. Have a great day and see you soon on campus!",
}
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    for w,lang in ((390,"uz"),(1440,"uz"),(360,"ru"),(390,"en")):
      mob=w<800
      pg=await b.new_page(viewport={"width":w,"height":860},is_mobile=mob,has_touch=mob);pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(U);await pg.evaluate(f"localStorage.clear();localStorage.setItem('hamroh.lang','{lang}')");await pg.goto(U)
      await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=plan]");await pg.click("[data-lv=sch]");await pg.click("[data-gr=\'11\']")
      for c in ("21","7"): await pg.click(f"[data-cty='{c}']")
      await pg.click("[data-ob=cnext]");await pg.click("[data-ob=yes]")
      cards=pg.locator("#v-onb .card")
      for k in range(await cards.count()):
        if await pg.locator("#v-onb [data-pk]").count(): await pg.locator("#v-onb [data-pk]").nth(k).click()
        for j in range(3): await cards.nth(k).locator("input").nth(j).check()
      await pg.click("[data-ob=pick]");await pg.wait_for_timeout(150)
      await pg.evaluate("show('ai')");await pg.click("[data-mailgo=ai]");await pg.wait_for_timeout(150)
      v=await pg.evaluate("document.querySelector('.view.on').id")
      if w==390 and lang=="uz": await pg.screenshot(path="/tmp/mail_empty.png",full_page=True)
      out={}
      for k,t in CASES.items():
        await pg.fill("#mTx",t);await pg.click("#mGo");await pg.wait_for_timeout(120)
        o=await pg.inner_text("#mOut");s=await pg.inner_text("#mSide")
        out[k]=" | ".join([x for x in o.split("\n") if x][:6])[:260]
        if k=="cond_it":
          out[k+"_side"]=s[:200].replace("\n"," / ")
          if w==390 and lang=="uz": await pg.screenshot(path="/tmp/mail_cond.png",full_page=True)
          if w==1440: await pg.screenshot(path="/tmp/mail_desk.png",full_page=True)
          # save deadline + status
          await pg.click("[data-mok='1']")
          if await pg.locator("[data-mdl]").count(): await pg.locator("[data-mdl]").first.click()
          await pg.click("[data-mst=ask]");await pg.click("[data-mst='1']");out["undo"]=await pg.locator("[data-mundo]").count();await pg.click("#mSave")
          out["state"]=await pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('hamroh.v2'));if(JSON.stringify(s).includes('subject to submitting'))return 'RAW SAVED';const a=s.apps.find(a=>a.uni.includes('Milano'));return [a&&a.st,a&&a.dl,(s.mails||[]).length]})()")
        if k=="docs": out["kept"]="AA1234567" in await pg.input_value("#mTx")
        if k=="scam" and w==390 and lang=="uz": await pg.screenshot(path="/tmp/mail_scam.png",full_page=True)
        await pg.click("#mNew")
      out["ov"]=await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
      await pg.click("#mailBack");out["back"]=await pg.evaluate("document.querySelector('.view.on').id")
      # share target
      await pg.goto(U+"?st=Offer&sx="+ "Congratulations%2C%20you%20have%20been%20admitted%20to%20the%20programme.%20Please%20accept%20your%20offer%20by%2010%20February%202027.")
      await pg.wait_for_timeout(300);out["share"]=[await pg.evaluate("document.querySelector('.view.on').id"),(await pg.inner_text("#mOut"))[:80].replace("\n"," / ")]
      print(w,lang,v);[print("  ",k,":",x) for k,x in out.items()]
      await pg.close()
    print("ERR",errs);await b.close()
asyncio.run(run())
