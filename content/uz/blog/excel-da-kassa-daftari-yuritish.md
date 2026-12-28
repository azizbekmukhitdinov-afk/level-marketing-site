---
title: Excel da kassa daftari yuritish: shablon va formulalar
description: Excel da kassa daftari yuritish: ustunlar tartibi, qoldiq va SUMIFS formulalari, so‘mda to‘ldirilgan misol, kunlik solishtirish va tipik xatolar ro‘yxati.
date: 2026-12-27
slug: excel-da-kassa-daftari-yuritish
type: article
tags: kassa daftari, Excel, naqd pul, kichik biznes
key: excel-da-kassa-daftari-yuritish
rubric: biznes
cohort: biz3
---

Excel da kassa daftari yuritish uchun har bir naqd pul harakatini alohida qatorga yozasiz: sana, hujjat raqami, izoh, toifa, kirim, chiqim va qoldiq. Qoldiq formulasi: oldingi qoldiq + kirim − chiqim. Kun oxirida jadvaldagi qoldiq kassadagi pul bilan solishtiriladi va farq sababi yoziladi.

## Kassa daftari nima uchun kerak

Kassa daftari pul qayerdan kelib, qayerga ketganini bir ko‘rinishda ko‘rsatadi. U egasiga uchta savolga javob beradi: bugun kassada qancha pul bo‘lishi kerak, qaysi xarajat o‘sib ketdi, qaysi pul shaxsiy ehtiyojga olingan. Bu boshqaruv jadvali: rasmiy kassa hujjatlari, onlayn kassa va chek berish talablarini almashtirmaydi. Qonuniy tartibni buxgalter bilan tekshiring; qo‘shimcha o‘qish uchun [Kassa intizomi nima: qoidalar, nazorat va kunlik shablon](/blog/kassa-intizomi-nima/) va [Onlayn kassa talablari: kim chek beradi va qanday xatolar bor](/blog/onlayn-kassa-talablari/).

## Ustunlar tartibi

Birinchi qatorga sarlavha, 2-qatordan yozuvlar:

| A: Sana | B: Hujjat № | C: Izoh | D: Toifa | E: Kirim | F: Chiqim | G: Qoldiq |
|---|---|---|---|---|---|---|
| 01.12 | — | Kun boshi qoldig‘i | Qoldiq | | | 1 500 000 |
| 01.12 | 001 | Chakana savdo | Savdo | 4 200 000 | | 5 700 000 |
| 01.12 | 002 | Yetkazib berish | Transport | | 180 000 | 5 520 000 |
| 01.12 | 003 | Qadoq sotib olindi | Material | | 320 000 | 5 200 000 |
| 01.12 | 004 | Bankka topshirildi | Inkassa | | 3 000 000 | 2 200 000 |

Bu shartli misol. Jadvalni «Insert → Table» (Ctrl+T) bilan rasmiy jadvalga aylantirsangiz, formula yangi qatorlarga o‘zi ko‘chadi.

## Formulalar

Boshlang‘ich qoldiqni G2 ga qo‘lda kiriting. G3 katakda: =G2+E3-F3 va pastga torting. Toifalar bo‘yicha oylik yig‘indi uchun alohida varaqda: =SUMIFS(Kassa!F:F; Kassa!D:D; "Transport"; Kassa!A:A; ">="&B1; Kassa!A:A; "<="&B2), bunda B1 va B2 da oy boshi va oxiri. Rus tilidagi Excel da funksiya nomi tarjima qilingan bo‘ladi, ajratgich kompyuter sozlamasiga qarab ; yoki , bo‘ladi. Funksiya tavsifi [Microsoft sahifasida](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b).

Toifa ustuniga erkin matn yozmaslik uchun «Data → Data Validation» orqali ro‘yxat qo‘ying: Savdo, Ijara, Ish haqi, Material, Transport, Soliq, Egasi oldi, Inkassa.

## Kunlik solishtirish

Kun oxirida kassadagi pulni sanang va uch qatorli akt yozing:

> Jadval bo‘yicha qoldiq: ______ so‘m
> Sanalgan naqd: ______ so‘m
> Farq va sababi: ______

Masalan, jadvalda 2 200 000, sanalgani 2 150 000 bo‘lsa, 50 000 so‘m farqning izohi yozilmaguncha kun yopilmaydi. Farqni «tuzatib» qo‘ymang, alohida qatorda ko‘rsating.

## Level Marketing tajribasi: reklama puli ham kassadan ko‘rinsin

Level Marketing — Toshkentdagi marketing agentligi; 30 dan ortiq brend bizga ishonadi va 700 ming dollardan ortiq reklama byudjetini boshqarganmiz. Reklama xarajatini kassa yoki bank jadvalida alohida toifa qiling: shunda u ijara yoki material bilan aralashmaydi. Shunday ustun bo‘lsa, arizalar soni bilan yonma-yon qo‘yib, bir ariza qanchaga tushganini hisoblash mumkin.

Solishtirish uchun: kabinetlarimizda lid-forma arizasi ta’limda o‘rtacha $1,59, mebelda $4,39. Bu reklama raqamlari, sotuv emas, shuning uchun o‘z hisobingizda ariza va sotuvni alohida yozing. Byudjetingizni birga ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Kunlik kassa jadvaliga «manba» ustunini qo‘shish ham foydali: mijoz reklama orqali kelganmi, tanish tavsiyasi bilanmi yoki ko‘chadan o‘zi kirganmi. Bir oydan keyin qaysi kanal pul keltirayotgani haqida taxmin emas, yozuv bo‘ladi. Sotuvchi bu ustunni to‘ldirishi uchun savolni chek berish paytiga qo‘ying.

## Tipik xatolar

- Kirim va chiqimni bitta ustunda «+» va «−» bilan yozish: filtr va yig‘indi adashadi.
- Egasi olgan pulni «xarajat» deb yozish: [Shaxsiy va biznes pulini ajratish: 7 qadamli tartib](/blog/shaxsiy-va-biznes-pulini-ajratish/) qoidalarini o‘qing.
- Qoldiq katagini qo‘lda yozish: formula buziladi.
- Kartadan tushgan to‘lovni naqd kassaga kiritish: karta va bank uchun alohida varaq oching.
- Chek va kvitansiyasiz chiqim: kamida qisqa izoh va rasm saqlang.

## Qachon jadval yetmay qoladi

Kuniga o‘nlab yozuv, bir nechta kassir yoki filial bo‘lsa, dasturiy kassa yoki hisob tizimi qulayroq: jadvalda yozuvni kim o‘zgartirganini kuzatish qiyin. Shuningdek pul oqimini oldindan rejalash uchun [To‘lov kalendari nima va qanday tuziladi: jadval namunasi](/blog/tolov-kalendari-nima-va-qanday-tuziladi/) usulini qo‘shing. Kassadagi pul yetmay qolishi sababini [Kassa uzilishi: foydali biznesda pul nega tugaydi](/blog/kassa-uzilishi/) maqolasi tushuntiradi.

## Oy yakuni hisoboti

Oy tugagach, toifalar bo‘yicha qisqa xulosa tuzing. Shartli misol:

| Toifa | Summa, so‘m |
|---|---|
| Oy boshi qoldig‘i | 1 500 000 |
| Savdo kirimi | 96 000 000 |
| Material | 41 000 000 |
| Transport | 4 500 000 |
| Egasi oldi | 12 000 000 |
| Bankka topshirildi | 37 000 000 |
| Oy oxiri qoldig‘i | 3 000 000 |

Tekshirish formulasi: oy boshi + kirim − barcha chiqimlar = oy oxiri. Bu yerda 1 500 000 + 96 000 000 − 94 500 000 = 3 000 000 so‘m. Tenglik chiqmasa, yozuv tushib qolgan yoki qoldiq qo‘lda o‘zgartirilgan.

«Egasi oldi» va «Bankka topshirildi» xarajat emas: foydani hisoblashda ularni alohida qoldiring, aks holda biznes zarar ko‘rgandek tuyuladi.

Oy yopilgach, varaqni himoyalang («Review → Protect Sheet»), shunda o‘tgan yozuvlar tasodifan o‘zgarmaydi. Xato topilsa, eski qatorni o‘chirmang, tuzatish qatorini qo‘shing va sababini izohga yozing.

## Birinchi hafta rejasi

Birinchi kuni faqat ustunlar va boshlang‘ich qoldiqni kiriting. Ikkinchi–uchinchi kuni kassir har operatsiyani shu zahoti yozishga odatlansin: kechqurun xotiradan to‘ldirilgan jadval deyarli doim farq beradi. To‘rtinchi kuni toifalar ro‘yxatini ko‘rib chiqing — «Boshqa» toifasi kattalashsa, undan yangi toifa ajrating. Hafta oxirida egasi jadvalni ochib uch narsani tekshiradi: farqlar izohlanganmi, hujjat raqamlari ketma-ketmi, bankka topshirilgan summa bank ko‘chirmasiga mos keladimi.

## Savol-javob

### Har kassir uchun alohida varaq kerakmi?

Bitta umumiy jadval va «Kassir» ustuni ko‘pincha yetadi; yig‘indini filtr bilan olasiz. Kassalar jismonan alohida bo‘lsa, varaqlarni ham ajrating.

### Jadvalni qaysi davrda yangi faylga o‘tkazaman?

Oylik varaq qulay: oy oxiridagi qoldiq keyingi oyning G2 katagiga yoziladi.

### Telefonda ham yuritsa bo‘ladimi?

Ha, Excel mobil ilovasi yoki Google Sheets bilan, lekin formulali ustunlarni tahrirlashdan himoyalang.

## Xulosa

Yetti ustun, bitta qoldiq formulasi va har kuni kassani sanash — kassa daftarining asosi shu. Birinchi hafta toifalarni kuzating, keraksizlarini birlashtiring.

## Shu mavzuda yana

- [Kassa intizomi nima: qoidalar, nazorat va kunlik shablon](/blog/kassa-intizomi-nima/)
- [Pul oqimi jadvalini tuzish: 2 usul, shablon va misol](/blog/pul-oqimi-jadvalini-tuzish/)
- [Excel da qarzdorlar hisobini yuritish: jadval va formula](/blog/excel-da-qarzdorlar-hisobini-yuritish/)
