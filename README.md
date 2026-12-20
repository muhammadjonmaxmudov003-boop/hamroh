# Hamroh — chet elda o‘qish uchun yo‘ldosh ilova (sinov versiyasi)

Hamroh — O‘zbekiston yoshlariga chet elda o‘qishga topshirish, viza, hujjatlar, grantlar va kelgandan keyingi hayotda yordam beradigan ilova.

## Imkoniyatlar
- **3 til** — oʻzbek, rus va ingliz tillari (birinchi ekranda va Profilda almashtiriladi).
- **Yo‘lim** — bosqichma-bosqich yo‘riqnoma (Italiya uchun to‘liq, 12 davlat uchun qisqa).
- **Arizalar** — bir nechta universitetga ariza, holatlarni kuzatish, muddatlar, universitet xatini tahlil qilish.
- **Universitetlar** — QS TOP 1000 (QS 2027), THE 2027 va ARWU 2026 reytinglari bilan.
- **Grantlar** — 17 ta dastur: El-yurt umidi, GKS, KOICA, DAAD, FLEX, Fulbright, Chevening, Erasmus Mundus, Stipendium Hungaricum, Türkiye Bursları, CSC, MEXT, MAECI, Invest Your Talent, DSU, Eiffel, Rossiya kvotasi.
- **Yordamchi, Hujjatlar, Hamjamiyat, Hamkorlik** bo‘limlari.

## Ilovani ochish va o‘rnatish
**https://muhammadjonmaxmudov003-boop.github.io/hamroh/** — havolani telefonda oching:
- **Android (Chrome):** «O‘rnatish» tugmasi yoki ⋮ menyusidan «Ilovani o‘rnatish».
- **iPhone (Safari):** «Ulashish» → «Bosh ekranga qo‘shish».
- **Kompyuter (Chrome/Edge):** manzil qatoridagi o‘rnatish belgisi.

Yangilanishlar avtomatik keladi — qayta o‘rnatish shart emas. O‘rnatilgan ilova internetsiz ham ochiladi.

## Ishga tushirish (dasturchilar uchun)
Ilova bitta fayldan iborat: `index.html` ni brauzerda oching. Ma’lumotlar faqat brauzerning o‘zida (localStorage) saqlanadi.

## Tuzilma
- `index.html` — ilovaning o‘zi
- `data/universities.txt` — `QS o‘rni~nomi~davlat indeksi~shahar~THE~ARWU~QS slug`
- `data/countries.json` — davlatlar ro‘yxati (o‘zbekcha nom, ISO kod)
- `tests/` — Playwright testlari (`pip install playwright && playwright install chromium`, so‘ng `python tests/t4.py`)

## Eslatma
Grant muddatlari va shartlari har yili o‘zgaradi — rasmiy saytlardan tekshiring. QS va THE ma’lumotlarini ommaviy mahsulotda ishlatishdan oldin ularning ruxsatini olish tavsiya etiladi.

Hamkorlik: +998 99 706 77 66 · Telegram @robotic_s
