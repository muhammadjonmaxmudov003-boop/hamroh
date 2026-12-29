# Hamroh: AI yordamchilar uchun qoidalar

Barcha AI vositalari (Claude, Codex, Antigravity) shu faylga amal qiladi.

## Loyiha
Oʻzbekiston yoshlariga chet elda oʻqishga, Work and Travel va konferensiyaga borishda yordam beradigan veb-ilova (PWA). Foydalanuvchilar 16 yoshdan yuqori.

## Tuzilma
- `index.html`: ilovaning oʻzi (HTML, CSS va JS bitta faylda)
- `data/bot.js`, `data/misol.js`: yordamchi botning bazasi va misol savollar
- `data/universities.txt`, `data/countries.json`: universitet va davlatlar roʻyxati
- `data/talablar.py`, `data/hamkorlik.py`: universitet talablari va hamkorliklar manbasi
- `sw.js`: oflayn kesh
- `tests/`: Playwright testlari

## Mahsulot qoidalari
- Ixcham, tushunarli, qulay; milliy va chiroyli dizayn.
- Uch til: oʻzbek, rus, ingliz. Har bir yangi matn uchala tilda yoziladi.
- Foydalanuvchidan kam soʻraladi, koʻp yoʻl koʻrsatiladi. Kiritilgan maʼlumot qayta soʻralmaydi.
- Faktlar uch darajada (29.12.2026, egasi qarori):
  - **Qattiq** (viza talabi, topshirish muddati, grant sharti, qabul talabi, toʻlov qilinadigan yoki ariza havolasi): faqat rasmiy sayt, manbasi koʻrsatiladi. Ishonch boʻlmasa, yozilmaydi.
  - **Oʻrtacha** (kontrakt, yotoqxona narxi): rasmiy saytdan tasdiqlanmasa ham qoʻyiladi, lekin “taxminiy, rasmiy sahifada tekshiring” yozuvi va rasmiy havola bilan.
  - **Erkin** (tavsif, tanlash sabablari, bitiruvchilar, reyting, talabalar fikri): istalgan ishonarli manba (Wikipedia, X, yangilik); manba koʻrsatiladi, fikr “talabalar fikri” deb alohida belgilanadi, matn oʻz soʻzimiz bilan.
- Toʻliq boʻlmagan maydon ilovani chiqarishga toʻsqinlik qilmaydi.

## Rollar
| Kim | Vazifasi | Kodga tegadimi |
|---|---|---|
| Claude | Kod yozadi va oʻzgartiradi | Ha, oʻz branch'ida |
| Codex | Branch'ni `origin/main` bilan solishtirib tekshiradi | Yoʻq: xatolarni jiddiyligi, fayl/qator va takrorlash qadami bilan yozadi |
| Gemini / Antigravity | Tadqiqot (rasmiy manbalar) va rasmlar | Yoʻq |
| ChatGPT | Dizayn boʻyicha maslahat | Yoʻq |

Rolni faqat ega oʻzgartiradi.

## Ish tartibi
1. Boshlashdan oldin: `git fetch`, soʻng yangi branch faqat eng oxirgi `origin/main` dan (`claude/...`, `codex/...`, `gemini/...`).
2. Bir vaqtda bitta yordamchi kod yozadi. `main` ga hali qoʻshilmagan, `index.html` ni oʻzgartirgan branch boʻlsa, ish boshlamasdan egadan soʻraladi.
3. Katta oʻzgarishdan oldin reja aytiladi va egasining tasdigʻi kutiladi.
4. `main` ga toʻgʻridan-toʻgʻri yozilmaydi. Qoʻshish faqat Pull Request orqali, testlar oʻtgach va egasining ruxsati bilan: `main` dagi oʻzgarish darhol foydalanuvchilarga yetib boradi.
5. `sw.js` dagi `V` versiyasi qoʻshish paytida, eng oxirgi `main` dagi raqamdan oshiriladi.
6. Topshirishda yoziladi: branch va commit, `main` dan farqi, qaysi test qanday natija berdi, nima tekshirilmadi.

## Kelishmovchilik boʻlsa
1. Avval dalil: xatoni takrorlash, test natijasi yoki rasmiy manba. Taxmin dalil emas.
2. Dalil hal qilmasa, ikki variant 2–3 qatordan yoziladi va **ega tanlaydi**. Yordamchilar bir-birining ishini oʻzicha qaytarmaydi.
3. Tanlov `docs/qarorlar.md` ga yoziladi. Yozilgan qaror egadan soʻramasdan oʻzgartirilmaydi.
4. Eganing eng oxirgi aytgani eski qoidadan ustun.

## Topshirishdan oldin
- `python tests/run.py` toʻliq oʻtishi kerak.
- Telefon (320–390 px) va noutbuk ekranida oʻzgargan joylar koʻzdan kechiriladi, konsolda xato boʻlmasligi kerak.
- Kartochka ochilganda yoki yakka qolganda yonida va tagida boʻsh katak qolmasin: koʻp ustunli toʻrga ochiladigan kartochka qoʻyilmaydi (`tests/tbosh.py` tekshiradi; yangi ekran qoʻshilsa, shu testga kiritiladi).

## Xavfsizlik
- Repozitoriyga parol, kalit va foydalanuvchilarning shaxsiy maʼlumotlari yozilmaydi.

## Testlar
`pip install playwright && playwright install chromium`, soʻng `python tests/run.py` (bittasini: `python tests/t419.py`).
Diqqat: koʻp testlar natijani chop etadi, lekin oʻzi tekshirmaydi (`assert` yoʻq). Yangi test har doim `assert` bilan yoziladi.
`t3.py`, `t4.py`, `t5.py` eski ekranlarga moʻljallangan va ishlamaydi; ular oʻtkazib yuboriladi.

## Tadqiqot (Antigravity / Gemini)
- Natija `docs/research/YYYY-MM-DD-mavzu.md` fayliga yoziladi. Tadqiqot vaqtida boshqa fayllar oʻzgartirilmaydi.
- Fayl qisqa boʻladi (1–2 bet): avval xulosa, keyin faktlar.
- Har bir faktning yonida rasmiy sahifa havolasi va tekshirilgan sana turadi.
- Rasmiy manba topilmasa, "tasdiqlanmagan" deb belgilanadi; ilovaga kiritish “Mahsulot qoidalari”dagi uch daraja boʻyicha.
- Repozitoriy ommaviy boʻlishi mumkin: shaxsiy maʼlumot yozilmaydi.
