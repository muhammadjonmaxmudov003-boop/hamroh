import asyncio,pathlib,json,random,re,sys
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parent.parent;U=(R/'index.html').as_uri()
def blocks(f):
    cur=None;out=[]
    for l in open(f).read().split('\n'):
        if not l: continue
        if l[0]=='@': cur=l[1:]
        else: out.append((cur,l.split('|')))
    return out
H=blocks(R/('tests/holdout2.txt' if '2' in sys.argv else 'tests/holdout.txt'))
M=json.loads((R/'data/misol.js').read_text().split('window.BOTMISOL=')[1].rstrip().rstrip(';'))
TR=[(k,r) for k,rows in M['misol'] for r in rows]
def swapL(s,r):
    w=s.split(' ');idx=[i for i,x in enumerate(w) if len(x)>=5]
    for i in r.sample(idx,min(1,len(idx))):
        x=w[i];p=r.randrange(1,len(x)-2);w[i]=x[:p]+x[p+1]+x[p]+x[p+2:]
    return ' '.join(w)
def shuf(s,r):
    w=s.rstrip('?').split(' ');r.shuffle(w);return ' '.join(w)
OUT=['bugun ob havo qanday','palov retsepti','telefonim buzildi','futbol yangiliklari','kayfiyatim yoq','menga mashina kerak','satr nima','sevgi haqida sher','kompyuter sotib olmoqchiman','dollar kursi qancha','what is the weather today','recipe for pizza','my phone is broken','football news','I want to buy a car','tell me a joke','who won the match','what time is it','какая сегодня погода','рецепт плова','сломался телефон','новости футбола','хочу купить машину','расскажи анекдот','который час','бугун об ҳаво қандай','telefon slomalsya','kakaya pogoda segodnya','намоз вақти қачон','iphone narxi qancha']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(U);await pg.evaluate("localStorage.clear()");await pg.goto(U)
    await pg.fill("#oName","Ali");await pg.click("[data-ob=name]");await pg.click("[data-purp=study]");await pg.click("[data-mode=study]");await pg.select_option("#oCty","21");await pg.click("[data-sl=ba]");await pg.click("[data-ob=study]")
    A=await pg.evaluate("K=>K.map(k=>{const y=window.BOTMISOL.yangi[k];return (y||BOTDB.aniq.find(e=>e.a.en===k).a).uz})",[k for k,_ in M['misol']])
    ID={k:a for (k,_),a in zip(M['misol'],A)}
    def key(sub):
        if sub.startswith('!'): return sub[1:]
        return next(k for k in ID if sub in k)
    ans=lambda qs:pg.evaluate("qs=>qs.map(q=>{const a=answer(q);return [a.t,!!a.send||!!(a.c&&a.c.length)]})",qs)
    async def score(name,pairs,show=False):
        res=await ans([q for _,q in pairs]);ok=none=0;bad=[]
        for (k,q),(t,n) in zip(pairs,res):
            if t==ID[k]: ok+=1
            else:
                none+=n;bad.append(('NONE' if n else 'BOSHQA',q,t[:60]))
        N=len(pairs);print(f"{name}: kutilgan javob {ok}/{N} ({100*ok//N}%), javobsiz {none}, boshqa javob {N-ok-none}")
        if show: [print('   ',*x) for x in bad]
    for i,L in enumerate(['uz','ru','en']):
        base=[(k,r[i]) for k,r in TR]
        await score(f"{L} oʻquv",base)
        await score(f"{L} soʻz tartibi almashgan",[(k,shuf(q,random.Random(j))) for j,(k,q) in enumerate(base)])
        await score(f"{L} harf almashgan",[(k,swapL(q,random.Random(j))) for j,(k,q) in enumerate(base)])
        await score(f"{L} YANGI jumlalar",[(key(k),r[i]) for k,r in H],'-v' in sys.argv)
    res=await ans(OUT);bad=[(q,t[:60]) for q,(t,n) in zip(OUT,res) if not n]
    print(f"mavzudan tashqari: {len(OUT)-len(bad)}/{len(OUT)} rad etildi",bad)
    ms=await pg.evaluate("qs=>{const t=performance.now();qs.forEach(answer);return (performance.now()-t)/qs.length}",[r[0] for k,r in TR[:100]])
    print("ms/javob",round(ms,1),"xatolar",errs)
    await b.close()
asyncio.run(main())
