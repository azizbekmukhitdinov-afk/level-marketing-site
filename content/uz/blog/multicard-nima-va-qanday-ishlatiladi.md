---
title: Multicard nima va qanday ishlatiladi: to‘lov shlyuzi
description: Multicard nima va qanday ishlatiladi: to‘lov shlyuzi imkoniyatlari, invoys havolasi, kartani bog‘lash, sinov muhiti va ulanish rejasi.
date: 2026-12-26
slug: multicard-nima-va-qanday-ishlatiladi
type: article
tags: Multicard, to‘lov shlyuzi, integratsiya, API
key: multicard-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Multicard — bu sayt, ilova yoki CRM’ga onlayn to‘lov ulash uchun to‘lov shlyuzi (gateway). Bitta integratsiya orqali mijoz karta yoki to‘lov ilovasi bilan to‘laydi, sizning tizimingiz esa natija haqida avtomatik xabar oladi. U API orqali ishlaydi, shuning uchun dasturchi kerak.

## Multicard kimga kerak

U bir nechta to‘lov usulini bitta joyda yig‘moqchi bo‘lgan internet do‘kon, xizmat ilovasi va obuna sotuvchiga foydali. Faqat kassadagi QR kerak bo‘lsa, bu ortiqcha murakkab: [Payme Business](/blog/payme-business-nima-va-qanday-ishlatiladi/) yoki [Click Business](/blog/click-business-nima-va-qanday-ishlatiladi/) kabi to‘g‘ridan-to‘g‘ri kabinet tezroq ishga tushadi.

## Multicard imkoniyatlari: turlari

[Rasmiy hujjat](https://docs.multicard.uz/) bo‘yicha (2026-yil dekabr holatiga) asosiy funksiyalar:

| Funksiya | Nima qiladi | Biznes misoli |
|---|---|---|
| To‘lov sahifasi (invoys) | havola yaratib mijozni yo‘naltiradi | buyurtma to‘lovi |
| Kartani bog‘lash | Uzcard va Humo kartasini saqlaydi | takroriy xizmat |
| Holdlash | summani bloklab, keyin yechadi | ijara depoziti |
| Bo‘lib taqsimlash (split) | to‘lovni qabul qiluvchilarga ajratadi | marketpleys |
| Kartaga chiqim (payout) | depozitdan kartaga o‘tkazadi | kuryer yoki sotuvchi haqi |
| Qaytarish | to‘liq yoki qisman | tovar qaytishi |

Sahifada mijoz kartani kiritishi yoki Payme, Click, Uzum Bank, Anorbank, Oson, Alif, Xazna, Beepul, Trastpay ilovalaridan birida to‘lashi mumkin. Alohida tez to‘lov usuli ilovadagi QR orqali yechishni qo‘llaydi.

## To‘lov qanday o‘tadi

1. Saytingiz server tomonida token olib, invoys yaratadi.
2. Javobda to‘lov sahifasi havolasi (checkout_url) keladi.
3. Mijoz shu sahifada to‘laydi.
4. Multicard sizning serveringizga callback yuboradi.
5. Buyurtma holati «to‘landi» bo‘ladi; shubha bo‘lsa, holatni so‘rov bilan tekshirasiz.

Har bir holat o‘zgarishida webhook yuborishni ham sozlash mumkin. API kalitlarini brauzerga yoki ochiq repozitoriyga qo‘ymang.

## Level Marketing tajribasi: lid to‘lovga aylanguncha

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi va 30 dan ortiq brend bizga ishonadi. Ish jarayonimiz 6 bosqichdan iborat: brif, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. To‘lov integratsiyasi aynan «nuqta B» ni o‘lchash uchun kerak: qaysi reklama nechta to‘lov bergani ko‘rinadi.

Maslahatimiz: invoys yaratishda buyurtma raqami bilan birga lid manbasini ham o‘z bazangizda saqlang. Shunda CRM’da reklama kanali va to‘lov bir qatorda turadi. CRM’imizda savdo qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni eslatadigan sun’iy intellekt yordamchisi bor — xuddi shunday, to‘lanmagan invoyslarni ham eslatib turish foydali. Marketing va to‘lov yo‘lini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/). Birinchi oyda to‘lanmagan invoyslar ulushini kuzating: agar u yuqori bo‘lsa, muammo ko‘pincha reklamada emas, to‘lov sahifasida yoki sotuvchining eslatmasida bo‘ladi.

## Sinov muhiti va ishga tushirish

Hujjatda ikki manzil ko‘rsatilgan: sinov uchun `dev-mesh.multicard.uz`, haqiqiy ish uchun `mesh.multicard.uz`. Sinov kartasi va SMS kodi ham hujjatda berilgan. Avval sinovda muvaffaqiyatli, rad etilgan, qaytarilgan va ikki marta yuborilgan callback holatlarini tekshiring.

Ulanishdan oldingi nazorat ro‘yxati:

- Hamkorlik shartnomasi va do‘kon (store) ma’lumotlari bormi?
- Callback manzili HTTPS va ochiqmi?
- Bir xil to‘lov ikki marta hisoblanmasligi tekshirilganmi?
- Fiskal chek havolasi qanday uzatiladi?
- Karta ma’lumotini o‘z sahifangizda yig‘asizmi? Hujjatga ko‘ra, API orqali karta qo‘shish PCI DSS sertifikati bor hamkorlarga ochiq.

## Multicard komissiyasi va narxi

Ochiq hujjatda komissiya stavkasi ko‘rsatilmagan, uni shartnoma taklifidan so‘rang. Taqqoslash uchun quyidagi jadvalni to‘ldiring (shartli misol, stavkalar o‘ylab olingan):

| Variant | Stavka | 40 000 000 so‘mdan xarajat |
|---|---|---|
| A taklif | 1,2% | 480 000 so‘m |
| B taklif | 2,0% | 800 000 so‘m |

Stavkadan tashqari ulanish to‘lovi, dasturchi soati va qo‘llab-quvvatlash muddatini ham yozing: arzon foiz qimmat integratsiya bilan kelishi mumkin.

## Dasturchiga beriladigan texnik vazifa namunasi

Quyidagi shablonni nusxalab, o‘z loyihangizga moslang:

> **Maqsad:** sayt buyurtmalari uchun onlayn to‘lov.
> **Usullar:** karta va to‘lov ilovalari, to‘lov sahifasi orqali.
> **Holatlar:** yaratildi, to‘landi, rad etildi, qaytarildi.
> **Callback:** HTTPS manzil, takroriy so‘rov bir marta hisoblanadi.
> **Qaytarish:** kim, qaysi muddatda, qisman yoki to‘liq.
> **Hisobot:** kunlik to‘lovlar ro‘yxati buxgalterga.
> **Xavfsizlik:** kalitlar serverda, karta raqami bazada saqlanmaydi.
> **Qabul mezoni:** sinovda to‘rtta ssenariy o‘tgan.

Aniq vazifa narx va muddatni ham aniq qiladi: dasturchilar bir xil ro‘yxat bo‘yicha taklif beradi.

## Qachon Multicard emas, boshqa yo‘l

Buyurtmalar kuniga bir-ikkita bo‘lsa, havolali hisob yetarli. Sizda faqat oflayn do‘kon bo‘lsa, QR arzon va tez. Marketpleys yoki ko‘p sotuvchili platforma qursangiz, split va payout funksiyalari muhim bo‘ladi — ana shunda shlyuz o‘zini oqlaydi. Obuna modelida kartani bog‘lash kerak bo‘ladi, mijozning roziligini va obunani bekor qilish yo‘lini ochiq yozing.

## Ishga tushirgach nimani kuzatish kerak

Haftada bir marta uch raqamni ko‘ring: invoyslar soni, to‘langan ulush va qaytarishlar. To‘lanmaganlar ko‘paysa, sahifani telefonda o‘zingiz sinab ko‘ring — sekin internetda ham ochilishi kerak. Callback kelmay qolgan holatlar uchun har soatda holatni qayta so‘raydigan vazifa qo‘ying. Buxgalter bilan shlyuz hisoboti va bank ko‘chirmasini oyiga bir marta solishtiring.

## Multicard bilan ishlaganda xavfsizlik

Kalit va parollarni faqat serverda saqlang va xodim ketganda almashtiring. Callback kelganda summani va buyurtma raqamini o‘z bazangizdagi yozuv bilan solishtiring — faqat «muvaffaqiyatli» degan javobga ishonmang. Sinov kartasi va sinov manzilini ishchi saytda qoldirib ketmang.

## Savol-javob

### Multicard bank kartasimi?

Yo‘q, bu to‘lov shlyuzi: kartalar va ilovalardan to‘lovni qabul qilish uchun API.

### Dasturchisiz ulasa bo‘ladimi?

Hujjat API uchun yozilgan. Dasturchi bo‘lmasa, kabinetli xizmatdan boshlang.

### Qaytarish mumkinmi?

Ha, hujjatda to‘liq bekor qilish va qisman qaytarish metodlari bor.

### Xalqaro kartalar qabul qilinadimi?

Ochiq hujjatda Uzcard va Humo tilga olingan; boshqa kartalar bo‘yicha alohida so‘rang.

## Xulosa

Multicard bir nechta to‘lov usulini bitta integratsiyada xohlaydigan dasturli loyihalar uchun. Talablarni yozing, sinov muhitida tekshiring, keyin komissiyani solishtiring. Reklamadan kelgan mijoz to‘lovgacha yetayotganini ko‘rmoqchi bo‘lsangiz, [bepul audit](/ariza/) yordam beradi.

## Shu mavzuda yana

- [API nima: oddiy misollar bilan biznes uchun tushuntirish](/blog/api-nima/)
- [Click va Payme ulash: to‘lov havolasi, integratsiya, solishtirish](/blog/click-payme-ulash/)
- [Payme Business nima va qanday ishlatiladi: ulash tartibi](/blog/payme-business-nima-va-qanday-ishlatiladi/)
