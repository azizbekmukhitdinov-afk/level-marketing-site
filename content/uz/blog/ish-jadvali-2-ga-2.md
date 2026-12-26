---
title: Ish jadvali 2 ga 2: taqvim, soatlar va oylik hisobi
description: Ish jadvali 2 ga 2: ikki kun ish, ikki kun dam tartibi, oylik smenalar va soatlar, 4 guruhli jadval namunasi, afzalliklari va qonun chegaralari.
date: 2026-12-26
slug: ish-jadvali-2-ga-2
type: article
tags: ish jadvali 2 ga 2, smena, xodimlar, mehnat kodeksi
key: ish-jadvali-2-ga-2
rubric: biznes
cohort: biz2
---

Ish jadvali 2 ga 2 — xodim ikki kun ketma-ket ishlaydi, keyin ikki kun dam oladi va sikl shunday takrorlanadi. 30 kunlik oyda bu odatda 14–16 smena degani. Smena 12 soatgacha bo‘lishi mumkin, shuning uchun bunday jadval do‘kon, kafe, qo‘riqlash va qabulxonalarda ko‘p qo‘llanadi.

## Jadval qanday ko‘rinadi

Bitta postni to‘liq yopish uchun ikki xodim yetarli: biri ishlaganda ikkinchisi dam oladi. Kun va tun smenalari bo‘lsa, to‘rtta guruh kerak bo‘ladi. 8 kunlik namuna (I — ish, D — dam):

| Xodim | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| A (kunduzgi) | I | I | D | D | I | I | D | D |
| B (kunduzgi) | D | D | I | I | D | D | I | I |

Hafta kunlari bilan sikl mos kelmaydi: dam olish kuni har hafta boshqa kunga tushadi, bu 2/2’ning asosiy xususiyati.

## Oyda nechta smena va soat chiqadi

Smena soni oydagi kunlar va sikl boshlanishiga bog‘liq. 12 soatlik smenada ikki tanaffus (har biri 30 daqiqa) bo‘lsa, ish vaqti 11 soat.

| Oydagi kunlar | Smena soni | Ish soati (11 soatdan) |
|---|---|---|
| 28 | 14 | 154 |
| 30 | 14–16 | 154–176 |
| 31 | 15–16 | 165–176 |

Bu raqamlarni rasmiy ishlab chiqarish taqvimidagi me’yor bilan solishtiring. Jamlangan hisobda hisob davri yakunida me’yordan oshgan soatlar ish vaqtidan tashqari ish hisoblanadi.

## Google Sheets’da jadval tuzish

Birinchi ish kunini A2 katagiga, sanalarni B1 dan boshlab yozing. Xodim qatorida formula:

> `=IF(MOD(B$1-$A2;4)<2;"I";"D")`

Ikkinchi xodim uchun A3 katagiga ikki kun keyingi sanani kiriting. Oylik smenalarni `=COUNTIF(B2:AF2;"I")` bilan sanaysiz. Jadval sozlamasiga qarab formuladagi ajratgich vergul bo‘lishi mumkin.

## Qonun chegaralari

Mehnat kodeksiga ko‘ra asosiy me’yor haftasiga 40 soat. 12 soatlik smenaga jamlangan ish vaqti hisobi kerak: hisob davri 12 oygacha, smena 12 soatgacha. Smenalar orasida dam 12 soatdan kam bo‘lmasligi, 8 soatdan uzun smenada ikki tanaffus berilishi, tungi soatlar (22:00–06:00) kamida 1,5 baravar to‘lanishi shart ([lex.uz](https://lex.uz/docs/6257288), 2026-yil dekabr holatiga). Qoidalar batafsil: [Smenali ish grafigi: do‘kon va restoran uchun qonun qoidalari](/blog/smenali-ish-grafigi/). O‘z holatingizni buxgalter yoki huquqshunos bilan tekshiring.

## Level Marketing tajribasi: jadval va ariza vaqti

Biz Toshkentdagi 3 yillik marketing agentlikmiz, 30 dan ortiq brend bilan ishlaganmiz. Reklama arizalari uchun 30 daqiqa ichida javob berishga amal qilamiz, CRM’imizdagi AI yordamchi esa qo‘ng‘iroqsiz qolgan arizalarni jamoaga eslatadi.

2/2 jadvalli biznesga maslahatimiz: xodim almashinuvi vaqtida arizalar kimga o‘tishini yozib qo‘ying. Masalan, smena topshirishda javobsiz xabarlar ro‘yxati bilan birga mas’ul ham topshirilsin, aks holda dam olish kunidagi mijoz unutiladi. Reklama soatlaringizni ham xodim bor vaqtga moslang. Arizalar qayerda yo‘qolayotganini ko‘rmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

Yana bir tekshiruv: oyiga bir marta har bir smenaga tushgan arizalar va javob berilgan vaqtni solishtiring. Qaysi smenada javob kechiksa, o‘sha yerda xodim yoki tartib yetishmayotgan bo‘lishi mumkin.

## Oylik qanday hisoblanadi

Oklad bo‘lsa, ko‘pincha oy davomida o‘zgarmaydi va farq hisob davri oxirida tenglashtiriladi. Soatbay to‘lovda hisob oddiy: **oylik = ishlangan soat × soatlik stavka + tungi va bayram qo‘shimchasi**.

Shartli misol: soatlik stavka 20 000 so‘m, 15 smena × 11 soat = 165 soat. Asosiy to‘lov 3 300 000 so‘m. Agar shundan 30 soat tungi bo‘lib, qo‘shimcha 50 foiz to‘lansa, yana 30 × 10 000 = 300 000 so‘m qo‘shiladi, jami 3 600 000 so‘m. Stavkalar faqat misol.

## Afzalliklari va kamchiliklari

| Afzalligi | Kamchiligi |
|---|---|
| Ketma-ket ikki dam kuni | 12 soatlik smena charchatadi |
| Har kuni ochiq ishlash mumkin | hisob va tabel murakkabroq |
| Kam yo‘l xarajati | dam olish kuni haftaga bog‘lanmaydi |
| Ikki xodim bilan post yopiladi | biri kasal bo‘lsa zaxira kerak |

Alternativalar: 5/2 (haftada 5 kun, 8 soatdan), ikki smenali qisqa jadval yoki aralash. Tayyor shakllar: [Ish jadvali namuna: smena va grafik shablonlari](/blog/ish-jadvali-namuna/).

## Ko‘p uchraydigan xatolar

- Kasal xodim o‘rniga ikkinchisini ketma-ket ikki smenaga chiqarish.
- Tanaffusni ish vaqtiga qo‘shib yoki umuman bermay qoldirish.
- Soatlarni tabelga yozmaslik.
- Hisob davri oxirida me’yorni solishtirmaslik.
- Jadvalni oldindan e’lon qilmaslik.

Soatlarni [Ish vaqti tabeli nima: to‘ldirish namunasi va qoidalar](/blog/ish-vaqti-tabeli-nima/) bo‘yicha yuriting.

## Kun va tun smenalari uchun 4 guruhli jadval

Obyekt tunu kun ishlasa, 12 soatdan ikki smena va to‘rt guruh kerak bo‘ladi. 8 kunlik shartli sikl (K — kunduz, T — tun, D — dam):

| Guruh | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| A | K | K | D | D | K | K | D | D |
| B | D | D | K | K | D | D | K | K |
| C | T | T | D | D | T | T | D | D |
| D | D | D | T | T | D | D | T | T |

Guruhlar oyma-oy kunduzdan tunga almashsa, adolatliroq bo‘ladi, lekin almashishda 12 soatlik dam olishni buzmang. Tungi ishga ayrim toifadagi xodimlarni jalb qilishda cheklovlar bor, shuning uchun huquqshunosdan so‘rang.

## Jadvalni joriy qilish qadamlari

1. Ish vaqti va zarur postlarni yozing.
2. Hisob davrini (oy yoki chorak) tanlang.
3. Tartibni ichki hujjatda rasmiylashtiring.
4. Xodimlarni jadval bilan oldindan tanishtiring.
5. Har oy tabel va haqiqiy soatlarni solishtiring.
6. Zaxira xodim yoki almashish qoidasini yozib qo‘ying.

## Kimga 2/2 mos kelmaydi

Ish soati faqat ofis vaqtida bo‘lsa, mijozlar asosan ertalab kelsa yoki ish kuchli diqqat talab qilsa, 12 soatlik smena xatolarni ko‘paytirishi mumkin. Bunda 5/2 yoki qisqa smenalar yaxshiroq. Qaror qabul qilishdan oldin mijoz oqimini soat bo‘yicha yozib chiqing va xodimlardan fikr so‘rang: jadval ularning uyqusi, yo‘li va oilasiga ham ta’sir qiladi.

## Savol-javob

### 2/2’da oyiga necha kun ishlanadi?

Odatda 14–16 kun, oy uzunligi va sikl boshlanishiga bog‘liq.

### Ta’til va bayramlar qanday?

Ta’til kodeks qoidalari bo‘yicha beriladi; bayramda ishlansa, kamida ikki baravar to‘lanadi yoki xodim xohishiga ko‘ra boshqa dam kuni berilib, kamida bir baravar haq to‘lanadi.

### 12 soatlik smenaga ruxsat bormi?

Faqat jamlangan hisob bo‘lsa va tanaffuslar berilsa.

### Zaxira xodim kerakmi?

Kasallik va ta’til uchun zaxira yoki boshqa postdan yordam rejasi tavsiya qilinadi.

## Xulosa

2 ga 2 jadval uzoq ish kuni va erkin dam kunlarini beradi, lekin tabel va me’yor nazorati talab qiladi. Jadvalni oldindan e’lon qiling va soatlarni solishtiring. Mijozlar oqimi va reklamani xodimlar jadvaliga moslash uchun [bepul auditga ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [Smenali ish grafigi: do‘kon va restoran uchun qonun qoidalari](/blog/smenali-ish-grafigi/)
- [Ish jadvali namuna: smena va grafik shablonlari](/blog/ish-jadvali-namuna/)
- [Ish vaqti tabeli nima: to‘ldirish namunasi va qoidalar](/blog/ish-vaqti-tabeli-nima/)
