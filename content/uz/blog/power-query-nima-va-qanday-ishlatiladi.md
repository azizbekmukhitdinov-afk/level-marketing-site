---
title: Power Query nima va qanday ishlatiladi: Excel’da qo‘llanma
description: Power Query — Excel va Power BI ichidagi ma’lumot tozalash vositasi. To‘rt bosqich, savdo hisobotini birlashtirish misoli, xatolar va tekshiruv ro‘yxati.
date: 2026-12-26
slug: power-query-nima-va-qanday-ishlatiladi
type: article
tags: Power Query, Excel, ma’lumotlarni tozalash, Power BI
key: power-query-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Power Query — bu ma’lumotlarni turli manbalardan olib, tozalab va birlashtirib, jadvalga yuklaydigan Microsoft vositasi. Excel’da u «Get & Transform» nomi bilan ham ma’lum, Power BI’da ham bor. Asosiy foydasi: qadamlar bir marta saqlanadi va keyingi oyda «Yangilash» tugmasi bilan qaytariladi.

## Power Query nima ish qiladi

[Microsoft Learn ta’rifiga](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query) ko‘ra, Power Query ma’lumotni tayyorlash va o‘zgartirish mexanizmi: u yuzlab manbalarga ulanadi va 350 dan ortiq o‘zgartirish turini taklif etadi. Kod yozmasdan, tugmalar orqali ishlash mumkin. U ma’lumotni saqlaydigan baza emas: natija Excel, Power BI yoki boshqa xizmatga yuklanadi.

Muhim jihati: asl fayl o‘zgarmaydi. Tozalash faqat so‘rov qadamlarida bajariladi.

## Power Query qayerda mavjud

[Microsoft yordam sahifasiga](https://support.microsoft.com/en-us/excel/about-power-query-in-excel) ko‘ra, Power Query Excel for Microsoft 365, Excel 2016–2024 uchun tegishli va Windows, Mac hamda veb versiyasida mavjud. Versiyalar orasida ulanadigan manbalar farq qilishi mumkin. Excel o‘zi haqida: [Excel qanday ishlatiladi: formulalar, jadval va namuna](/blog/excel-qanday-ishlatiladi/).

## To‘rt bosqich

| Bosqich | Nima qilinadi | Misol |
|---|---|---|
| Ulanish | fayl, papka, sayt yoki bazani tanlash | 12 ta oylik savdo fayli |
| O‘zgartirish | ustun o‘chirish, turini o‘zgartirish, filtr | bo‘sh qatorlarni olib tashlash |
| Birlashtirish | jadvallarni qo‘shish yoki bog‘lash | narx ro‘yxatini savdoga ulash |
| Yuklash | natijani varaq yoki ma’lumot modeliga | xulosa jadvali uchun |

## Amaliy misol: uch filialning savdosi

Toshkentdagi uch filial har oy alohida Excel yuboradi. Ustunlar: sana, mahsulot, miqdor, summa.

1. Fayllarni bitta papkaga soling va ustun nomlarini bir xil qiling.
2. Excel’da «Data» bo‘limidan «Get Data» orqali papkadan ulaning.
3. «Combine» bilan fayllarni bitta jadvalga yig‘ing.
4. Sana ustuniga sana turi, summaga son turi bering.
5. Takror qatorlar va «Jami» degan qatorlarni olib tashlang.
6. Fayl nomidan «Filial» ustunini yarating.
7. «Close & Load» bilan natijani yuklang va xulosa jadvali tuzing.

Shartli natija:

| Filial | Sotuv soni | Summa |
|---|---|---|
| Chilonzor | 210 | 84 000 000 so‘m |
| Yunusobod | 180 | 90 000 000 so‘m |
| Sergeli | 140 | 49 000 000 so‘m |

Jami 530 sotuv va 223 000 000 so‘m, o‘rtacha chek ≈ 420 755 so‘m. Keyingi oyda yangi faylni papkaga tashlab, «Refresh All» bosasiz.

## Ko‘p uchraydigan xatolar

Ustun nomi bir harfga o‘zgarsa, qadam xato beradi. Summa matn sifatida kelsa, hisob chiqmaydi. «1.000» va «1,000» yozuvi mintaqa sozlamasiga qarab boshqacha o‘qiladi. Fayl joyi o‘zgarsa, manba yo‘lini yangilash kerak. Har so‘rovdan keyin qatorlar sonini va jami summani asl fayl bilan solishtiring.

## So‘rovni tartibli yuritish

Har so‘rovga mazmunli nom bering: «Savdo_tozalangan», «Narxlar». Keraksiz ustunlarni eng boshida olib tashlang, shunda fayl yengillashadi. Qiymatlarni qo‘lda tahrirlamang: tuzatish qo‘lda qilinsa, keyingi yangilashda yo‘qoladi. Manbadagi xatoni manbaning o‘zida yoki so‘rov qadamida tuzating. Faylni hamkasbga berganda unga qaysi papka kerakligini va qayerga yangi fayl qo‘yilishini bir varaqda yozib bering.

Katta jadvallarda natijani varaqqa emas, ma’lumot modeliga yuklash foydali: Excel sekinlashmaydi va xulosa jadvallari shu modeldan quriladi.

## Power Query yoki formulalar

Bir martalik kichik ish uchun formula tezroq. Har oy takrorlanadigan tozalash va bir nechta faylni yig‘ish uchun Power Query ustun. Diagramma va hisobot paneli uchun [Power BI Copilot nima: talablar, narx va 3 ta biznes vazifa](/blog/power-bi-copilot-biznes-uchun/) va [AI bilan dashboard yaratish: jadvaldan tayyor panelgacha](/blog/ai-bilan-dashboard-yaratish/) maqolalari yo‘nalish beradi.

## Level Marketing tajribasi: hisobot va haqiqiy raqam

Level Marketing — Toshkentdagi marketing agentlik, jamoada 25 dan ortiq mutaxassis bor va Meta kabinetlarimizda 600 000 dollardan ortiq reklama byudjeti boshqarilgan. Ishimizdagi 6 bosqichli jarayonda strategiya bosqichida reja va fakt taqqoslanadi, oylik hisobotni esa mijoz ofisida shaxsan taqdim etamiz. Reklama videolarimizning 3 000 ga yaqinini o‘rganib, hook rate, hold rate va lid narxini solishtirganmiz.

Ko‘pincha muammo ma’lumot yo‘qligida emas, uchta joyda uch xil yozilganida. Bir manba «insta», ikkinchisi «Instagram», uchinchisi «IG» deb yozsa, hisobot uni uch xil kanal deb o‘qiydi; Power Query’da «Replace Values» bilan bitta nomga keltirish kerak. Telefon raqamlarini ham bir formatga o‘tkazing.

Amaliy maslahat: reklama hisoboti, CRM va savdo faylini bitta kalit (sana, manba yoki telefon) orqali Power Query’da birlashtiring. Shunda arzon lid sotuvga aylanganmi yoki yo‘qmi ko‘rinadi. Maxfiy mijoz ma’lumotini umumiy papkada saqlamang. Hisobot tuzilmangizni birga ko‘rish uchun [bepul audit](/ariza/) so‘rang.

## Tekshirish ro‘yxati

- manba fayllarda ustun nomlari bir xil;
- har ustunga to‘g‘ri tur berilgan;
- jami summa asl fayl bilan teng;
- so‘rov qadamlari tushunarli nomlangan;
- fayl yo‘li barqaror, papka ko‘chirilmaydi;
- hisobotni boshqa xodim ham yangilay oladi.

Har qadamni qisqa nomlang va o‘zgartirishlar tarixini hujjatlashtiring: olti oydan keyin ham nima qilinganini tushunasiz.

## Birinchi haftada nimani mashq qilish kerak

Birinchi kuni bitta CSV faylni ulab, ustun turlarini to‘g‘rilang. Ikkinchi kuni bo‘sh va takror qatorlarni olib tashlashni sinang. Uchinchi kuni ikki jadvalni umumiy ustun, masalan mahsulot kodi bo‘yicha bog‘lang. To‘rtinchi kuni papkadan bir nechta faylni yig‘ing. Beshinchi kuni yangi fayl qo‘shib, «Refresh All» ishlashini tekshiring. Mashqni kompaniyaning nusxa qilingan, maxfiy bo‘lmagan ma’lumotida bajaring.

## Savol-javob

### Power Query bepulmi?
U Excel’ning bir qismi; alohida sotilmaydi, lekin Excel litsenziyasi kerak.

### Mac’da ishlaydimi?
Ha, Microsoft Excel for Mac’da ham mavjud deb yozadi, ammo ba’zi manbalar farq qilishi mumkin.

### Kod bilish shartmi?
Yo‘q. Kengroq imkoniyat uchun M tilidan foydalanish mumkin.

### Google Sheets fayllarini ulasa bo‘ladimi?
Faylni CSV yoki Excel formatida yuklab, papkaga qo‘yish eng oddiy yo‘l.

Tiqilib qolsangiz, so‘rov qadamlarini birma-bir bosing: jadval qanday o‘zgarganini ko‘rasiz va xato joyini topasiz. Hisobot ko‘p bog‘langan jadvallardan iborat bo‘lib, bir nechta bo‘lim ishlatsa, Power BI yoki ma’lumotlar bazasini ko‘rib chiqing.

## Xulosa

Power Query takroriy tozalash ishini bir marta sozlanadigan jarayonga aylantiradi. Avval bitta hisobotda sinang, natijani asl raqam bilan solishtiring va keyin kengaytiring.

## Shu mavzuda yana

- [Excel qanday ishlatiladi: formulalar, jadval va namuna](/blog/excel-qanday-ishlatiladi/)
- [Excel yoki Google Sheets farqi: biznesga qaysi biri](/blog/excel-yoki-google-sheets-farqi/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
