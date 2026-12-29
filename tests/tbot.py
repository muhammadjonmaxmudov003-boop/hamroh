import asyncio, pathlib
from playwright.async_api import async_playwright
U=(pathlib.Path(__file__).resolve().parent.parent/"index.html").as_uri()
# (savol, javobda bo'lishi shart bo'lgan parcha)
CASES=[("salom","Vaalaykum"),("Assalomu alaykum","Vaalaykum"),("rahmat","Arzimaydi"),
("vizaga nima kerak","pasport"),("vizani qanday olaman","pasport"),("визага нима керак","pasport"),("vzia kerakmi viza","pasport"),
("Koreya vizasi","Koreya"),("Germaniyada ishlasa boladimi","140"),("italiyada talaba ishlay oladimi","20 soat"),
("11 yillik maktab yetadimi","12 yillik"),("attestat bilan kirsam boladimi","12 yillik"),("SAT kerakmi","test-optional"),("satni qayerda topshiraman","test-optional"),
("DAAD haqida ayting","DAAD"),("el yurt umidi granti","yurt"),("grant olsam boladimi","DSU"),("stipendiya bormi","DSU"),
("Bologna universiteti haqida","Bologna"),("bolonya universiteti reytingi","Bologna"),("MIT qabul foizi","Massachusetts"),("Oxford","University of Oxford"),
("permesso qachon olinadi","8 ish kuni"),("codice fiscale nima","soliq"),("CIMEA nima","diplom"),("universitaly","Universitaly"),
("motivatsion xat qanday yoziladi","1 sahifadan"),("tavsiyanoma kimdan olinadi","2 ta"),("yotoqxona topsa boladimi","yotoqxona"),
("qayerdan boshlayman","Yoʻlim"),("internetsiz ishlaydimi","internetsiz"),("phd ga qanday kiraman","PhD"),("ielts kerakmi","IELTS"),("apostil qayerda qoyiladi","postil"),
("bugun ob havo qanday","Derazadan"),("palov retsepti","Oshpaz"),("dollar kursi qancha","grant kursini"),("iphone narxi qancha","iPhone"),("namoz vaqti qachon","masjid"),("futbol stipendiyasi bormi","DSU"),("satr nima","taxmin"),("kontrakt qancha","Aniqroq"),
("Padova universiteti","Padova"),("Milan politexnika","Politecnico di Milano"),("garvard","Harvard"),("Korea University reytingi","Korea University"),("korea visa","Koreya"),("Sperrkonto nima","bank"),("Anmeldung qachon","manzil"),("VLS-TS qanday tasdiqlanadi?","validation"),("ob-havo qanday","Derazadan"),("tibbiy sugurta","majburiy"),
("vzia nma kerak","pasport"),("vizzaga nma kerak","pasport"),("visaga nima kerek","pasport"),("stipendya bormi","DSU"),("grnt olsam boladimi","DSU"),("motivatson hat","1 sahifadan"),("tavsianoma kimdan","2 ta"),("yotokhona","yotoqxona"),("apastil qayerda","postil"),("tarjma qanday","arjima"),("germaniada ishlash","140"),("koreya vizsi","Koreya"),("univarsitet bolonya","Bologna"),("oxfrd universiteti","Oxford"),("sperkonto nima","bank"),("permeso qachon","8 ish kuni"),("ielst kerakmi","IELTS"),("fulbrait granti","Fulbright"),
("bizga osh pishirib ber","Oshpaz"),("satr nima","taxmin"),("telefonim buzildi","taxmin"),("kayfiyatim yoq","taxmin"),("ariza qanday topshiriladi","Universit"),("chet elga ketmoqchiman","Aniqroq"),("futbol yangiliklari","offside" if False else "oʻyindan tashqarida"),("menga mashina kerak","taxmin")]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];bad=[]
    pg=await b.new_page(viewport={"width":390,"height":844});pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U)
    await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=study]");await pg.select_option("#oCty","21");await pg.select_option("#oUni",index=1);await pg.click("[data-sl=ba]");await pg.click("[data-ob=study]")
    await pg.evaluate("location.hash='#ai'");await pg.wait_for_timeout(200)
    for q,exp in CASES:
      a=await pg.evaluate("q=>answer(q).t",q)
      if exp.lower() not in a.lower():bad.append((q,exp,a[:110]))
    ms=await pg.evaluate("()=>{const t=performance.now();for(let i=0;i<50;i++)answer('bolonya universiteti');return (performance.now()-t)/50}")
    for w,h in ((320,640),(390,844),(1366,800)):
      await pg.set_viewport_size({"width":w,"height":h})
      await pg.fill("#aiForm input","zzqx qqwv");await pg.click("#aiForm button")
      n=await pg.locator("#aiMsgs .bq button").count()
      await pg.locator("#aiMsgs .bq button").last.click()
      if await pg.evaluate("document.documentElement.scrollWidth>innerWidth+1"):bad.append(("overflow",w,""))
      await pg.screenshot(path=f"/tmp/bot_{w}.png")
      print(w,"chips",n)
    for lang,q,exp in (("ru","нужен ли SAT","SAT нужен"),("en","do I need SAT","mainly for"),("ru","нужна виза","")):
      await pg.evaluate(f"localStorage.setItem('hamroh.lang','{lang}')");await pg.reload();await pg.wait_for_timeout(300)
      await pg.evaluate("location.hash='#ai'");await pg.wait_for_timeout(200)
      await pg.fill("#aiForm input",q);await pg.click("#aiForm button");await pg.wait_for_timeout(100)
      t=await pg.locator("#aiMsgs .m").last.inner_text()
      print(lang,t[:200].replace("\n"," | "))
      if exp not in t:bad.append((lang,q,t[:100]))
    print(f"{len(CASES)} savol, xato {len(bad)}, {ms:.1f} ms/javob, JS xato {errs}")
    for x in bad:print("  X",x)
    await b.close()
asyncio.run(main())
