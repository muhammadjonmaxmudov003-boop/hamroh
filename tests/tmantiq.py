# Mantiq tekshiruvi: Work and Travel, qabul qilgan universitet tanlash, til sertifikati yo'q holati
import os
from playwright.sync_api import sync_playwright
URL='file://'+os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'index.html')
with sync_playwright() as p:
    b=p.chromium.launch(); err=[]
    def new():
        g=b.new_page(viewport={'width':360,'height':780}); g.on('pageerror',lambda e:err.append(str(e))); g.goto(URL); g.wait_for_timeout(800)
        tap(g,'[data-ob=name]'); return g
    def tap(g,s): g.locator(s+':visible').first.click(); g.wait_for_timeout(350)
    def pick(g,t): g.locator('#v-onb button:visible').filter(has_text=t).first.click(); g.wait_for_timeout(350)
    def plan(g,lv):
        tap(g,'[data-mode=plan]'); pick(g,lv)
        if lv=='Maktab': g.locator('#v-onb button:visible').get_by_text('11',exact=True).click(); g.wait_for_timeout(350)
        else: pick(g,'Magistraturaga')
        tap(g,'[data-ob=next]')
        for _ in range(4): tap(g,'[data-ob=skip]')
        tap(g,'[data-cty="21"]'); tap(g,'[data-ob=cnext]'); tap(g,'[data-ob=no]')
    def wt(g):
        tap(g,'#matchDone'); g.locator('nav button:visible').filter(has_text='Yoʻlim').click(); g.wait_for_timeout(350); tap(g,'[data-tt=wt]')
    g=new(); plan(g,'Maktab'); wt(g); assert g.locator('#wtNo').is_visible(),'maktab: ogohlantirish yoq'; g.close()
    g=new(); plan(g,'Bakalavr')
    g.locator('#matchForm input:visible').first.fill('4.5'); g.locator('#matchForm input:visible').first.press('Tab'); g.wait_for_timeout(300)
    g.locator('#matchForm button:visible').get_by_text('Hali yoʻq',exact=True).click(); g.wait_for_timeout(600)
    t=g.locator('#matchList').inner_text(); assert 'Yetishmayotgan natijani kiriting' not in t and 'sertifikatini olgach' in t,t[:600]
    wt(g); assert g.locator('#wtNo').count()==0,'talabaga ogohlantirish chiqmasin'; g.close()
    g=new(); tap(g,'[data-mode=got]')
    assert g.eval_on_selector('#oUni','e=>e.value')=='','universitet oldindan tanlanmasin'
    assert '57' not in g.locator('#oCty option').evaluate_all('o=>o.map(x=>x.value)'),'oz davlati royxatda'
    tap(g,'[data-sl=ma]'); tap(g,'[data-ob=got]'); assert g.locator('#oErr').inner_text()=='Universitetni tanlang'
    g.select_option('#oUni',index=1); tap(g,'[data-ob=got]'); assert g.locator('nav button:visible').count()==4
    assert not err,err; b.close()
print('OK')
