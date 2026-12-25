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
- Faktlar (muddat, grant, viza, talab) faqat rasmiy saytdan tekshirib yoziladi, manbasi koʻrsatiladi. Ishonch boʻlmasa, yozilmaydi.

## Ish tartibi
- Katta oʻzgarishdan oldin reja aytiladi va egasining tasdigʻi kutiladi.
- `main` ga toʻgʻridan-toʻgʻri yozilmaydi: har bir ish alohida branch'da (`claude/...`, `codex/...`, `gemini/...`).
- Bir vaqtda faqat bitta yordamchi kod yozadi.
- `push` va `main` ga qoʻshish faqat egasining ruxsati bilan: `main` dagi oʻzgarish darhol foydalanuvchilarga yetib boradi.
- Ilova yangilanganda `sw.js` dagi `V` versiyasi oshiriladi.
- Topshirishdan oldin: telefon (320–390 px) va noutbuk ekranida hamma tugmalar tekshiriladi, konsolda xato boʻlmasligi kerak.

## Xavfsizlik
- Repozitoriyga parol, kalit va foydalanuvchilarning shaxsiy maʼlumotlari yozilmaydi.

## Testlar
`pip install playwright && playwright install chromium`, soʻng masalan `python tests/t419.py`.
Diqqat: ayrim testlarda `/home/claude/hamroh` manzili qattiq yozilgan, bu kompyuterda ular ishlashi uchun manzilni nisbiy qilish kerak.

## Tadqiqot (Antigravity / Gemini)
- Natija `docs/research/YYYY-MM-DD-mavzu.md` fayliga yoziladi. Tadqiqot vaqtida boshqa fayllar oʻzgartirilmaydi.
- Fayl qisqa boʻladi (1–2 bet): avval xulosa, keyin faktlar.
- Har bir faktning yonida rasmiy sahifa havolasi va tekshirilgan sana turadi.
- Rasmiy manba topilmasa, "tasdiqlanmagan" deb belgilanadi va ilovaga kiritilmaydi.
- Repozitoriy ommaviy boʻlishi mumkin: shaxsiy maʼlumot yozilmaydi.
