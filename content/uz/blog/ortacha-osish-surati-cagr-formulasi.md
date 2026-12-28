---
title: CAGR formulasi: o‘rtacha yillik o‘sish sur’atini hisoblash
description: CAGR formulasi bilan o‘rtacha yillik o‘sish sur’atini hisoblang: so‘mdagi misol, oddiy o‘rtachadan farqi, Excel va Google Sheets funksiyalari.
date: 2026-12-27
slug: ortacha-osish-surati-cagr-formulasi
type: article
tags: CAGR, o‘sish sur’ati, moliyaviy tahlil, Excel
key: ortacha-osish-surati-cagr-formulasi
rubric: biznes
cohort: biz3
---

CAGR (Compound Annual Growth Rate) — ko‘rsatkich boshlang‘ich qiymatdan oxirgisiga har yili bir xil foiz bilan o‘sganda, shu foiz qancha bo‘lishini ko‘rsatadi. Formulasi: CAGR = (oxirgi qiymat ÷ boshlang‘ich qiymat) darajasi (1 ÷ yillar soni) − 1. U yillik tebranishlarni tekislab, ikki davrni solishtirishga imkon beradi.

## CAGR formulasi va uni o‘qish

**CAGR = (V_oxiri ÷ V_boshi)^(1/n) − 1**

Bunda n — oraliqlar soni, ya’ni yillar orasidagi davrlar. 2022 va 2026-yil qiymatlari olinsa, n = 4, 5 emas. Natijani 100 ga ko‘paytirib foizda ifodalang.

CAGR haqiqiy yillik o‘sishni emas, hisoblangan teng o‘sishni ko‘rsatadi. Yo‘l davomida nima bo‘lgani formulaga kirmaydi.

## Misol: tushum 4 yilda qanday o‘sdi

Shartli kompaniya tushumi.

| Yil | Tushum, so‘m | Yillik o‘sish |
|---|---|---|
| 2022 | 800 000 000 | — |
| 2023 | 1 000 000 000 | 25% |
| 2024 | 900 000 000 | −10% |
| 2025 | 1 260 000 000 | 40% |
| 2026 | 1 400 000 000 | 11,1% |

CAGR = (1 400 ÷ 800)^(1/4) − 1 = 1,75^0,25 − 1 = taxminan **15,0%**. Tekshiruv: 800 × 1,150⁴ ≈ 1 399 million so‘m.

## Oddiy o‘rtacha bilan farqi

Yillik foizlarning oddiy o‘rtachasi (25 − 10 + 40 + 11,1) ÷ 4 = 16,5%. Bu CAGR’dan yuqori, chunki oddiy o‘rtacha tebranishni hisobga olmaydi.

| Ko‘rsatkich | Qiymat | Nima uchun |
|---|---|---|
| Arifmetik o‘rtacha | 16,5% | har yil o‘sishining o‘rtachasi |
| CAGR | 15,0% | boshi va oxiri orasidagi teng o‘sish |

Eng oddiy sinov: 100 so‘m 50% tushib, keyin 50% o‘ssa, o‘rtacha 0% ko‘rinadi, lekin qo‘lda 75 so‘m qoladi.

## Excel va Google Sheets’da hisoblash

A ustunida yillar, B ustunida tushum bo‘lsin: B2 = 800 000 000, B6 = 1 400 000 000.

| | A | B |
|---|---|---|
| 2 | 2022 | 800000000 |
| 3 | 2023 | 1000000000 |
| 4 | 2024 | 900000000 |
| 5 | 2025 | 1260000000 |
| 6 | 2026 | 1400000000 |

Uch usul bir xil natija beradi:

- =(B6/B2)^(1/(A6-A2))-1
- =POWER(B6/B2; 1/4)-1
- =RRI(4; B2; B6)

RRI argumentlari: davrlar soni, hozirgi qiymat, kelajak qiymat ([Microsoft ma’lumoti](https://support.microsoft.com/en-us/excel/functions/rri-function)). Ajratuvchi belgi hudud sozlamasiga qarab ; yoki , bo‘ladi. Katakka foiz formatini bering.

## Level Marketing tajribasi: o‘sishni davrlar bo‘yicha ko‘rish

Level Marketing Toshkentda 3 yildan beri ishlayotgan marketing agentligi, 30 dan ortiq brend bizga ishonadi va 200 dan ortiq loyiha qildik. Reklamada bitta kuchli oy bo‘yicha xulosa chiqarish xavfli: bayram mavsumi yoki aksiya raqamni vaqtincha ko‘tarishi mumkin.

Oylik hisobotni mijozning ofisida shaxsan taqdim qilamiz va unda reja bilan fakt yonma-yon turadi. Maslahatimiz: uzoq davr bo‘yicha tushum o‘sishini CAGR bilan, reklama samarasini esa oyma-oy lid narxi va sotuvga aylanish bilan kuzating — bu ikkalasi bir-birining o‘rnini bosmaydi. Kabinetlarimizda Toshkent va viloyat auditoriyasida narx farqi ham bo‘ladi, shuning uchun hududlarni alohida yozing.

Ko‘rsatkichlaringizni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Kichik biznesga qo‘shimcha maslahat: yillik qator yonida shu yillarda nima o‘zgarganini bir gap bilan yozib qo‘ying — yangi filial, narx ko‘tarilishi, yangi reklama kanali. Aks holda raqam bor, sababi esa esdan chiqadi.

Agar yil noodatiy bo‘lsa, buni raqam yonida belgilab qo‘ying va keyingi davr rejasini unga qurmang.

## CAGR qayerda ishlatiladi va qayerda adashtiradi

Foydali joylari: tushum, mijozlar soni yoki aktivning ko‘p yillik o‘sishi, ikki filial yoki mahsulotni solishtirish, rejadagi o‘sishni baholash.

Adashtiradigan holatlar:

- boshlang‘ich yil g‘ayrioddiy past bo‘lsa, sur’at sun’iy yuqori chiqadi;
- boshlang‘ich qiymat nol yoki manfiy bo‘lsa, formula ishlamaydi;
- o‘rtada keskin tushish yashirinib qoladi;
- inflyatsiya hisobga olinmasa, so‘mdagi o‘sish haqiqiy o‘sishdan katta ko‘rinadi.

Shuning uchun CAGR yonida yillik qatorni ham ko‘rsating.

## Rejalashtirish: kelgusi qiymatni hisoblash

CAGR ma’lum bo‘lsa: V_n = V_boshi × (1 + CAGR)^n. Masalan, 1 400 000 000 so‘m tushum yiliga 15% o‘ssa, 3 yildan keyin 1 400 × 1,15³ ≈ 2 129 million so‘m. Bu bashorat emas, shartli hisob: o‘sish sur’ati saqlanishi kafolatlanmaydi.

Maqsaddan orqaga ham hisoblash mumkin: 3 yilda 2 800 million so‘mga yetish uchun (2 800 ÷ 1 400)^(1/3) − 1 ≈ 26% yillik o‘sish kerak.

## Misol: ikki yo‘nalishni solishtirish

Shartli kompaniyada ikki yo‘nalish bor. Do‘kon savdosi 3 yilda 500 000 000 so‘mdan 700 000 000 so‘mga, onlayn savdo esa 100 000 000 dan 250 000 000 so‘mga chiqdi.

| Yo‘nalish | Boshi | 3 yildan keyin | O‘sgan summa | CAGR |
|---|---|---|---|---|
| Do‘kon | 500 000 000 | 700 000 000 | 200 000 000 | 11,9% |
| Onlayn | 100 000 000 | 250 000 000 | 150 000 000 | 35,7% |

So‘m hisobida do‘kon ko‘proq qo‘shgan, sur’at bo‘yicha esa onlayn ancha tez. Qarorga ikkalasi ham kerak: kichik bazadagi yuqori foiz hali katta pul emas.

## Inflyatsiyani hisobga olish

Haqiqiy o‘sishni topish uchun: (1 + nominal CAGR) ÷ (1 + o‘rtacha inflyatsiya) − 1. Masalan, nominal 15% va shartli 9% inflyatsiyada 1,15 ÷ 1,09 − 1 ≈ 5,5%. Ayirish (15 − 9 = 6) taxminiy javob beradi, bo‘lish aniqroq. Haqiqiy inflyatsiya qiymatini rasmiy statistikadan oling, bu yerdagi 9% faqat misol.

Narx ko‘tarilishi hisobiga o‘sgan tushum sotilgan dona soni o‘sganini bildirmaydi. Shuning uchun imkon bo‘lsa, so‘m bilan birga sotuvlar soni bo‘yicha ham CAGR hisoblang.

## Hisoblashdan oldin tekshiruv ro‘yxati

- ikkala yil ham to‘liq 12 oymi;
- qiymatlar bir xil usulda hisoblanganmi (soliq bilan yoki soliqsiz);
- oraliqlar soni to‘g‘ri olinganmi;
- bir martalik yirik bitim natijani buzmayaptimi.

## Savol-javob

### CAGR va o‘sish foizi farqi nima?

O‘sish foizi ikki davrni solishtiradi, CAGR esa bir necha yilni bitta teng yillik sur’atga aylantiradi.

### Oylik ma’lumot uchun CAGR bo‘ladimi?

Ha, n ni oylar soni deb olsangiz, o‘rtacha oylik o‘sish chiqadi. Uni yillik deb atamang.

### Manfiy CAGR nima?

Ko‘rsatkich davr oxirida boshlang‘ichdan past bo‘lgan.

## Xulosa

CAGR uzoq davr o‘sishini bitta raqamga keltiradi. Uni yillik qator va inflyatsiya bilan birga o‘qing. Marketing qismini tahlil qilishda [bepul audit](/ariza/) bor.

## Shu mavzuda yana

- [Excel da o‘sish foizini hisoblash: formula va misol](/blog/excel-da-osish-foizini-hisoblash/)
- [Murakkab foiz formulasi: hisob, misol va oddiy foizdan farqi](/blog/murakkab-foiz-formulasi/)
- [Foiz hisoblash: formulalar, misollar va jadval](/blog/foiz-hisoblash/)
