---
title: Oilaviy byudjet jadvali Excel da: namuna va formulalar
description: Oilaviy byudjet jadvali Excel da: toifalar, reja va fakt ustunlari, SUMIFS formulalari, so‘mda to‘ldirilgan oy, jamg‘arma maqsadi va oylik tahlil tartibi.
date: 2026-12-27
slug: oilaviy-byudjet-jadvali-excel-da
type: article
tags: oilaviy byudjet, Excel, jamg‘arma, xarajat
key: oilaviy-byudjet-jadvali-excel-da
rubric: biznes
cohort: biz3
---

Oilaviy byudjet jadvali Excel da ikki qismdan iborat: barcha kirim-chiqim yoziladigan jurnal va toifalar bo‘yicha reja-fakt hisoboti. Har xarajatni sana, toifa va summa bilan kiriting, oy boshida har toifaga reja qo‘ying, oy oxirida farqni ko‘ring va keyingi oy rejasini tuzating.

## Jadval tuzilishi

Birinchi varaq «Jurnal»: A — sana, B — kim, C — toifa, D — summa, E — izoh. Ikkinchi varaq «Reja»: A — toifa, B — reja, C — fakt, D — farq. Daromadlarni alohida blokda yozing.

Toifalar namunasi: oziq-ovqat, uy-joy va kommunal, transport, bolalar va ta’lim, sog‘liq, kiyim, qarz to‘lovlari, sovg‘a va to‘y, dam olish, jamg‘arma.

## Formulalar

«Reja» varag‘ida fakt: =SUMIFS(Jurnal!D:D; Jurnal!C:C; A2; Jurnal!A:A; ">="&$G$1; Jurnal!A:A; "<="&$G$2), bunda G1 va G2 oy boshi va oxiri. Farq: =B2-C2. Sarf foizi: =IF(B2=0;0;C2/B2). Funksiya tavsifi [Microsoft sahifasida](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b). Ajratgich sozlamaga qarab ; yoki , bo‘ladi. Sarf 100% dan oshsa, katakni qizil rangga bo‘yang (Conditional Formatting, =$C2>$B2).

## So‘mda to‘ldirilgan oy

Shartli misol, ikki kishi ishlaydigan oila: daromad 14 000 000 so‘m.

| Toifa | Reja | Fakt | Farq |
|---|---|---|---|
| Oziq-ovqat | 4 000 000 | 4 350 000 | −350 000 |
| Uy-joy va kommunal | 2 500 000 | 2 400 000 | 100 000 |
| Transport | 1 200 000 | 1 100 000 | 100 000 |
| Bolalar va ta’lim | 2 000 000 | 2 000 000 | 0 |
| Qarz to‘lovi | 1 500 000 | 1 500 000 | 0 |
| Boshqa | 1 300 000 | 1 650 000 | −350 000 |
| Jamg‘arma | 1 500 000 | 1 000 000 | 500 000 kam |
| Jami | 14 000 000 | 14 000 000 | 0 |

Bu yerda oziq-ovqat va «boshqa» rejadan 700 000 so‘mga oshib ketgani sababli jamg‘arma 500 000 ga kamaydi (qolgan 200 000 tejalgan toifalar hisobiga yopildi). Aynan shu farq keyingi oyning muhokama mavzusi.

## Level Marketing tajribasi: har bir toifaga bir savol

Level Marketing — 3 yildan beri ishlayotgan Toshkent marketing agentligi; ishimizda reja va faktni solishtiradigan strategiya va oy oxirida hisobot bor. Oilada ham shu usul qulay: oy oxirida har oshib ketgan toifaga bitta savol bering — reja noto‘g‘rimi yoki xarajat kutilmaganmi?

Agar biznesingiz bo‘lsa, oilaviy jadvalga faqat o‘zingizga olgan maoshni kiriting: [Shaxsiy va biznes pulini ajratish: 7 qadamli tartib](/blog/shaxsiy-va-biznes-pulini-ajratish/). Biznes reklama va sotuv qismini tahlil qilishda [bepul audit](/ariza/) yordam beradi.

Ishimizdagi oylik hisobot odatini uyga ko‘chiring: uyda ham shu ikki ustun eng ko‘p gap ochadi. Jadvalni hamma ko‘ra olsin, shunda muhokama ayblovga emas, raqamga tayanadi.

Biznes egasi uchun yana bir maslahat: reklama, tovar va ijara to‘lovlarini oilaviy jadvalga yozmang, ular biznes hisobida tursin. Uy jadvalida faqat oilaga kirgan va oiladan chiqqan pul bo‘lsa, rejani tuzish ancha osonlashadi.

## Oylik uchrashuv

Oy boshida 30 daqiqa: o‘tgan oy natijasi, keyingi oy katta xarajatlari (to‘y, maktab, ta’mirlash), jamg‘arma maqsadi. Har kimning shaxsiy «cho‘ntak puli» bo‘lsa, bahs kamayadi. Katta xaridlar uchun yig‘ish rejasi tuzing: 6 000 000 so‘mlik uskunani 6 oyda olish uchun oyiga 1 000 000 ajrating.

## Kutilmagan xarajat uchun zaxira

Maqsad — bir necha oylik majburiy xarajat. Avval bir oylik summani yig‘ing, keyin kattalashtiring. Qarz bo‘lsa, to‘lov muddatini jadvalga qo‘ying va kechiktirmang.

## Tipik xatolar

Faqat katta xaridlarni yozish; naqd xarajatlarni unutish; to‘y va bayram kabi mavsumiy xarajatlarni rejaga kiritmaslik; jadvalni oy oxirida xotiradan to‘ldirish; maqsadsiz «tejash».

## Yillik xarajatlarni oylarga bo‘lish

To‘y, maktabga tayyorgarlik, sug‘urta yoki ta’mirlash yilda bir-ikki marta keladi, lekin byudjetni buzadi. Ularni ro‘yxatga oling va 12 ga bo‘ling. Shartli misol: maktab 3 600 000, ta’mir 6 000 000, sovg‘a va bayramlar 2 400 000 — jami 12 000 000, ya’ni oyiga 1 000 000 so‘mni alohida ajratish kerak.

| Xarajat | Yiliga | Oyiga |
|---|---|---|
| Maktabga tayyorgarlik | 3 600 000 | 300 000 |
| Ta’mirlash | 6 000 000 | 500 000 |
| Sovg‘a va bayramlar | 2 400 000 | 200 000 |
| Jami | 12 000 000 | 1 000 000 |

Excel da =B2/12 formulasi yetadi, yig‘ilgan summani alohida ustunda kuzating: oy oxirida oldingi qoldiqqa 1 000 000 qo‘shiladi, sarf esa ayiriladi.

## Daromad o‘zgaruvchan bo‘lsa

Oila a’zosi mavsumiy yoki shartnoma asosida ishlasa, rejani oxirgi olti oyning eng past daromadiga quring. Ortiqcha tushgan pul avval zaxiraga, keyin qarzga, so‘ng istakka yo‘naltiriladi. Shunda kam oyda ham majburiy to‘lovlar yopiladi.

## Bolalar va qarilar

Katta yoshli ota-onaga yordam, bolalarning cho‘ntak puli kabi summalarni ham alohida toifa qiling. Ular yozilmasa, «boshqa» toifasi shishib ketadi va tahlil ma’nosini yo‘qotadi.

## Birinchi oydan keyin

Birinchi oy rejasi deyarli hech qachon aniq chiqmaydi. Uni xato emas, o‘lchov deb qabul qiling: toifa rejasini haqiqiy sarfga yaqinlashtiring va uchinchi oydan boshlab qisqartirishni boshlang.

## Jadvalni soddalashtirish

Toifalar juda ko‘p bo‘lsa, yozish zerikarli bo‘lib qoladi. 8–10 ta toifadan boshlang va faqat katta yoki o‘zgarib turadigan moddani ajrating. «Toifa» ustuniga Data Validation bilan ro‘yxat qo‘ying, shunda bir xil nom har xil yozilmaydi va SUMIFS to‘g‘ri ishlaydi. Har juma 10 daqiqa naqd cheklarni kiritish odati yetarli.

## Jadvalni kim yuritadi

Bitta mas’ul tayinlang, lekin har kim o‘z xarajatini o‘sha kuni aytsin yoki yozsin. Mas’ulni har chorakda almashtirish mumkin: shunda oiladagi hamma pul qayerga ketishini ko‘radi.

## Savol-javob

### Excel bo‘lmasa-chi?

Google Sheets da ham shu formulalar ishlaydi; telefonda yozib borish oson.

### Bank ko‘chirmasidan yuklasa bo‘ladimi?

Ko‘chirmani faylga yuklab olib, toifani qo‘lda qo‘shing. Bank ma’lumotlarini begona xizmatlarga bermang.

### Qancha vaqt ketadi?

Kuniga bir necha daqiqa va oy oxirida yarim soat.

## Xulosa

Toifalar, reja-fakt va oylik suhbat — oilaviy byudjetning asosi. Bu oy kamida bitta toifada rejani to‘g‘rilab ko‘ring.

## Shu mavzuda yana

- [Byudjet nima: turlari, formulasi va namuna](/blog/byudjet-nima/)
- [Byudjet uchun neyroset: toifalar, jadval formulasi va 8 ta prompt](/blog/byudjet-uchun-neyroset/)
- [Shaxsiy va biznes pulini ajratish: 7 qadamli tartib](/blog/shaxsiy-va-biznes-pulini-ajratish/)
