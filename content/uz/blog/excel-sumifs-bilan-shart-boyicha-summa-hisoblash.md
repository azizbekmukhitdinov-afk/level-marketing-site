---
title: Excel SUMIFS: shart bo‘yicha summa hisoblash
description: SUMIFS bilan menejer, mahsulot va sana bo‘yicha savdoni hisoblash: sintaksis, savdo jadvali misoli, oy kesimidagi hisobot va xatolar.
date: 2026-12-27
slug: excel-sumifs-bilan-shart-boyicha-summa-hisoblash
type: article
tags: excel, sumifs, sotuv hisoboti, formulalar
key: excel-sumifs-bilan-shart-boyicha-summa-hisoblash
rubric: biznes
cohort: biz3
---

SUMIFS — bu bir yoki bir nechta shartga mos qatorlardagi sonlarni qo‘shadigan Excel funksiyasi: `=SUMIFS(yig'indi_diapazoni; shart_diapazoni1; shart1; …)`. Masalan, faqat bitta menejerning dekabrdagi naqd savdosini bir formulada chiqaradi. Ruscha interfeysda funksiya nomi tarjima qilingan. Filtr qo‘yib qo‘lda qo‘shishga hojat qolmaydi.

## SUMIFS sintaksisi

Birinchi argument har doim qo‘shiladigan sonlar ustuni, keyin “diapazon va shart” juftliklari keladi.

`=SUMIFS(D2:D7;B2:B7;"Aziza";C2:C7;"Stul")`

Juftliklar 127 tagacha bo‘lishi mumkin, barchasi bir vaqtda bajarilishi kerak (mantiqiy VA). Diapazonlar bir xil o‘lchamda bo‘lsin. SUMIF bilan farqi: SUMIF bitta shart oladi va yig‘indi diapazoni oxirida yoziladi. Rasmiy ta’rif [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/functions/sumifs-function).

## Savdo jadvali bo‘yicha misol

Shartli ma’lumot A1:D7 da turibdi.

| Sana (A) | Menejer (B) | Mahsulot (C) | Summa, so‘m (D) |
|---|---|---|---|
| 02.12.2026 | Aziza | Stul | 1 350 000 |
| 05.12.2026 | Bekzod | Stol | 2 400 000 |
| 09.12.2026 | Aziza | Stol | 1 200 000 |
| 14.12.2026 | Aziza | Stul | 900 000 |
| 21.12.2026 | Bekzod | Stul | 450 000 |
| 03.01.2027 | Aziza | Stul | 1 800 000 |

Aziza’ning barcha savdosi: `=SUMIFS(D2:D7;B2:B7;"Aziza")` — 5 250 000. Faqat stul: yuqoridagi formula — 4 050 000. Shartni katakdan olsangiz, hisobot moslashuvchan bo‘ladi: `=SUMIFS(D2:D7;B2:B7;F2)`.

## Sana oralig‘i va oy bo‘yicha hisoblash

Oy uchun ikki shart beriladi: boshlanish sanasidan katta yoki teng va keyingi oyning birinchi kunidan kichik. F1 da 01.12.2026 tursa:

`=SUMIFS(D2:D7;A2:A7;">="&F1;A2:A7;"<"&EDATE(F1;1))`

Natija: 6 300 000. Taqqoslash belgisi qo‘shtirnoqda, katak manzili esa `&` bilan ulanadi. `">=F1"` deb yozish — eng ko‘p uchraydigan xato. Ajratgich ruscha sozlamada `;`, inglizchada `,`.

## Hisobot jadvalini bir marta qurish

Menejerlar qatorlarga, oylar ustunlarga yoziladi va bitta formula butun jadvalga tortiladi. F ustunda ismlar, G1 dan boshlab oy boshlari bo‘lsa:

`=SUMIFS($D$2:$D$500;$B$2:$B$500;$F2;$A$2:$A$500;">="&G$1;$A$2:$A$500;"<"&EDATE(G$1;1))`

Dollar belgisining joyiga e’tibor bering: `$F2` ustunni, `G$1` qatorni mahkamlaydi.

## Level Marketing tajribasi: reklama xarajatini kesimlarga ajratish

Biz Toshkentdagi marketing agentlikmiz, Meta kabinetlarida $700 000 dan ortiq reklama byudjetini boshqarganmiz va oylik hisobotni mijoz ofisida shaxsan taqdim etamiz. Bunday uchrashuvda bitta jami raqam yetmaydi: xarajat va arizalar kanal, mahsulot va hudud bo‘yicha ajratilgan bo‘lishi kerak.

Hudud kesimi nega kerakligini raqam ko‘rsatadi. Reklama kabinetlarimiz bo‘yicha B2B va ishlab chiqarishda lid-forma arizasi o‘rtacha $1.89: viloyatlarda $1.33, Toshkentda $2.18. Ikki SUMIFS (xarajat va arizalar) bo‘linmasi har bir hudud uchun o‘z narxini beradi. Maslahatimiz: o‘rtacha narxlarni o‘rtachalamang, avval summalarni yig‘ib, keyin bo‘ling.

Mavzuga yaqin misol: [TEH ulgurji savdo keysi](/blog/keys-teh-elektr-asboblar/). Hisobotingizni ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Yana bir odat foydali: ma’lumot varag‘iga qo‘lda jami qator qo‘shmang. Jami satr diapazonga tushib qolsa, SUMIFS summani ikki marta hisoblashi mumkin.

Hisobotni har safar bir xil kunda yangilang.

Hisobotni kim tekshirishini ham belgilab qo‘ying.

## Maxsus shartlar

| Kerakli natija | Shart yozilishi |
|---|---|
| Stul bilan boshlanadigan mahsulotlar | `"Stul*"` |
| Aziza’dan boshqalar | `"<>Aziza"` |
| 1 mln so‘mdan katta cheklar | `">1000000"` |
| Bo‘sh bo‘lmagan kataklar | `"<>"` |

## Natija nol chiqsa

Avval summa ustuni matn emasligini tekshiring: chapga yopishgan raqamlar ko‘pincha matn bo‘ladi. Ismlardagi ortiqcha bo‘sh joyni TRIM bilan tozalang. Sanalar ham matn bo‘lishi mumkin — bunda oy sharti hech narsani topmaydi. Sinov uchun filtr qo‘yib, ko‘ringan summani formula natijasi bilan solishtiring. Ma’lumot kiritishda [ochiladigan ro‘yxat](/blog/excel-da-ochiladigan-royxat-yasash/) ismlarning bir xil yozilishini ta’minlaydi.

## Ulush va reja bajarilishi

Summani hisoblashdan keyingi savol: bu kattami yoki kichikmi? Menejer ulushi uchun `=SUMIFS(D2:D7;B2:B7;F2)/SUM(D2:D7)` yozib, katakni foiz formatiga o‘tkazing. Yuqoridagi misolda Aziza ulushi 5 250 000 / 8 100 000, ya’ni taxminan 65%.

Reja G2 da tursa, bajarilish `=SUMIFS(D2:D7;B2:B7;F2)/G2` bo‘ladi. Oylik reja uchun sana shartlarini ham qo‘shing, aks holda yil boshidan yig‘ilgan summa oylik rejaga bo‘linib, chiroyli, ammo noto‘g‘ri raqam chiqadi.

## O‘rtacha chek va sotuvlar soni

SUMIFS bilan bir xil shartlarda ishlaydigan ikki “qarindosh” bor. COUNTIFS qatorlar sonini, AVERAGEIFS esa o‘rtachani beradi:

| Ko‘rsatkich | Formula (Aziza) | Misol natijasi |
|---|---|---|
| Sotuv summasi | `=SUMIFS(D2:D7;B2:B7;"Aziza")` | 5 250 000 |
| Cheklar soni | `=COUNTIFS(B2:B7;"Aziza")` | 4 |
| O‘rtacha chek | `=AVERAGEIFS(D2:D7;B2:B7;"Aziza")` | 1 312 500 |

Uch ustunni yonma-yon qo‘ysangiz, summa nega kamayganini ko‘rasiz: cheklar soni tushganmi yoki har bir chek kichrayganmi. Ikkisiga chora boshqacha bo‘ladi.

## SUMIFS hisobotini nazorat qilish

Raqam ishonchli bo‘lishi uchun bitta tekshiruv katagi qo‘shing. Barcha menejerlar bo‘yicha yig‘indilar umumiy summaga teng bo‘lishi kerak: `=SUM(D2:D500)-SUM(G2:G10)`, bu yerda G ustunida SUMIFS natijalari turibdi. Natija nol bo‘lmasa, qaysidir savdo hech kimga tushmagan: ism bo‘sh, noto‘g‘ri yozilgan yoki ro‘yxatga yangi menejer qo‘shilgan.

Shartli misol: umumiy savdo 8 100 000, menejerlar bo‘yicha jami 7 650 000. Farq 450 000 — demak bitta chekda ism xato yozilgan. Filtrda o‘sha summani topib, ismni to‘g‘rilang.

Yana ikki odat foydali. Birinchisi, diapazonlarni Excel jadvaliga aylantiring: yangi savdo qo‘shilganda formula uni o‘zi qamrab oladi. Ikkinchisi, hisobot sanasini alohida katakda saqlang va oy tanlashni shu katakdan boshqaring, shunda har oy formulani qayta yozmaysiz.

## Hisobot tuzilishi bo‘yicha bir maslahat

Ma’lumot, shartlar va natijani uch alohida varaqda saqlang. Ma’lumot varag‘iga faqat yozuv qo‘shiladi, shartlar varag‘ida oy va menejer tanlanadi, natija varag‘ida esa faqat formulalar turadi. Shunda hisobotni buzmasdan yangi ma’lumot kiritish mumkin.

## Savol-javob

### SUMIFS “YOKI” shartini bajaradimi?

To‘g‘ridan-to‘g‘ri yo‘q. Ikki SUMIFS ni qo‘shing yoki `=SUM(SUMIFS(D2:D7;B2:B7;{"Aziza";"Bekzod"}))` ko‘rinishidan foydalaning.

### Boshqa varaqdan hisoblasa bo‘ladimi?

Ha: `Savdo!D2:D500` kabi varaq nomi bilan.

### Sonlarni emas, qatorlarni sanash kerakmi?

Unda COUNTIFS ishlatiladi.

### Pivot jadval yaxshiroqmi?

Tez ko‘rib chiqishga pivot qulay, doimiy shakldagi hisobotga SUMIFS.

## Xulosa

Toza sana va bir xil yozilgan nomlar bo‘lsa, SUMIFS butun savdo hisobotini o‘zi yangilaydi. Kanal bo‘yicha reklama qaytimini hisoblashda yordam kerak bo‘lsa, [bepul auditdan](/ariza/) boshlang.

## Shu mavzuda yana

- [Excel COUNTIF: takrorlanishni sanash va topish](/blog/excel-countif-bilan-takrorlanishni-sanash/)
- [Excel da IF funksiyasi: shartli hisoblash va misollar](/blog/excel-da-if-funksiyasi-bilan-shartli-hisoblash/)
- [Xarajatlar jadvali namuna: ustunlar va formulalar](/blog/xarajatlar-jadvali-namuna/)
