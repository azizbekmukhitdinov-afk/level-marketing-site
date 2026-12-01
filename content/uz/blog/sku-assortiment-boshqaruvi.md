---
title: SKU va assortiment boshqaruvi: ABC/XYZ tahlil va o‘lik zaxira
description: SKU va assortimentni boshqarish: ABC/XYZ tahlil misol bilan, o‘lik zaxirani topish, SKU nomlash tizimi, o‘lcham va rang variantlari, tovarni qachon olib tashlash.
date: 2026-12-01
slug: sku-assortiment-boshqaruvi
type: article
tags: SKU, assortiment, ABC tahlil, o‘lik zaxira, onlayn do‘kon
key: sku-assortiment-boshqaruvi
rubric: biznes
---

Assortiment kengaygan sari do‘kon egasi ko‘proq pulni omborga “muzlatadi”, lekin foyda har doim ham o‘smaydi. Odatda foydaning katta qismini bir nechta tovar beradi, qolganlari esa joy, pul va menejerlar vaqtini egallaydi. SKU (stock keeping unit — zaxira birligi) bo‘yicha tartib bu muammoni ko‘rinadigan qiladi. Quyida — ABC/XYZ tahlil, o‘lik zaxira, SKU nomlash va tovarni qachon olib tashlash qoidalari.

## SKU nima va nima uchun u “tovar” emas

SKU — omborda alohida hisobga olinadigan har bir variant. Bitta futbolka modeli uch rangda va to‘rt o‘lchamda bo‘lsa, bu bitta tovar, lekin 12 ta SKU. Bu farq muhim, chunki:

- Zaxira SKU darajasida tugaydi: M o‘lcham tugashi mumkin, XL esa yotib qoladi.
- Foyda SKU darajasida farq qiladi: bir rang yaxshi sotiladi, boshqasi chegirma bilan ham sotilmaydi.
- Reklama va katalog feed’i ham SKU bo‘yicha ishlaydi.

Shuning uchun tahlilni “model” emas, SKU darajasida qiling, xulosani esa model darajasida chiqaring.

## SKU nomlash tizimi

Tartibsiz nomlar (“futbolka qora yangi”, “futbolka-qora-2”) hisobotni buzadi va omborda xatolarga olib keladi. Oddiy qoidalar:

- **Bir xil tuzilma:** kategoriya — model — rang — o‘lcham. Masalan, FUT-BAZ-QORA-M.
- **Faqat lotin harflari, raqamlar va chiziqcha.** Bo‘sh joy va maxsus belgilar Excel va integratsiyalarda muammo beradi.
- **Ma’no o‘zgarmaydi.** Bir marta berilgan kod boshqa tovarga qayta berilmaydi, hatto eskisi sotuvdan chiqsa ham.
- **Qisqa, lekin o‘qiladigan.** Menejer kodga qarab tovarni tanib olishi kerak.
- **Barkod yoki marketpleys ID alohida maydonda.** Ichki SKU va tashqi kodlarni aralashtirmang.

Bitta jadvalda har SKU uchun quyidagilar bo‘lsin: kod, nom, model, rang, o‘lcham, tannarx, narx, joriy qoldiq, oxirgi sotuv sanasi. Bu keyingi tahlillar uchun asos.

## ABC tahlil: foydani kim beradi

ABC tahlil tovarlarni hissasi bo‘yicha uch guruhga ajratadi. Daromad emas, yalpi foyda bo‘yicha qilish yaxshiroq: arzon marjali tovar katta daromad ko‘rsatishi mumkin, lekin kam foyda beradi. Marja hisobini adashtirmaslik uchun [Marja va ustama: farqi, formulalar va hisoblash jadvali](/blog/marja-va-ustama/) maqolasiga qarang.

Tartib:

1. Har SKU bo‘yicha davr (masalan, 3 oy) uchun yalpi foydani hisoblang.
2. Kamayish tartibida saralang.
3. Jamlangan ulushni hisoblang.
4. Odatda qo‘llanadigan chegaralar: A — jamlangan foydaning 80% gacha, B — 80–95%, C — qolgan 5%.

Shartli misol — 10 SKU, uch oylik yalpi foyda (mln so‘m):

| SKU | Yalpi foyda | Ulush | Jamlangan ulush | Guruh |
|---|---|---|---|---|
| SKU-01 | 32 | 32% | 32% | A |
| SKU-02 | 22 | 22% | 54% | A |
| SKU-03 | 14 | 14% | 68% | A |
| SKU-04 | 12 | 12% | 80% | A |
| SKU-05 | 7 | 7% | 87% | B |
| SKU-06 | 5 | 5% | 92% | B |
| SKU-07 | 3 | 3% | 95% | B |
| SKU-08 | 2 | 2% | 97% | C |
| SKU-09 | 2 | 2% | 99% | C |
| SKU-10 | 1 | 1% | 100% | C |

Xulosa: 10 tadan 4 ta SKU foydaning 80% ini beradi. A guruhi hech qachon tugamasligi, eng yaxshi fotolarga, reklamaga va kanalda yuqori o‘rinlarga ega bo‘lishi kerak. C guruhi — qayta ko‘rib chiqish nomzodlari, lekin darhol o‘chirish emas (pastda qoidalar bor).

## XYZ tahlil: savdo qanchalik barqaror

ABC “qancha foyda” deydi, XYZ esa “qanchalik oldindan aytib bo‘ladi” deydi. Har SKU uchun oylik savdoning o‘zgaruvchanlik koeffitsiyentini hisoblang: standart og‘ish / o‘rtacha × 100%. Ko‘p qo‘llanadigan chegaralar: X — 10% gacha (barqaror), Y — 10–25%, Z — 25% dan yuqori (tartibsiz yoki mavsumiy).

Shartli misol, 6 oylik savdo (dona):

- SKU-01: 100, 110, 90, 105, 95, 100 → o‘rtacha 100, og‘ish taxminan 6,5 → koeffitsiyent ~7%, **X**.
- SKU-08: 20, 80, 10, 60, 5, 45 → o‘rtacha ~37, og‘ish taxminan 27 → koeffitsiyent ~74%, **Z**.

Google Sheets’da bu ikki formula bilan hisoblanadi: STDEV.P va AVERAGE.

## ABC va XYZ birga: harakatlar matritsasi

| Guruh | X (barqaror) | Y (o‘zgaruvchan) | Z (tartibsiz) |
|---|---|---|---|
| A | Doimiy zaxira, avtomatik qayta buyurtma | Xavfsizlik zaxirasini kattaroq saqlang | Mavsumga qarab rejalang, sababini o‘rganing |
| B | Standart zaxira | Oylik ko‘rib chiqish | Kichik partiyalar bilan ishlang |
| C | Minimal zaxira | Buyurtma asosida yoki kam miqdorda | Olib tashlash nomzodi |

AX tovarlar — do‘konning “umurtqasi”, ular tugashi eng qimmat xato. CZ tovarlar esa pulni muzlatadi va menejer vaqtini oladi.

## O‘lik zaxira: qanday topish va qancha turadi

O‘lik zaxira — ma’lum muddat davomida sotilmagan tovar. Muddatni o‘zingiz belgilang: tez aylanadigan tovarlar uchun 60 kun, sekin kategoriyalar uchun 120–180 kun. Har oy “oxirgi sotuv sanasi” ustuni bo‘yicha filtr qiling.

Shartli misol: omborda 300 dona tovar, tannarxi 80 000 so‘m dan. Bu 24 000 000 so‘m muzlatilgan pul. Agar shu pulni A guruhidagi tovarga sarflaganingizda va u oyiga bir marta aylanib 35% marja bersa, oyiga ~8 400 000 so‘m yalpi foyda bo‘lishi mumkin edi. O‘lik zaxiraning haqiqiy narxi — aynan shu yo‘qotilgan imkoniyat, ustiga ombor joyi va tovarning eskirishi.

O‘lik zaxira bilan nima qilish mumkin:

- **To‘plamga qo‘shish:** A tovar bilan birga sovg‘a yoki arzon qo‘shimcha sifatida.
- **Cheklangan aksiya:** qisqa muddatli taklif, marjani oldindan hisoblab — qanday o‘tkazish haqida [Flesh-savdo: onlayn do‘konda qisqa muddatli aksiya qoidalari](/blog/flesh-savdo/).
- **Boshqa kanal:** marketpleys, ulgurji xaridor, outlet.
- **Hisobdan chiqarish:** agar boshqa variantlar marjasi saqlash xarajatidan past bo‘lsa.

Eng muhimi — nima uchun o‘lik zaxira paydo bo‘lganini yozib qo‘ying: noto‘g‘ri o‘lcham to‘plami, yomon foto, yuqori narx yoki trend o‘tib ketdi. Keyingi xarid shu xulosaga asoslansin.

## O‘lcham va rang variantlari

Variantlar talabni qondiradi, lekin zaxirani bo‘ladi. Har bir yangi rang zaxira hajmini ko‘paytiradi va “bitta o‘lcham tugadi” xavfini oshiradi. Amaliy qoidalar:

- Yangi model uchun avval 2–3 asosiy rang va eng ko‘p sotiladigan o‘lchamlarni oling, keyin savdo ma’lumotlariga qarab kengaytiring.
- O‘lchamlar bo‘yicha buyurtma nisbatini o‘tgan savdodan oling, “har biridan teng” emas.
- Sotilmayotgan variantni modeldan alohida baholang: model A guruhida bo‘lishi, lekin bitta rangi C bo‘lishi mumkin.
- Saytda va katalogda variantlarni bitta kartochkada ko‘rsating — SEO va reklama uchun ham qulay. Batafsil: [Onlayn do‘kon SEO: kategoriya, tovar sahifasi va filtrlar](/blog/onlayn-dokon-seo/).

## Tovarni qachon olib tashlash kerak

C guruhidagi tovarni avtomatik o‘chirish xato bo‘lishi mumkin. Avval quyidagi savollarga javob bering:

| Savol | Agar “ha” bo‘lsa |
|---|---|
| Tovar boshqa tovarlar bilan birga xarid qilinadimi? | Qoldiring — u o‘rtacha chekni oshiradi |
| Tovar yangimi (3 oydan kam)? | Yana bir davr kuting, foto va tavsifni tekshiring |
| Tovar mavsumiymi? | Mavsum bo‘yicha baholang, yillik emas |
| Tovar reklama yoki katalogda “kirish eshigi”mi? | Yangi mijozlarni olib kelishini tekshiring |
| Yuqoridagilarning hech biri emas va 2 davr ketma-ket C/Z? | Qayta buyurtma bermang, qoldiqni soting |

Har chorakda shu jadvalni o‘tkazing va qarorni yozib qo‘ying. Assortimentni qisqartirish ko‘pincha foydani kamaytirmaydi, balki pulni A tovarlarga bo‘shatadi va ombor, foto, kontent ishini soddalashtiradi.

Haftalik savdo raqamlarini bu tahlil bilan bog‘lash uchun [Onlayn do‘kon analitikasi: asosiy metrikalar va haftalik dashbord](/blog/onlayn-dokon-analitikasi/) maqolasidagi dashborddan foydalaning. Katalog reklamasini esa A va B tovarlarga qarating: [Meta katalog reklamasi: feed, mahsulot to‘plamlari va retargeting](/blog/katalog-reklamasi/).

## Savol-javob

### ABC tahlilni qanchalik tez-tez qilish kerak?

Ko‘pchilik do‘konlar uchun chorakda bir marta yetarli. Tez o‘zgaruvchan assortiment (moda, trend tovarlar) bo‘lsa — oyiga bir marta. Davr juda qisqa bo‘lsa, natija tasodifiy chiqadi.

### Daromad bo‘yicha emas, nima uchun foyda bo‘yicha?

Chunki ikki tovar bir xil daromad berishi, lekin biri ikki baravar ko‘p foyda keltirishi mumkin. Pul va ombor joyi foyda bergan tovarga ketishi kerak.

### Nechta SKU optimal?

Universal raqam yo‘q. Yo‘naltiruvchi qoida: har bir SKU’ni yetarli zaxirada ushlab tura olasizmi, uning uchun sifatli foto va tavsif bormi va menejerlar uni bilishadimi. Agar yo‘q bo‘lsa, assortiment boshqaruv imkoniyatingizdan katta.

### Tahlil uchun maxsus dastur kerakmi?

Boshlash uchun Google Sheets yetarli: SKU ro‘yxati, oylik savdo va tannarx. Ombor dasturi yoki CRM eksporti jarayonni tezlashtiradi, lekin mantiq bir xil.

## Xulosa

Assortiment boshqaruvi — muntazam ish: SKU’larni tartibli nomlash, chorakda ABC/XYZ tahlil, o‘lik zaxirani oyma-oy topish va tovarni olib tashlash bo‘yicha aniq qoidalar. Natijada pul foyda beradigan tovarlarga ishlaydi, reklama esa eng yaxshi sotiladigan pozitsiyalarga qaratiladi. Agar reklama va kontentni assortimentingizdagi A tovarlarga qanday yo‘naltirishni birga ko‘rib chiqmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Marja va ustama: farqi, formulalar va hisoblash jadvali](/blog/marja-va-ustama/)
- [Meta katalog reklamasi: feed, mahsulot to‘plamlari va retargeting](/blog/katalog-reklamasi/)
- [Onlayn do‘kon SEO: kategoriya, tovar sahifasi va filtrlar](/blog/onlayn-dokon-seo/)
