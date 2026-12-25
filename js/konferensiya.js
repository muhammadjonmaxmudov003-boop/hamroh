/* KONFERENSIYALAR: «Mening konferensiyalarim» va katalog.
   Matnlar shu faylda uch tilda: T(oʻzbekcha, ruscha, inglizcha). Tadbirlar — data/konferensiya.js.
   index.html shunday chaqiradi: HKONF.init(api) bir marta, HKONF.html() — boʻlim sahifasi,
   HKONF.home() — bosh sahifa: faqat foydalanuvchi yoʻliga qoʻshgan konferensiyalar, katalog u yerda chiqmaydi. */
window.HKONF=(()=>{
const LX={uz:0,ru:1,en:2}[window.HLANG]||0,T=(...a)=>a[LX],DB=window.KONFDB||[];
const MON=[["yanvar","fevral","mart","aprel","may","iyun","iyul","avgust","sentabr","oktabr","noyabr","dekabr"],
 ["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"],
 ["January","February","March","April","May","June","July","August","September","October","November","December"]][LX];
const TYPE={sci:T("Ilmiy","Научная","Academic"),youth:T("Yoshlar","Молодёжная","Youth"),pro:T("Kasbiy","Профессиональная","Professional")};
const FUND={full:["Fully funded",T("hammasi qoplanadi","всё оплачивают","all covered"),"p-ok"],part:["Partially funded",T("bir qismi qoplanadi","оплачивают часть","part covered"),"p-gold"],self:["Self-funded",T("oʻz hisobidan","за свой счёт","you pay"),"p-mute"]};
/* Yordamga ariza yopilgan boʻlsa, yorliq aldamasligi kerak: rangi soʻnadi va «yopilgan» deb yoziladi */
const fOff=f=>!!(f&&(f.off||(f.dl&&A.days(f.dl)<0)));
const fPill=(k,off)=>FUND[k]?`<span class="pill ${off?"p-mute":FUND[k][2]}" style="white-space:normal">${FUND[k][0]} · ${off?T("ariza yopilgan","приём закрыт","applications closed"):FUND[k][1]}</span>`:k==="unk"?`<span class="pill p-warn" style="white-space:normal">${T("Yordam haqida maʼlumot topilmadi","О помощи информации не нашли","No aid information found")}</span>`:"";
const fundOf=x=>{const c=x.cid&&DB.find(q=>q.id===x.cid),f=c&&c.fund;return x.fk!=null?fPill(x.fk,f&&f.k===x.fk&&fOff(f)):f?fPill(f.k,fOff(f)):""};
let A=null,form=null,open=null,del=null,sec=null;

const day=(d,m)=>LX===0?`${d}-${MON[m-1]}`:`${d} ${MON[m-1]}`;
function dates(s,e){
  if(!s)return "";const [y,m,d]=s.split("-").map(Number),pre=LX===0?`${y}-yil `:"",post=LX===0?"":` ${y}`;
  if(!e||e===s)return pre+day(d,m)+post;
  const [y2,m2,d2]=e.split("-").map(Number);
  if(y2!==y)return `${dates(s)} – ${dates(e)}`;
  return pre+(m2===m?day(`${d}–${d2}`,m):`${day(d,m)} – ${day(d2,m2)}`)+post}
const left=d=>d===0?T("Bugun oxirgi kun!","Сегодня последний день!","Last day today!"):T(`${d} kun qoldi`,`Осталось дней: ${d}`,`${d} day${d===1?"":"s"} left`);
const list=()=>{const S=A.S();return Array.isArray(S.conf)?S.conf:(S.conf=[])};
const place=(c,city)=>{const x=A.cty.find(q=>q[1]===c);return [x?`<span>${A.esc(x[0])}</span>`:"",city?`<span>${A.esc(city)}</span>`:""].filter(Boolean).join(" · ")};
const over=x=>{const d=A.days(x.e||x.s);return d!==null&&d<0};
const steps=x=>A.steps.map((t,i)=>i===1&&x.t&&x.t!=="sci"?T("Ariza shakli va motivatsion xatni muddatida topshiring","Подайте анкету и мотивационное письмо в срок","Submit the application form and motivation letter on time"):t);
const link=u=>/^https?:\/\//i.test(u||"")?`<a class="srcl" href="${A.esc(u)}" target="_blank" rel="noopener">${T("Rasmiy sayt","Официальный сайт","Official site")} ↗</a>`:"";

function when(x){
  if(over(x))return `<span class="pill p-mute">${T("Tugagan","Завершена","Finished")}</span>`;
  const d=A.days(x.dl);
  if(x.dl&&!(x.ck||{})[1])return d<0?`<span class="pill p-no">${T("Ariza muddati oʻtgan","Срок подачи прошёл","Deadline passed")}</span>`
    :`<span class="pill ${d<=3?"p-no":d<=14?"p-warn":"p-ok"}">${T("Ariza","Подача","Apply")}: ${left(d)}</span>`;
  const s=A.days(x.s);if(s===null)return "";
  return s<=0?`<span class="pill p-ok">${T("Hozir boʻlyapti","Идёт сейчас","Happening now")}</span>`:`<span class="pill p-pri">${T(`Boshlanishiga ${s} kun`,`До начала дней: ${s}`,`Starts in ${s} day${s===1?"":"s"}`)}</span>`}

function formHtml(){
  const v=form;
  return `<form id="cfForm" class="card" novalidate><h2>${v.id?T("Tahrirlash","Изменить","Edit"):T("Konferensiya qoʻshish","Добавить конференцию","Add a conference")}</h2>
  <label class="f"><span>${T("Nomi","Название","Name")}</span><input name="n" maxlength="150" autocomplete="off" value="${A.esc(v.n||"")}"></label>
  <label class="f"><span>${T("Turi","Тип","Type")}</span><select name="t"><option value="sci"${v.t!=="youth"?" selected":""}>${T("Ilmiy konferensiya","Научная конференция","Academic conference")}</option><option value="youth"${v.t==="youth"?" selected":""}>${T("Yoshlar tadbiri (forum, Model UN, sammit)","Молодёжное мероприятие (форум, Model UN, саммит)","Youth event (forum, Model UN, summit)")}</option><option value="pro"${v.t==="pro"?" selected":""}>${T("Kasbiy tadbir (IT, internet, sanoat)","Профессиональное мероприятие (IT, интернет, индустрия)","Professional event (IT, internet, industry)")}</option></select></label>
  <label class="f"><span>${T("Davlat","Страна","Country")}</span><select name="c"><option value="">—</option>${A.cty.map(c=>`<option value="${c[1]}"${c[1]===v.c?" selected":""}>${A.esc(c[0])}</option>`).join("")}</select></label>
  <label class="f"><span>${T("Kim toʻlaydi","Кто платит","Who pays")}</span><select name="fk"><option value="">${T("Hali bilmayman","Пока не знаю","Not sure yet")}</option>${Object.keys(FUND).map(k=>`<option value="${k}"${k===(v.fk!=null?v.fk:((DB.find(q=>q.id===v.cid)||{}).fund||{}).k)?" selected":""}>${FUND[k][0]} — ${FUND[k][1]}</option>`).join("")}</select></label>
  <label class="f"><span>${T("Ariza yoki tezis muddati","Срок подачи заявки или тезисов","Application or abstract deadline")}</span><input type="date" name="dl" value="${A.esc(v.dl||"")}"></label>
  <label class="f"><span>${T("Boshlanish sanasi","Дата начала","Start date")}</span><input type="date" name="s" value="${A.esc(v.s||"")}"></label>
  <label class="f"><span>${T("Tugash sanasi","Дата окончания","End date")}</span><input type="date" name="e" value="${A.esc(v.e||"")}"></label>
  <label class="f"><span>${T("Sayt havolasi","Ссылка на сайт","Website link")}</span><input type="url" name="u" autocomplete="off" placeholder="https://" value="${A.esc(v.u||"")}"></label>
  <p id="cfErr" role="alert" style="color:var(--red);margin:0 0 10px"></p>
  <div class="acts"><button class="btn sm" type="submit">${T("Saqlash","Сохранить","Save")}</button><button class="btn sm line" type="button" data-cf="cancel">${T("Bekor qilish","Отмена","Cancel")}</button></div></form>`}

function mineCard(x){
  const st=steps(x),ck=x.ck||{},n=st.filter((_,i)=>ck[i]).length,op=open===x.id,nx=st.findIndex((_,i)=>!ck[i]),pl=place(x.c,x.city),id=A.esc(x.id);
  return `<div class="ac"><button type="button" class="ach" data-cf="open" data-id="${id}" aria-expanded="${op}"><span class="mi"><span class="t1"><b>${A.esc(x.n)}</b></span>
    <span class="mut" style="display:block;font-size:13px">${[pl,x.s?`<span>${dates(x.s,x.e)}</span>`:""].filter(Boolean).join(" · ")}</span>${fundOf(x)?`<span style="display:block;margin-top:6px">${fundOf(x)}</span>`:""}
    <span class="abar"><i style="width:${Math.round(n/st.length*100)}%"></i></span><span class="ameta"><span class="mut">${n}/${st.length}</span>${when(x)}</span></span></button>
  ${!op&&nx>=0&&!over(x)?`<p class="mut sm" style="margin:0 0 12px"><b>${T("Keyingi qadam","Следующий шаг","Next step")}:</b> <span>${st[nx]}</span></p>`:""}
  ${op?`<div class="areq">${st.map((t,i)=>`<label class="trc"><input type="checkbox" data-cfck="${i}" data-id="${id}"${ck[i]?" checked":""}><span>${t}</span></label>`).join("")}
   ${link(x.u)}<div class="acts" style="margin:12px 0">${x.dl&&A.days(x.dl)>=0?`<button type="button" class="btn sm" data-cf="ics" data-id="${id}">${T("Muddatni taqvimga qoʻshish","Добавить срок в календарь","Add deadline to calendar")}</button>`:""}<button type="button" class="btn sm line" data-cf="edit" data-id="${id}">${T("Tahrirlash","Изменить","Edit")}</button>
   ${del===x.id?`<button type="button" class="btn sm danger2" data-cf="delyes" data-id="${id}">${T("Ha, oʻchirilsin","Да, удалить","Yes, delete")}</button><button type="button" class="btn sm line" data-cf="delno">${T("Yoʻq","Нет","No")}</button>`:`<button type="button" class="btn sm line danger" data-cf="del" data-id="${id}">${T("Oʻchirish","Удалить","Delete")}</button>`}</div></div>`:""}</div>`}

/* Katalog boʻlimlari. Yordamga ariza yopilgan boʻlsa, hozir oʻz hisobidan — shuning uchun oʻsha boʻlimda turadi */
const SECT=[["full","Fully funded",T("Tanlovdan oʻtsangiz, yoʻl, turar joy va ovqat qoplanadi.","Если пройдёте отбор, оплатят дорогу, жильё и питание.","If you are selected, travel, housing and meals are covered.")],
 ["part","Partially funded",T("Xarajatning bir qismi qoplanadi, qolgani oʻzingizdan.","Оплачивают часть расходов, остальное — за свой счёт.","Part of the cost is covered; you pay the rest.")],
 ["self","Self-funded",T("Oʻz hisobingizdan: yordam yoʻq, topilmadi yoki unga ariza yopilgan.","За свой счёт: помощи нет, её не нашли или приём заявок на неё закрыт.","You pay: no aid, none found, or aid applications have closed.")]];
const sect=x=>fOff(x.fund)||x.fund.k==="unk"?"self":x.fund.k;
function catCard(x){
  const has=list().some(y=>y.cid===x.id),d=A.days(x.dl);
  const p=x.dl===null?`<span class="pill p-mute">${T("Muddatini saytdan tekshiring","Срок уточните на сайте","Check site for deadline")}</span>`:d<0?`<span class="pill p-no">${T("Qabul yopilgan","Приём закрыт","Closed")}</span>`:`<span class="pill ${d<=3?"p-no":d<=14?"p-warn":"p-ok"}">${left(d)}</span>`;
  return `<div class="card cfc"><div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px"><span class="pill p-pri">${TYPE[x.t]}</span>${fPill(x.fund.k,fOff(x.fund))}${p}</div><h3 style="margin:0 0 4px;font-size:16px;line-height:1.3">${A.esc(x.n)}</h3>
  <p class="mut" style="margin:0 0 8px">${place(x.c,x.city)} · <span>${dates(x.s,x.e)}</span></p>
  ${x.dl?`<p class="sm" style="margin:0 0 6px"><b>${T("Ariza muddati","Срок подачи","Deadline")}:</b> <span>${dates(x.dl)}</span></p>`:""}
  <p class="sm" style="margin:0 0 6px"><b>${T("Kimlar uchun","Для кого","Who it’s for")}:</b> <span>${T(...x.who)}</span></p>
  <p class="sm" style="margin:0 0 6px"><b>${T("Moliyalashtirish","Финансирование","Funding")}:</b> <span>${T(...x.fund.x)}</span>${x.fund.dl&&!fOff(x.fund)?` <span>(${T("ariza muddati","подать до","apply by")}: ${dates(x.fund.dl)})</span>`:""}</p>
  <p class="sm" style="margin:0 0 6px"><b>${T("Xarajat","Расходы","Cost")}:</b> <span>${T(...x.pay)}</span></p>
  <p class="sm" style="margin:0 0 6px"><b>${T("Muhim","Важно","Important")}:</b> <span>${T(...x.note)}</span></p>
  ${link(x.u)}<p class="mut sm" style="margin:6px 0 10px">${T("Tekshirilgan","Проверено","Checked")}: ${dates(x.chk)}</p>
  <button type="button" class="btn sm ${has?"ghost":""}" data-cf="add" data-id="${x.id}"${has?" disabled":""}>${has?"✓ "+T("Qoʻshilgan","Добавлено","Added"):T("Yoʻlimga qoʻshish","Добавить в мой путь","Add to my path")}</button></div>`}

const key=x=>over(x)?"9":!(x.ck||{})[1]&&x.dl&&A.days(x.dl)>=0?"0"+x.dl:x.s?"1"+x.s:"2";
/* Tugagan yoki topshirilmay muddati oʻtganlari bosh sahifada koʻrsatilmaydi */
function home(){
  const L=list().filter(x=>!over(x)&&!(x.dl&&!(x.ck||{})[1]&&A.days(x.dl)<0)).sort((a,b)=>key(a).localeCompare(key(b)));
  if(!L.length)return "";
  return `<div class="row"><h2 style="margin:0">${T("Mening konferensiyalarim","Мои конференции","My conferences")}</h2><button type="button" class="btn sm line" style="white-space:nowrap;flex:none;width:auto" data-go2="trip" data-tt="conf">${T("Hammasi","Все","All")} →</button></div>`+L.slice(0,3).map(x=>{const st=steps(x),nx=st.findIndex((_,i)=>!(x.ck||{})[i]);
    return `<button type="button" class="cfh" data-go2="trip" data-tt="conf" data-cfgo="${A.esc(x.id)}"><b>${A.esc(x.n)}</b><span>${when(x)}</span>${nx>=0?`<span class="mut sm">${st[nx]}</span>`:""}</button>`}).join("")}

/* Boʻlimga kirganda: uchta boʻlim, ostida «Mening konferensiyalarim». Boʻlim tanlansa — faqat oʻshaning tadbirlari */
function html(){
  if(form)return formHtml();
  const rank=x=>x.dl===null?1:A.days(x.dl)>=0?0:2;
  const all=DB.filter(x=>!over(x)).sort((a,b)=>rank(a)-rank(b)||(a.dl||a.s).localeCompare(b.dl||b.s)),of=k=>all.filter(x=>sect(x)===k);
  if(sec){const s=SECT.find(q=>q[0]===sec),l=of(sec);
    return `<section data-fund="${sec}"><h2 style="margin:0 16px 2px;font-size:20px">${s[1]}</h2><p class="mut" style="margin:0 16px 12px">${s[2]}</p>
    ${l.length?l.map(catCard).join(""):`<p style="margin:0 16px 14px">${T("Hozircha yoʻq.","Пока нет.","None right now.")}</p>`}</section>
    <p class="mut sm" style="margin:0 16px 14px">${T("Sana va shartlar oʻzgarishi mumkin. Pul toʻlashdan oldin rasmiy saytdan tekshiring.","Даты и условия могут измениться. Перед оплатой проверьте официальный сайт.","Dates and terms may change. Check the official site before paying.")}</p>`}
  const mine=list().slice().sort((a,b)=>key(a).localeCompare(key(b)));
  return `<div style="padding:0 16px 4px">${SECT.map(s=>`<button type="button" class="choice" data-cf="sec" data-id="${s[0]}"><span style="flex:1;min-width:0"><b>${s[1]}</b><span class="mut" style="display:block">${s[2]}</span></span><span class="pill ${FUND[s[0]][2]}">${of(s[0]).length}</span><span aria-hidden="true">›</span></button>`).join("")}</div>
  <div class="card"><h2>${T("Mening konferensiyalarim","Мои конференции","My conferences")}</h2>${mine.length?mine.map(mineCard).join(""):`<p class="mut" style="margin:0 0 12px">${T("Hali konferensiya yoʻq. Yuqoridagi boʻlimlardan tanlang yoki oʻzingiz topganini qoʻshing — muddat va qadamlar shu yerda koʻrinadi.","Пока конференций нет. Выберите в разделах выше или добавьте свою — здесь появятся сроки и шаги.","No conferences yet. Pick one from the sections above or add your own — deadlines and steps will show here.")}</p>`}
  <button type="button" class="btn sm line" data-cf="new" style="margin-top:4px">+ ${T("Oʻzim qoʻshaman","Добавить свою","Add my own")}</button></div>`}

function put(x){
  const L=list(),S=A.S();x.id="c"+Date.now().toString(36)+Math.random().toString(36).slice(2,6);x.ck={};
  /* 4.32 gacha umumiy «Qadamlar» roʻyxati bor edi: oʻsha paytdagi belgilar birinchi konferensiyaga oʻtadi */
  if(!L.length&&S.trip)A.steps.forEach((_,i)=>{if(S.trip["cf"+i])x.ck[i]=1});
  L.push(x);open=x.id;A.save()}
function draw(sel){const y=scrollY;A.draw();scrollTo(0,y);const el=sel&&document.querySelector(sel);if(el)el.focus({preventScroll:true})}
const top=()=>{A.draw();document.getElementById("tripBody").scrollIntoView({block:"start"})};

function init(api){
  A=api;const v=document.getElementById("v-trip");
  v.addEventListener("click",e=>{
    const b=e.target.closest("[data-cf]");if(!b)return;const k=b.dataset.cf,id=b.dataset.id,x=list().find(q=>q.id===id);
    const at=`[data-cf="${k}"][data-id="${id}"]`;
    if(k==="new"){form={};top();v.querySelector("[name=n]").focus({preventScroll:true})}
    else if(k==="cancel"){form=null;top()}
    else if(k==="sec"){sec=id;A.draw();scrollTo(0,0);const b=v.querySelector(at);if(b)b.focus({preventScroll:true})}
    else if(k==="open"){open=open===id?null:id;del=null;draw(at)}
    else if(k==="edit"&&x){form=Object.assign({},x);top();v.querySelector("[name=n]").focus({preventScroll:true})}
    else if(k==="del"){del=id;draw(`[data-cf="delno"]`)}
    else if(k==="delno"){del=null;draw()}
    else if(k==="delyes"&&x){list().splice(list().indexOf(x),1);open=del=null;A.save();draw()}
    else if(k==="ics"&&x){A.ics({rd:x.dl,uni:x.n});A.toast(T("Taqvim fayli tayyorlandi. Uni ochib, saqlang.","Файл календаря готов. Откройте и сохраните его.","Calendar file ready. Open it and save."))}
    else if(k==="add"){const c=DB.find(q=>q.id===id);if(!c||list().some(q=>q.cid===id))return;put({cid:c.id,n:c.n,t:c.t,c:c.c,city:c.city,s:c.s,e:c.e,dl:c.dl,u:c.u});draw();A.toast(T("Yoʻlingizga qoʻshildi","Добавлено в ваш путь","Added to your path"))}
  });
  v.addEventListener("change",e=>{const i=e.target.dataset.cfck;if(i==null)return;const id=e.target.dataset.id,x=list().find(q=>q.id===id);if(!x)return;
    x.ck=x.ck||{};if(e.target.checked)x.ck[i]=1;else delete x.ck[i];A.save();draw(`[data-cfck="${i}"][data-id="${id}"]`)});
  v.addEventListener("submit",e=>{if(e.target.id!=="cfForm")return;e.preventDefault();
    const q=n=>e.target.elements[n].value.trim(),d={n:q("n"),t:q("t"),c:q("c"),fk:q("fk"),dl:q("dl")||null,s:q("s")||null,e:q("e")||null,u:q("u")};
    if(d.u&&!/^https?:\/\//i.test(d.u))d.u="https://"+d.u;
    const bad=(m,f)=>{document.getElementById("cfErr").textContent=m;e.target.elements[f].focus()};
    if(!d.n)return bad(T("Konferensiya nomini kiriting","Введите название конференции","Enter the conference name"),"n");
    if(d.e&&!d.s)return bad(T("Boshlanish sanasini ham kiriting","Укажите и дату начала","Enter the start date too"),"s");
    if(d.s&&d.e&&d.e<d.s)return bad(T("Tugash sanasi boshlanishidan oldin boʻlmaydi","Окончание не может быть раньше начала","The end can’t be before the start"),"e");
    if(d.dl&&d.s&&d.dl>d.s)return bad(T("Ariza muddati konferensiya boshlanishidan keyin boʻlmaydi","Срок подачи не может быть позже начала конференции","The deadline can’t be after the conference starts"),"dl");
    const x=form&&form.id&&list().find(z=>z.id===form.id);
    if(x){if(x.c!==d.c)delete x.city;Object.assign(x,d);A.save()}else put(d);
    form=null;top()});
}
return {init,html,home,enter:()=>{sec=form=null},back:()=>{if(!sec&&!form)return false;sec=form=null;A.draw();scrollTo(0,0);return true},focus:id=>{open=id;form=del=null},reveal:()=>{const b=[...document.querySelectorAll("#v-trip [data-cf=open]")].find(q=>q.dataset.id===open);if(b){b.scrollIntoView({block:"center"});b.focus({preventScroll:true})}},has:()=>list().length>0,reset:()=>{form=open=del=sec=null}};
})();
