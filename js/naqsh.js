/* SOʻZANA NAQSHLARI: talabaning har bir javobi naqshga bitta halqa qoʻshadi; davlat ramzlari ham shu tikuvdan.
   Hammasi SVG, tashqi fayl yoʻq. window.HN orqali ishlatiladi. */
(()=>{
const pat=(i,v)=>`<pattern id="${i}" width="3" height="3" patternUnits="userSpaceOnUse"><rect width="3" height="3" fill="var(--${v})"/><path d="M0 .7H3M0 2.2H3" stroke="#fff" stroke-opacity=".2" stroke-width=".55"/></pattern>`;
document.body.insertAdjacentHTML("afterbegin",'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+[["sPom","pom"],["sSaf","saf"],["sInd","ind"],["sRose","rose"],["sLeaf","leaf"],["sMute","line"]].map(x=>pat(...x)).join("")+'<clipPath id="emc"><circle cx="50" cy="50" r="46"/></clipPath></defs></svg>');
const petal=(l,w)=>`M0 0C${w} ${-l*.28} ${w} ${-l*.72} 0 ${-l}C${-w} ${-l*.72} ${-w} ${-l*.28} 0 0Z`;
const hash=s=>{let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))>>>0;return h};
const COL=["sPom","sSaf","sInd","sRose","sLeaf"];
function ring(k,val,r,i,anim){
 const h=hash(k+JSON.stringify(val)),ty=h%6,w=15+i*1.300,sp=[13,12,12,13,11,15][ty]+i*.9,n=Math.max(8,2*Math.round(Math.PI*(r+w*.45)/sp)),c=COL[(i+(h>>6)%2)%5],c2=COL[(i+2+(h>>8)%2)%5];let o="";
 const wd=2*Math.PI*(r+w*.5)/n*.6;
 for(let j=0;j<n;j++){const a=360/n*j,al=j%2;let p="";
  if(ty===0)p=`<path d="${petal(w,wd)}" fill="url(#${al?c2:c})"/>`;
  else if(ty===1)p=`<circle cy="${-w*.42}" r="${wd*.62}" fill="url(#${c})"/><circle cy="${-w*.42}" r="${wd*.26}" fill="url(#${c2})"/><path d="M${-wd*.34} ${-w*.42-wd*.5}L0 ${-w}L${wd*.34} ${-w*.42-wd*.5}Z" fill="url(#${c})"/>`;
  else if(ty===2)p=`<g transform="rotate(${al?30:-30})"><path d="${petal(w,wd*.85)}" fill="url(#${al?"sLeaf":c})"/></g>`;
  else if(ty===3)p=`<path d="M0 0C${wd} 0 ${wd*1.100} ${-w*.8} ${-wd*.1} ${-w}C${wd*.35} ${-w*.62} ${-wd*.6} ${-w*.5} 0 0Z" fill="url(#${al?c2:c})"/>`;
  else if(ty===4)p=al?`<circle cy="${-w*.5}" r="${wd*.36}" fill="url(#${c2})"/>`:`<path d="${petal(w,wd*1.250)}" fill="url(#${c})"/><path transform="translate(0 ${-w*.25})" d="${petal(w*.5,wd*.5)}" fill="url(#${c2})"/>`;
  else p=`<path d="M${-wd*.85} 0Q${-wd*.9} ${-w*.85} 0 ${-w*.95}Q${wd*.9} ${-w*.85} ${wd*.85} 0Q0 ${-w*.36} ${-wd*.85} 0Z" fill="url(#${c})"/><circle cy="${-w*.14}" r="${wd*.2}" fill="url(#${c2})"/>`;
  o+=`<g transform="rotate(${a.toFixed(2)}) translate(0 ${-r})">${p}</g>`}
 return `<g${anim?' class="grow"':""}>${o}<circle r="${r+w+2.500}" fill="none" stroke="var(--${["pom","ind","leaf","rose"][i%4]})" stroke-width="1.600" stroke-dasharray="4 2.200"/></g>`}
const RK=["goal","lvl","home","one","place","field","marks","bud","pri","picks"];
function palak(a,anim,cls="",box){
 const ks=RK.filter(k=>k==="picks"?a.picks&&a.picks.length:a[k]!==undefined);let r=17,o="";
 ks.forEach((k,i)=>{o=ring(k,a[k],r,i,anim&&k===anim)+o;r+=19.500+i*1.300});
 const R=box||Math.max(64,r+6);
 let c="";for(let j=0;j<8;j++)c+=`<path transform="rotate(${j*45})" d="${petal(15,5.500)}" fill="url(#${j%2?"sSaf":"sPom"})"/>`;
 return `<svg class="${cls}" viewBox="${-R} ${-R} ${2*R} ${2*R}" aria-hidden="true">${o}${c}<circle r="4" fill="url(#sInd)"/></svg>`}
const FULL={goal:"degree",lvl:"b2",one:3,place:["UZ","UZ"],field:"ee",marks:{g:4},bud:2,pri:["cost"],picks:[21,10]};
const flower=(n,done,open)=>{let o="";const rp=n===1?4:n<4?2:1,m=n*rp;for(let j=0;j<m;j++){const on=Math.floor(j/rp)<done;o+=`<path transform="rotate(${360/m*j}) translate(0 -9)" d="${petal(25,Math.min(13,46/m+3))}" fill="${on?"url(#sLeaf)":open?"var(--blush)":"none"}" stroke="${on?"var(--leaf)":open?"var(--pomT)":"var(--mute)"}" stroke-width="1.300" ${on?"":'stroke-dasharray="3.200 2.400"'}/>`}
 return `<svg class="fl" viewBox="-37 -37 74 74" aria-hidden="true"><circle r="36" fill="var(--bg)"/>${o}<circle r="8" fill="url(#${done>=n?"sLeaf":open?"sPom":"sMute"})"/></svg>`};
const optP=(on,i)=>`<svg class="pt" viewBox="-17 -17 34 34" aria-hidden="true">${[0,1,2,3,4,5].map(j=>`<path transform="rotate(${j*60})" d="${petal(16,6)}" fill="${on?`url(#${j%2?"sSaf":"sPom"})`:"none"}" stroke="${on?"none":"var(--pomT)"}" stroke-width="1.200" stroke-dasharray="2.600 2"/>`).join("")}</svg>`;
/* Country emblems: each one a small stitched collage of famous landmarks. viewBox 0 0 100 100, ground at y=80 */
const EM=(()=>{const C={p:"url(#sPom)",s:"url(#sSaf)",i:"url(#sInd)",r:"url(#sRose)",l:"url(#sLeaf)",w:"var(--emb)"};
const p=(d,c)=>`<path d="${d}" fill="${C[c]}"/>`,b=(x,y,w,h,c)=>p(`M${x} ${y}h${w}v${h}h${-w}Z`,c),o=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${C[c]}"/>`;
const a=(x,y,w,h,c="w")=>p(`M${x} ${y+h}V${y+w/2}a${w/2} ${w/2} 0 0 1 ${w} 0V${y+h}Z`,c);
const ln=(d,c,w=2.4)=>`<path d="${d}" fill="none" stroke="${C[c]}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const ar=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join("");const sp=(x,y,w,h,c)=>p(`M${x-w/2} ${y}L${x} ${y-h}L${x+w/2} ${y}Z`,c);
const dome=(x,y,r,c)=>p(`M${x-r} ${y}C${x-r*1.3} ${y-r} ${x-r*.3} ${y-r*1.2} ${x} ${y-r*1.9}C${x+r*.3} ${y-r*1.2} ${x+r*1.3} ${y-r} ${x+r} ${y}Z`,c);
const hd=(x,y,r,c)=>p(`M${x-r} ${y}a${r} ${r} 0 0 1 ${2*r} 0Z`,c);
const M={
IT:()=>p("M9 80V43q13-6 27-4v8q12 1 21 6v27Z","s")+ar(4,i=>a(13+i*11,64,6,11))+ar(4,i=>a(13+i*11,50+(i>2?4:0),6,8))+`<g transform="rotate(7 75 80)">`+b(67,28,17,52,"r")+b(70,19,11,9,"r")+ar(5,i=>b(65,34+i*9.500,21,2.400,"w"))+`</g>`+p("M58 80q-4-14 3-26q7 12 3 26Z","l"),
KR:()=>b(10,58,52,22,"r")+b(8,76,56,4,"i")+a(30,62,12,18)+a(16,66,7,10)+a(49,66,7,10)+p("M4 58q14-4 16-13h32q2 9 16 13Z","i")+p("M14 45q10-3 11-10h22q1 7 11 10Z","l")+b(20,44,32,3,"p")+p("M62 80q14-26 30-8v8Z","l")+b(78,34,4,38,"p")+p("M73 40h14l-3 8h-8Z","s")+b(79.200,20,1.600,15,"i"),
DE:()=>b(8,44,58,8,"s")+b(12,39,50,5,"s")+ar(6,i=>b(10+i*10,52,5,25,"s"))+b(8,76,58,4,"s")+p("M26 39q2-9 8-9h8q6 2 6 9Z","l")+ln("M37 30v-7M33 26h8","l")+o(79,42,7,"p")+p("M77 48h4l2.500 32h-9Z","i")+b(77.800,15,2.400,20,"p"),
GB:()=>b(16,34,16,46,"s")+b(14,30,20,5,"s")+sp(24,30,18,20,"i")+o(24,42,5.500,"w")+ln("M24 39v3.300l2.300 1.500","p",1.500)+ar(3,i=>b(18.500+i*4.500,52,2,22,"w"))+`<circle cx="65" cy="50" r="22" fill="none" stroke="${C.p}" stroke-width="3"/>`+ar(6,i=>`<path transform="rotate(${i*30} 65 50)" d="M65 28V72" stroke="${C.r}" stroke-width="1.200"/>`)+ar(12,i=>`<circle transform="rotate(${i*30} 65 50)" cx="65" cy="26" r="2.800" fill="${C.i}"/>`)+ln("M65 50L55 80M65 50L75 80","i",3),
TR:()=>b(16,58,52,22,"i")+hd(42,52,17,"i")+b(25,50,34,9,"s")+hd(24,58,8,"l")+hd(60,58,8,"l")+ar(5,i=>a(21+i*9.500,66,5,14))+ar(4,i=>a(28+i*7.500,52,3.500,6))+ln("M42 35v-6","s",2)+[8,71].map(x=>b(x,34,5,46,"p")+sp(x+2.500,34,7,14,"p")+b(x-1.500,48,8,2.500,"s")).join("")+p("M78 32a10 10 0 1 1 15 0l-5 8h-5Z","r")+b(83.500,42,4,4,"s")+ln("M85.500 15v24","w",1.800),
US:()=>p("M26 80V72h18v8Z","s")+b(22,76,26,4,"s")+p("M29 72q-2-22 4-32h5q6 12 4 32Z","l")+o(35.500,35,4.500,"l")+ar(5,i=>`<path transform="rotate(${-50+i*25} 35 32)" d="M35 30v-7" stroke="${C.l}" stroke-width="1.800"/>`)+ln("M39 44L47 27","l",4)+p("M44 27q0-7 4-11q3 6 1 11Z","s")+ln("M52 64H96M60 64V80M84 64V80","p",3)+b(58,30,4.500,50,"p")+b(82,30,4.500,50,"p")+ln("M52 52Q58 38 60 32Q72 74 84 32Q88 42 95 52","p",2)+ar(4,i=>ln(`M${65+i*4.700} ${[49,57,57,49][i]}V63`,"p",1)),
CN:()=>b(14,70,40,4,"s")+b(10,74,48,6,"s")+p("M10 58q16-3 24-8q8 5 24 8Z","i")+p("M15 47q12-3 19-8q7 5 19 8Z","i")+p("M20 36q9-3 14-12q5 9 14 12Z","i")+b(20,47,28,4,"p")+b(24,36,20,4,"p")+b(16,58,36,12,"p")+ar(4,i=>b(20+i*8,60,4,10,"s"))+o(34,22,3,"s")+p("M52 80L60 62L76 54L94 40V80Z","l")+b(70,40,13,18,"r")+ar(3,i=>b(70+i*5,36,3,4,"r"))+a(74,46,5,7)+ln("M58 66L70 56M83 50L93 42","r",3.500),
JP:()=>p("M6 80L36 30q4-4 8 0L74 80Z","i")+p("M26 47L36 30q4-4 8 0L54 47l-5-3l-4 5l-5-6l-5 6l-4-5Z","w")+o(76,28,9,"p")+b(58,52,4,28,"p")+b(82,52,4,28,"p")+p("M50 44q22 5 44 0v6q-22 4-44 0Z","p")+b(55,58,34,4,"p"),
MY:()=>[30,58].map(x=>b(x-8,46,16,34,"i")+b(x-6,34,12,12,"i")+b(x-4,25,8,9,"i")+sp(x,25,6,15,"s")+ar(5,i=>b(x-8,50+i*6,16,1.700,"w"))).join("")+b(38,52,12,4,"s")+ln("M40 56L37 64M48 56L51 64","s",1.800)+b(81,38,3.500,42,"r")+p("M76 30h14l-3 9h-8Z","p")+b(82,16,1.600,14,"p")+p("M4 80q2-13 9-13q6 0 8 13Z","l"),
KZ:()=>p("M48 80L66 50L74 60L82 46L98 72V80Z","i")+p("M61 58L66 50l4 5l-4 3Z","w")+p("M78 53L82 46l5 8l-5 1Z","w")+b(30,44,4,36,"l")+b(37,44,4,36,"l")+ln("M24 80L32 48M47 80L39 48M22 30Q26 44 33 48M49 30Q45 44 38 48M29 28Q31 42 34 47M42 28Q40 42 37 47","l",2.200)+o(35.500,28,9.500,"s")+p("M8 80q4-9 10-9t10 9Z","r"),
RU:()=>b(20,58,50,22,"p")+b(36,40,18,20,"r")+dome(45,40,9,"s")+b(20,50,13,10,"r")+dome(26.500,50,7.500,"l")+b(57,50,13,10,"r")+dome(63.500,50,7.500,"i")+ln("M45 23v-6M42.500 19.500h5M26.500 36v-4M63.500 36v-4","s",1.800)+a(41,64,8,16)+a(26,66,6,9)+a(58,66,6,9)+b(78,42,13,38,"p")+sp(84.500,42,15,20,"l")+o(84.500,52,4,"s")+p("M84.500 15l1.600 3.600l3.800.4l-2.900 2.600l.9 3.800l-3.400-2l-3.400 2l.9-3.800l-2.900-2.600l3.800-.4Z","p"),
CA:()=>p("M26 80L30 40H34L38 80Z","i")+p("M24 36h16l-3 7h-10Z","p")+b(31,12,2,24,"i")+b(29.500,26,5,5,"i")+b(8,58,11,22,"s")+b(42,62,9,18,"s")+b(10,62,7,2,"w")+b(10,68,7,2,"w")+p("M70 78V66q-8 2-13 1l2-4l-10-9l3-2l-2-7l7 1l2-3l7 7l-2-14l5 3l4-7l4 7l5-3l-2 14l7-7l2 3l7-1l-2 7l3 2l-10 9l2 4q-5 1-13-1v12Z","p"),
FR:()=>p("M20 80Q32 58 35 16h3Q41 58 53 80H45Q43 68 36.500 68Q30 68 28 80Z","i")+b(30,44,13,3,"s")+b(26,60,21,3,"s")+b(36,10,1.200,8,"i")+p("M34.500 48h4l2 10h-8Z","w")+b(60,46,34,34,"s")+b(58,42,38,5,"s")+a(71,56,12,24)+b(63,54,5,8,"r")+b(86,54,5,8,"r"),
AU:()=>p("M6 76h62v4H6Z","s")+p("M8 76Q10 52 30 42Q30 62 22 76Z","r")+p("M22 76Q24 46 46 34Q46 60 36 76Z","p")+p("M36 76Q40 52 60 42Q60 62 50 76Z","r")+p("M50 76Q54 62 67 57Q67 68 62 76Z","p")+ln("M58 42Q76 20 96 42","i",3)+ln("M52 50H97M64 50V36M72 50V32M80 50V32M88 50V36","i",1.800)+p("M72 80q2-8 8-9q2-8 9-7l3-4l1 6l-3 3q1 7-6 11Z","l"),
HU:()=>b(8,58,60,22,"s")+hd(38,50,10,"p")+b(28,48,20,10,"s")+sp(38,42,5,20,"p")+ar(7,i=>sp(12+i*8.700,58,4,i%2?8:12,"p"))+ar(7,i=>a(11+i*8.300,64,4,12))+b(74,46,8,34,"i")+a(76,54,4,10)+b(72,43,12,4,"i")+ln("M58 78Q72 66 78 46Q84 66 97 72M58 79H97","i",2)};
return M})();
const emb=(c,s=56)=>`<svg class="em" width="${s}" height="${s}" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="49" fill="var(--emb)"/><g clip-path="url(#emc)"><path d="M0 79.500H100V100H0Z" fill="url(#sLeaf)"/><path d="M0 88q12-5 25 0t25 0t25 0t25 0V100H0Z" fill="url(#sInd)"/>${EM[c]?EM[c]():""}</g><circle cx="50" cy="50" r="47" fill="none" stroke="var(--pomT)" stroke-width="2.400" stroke-dasharray="5 3"/></svg>`;

window.HN={palak,flower,optP,emb,FULL,has:c=>!!EM[c]};
})();
