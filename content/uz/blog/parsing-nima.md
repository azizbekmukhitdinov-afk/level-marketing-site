---
title: Parsing nima: ma’lumot yig‘ish usuli, misol va qoidalar
description: Parsing nima: sayt yoki fayldan kerakli ma’lumotni dastur bilan avtomatik ajratib olish. Turlari, narx monitoringi misoli, qonuniy chegaralar va reja.
date: 2026-12-25
slug: parsing-nima
type: article
tags: parsing, ma’lumot yig‘ish, narx monitoringi, avtomatlashtirish
key: parsing-nima
rubric: biznes
cohort: biz
---

Parsing — bu veb-sahifa, fayl yoki boshqa manbadagi ma’lumotni dastur yordamida avtomatik o‘qib, kerakli qismini ajratib, tartibli ko‘rinishga keltirish. Masalan, yuzlab mahsulot nomi va narxini jadvalga yozish. Inglizchada veb-sahifalar uchun “web scraping” so‘zi ham ishlatiladi.

## Parsing qanday ishlaydi

Jarayon to‘rt qadamdan iborat: sahifani yuklash, HTML tuzilmasidan kerakli elementni topish, qiymatni tozalash va saqlash. Masalan, dastur mahsulot kartochkasidagi nom va narx teglarini topadi, “so‘m” belgisini olib tashlaydi va raqamni jadvalga yozadi. Ayrim saytlar ma’lumotni JavaScript orqali keyinroq yuklaydi, unda dastur brauzerni boshqarishi kerak bo‘ladi.

## Parsing turlari

| Turi | Manba | Misol vazifa |
|---|---|---|
| Veb-parsing | sayt sahifalari | narx va mavjudlik monitoringi |
| Fayl parsingi | CSV, Excel, PDF | hisobotlarni birlashtirish |
| API orqali olish | rasmiy interfeys | buyurtma va statistika |
| Matn tahlili | xabar va izohlar | savollarni mavzuga ajratish |

API — eng toza yo‘l: ma’lumot egasi o‘zi ruxsat bergan formatda beradi. Imkon bo‘lsa, avval shundan foydalaning.

## Misol: narx monitoringi (shartli)

Toshkentdagi asbob-uskuna do‘koni 200 ta tovarni kuzatmoqchi, deylik. Dastur haftada bir marta ochiq sahifadan narxni yozib, jadvalga sana bilan qo‘shadi. Menejer 5 foizdan katta o‘zgarishlarni ko‘radi va narxni o‘zi qaror qiladi. Qo‘lda bir tovarga 1 daqiqa ketsa, 200 ta tovar haftasiga 3 soatdan ortiq; yiliga taxminan 170 soat vaqt tejaladi. Bu shartli hisob.

## Qonuniy va axloqiy chegaralar

Ochiq ma’lumot ham qoidasiz olinmaydi. Saytning foydalanish shartlari va `robots.txt` faylini o‘qing, serverga ortiqcha yuk bermang, parol ortidagi yoki shaxsiy ma’lumotni ruxsatsiz yig‘mang. Shaxsiy ma’lumotlar [qonun](https://lex.uz/docs/-4396419) bilan himoyalangan. Mualliflik huquqi bilan himoyalangan matn va rasmni ko‘chirib joylashtirish ham boshqa masala.

## Natijani tozalash va tekshirish

Yig‘ilgan jadval darrov ishlatishga tayyor bo‘lmaydi. Bir xil mahsulot turli nom bilan yozilishi, narx valyutada kelishi yoki bo‘sh katak qolishi mumkin. Shu sababli nomlarni yagona ko‘rinishga keltiring, valyuta va birlikni alohida ustunga yozing, takrorlarni o‘chiring va tasodifiy 20 qatorni manba bilan solishtiring. Har qatorga manba havolasi va sana qo‘shsangiz, xato chiqqanda tezda topasiz. Noto‘g‘ri ma’lumot asosida narxni o‘zgartirish to‘g‘ri ma’lumotsiz qolishdan ham zararli bo‘lishi mumkin.

## Level Marketing tajribasi: ma’lumot qarorga aylanishi kerak

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, jamoada 25 dan ortiq mutaxassis bor. O‘zimizning 3 000 ga yaqin reklama videomizni yozib chiqib, boshlanishi ushlab turishi va lid narxini solishtirganmiz — qoidalarimiz shu tahlildan chiqqan. Saboq: ma’lumot yig‘ishning o‘zi yetarli emas, avval qaysi qaror uchun kerakligini yozish kerak.

Maslahat: parsing boshlashdan oldin “bu jadvalni kim, qachon ko‘radi va nimani o‘zgartiradi?” degan savolga javob bering. Javob bo‘lmasa, avtomatlashtirish keraksiz fayllar yig‘adi. Reklama ma’lumotlaringizni tahlil qilishni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Kuzatuv raqamlarini bir xil davr bilan solishtiring va bayram yoki aksiya haftalarini alohida belgilang, aks holda tasodifiy o‘zgarishni tendensiya deb o‘ylaysiz.

Bir marta yaxshi qurilgan sodda jadval ko‘pincha murakkab tizimdan foydaliroq bo‘ladi.

## Qanday vositalar bilan qilinadi

Dasturlashsiz: tayyor xizmatlar, jadval formulalari yoki brauzer kengaytmasi. Dastur bilan: Python va uning kutubxonalari ko‘p ishlatiladi. Katta hajmda bulutli vositalar ham bor, masalan [Apify](/blog/apify-biznes-uchun/). AI yordamida skript yozish haqida: [parsing uchun neyroset](/blog/parsing-uchun-neyroset/).

## Ko‘p uchraydigan muammolar

Sayt dizayni o‘zgarsa, parser sinadi. Juda tez so‘rov yuborilsa, sayt bloklashi mumkin. Takroriy va bo‘sh qiymatlar hisobotni buzadi. Shuning uchun natijani tekshiruvchi oddiy qoida qo‘ying: narx nol bo‘lsa yoki keskin o‘zgarsa, ogohlantirsin.

## Ishni boshlash rejasi

1. Savol va ko‘rsatkichni yozing.
2. API yoki rasmiy eksport bor-yo‘qligini tekshiring.
3. Shartlar va ruxsatni o‘qing.
4. 10 ta yozuvda sinang va qo‘lda solishtiring.
5. Jadvalga sana va manba qo‘shing.
6. Haftada bir xatolarni ko‘rib chiqing.

## Qachon parsing kerak emas

Ma’lumot oyiga bir marta o‘zgarsa va 20 ta qatordan oshmasa, qo‘lda nusxalash arzonroq. Ega rasmiy hisobot yoki eksport bersa, parser yozish ortiqcha. Ma’lumot sirli yoki shaxsiy bo‘lsa, uni avtomatik yig‘ish xavfni oshiradi. Shu uch holatda vaqtingizni jarayonni yaxshilashga sarflang: qaysi qaror uchun raqam kerakligini yozib, uni eng sodda yo‘l bilan oling. Keyin hajm o‘ssa, avtomatlashtirishga qayting.

## Hisobotni qanday ko‘rsatish

Jadval qancha katta bo‘lsa, shuncha kam o‘qiladi. Rahbar uchun bitta sahifalik xulosa tayyorlang: qaysi narx o‘zgardi, qaysi tovar tugadi va qanday harakat taklif qilinadi. Qolgan ma’lumotni alohida varaqda qoldiring. Shunda ma’lumot qaror uchun ishlaydi.

## Xavfsiz saqlash

Yig‘ilgan fayllarda nima bo‘lishidan qat’i nazar, kirish huquqini cheklang. Jadvalni umumiy havola bilan tarqatmang, eskisini belgilangan muddatdan keyin o‘chiring va zaxira nusxa saqlang. Agar fayl ichiga tasodifan telefon raqami yoki ism tushib qolsa, uni darhol olib tashlang va skriptni shunday sozlang.

Shunda keraksiz xavf ham kamayadi.

Yig‘ilgan ma’lumotni jadvalda ishlash: [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/).

O‘z saytingiz tashrifchilari bo‘yicha ma’lumot: [Sayt tashrifchilari auditoriyasi: sahifa, hodisa va vaqt](/blog/sayt-tashrifchilari-auditoriyasi/).

## Savol-javob

### Parsing qonuniymi?

Manba, ma’lumot turi va foydalanishga bog‘liq. Shartlarni o‘qing, shubhada huquqshunosdan so‘rang.

### Parser yozish uchun dasturlash shartmi?

Oddiy vazifada yo‘q, murakkabida kerak.

### API bilan parsing farqi?

API rasmiy eshik, parsing esa sahifadan o‘qish.

### Nega parser to‘satdan ishlamay qoladi?

Ko‘pincha sayt tuzilmasi o‘zgargani uchun.

## Xulosa

Parsing — takroriy ma’lumot yig‘ishni avtomatlashtirish. Qoidalarni hurmat qiling, shaxsiy ma’lumotdan ehtiyot bo‘ling va har ma’lumotni qarorga bog‘lang. Reklama raqamlarini tartibga solishda yordam kerak bo‘lsa, bepul auditga yoziling.

## Shu mavzuda yana

- [Parsing uchun neyroset: qoidalar, skript va narx monitoringi](/blog/parsing-uchun-neyroset/)
- [Apify nima: narxi, Actor’lar va scraping qonuniymi (2026)](/blog/apify-biznes-uchun/)
- [Brauzer nima: qanday ishlaydi, turlari va xavfsizlik](/blog/brauzer-nima/)
