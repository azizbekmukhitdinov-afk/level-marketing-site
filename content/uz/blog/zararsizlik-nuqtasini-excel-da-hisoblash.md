---
title: Zararsizlik nuqtasini Excel da hisoblash: formula, jadval
description: Zararsizlik nuqtasini Excel da hisoblash: doimiy va o‘zgaruvchan xarajat, formula, so‘mda to‘ldirilgan misol, Goal Seek, sezuvchanlik jadvali va xatolar.
date: 2026-12-27
slug: zararsizlik-nuqtasini-excel-da-hisoblash
type: article
tags: zararsizlik nuqtasi, Excel, tannarx, biznes-reja
key: zararsizlik-nuqtasini-excel-da-hisoblash
rubric: biznes
cohort: biz3
---

Zararsizlik nuqtasini Excel da hisoblash uchun uch katakka narx, birlik o‘zgaruvchan xarajati va oylik doimiy xarajatni yozasiz, so‘ng =B3/(B1-B2) formulasi bilan nechta mahsulot sotilsa zarar ham, foyda ham bo‘lmasligini topasiz. Tushum ko‘rinishi uchun donani narxga ko‘paytirasiz.

## Kerakli ma’lumotlar

Uchta raqam kifoya. Birinchisi — bir birlik narxi. Ikkinchisi — har birlik bilan birga o‘sadigan xarajat: xomashyo, qadoq, yetkazish, sotuv foizi, to‘lov tizimi ushlagani. Uchinchisi — sotuv bo‘lsa ham, bo‘lmasa ham to‘lanadigan doimiy xarajat: ijara, oklad, internet, dastur, amortizatsiya. Toifalash mantig‘i [Doimiy va o‘zgaruvchan xarajatlar nima: farqi va misol](/blog/doimiy-va-ozgaruvchan-xarajatlar-nima/) maqolasida, umumiy tushuncha esa [Zararsizlik nuqtasi: dona va so‘mda hisoblash, reklama byudjeti](/blog/zararsizlik-nuqtasi/) sahifasida.

## Excel da jadval

Shartli misol: kichik kofe nuqtasi, bir stakan narxi 20 000 so‘m.

| Katak | Ko‘rsatkich | Qiymat | Formula |
|---|---|---|---|
| B1 | Narx | 20 000 | qo‘lda |
| B2 | O‘zgaruvchan xarajat (stakan) | 8 000 | qo‘lda |
| B3 | Doimiy xarajat (oy) | 24 000 000 | qo‘lda |
| B4 | Birlik marjasi | 12 000 | =B1-B2 |
| B5 | Zararsizlik, dona | 2 000 | =B3/B4 |
| B6 | Zararsizlik, tushum | 40 000 000 | =B5*B1 |
| B7 | Kunlik dona (30 kun) | 67 | =ROUNDUP(B5/30;0) |

Demak, oyda 2 000 stakan, ya’ni kuniga o‘rtacha 67 tadan kam sotilsa, zarar bo‘ladi. Marja manfiy yoki nol bo‘lsa (B4 ≤ 0), formula ma’nosiz: narx o‘zgaruvchan xarajatni qoplamayapti. Buni =IF(B4<=0;"Narx past";B3/B4) bilan tekshirib qo‘ying. Ajratgich sozlamaga qarab ; yoki , bo‘ladi.

## Kerakli foyda uchun sotuv

Faqat zararsizlik emas, egasi oyiga, masalan, 12 000 000 so‘m foyda xohlasin: dona = (doimiy + maqsad foyda) ÷ marja = (24 000 000 + 12 000 000) ÷ 12 000 = 3 000 stakan. Maqsad foydani B8 katakka yozing, natija: =(B3+B8)/B4.

## Goal Seek bilan teskari savol

Savol teskari bo‘lsin: 1 500 stakan sotsak, narx qancha bo‘lishi kerak? Foyda katagi B10 =(B1-B2)*B9-B3, bunda B9 — sotuv soni. «Data → What-If Analysis → Goal Seek» oynasida B10 ni 0 ga teng qilib, B1 ni o‘zgartiring. Excel narxni 24 000 so‘m qilib topadi. Bu vosita [Microsoft yordam sahifasida](https://support.microsoft.com/en-us/office/use-goal-seek-to-find-the-result-you-want-by-adjusting-an-input-value-320cb99e-f4a4-417f-b1c3-4f369d6e66c7) tushuntirilgan va bitta o‘zgaruvchi bilan ishlaydi.

## Level Marketing tajribasi: reklamani xarajat sifatida qo‘shing

Level Marketing — 25 dan ortiq mutaxassisli Toshkent marketing agentligi; Meta reklama kabinetlarida 600 ming dollardan ortiq byudjet boshqarganmiz. Reklama byudjetini zararsizlik jadvalida alohida ko‘rsatishni maslahat beramiz: doimiy qismi bo‘lsa B3 ga, sotuvga qarab o‘ssa B2 ga qo‘shiladi.

Masalan, ariza narxini bilsangiz, bitta sotuvga to‘g‘ri keladigan reklama xarajatini = ariza narxi ÷ arizadan sotuvga o‘tish ulushi deb hisoblang. Kabinetlarimizda o‘rtacha ariza narxi ta’limda $1,59, asbob-uskuna va elektronika do‘konlarida $0,39. O‘tish ulushi esa sizning o‘z ma’lumotingiz. Hisobni birga ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Yana bir amaliy qadam: jadvaldagi B3 ga reklama uchun oylik minimal summani alohida qatorda yozing, shunda uni o‘chirish yoki oshirish zararsizlik chegarasini qanchaga siljitishini darhol ko‘rasiz. Natijani har oyda fakt bilan solishtiring va ariza soni, sotuv soni hamda o‘rtacha marjani bir qatorga yozing.

## Sezuvchanlik jadvali

Narx yoki doimiy xarajat o‘zgarsa nima bo‘lishini ko‘rsating:

| Narx | Marja | Zararsizlik, dona |
|---|---|---|
| 18 000 | 10 000 | 2 400 |
| 20 000 | 12 000 | 2 000 |
| 22 000 | 14 000 | 1 715 |

Narxni 10% tushirish sotuv talabini 20% oshirdi. Chegirma o‘ylayotgan bo‘lsangiz, avval [Chegirma foydaga qancha ta’sir qiladi: hisob va jadval](/blog/chegirma-foydaga-qancha-tasir-qiladi/) hisobini bajaring.

## Bir nechta mahsulot bo‘lsa

Har mahsulot marjasi har xil bo‘lsa, o‘rtacha vaznli marja oling: =SUMPRODUCT(marja ustuni; ulush ustuni). Ulushlar yig‘indisi 100% bo‘lsin. Sotuv tarkibi o‘zgarsa, nuqta ham o‘zgaradi, shuning uchun oyda bir marta yangilang.

## Tipik xatolar

Egasi maoshini doimiy xarajatga kiritmaslik; soliq va komissiyani unutish; sotilmagan tovarni o‘zgaruvchan xarajat deb hisoblash; bir martalik jihoz xaridini bitta oyga yozish.

## Reja sotuvga nisbatan xavfsizlik zaxirasi

Zararsizlik nuqtasi topilgach, undan qancha yuqorida ekaningizni hisoblang: (rejadagi sotuv − zararsizlik) ÷ rejadagi sotuv. Kofe nuqtasi oyiga 2 800 stakan sotishni rejalasa: (2 800 − 2 000) ÷ 2 800 ≈ 29%. Sotuv 29% tushsa ham zarar bo‘lmaydi. Bu ko‘rsatkich kichik bo‘lsa, mavsumiy pasayish biznesni zararga olib boradi.

Excel da B12 ga rejadagi sotuvni yozib, =(B12-B5)/B12 formulasini kiriting va foiz formatini bering.

## Ijara oshsa nima bo‘ladi

Doimiy xarajat 24 000 000 dan 30 000 000 so‘mga chiqsa, nuqta 30 000 000 ÷ 12 000 = 2 500 stakanga ko‘tariladi. Ya’ni ijara bo‘yicha muzokarada har 1 200 000 so‘m farq oyiga 100 stakanga teng. Shu tarzda har bir xarajatni «stakan»ga tarjima qilsangiz, qaror qabul qilish osonlashadi.

## Oylik yangilash

Har oy oxirida haqiqiy narx, tannarx va xarajatni kiriting. O‘zgaruvchan xarajat ulushi oshib ketsa, buning sababini qidiring: yetkazib beruvchi narxi, isrof yoki chegirma. Eski varaqni saqlang: qaysi oyda nuqta ko‘tarilgani ko‘rinadi.

## Jadvalni boshqalarga tushunarli qilish

Kiritiladigan kataklarni sariq rangga bo‘yang, formulalarni himoyalang va har bir qator yoniga o‘lchov birligini yozing: so‘m, dona, oy. Alohida katakka hisob sanasi va narx manbasini kiriting. Sherik yoki bank vakili jadvalni ochganda raqam qayerdan kelganini darhol ko‘rsin. Bitta faylda eski hisobni ustidan yozmang, yangi varaq oching.

## Savol-javob

### Doimiy xarajatga kredit to‘lovi kiradimi?

Foiz xarajat hisoblanadi; asosiy qarz foyda hisobida emas, pul oqimi rejasida ko‘rinadi.

### Zararsizlik nuqtasini qanchada yangilayman?

Narx, ijara yoki tannarx o‘zgarganda darhol, aks holda oyda bir.

### Xizmat ko‘rsatuvchi uchun dona nima?

Bitta buyurtma yoki ish soati; uning narxi va o‘zgaruvchan xarajatini oling.

## Xulosa

Uch raqam va bitta formula sizga eng past sotuv chegarasini beradi. Ustiga maqsad foyda va sezuvchanlik jadvalini qo‘shing — shunda qaror taxmin emas, hisob bo‘ladi.

## Shu mavzuda yana

- [Zararsizlik nuqtasi: dona va so‘mda hisoblash, reklama byudjeti](/blog/zararsizlik-nuqtasi/)
- [Doimiy va o‘zgaruvchan xarajatlar nima: farqi va misol](/blog/doimiy-va-ozgaruvchan-xarajatlar-nima/)
- [Chegirma foydaga qancha ta’sir qiladi: hisob va jadval](/blog/chegirma-foydaga-qancha-tasir-qiladi/)
