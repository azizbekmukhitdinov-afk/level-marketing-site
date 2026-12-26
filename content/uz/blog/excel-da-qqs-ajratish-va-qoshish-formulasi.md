---
title: Excel da QQS ajratish va qo‘shish formulasi
description: Excel da QQS ajratish va qo‘shish formulasi: 12% va 6% stavkalari, so‘mdagi misol, hisob-faktura jadvali, yaxlitlash va tez-tez uchraydigan xatolar.
date: 2026-12-27
slug: excel-da-qqs-ajratish-va-qoshish-formulasi
type: article
tags: excel, qqs, formulalar, soliq
key: excel-da-qqs-ajratish-va-qoshish-formulasi
rubric: biznes
cohort: biz3
---

Excel da QQS qo‘shish uchun =A2*1,12, summa ichidan QQSni ajratish uchun =A2*12/112 formulasi ishlatiladi, bu yerda A2 — summa, 12% — umumiy stavka. QQSsiz narxni topish uchun =A2/1,12 yoziladi. Stavkani alohida katakka qo‘ysangiz, o‘zgarish bo‘lsa faqat bitta raqamni almashtirasiz.

## Qaysi stavka olinadi

Soliq kodeksining 258-moddasiga ko‘ra umumiy stavka 12%, ayrim aylanmalar uchun 0% ([lex.uz](https://lex.uz/docs/4674902), 2026-yil dekabr holatiga). Bundan tashqari, 2026-yil 26-maydagi PF-100 umumiy ovqatlanish, savdo va xizmat sohasidagi ayrim tadbirkorlarga ixtiyoriy soddalashtirilgan tartibda 6% stavkani tanlash imkonini bergan ([hujjat matni](https://lex.uz/docs/8237115)). Bunda xaridlar bo‘yicha QQS hisobga olinmaydi. Sizga qaysi tartib tegishli ekanini buxgalter bilan tekshiring.

## Uchta asosiy formula

B1 katagiga stavkani yozing: 12%.

| Vazifa | Summa qayerda | Formula |
|---|---|---|
| QQS qo‘shish | A4 — QQSsiz narx | =A4*(1+$B$1) |
| QQS summasi (ustiga) | A4 — QQSsiz narx | =A4*$B$1 |
| QQSni ajratish | A4 — QQS bilan narx | =A4*$B$1/(1+$B$1) |
| QQSsiz narx | A4 — QQS bilan narx | =A4/(1+$B$1) |

Dollar belgisi ($B$1) formulani pastga tortganda stavka katagi «siljib ketmasligi» uchun kerak.

## So‘mda misol

Shartli misol: tovar QQSsiz 2 500 000 so‘m. QQS = 2 500 000 × 12% = 300 000, jami 2 800 000. Endi teskarisi: shartnomada «2 800 000 so‘m, QQS bilan» yozilgan. =2800000*12/112 → 300 000, QQSsiz qiymat 2 500 000.

Eng ko‘p uchraydigan xato — ichidagi QQSni 12% ga ko‘paytirib topish: 2 800 000 × 12% = 336 000, ya’ni 36 000 so‘m ortiqcha.

## Hisob-kitob jadvali

A8:E10 diapazonidagi shartli jadval (B1 = 12%):

| Nomi | Soni | Narx (QQSsiz) | Summa | QQS |
|---|---|---|---|---|
| Printer | 2 | 1 800 000 | =B8*C8 | =ROUND(D8*$B$1;2) |
| Qog‘oz | 20 | 55 000 | =B9*C9 | =ROUND(D9*$B$1;2) |
| Xizmat | 1 | 400 000 | =B10*C10 | =ROUND(D10*$B$1;2) |

Jami: =SUM(D8:D10) → 5 100 000, QQS: =SUM(E8:E10) → 612 000, to‘lovga 5 712 000 so‘m. Ingliz mintaqa sozlamasida ; o‘rniga vergul, 1,12 o‘rniga 1.12 yoziladi. Yaxlitlash usulini barcha hujjatda bir xil saqlang: [yaxlitlash funksiyalari](/blog/excel-da-yaxlitlash-funksiyalari/) haqida alohida maqola bor.

## Level Marketing tajribasi: narxni QQS bilanmi, QQSsizmi aytish

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis bor. Reklamada ko‘rsatilgan narx va hisobvaraqdagi summa bir xil tushunilmasa, mijoz oxirgi bosqichda qaytib ketishi mumkin. Shuning uchun e’londa va taklifda «QQS bilan» yoki «QQSsiz» degan izohni ochiq yozishni maslahat beramiz.

Bu ayniqsa B2B uchun muhim: reklama kabinetlarimiz bo‘yicha B2B va ishlab chiqarishda lid formasidagi bitta lid o‘rtacha 1,89 dollar. To‘lovli lidni narxdagi tushunmovchilik tufayli yo‘qotish achinarli. Menejerga bitta jadval bering, unda ikkala narx yonma-yon tursin va formula o‘zi hisoblasin.

Takliflaringizda narx qanday ko‘rsatilayotganini va arizalar qayerda to‘xtab qolayotganini birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

Bu ayniqsa ulgurji takliflarda sezilarli.

Narx izohi shablonning o‘zida yozib qo‘yilsa, menejer uni har safar eslab o‘tirmaydi.

## Turli stavkali qatorlar

Bitta hujjatda 12% li va soliqsiz tovar bo‘lsa, stavkani har qatorga alohida ustunda yozing: =D8*F8, bu yerda F8 — qator stavkasi. Stavka bo‘yicha jamlash uchun =SUMIFS(E8:E20;F8:F20;12%). Imtiyozli qatorni 0% emas, «QQSsiz» deb belgilash kerak bo‘lishi mumkin — ikkisi huquqiy jihatdan boshqa-boshqa holat, buni buxgalter aniqlaydi.

## Tekshirish ro‘yxati

- QQSsiz summa + QQS = jami (tiyinigacha).
- Stavka bitta katakda, formulalarda qo‘lda «0,12» yozilmagan.
- Yaxlitlash har qatorda yoki faqat jamida — bir xil qoida.
- Excel jadvali faqat hisoblash uchun: rasmiy [elektron hisob-faktura](/blog/elektron-hisob-faktura/) operator tizimida tuziladi.

## 6% lik soddalashtirilgan tartibda hisob

Agar korxonangiz PF-100 bo‘yicha 6% lik tartibni tanlagan bo‘lsa, formulalar o‘zgarmaydi, faqat B1 = 6%. Masalan, 1 060 000 so‘mlik (QQS bilan) chek uchun =1060000*6/106 → 60 000, soliqsiz qiymat 1 000 000. Bir xil savdo hajmida ikki tartibni solishtirish uchun shartli jadval tuzing:

| Ko‘rsatkich | Umumiy (12%) | Soddalashtirilgan (6%) |
|---|---|---|
| Sotuv (soliqsiz) | 100 000 000 | 100 000 000 |
| Hisoblangan QQS | 12 000 000 | 6 000 000 |
| Hisobga olinadigan xarid QQSi | xaridlarga bog‘liq | hisobga olinmaydi |
| Byudjetga | 12 000 000 − xarid QQSi | 6 000 000 |

Ta’minotchilardan QQS bilan katta hajmda xarid qilsangiz, umumiy tartib foydaliroq bo‘lib chiqishi mumkin. Misolda xarid QQSi 6 000 000 dan oshsa, 12% lik variantda byudjetga kamroq to‘lanadi. Bu faqat arifmetik taqqoslash: foyda solig‘i va boshqa shartlarni hisobga olib, buxgalter xulosa bersin.

## Faqat jami summa berilgan hujjat

Ta’minotchi bitta raqam yuborsa (masalan, 4 480 000 «QQS bilan»), C ustuniga =ROUND(A2*12/112;2) → 480 000, D ustuniga =A2-C2 → 4 000 000 yozing. Ayirish bilan topilgan qiymat jami bilan har doim tiyinigacha mos keladi, chunki yaxlitlash bir marta bajariladi.

## Choraklik yig‘ma

Sotuvlar ro‘yxatida sana bo‘lsa, chorak bo‘yicha QQSni =SUMIFS(E:E;A:A;">="&DATE(2026;10;1);A:A;"<="&DATE(2026;12;31)) bilan jamlang. Bu raqam buxgalter hisobi bilan solishtirish uchun nazorat ko‘rsatkichi xolos: rasmiy hisobot elektron hisob-fakturalar asosida tuziladi. Farq chiqsa, qaysi sotuvga hujjat rasmiylashtirilmaganini yoki qaysi sana noto‘g‘ri kiritilganini qidiring.

Formulalarni yangi faylga ko‘chirganda B1 katagi bo‘sh qolmaganini tekshiring, aks holda soliq nol chiqadi.

## Savol-javob

### 15% stavka bo‘yicha formulalar ishlaydimi?

Formulalar istalgan stavkada ishlaydi, chunki stavka B1 dan olinadi. Qaysi stavka amal qilishini lex.uz dan tekshiring.

### Nega natija 299 999,99 chiqadi?

Kompyuter kasr sonlarni yaqinlashtirib saqlaydi. =ROUND(…;2) bilan yaxlitlang.

### Aylanma solig‘idagi tadbirkor QQS qo‘shadimi?

QQS to‘lovchisi bo‘lmasa, odatda qo‘shmaydi va hujjatda «QQSsiz» deb yozadi. Maqomingizni soliq kabinetidan tekshiring.

### Chegirma bo‘lsa, QQS nimadan hisoblanadi?

Jadvalda avval chegirmali narxni hisoblang, keyin QQSni qo‘llang; hujjatdagi tartibni buxgalter tasdiqlasin.

## Xulosa

Qo‘shish — 1,12 ga ko‘paytirish, ajratish — 12/112. Stavkani bitta katakda saqlang va yaxlitlash qoidasini belgilang.

## Shu mavzuda yana

- [Excel da yaxlitlash funksiyalari: ROUND va boshqalar](/blog/excel-da-yaxlitlash-funksiyalari/)
- [Excel da hisob-faktura shakli tayyorlash: formulalar](/blog/excel-da-hisob-faktura-shakli-tayyorlash/)
- [Elektron hisob-faktura: kim beradi, muddat va namuna 2026](/blog/elektron-hisob-faktura/)
