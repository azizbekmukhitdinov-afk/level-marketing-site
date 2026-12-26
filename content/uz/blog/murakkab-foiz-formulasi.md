---
title: Murakkab foiz formulasi: hisob, misol va oddiy foizdan farqi
description: Murakkab foiz formulasi: so‘mdagi tayyor misol, yillik va oylik kapitalizatsiya jadvali, 72 qoidasi, Excelda hisoblash va ko‘p uchraydigan xatolar.
date: 2026-12-27
slug: murakkab-foiz-formulasi
type: article
tags: murakkab foiz, kapitalizatsiya, moliyaviy hisob, Excel
key: murakkab-foiz-formulasi
rubric: biznes
cohort: biz3
---

Murakkab foiz — foiz har davrda dastlabki summaga emas, oldingi foizlar qo‘shilgan yangi qoldiqqa hisoblanadigan usul. Formulasi: S = P × (1 + r ÷ n) darajasi (n × t), bunda P — boshlang‘ich summa, r — yillik stavka, n — yiliga kapitalizatsiya soni, t — yillar. Shu sabab pul vaqt o‘tishi bilan tezlashib o‘sadi.

## Murakkab foiz formulasi va belgilari

**S = P × (1 + r / n)^(n × t)**

| Belgi | Ma’nosi | Misoldagi qiymat |
|---|---|---|
| S | muddat oxiridagi summa | topiladi |
| P | boshlang‘ich summa | 10 000 000 so‘m |
| r | yillik stavka (ulushda) | 0,20 |
| n | yiliga necha marta qo‘shiladi | 1 yoki 12 |
| t | yillar soni | 3 |

Faqat foizning o‘zini topish uchun S dan P ni ayiring. Quyidagi stavka va summalar shartli, bank taklifi emas.

## Misol: 10 million so‘m, yillik 20%, 3 yil

Yillik kapitalizatsiyada har yil oxirida foiz asosiy summaga qo‘shiladi.

| Yil | Yil boshida | Foiz (20%) | Yil oxirida |
|---|---|---|---|
| 1 | 10 000 000 | 2 000 000 | 12 000 000 |
| 2 | 12 000 000 | 2 400 000 | 14 400 000 |
| 3 | 14 400 000 | 2 880 000 | 17 280 000 |

Formula bilan: 10 000 000 × 1,2³ = 17 280 000 so‘m.

## Oddiy va murakkab foiz farqi

Oddiy foizda hisob har doim boshlang‘ich summadan olinadi: S = P × (1 + r × t).

| Muddat | Oddiy foiz | Murakkab (yillik) | Farq |
|---|---|---|---|
| 1 yil | 12 000 000 | 12 000 000 | 0 |
| 3 yil | 16 000 000 | 17 280 000 | 1 280 000 |
| 5 yil | 20 000 000 | 24 883 200 | 4 883 200 |

Birinchi yilda farq yo‘q, muddat uzaygan sari ortadi.

## Kapitalizatsiya chastotasi: yillik yoki oylik

n qancha katta bo‘lsa, natija shuncha yuqori, lekin farq cheksiz emas.

| Kapitalizatsiya | n | 1 yildan keyin 10 000 000 so‘m |
|---|---|---|
| Yillik | 1 | 12 000 000 |
| Choraklik | 4 | 12 155 063 |
| Oylik | 12 | 12 193 911 |

Oylik kapitalizatsiyadagi haqiqiy yillik daromad (samarali stavka) (1 + 0,20 ÷ 12)^12 − 1 = taxminan 21,94%. Bank takliflarini shu samarali stavka bo‘yicha solishtiring.

## Level Marketing tajribasi: uzoq muddatli hisob odati

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishonadi. Omonat va kredit bizning sohamiz emas, lekin biznes egalariga bir maslahatimiz bor: reklama natijasini ham bir oylik emas, davrlar bo‘yicha yonma-yon ko‘ring.

Ishimizda oylik hisobot mijozning ofisida shaxsan taqdim qilinadi, unda B nuqtasi A nuqtasiga solishtiriladi. Murakkab foizga o‘xshash mantiq shu yerda ham foydali: har oydagi kichik yaxshilanish (masalan, qo‘ng‘iroq tezligi yoki taklif matni) keyingi oyning bazasiga qo‘shiladi. Lekin bu kafolat emas — har bir o‘zgarishni raqam bilan tekshiring va reklama sarfini tushum bilan aralashtirmang.

Reklama hisobingizni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Hisobni yuritishda oddiy tartib yetadi: har oy bir xil kunda sarf, ariza, sotuv va tushumni yozing. Uch-to‘rt oylik qator paydo bo‘lgach, o‘sish tezlashyaptimi yoki joyida turibdimi, taxminsiz ko‘rinadi. Bitta yaxshi oy tendensiya emas, shuning uchun byudjetni keskin oshirishdan oldin kamida yana bir davrni kuzating.

## Excel va Google Sheets’da hisoblash

B1 ga summa, B2 ga stavka, B3 ga n, B4 ga yillarni yozing.

| | A | B |
|---|---|---|
| 1 | Summa | 10000000 |
| 2 | Yillik stavka | 20% |
| 3 | Yiliga marta | 12 |
| 4 | Yillar | 3 |

Formula: =B1*(1+B2/B3)^(B3*B4). Natija taxminan 18 131 000 so‘m. Shu qiymatni FV funksiyasi ham beradi: =FV(B2/B3; B3*B4; 0; -B1). Argumentlarni ajratuvchi belgi tizim sozlamasiga qarab ; yoki , bo‘ladi. Manfiy ishora pul sizdan chiqayotganini bildiradi.

## 72 qoidasi: pul necha yilda ikki baravar bo‘ladi

Tez mo‘ljal uchun 72 ni yillik stavka foiziga bo‘ling. 20% da 72 ÷ 20 = 3,6 yil. Aniq hisob: ln 2 ÷ ln 1,2 = taxminan 3,8 yil. Qoida taxminiy, qaror uchun to‘liq formuladan foydalaning.

## Qarz tomondan qarash

Murakkab foiz omonatda foyda, qarzda esa xavf. To‘lanmagan foiz qoldiqqa qo‘shilib ketsa, qarz tez o‘sadi. Kredit shartnomasida foiz qanday hisoblanishini, jarima va sug‘urta to‘lovlarini o‘qing. Annuitet va differensial to‘lov alohida mavzu — [kredit foizini hisoblash](/blog/kredit-foizini-hisoblash/) maqolasida ko‘ring.

Inflyatsiya ham muhim: nominal 20% olsangiz-u, narxlar shu davrda ko‘tarilsa, pulning xarid kuchi 20% ga o‘smaydi. Haqiqiy daromadni baholash uchun inflyatsiyani rasmiy manbadan oling va ayiring.

## Ko‘p uchraydigan xatolar

- stavkani 20 deb yozish (0,20 yoki 20% bo‘lishi kerak);
- oylik kapitalizatsiyada n ni unutish;
- soliq va komissiyalarni hisobga olmaslik;
- yillik stavkani oylik stavka bilan aralashtirish.

## Har oy pul qo‘shib borish: misol

Shartli reja: har oy oxirida 1 000 000 so‘m qo‘shiladi, yillik stavka 18%, oylik kapitalizatsiya, muddat 2 yil. Oylik stavka 0,18 ÷ 12 = 1,5%.

Formula: S = A × ((1 + i)^m − 1) ÷ i, bunda A — oylik to‘lov, i — oylik stavka, m — oylar soni. Hisob: 1 000 000 × (1,015²⁴ − 1) ÷ 0,015 ≈ 28 634 000 so‘m. Shundan o‘zingiz qo‘shgan pul 24 000 000, foiz taxminan 4 634 000 so‘m.

Sheets’da: =FV(1,5%; 24; -1000000). Kasr belgisi sozlamaga qarab vergul yoki nuqta bo‘ladi.

## Teskari hisob: maqsadga yetish uchun qancha kerak

Uch yildan keyin ma’lum summa kerak bo‘lsa, formulani teskari yozing: P = S ÷ (1 + r)^t. Masalan, 50 000 000 so‘m uchun yillik 20% da hozir 50 000 000 ÷ 1,728 ≈ 28 935 000 so‘m qo‘yish kerak. Stavka pastroq bo‘lsa, boshlang‘ich summa kattaroq chiqadi: 15% da 50 000 000 ÷ 1,520875 ≈ 32 876 000 so‘m.

Bu hisoblar stavka butun muddatda o‘zgarmaydi deb oladi. Amalda bank shartlari o‘zgarishi, muddatidan oldin yechishda foiz qayta hisoblanishi mumkin.

## Savol-javob

### Murakkab foiz qayerda ishlatiladi?

Kapitalizatsiyali omonatlar, investitsiyalar, qarz va tushum o‘sishi hisobida.

### Har oy pul qo‘shib borilsa-chi?

FV funksiyasining uchinchi argumentiga oylik qo‘shimchani manfiy son bilan yozing, n oylik bo‘lsin.

### Kapitalizatsiyasiz omonatda murakkab foiz bormi?

Yo‘q, foiz alohida to‘lansa va qayta qo‘yilmasa, hisob oddiy foizga teng.

## Xulosa

Formula to‘rtta kattalikni bog‘laydi: summa, stavka, chastota va muddat. Muddat eng kuchli omil. O‘z hisobingizni jadvalda yozib chiqing, shartlarni esa bank hujjatidan tekshiring. Reklama sarfi hisobiga yordam kerak bo‘lsa, [bepul audit](/ariza/) bor.

## Shu mavzuda yana

- [Foiz hisoblash: formulalar, misollar va jadval](/blog/foiz-hisoblash/)
- [Depozit nima: turlari, kafolat va foiz hisobi](/blog/depozit-nima/)
- [CAGR formulasi: o‘rtacha yillik o‘sish sur’atini hisoblash](/blog/ortacha-osish-surati-cagr-formulasi/)
