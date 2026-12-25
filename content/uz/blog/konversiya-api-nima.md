---
title: Konversiya API nima: Pixel’dan farqi va ulash yo‘llari
description: Konversiya API nima: hodisalarni serverdan yoki CRM’dan Meta’ga yuborish usuli. Pixel’dan farqi, dublikatni yo‘qotish, ulash variantlari va tayyor jadval.
date: 2026-12-25
slug: konversiya-api-nima
type: article
tags: Conversions API, Meta Pixel, konversiya, Meta reklama, analitika
key: konversiya-api-nima
rubric: target
cohort: biz
---

Konversiya API (Conversions API) — bu saytdagi, ilovadagi, CRM’dagi yoki oflayn sodir bo‘lgan harakatlarni biznes serveridan to‘g‘ridan-to‘g‘ri Meta’ga yuborish usuli. Brauzerdagi Pixel ko‘rmay qolgan ariza va xaridlarni ham yetkazadi, shu bilan reklama algoritmi kimga ko‘rsatishni aniqroq o‘rganadi va hisobot to‘liqroq bo‘ladi.

## Konversiya API qanday ishlaydi

Hodisa sizning tizimingizda yuz beradi, server uni Meta’ga jo‘natadi, Meta esa uni reklama ko‘rgan yoki bosgan odamga moslashtirishga harakat qiladi. Har bir hodisada nomi (masalan, Lead yoki Purchase), vaqti, manbasi va mijozni tanishga yordam beradigan ma’lumotlar (telefon yoki email shifrlangan, ya’ni xeshlangan holda) bo‘ladi. Texnik tavsif [Meta’ning dasturchilar hujjatida](https://developers.facebook.com/documentation/ads-commerce/conversions-api) berilgan.

Muhimi: API reklama yaratmaydi va o‘zi sotuv keltirmaydi. U faqat ma’lumot yo‘lini mustahkamlaydi.

## Konversiya API va Meta Pixel farqi

Pixel mijozning brauzerida ishlaydi, Konversiya API esa sizning serveringizdan. Ikkisi birga ishlatilganda eng to‘liq manzara chiqadi.

| Belgi | Meta Pixel | Konversiya API |
|---|---|---|
| Qayerdan yuboradi | Foydalanuvchi brauzeri | Server, sayt platformasi yoki CRM |
| Reklama bloklovchi ta’siri | Hodisa yo‘qolishi mumkin | Ta’sir deyarli yo‘q |
| Qo‘ng‘iroq va do‘kondagi to‘lov | Ko‘rmaydi | CRM’dan yuborilsa, ko‘radi |
| O‘rnatish | Kodni sahifaga qo‘yish | Integratsiya yoki tayyor ulanish |

Pixel o‘rnatish tartibi va 2026-yil o‘zgarishlari [Meta Pixel va Conversions API qo‘llanmasida](/blog/meta-pixel-conversions-api/) batafsil yozilgan.

## Misol: o‘quv markazida qaysi hodisa qayerdan keladi

Qaysi hodisani qaysi yo‘l bilan yuborishni oldindan jadvalda yozib oling. Quyidagisi shartli misol.

| Mijoz harakati | Hodisa nomi | Manba |
|---|---|---|
| Kurs sahifasini ochdi | ViewContent | Pixel + API |
| Saytda ariza qoldirdi | Lead | Pixel + API |
| Sinov darsiga keldi | CRM bosqichi (maxsus hodisa) | faqat API |
| Kurs uchun to‘ladi | Purchase, summa so‘mda | faqat API (CRM) |

Sinov darsi va to‘lov saytda ko‘rinmaydi. Ularni CRM’dan qaytarsangiz, qaysi e’lon arzon ariza emas, haqiqiy o‘quvchi berayotgani bilinadi. Bu jarayon [Meta oflayn konversiyalar](/blog/meta-oflayn-konversiyalar/) maqolasida ko‘rsatilgan.

## Level Marketing tajribasi: arizadan sotuvgacha ma’lumot

Biz Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz va Meta reklama kabinetlarida 600 000 dollardan ortiq byudjetni boshqarganmiz. Kabinetlarimiz bo‘yicha ta’lim yo‘nalishida lid-forma orqali bitta lid o‘rtacha $1,59 turadi: Toshkentda $1,27, hududlarda $2,13. Bu reklama raqami, sotuv emas.

Aynan shu chegara Konversiya API kerakligini ko‘rsatadi. Arzon lid beradigan e’lon to‘lovgacha yetadigan odamni ham beradimi, buni kabinet o‘zi bilmaydi. Shuning uchun maslahatimiz: avval CRM bosqichlarini tartibga keltiring, har bir lidga telefonni bir xil formatda yozing, keyin «sifatli lid» va «to‘lov» hodisalarini Meta’ga qaytaring. O‘z CRM’imizda qo‘ng‘iroqsiz qolgan lidlarni eslatib turadigan AI-yordamchi bor, chunki javobsiz lid hech qanday integratsiya bilan sotuvga aylanmaydi. Kuzatuvingiz to‘g‘ri yig‘ilayotganini tekshirib berishimizni istasangiz, [bepul auditga ariza qoldiring](/ariza/).

## Konversiya API’ni qanday ulash mumkin

Uch yo‘l bor, tanlov saytingiz va dasturchingizga bog‘liq.

1. Sayt platformasi yoki CRM’ning tayyor integratsiyasi: sozlamalarda Meta hisobini ulaysiz.
2. Events Manager’dagi dasturchisiz variantlar (masalan, API Gateway yoki bir bosishda ulash): Pixel hodisalari serverdan ham yuboriladi.
3. To‘g‘ridan-to‘g‘ri integratsiya: dasturchi serverdan so‘rov yuboradi, CRM bosqichlarini ham qo‘sha oladi.

Qaysi variant sizga ochiqligini Events Manager va [Meta yordam markazidan](https://www.facebook.com/business/help/2041148702652965) tekshiring.

## Dublikat hodisalarni qanday oldini olish

Pixel va API bir hodisani yuborsa, ikkalasida ham bir xil hodisa nomi va bir xil event_id bo‘lishi kerak. 2026-yil dekabr holatiga [Meta hujjatiga](https://developers.facebook.com/documentation/ads-commerce/conversions-api/deduplicate-pixel-and-server-events) ko‘ra, bir xil identifikatorli hodisalar 48 soat ichida kelsa, keyingisi hisobga olinmaydi.

Ulashdan keyin tekshiruv ro‘yxati:

- Events Manager’da hodisa ikkala manbadan ko‘rinyaptimi;
- xarid soni CRM’dagi haqiqiy songa yaqinmi;
- summa va valyuta to‘g‘ri yozilyaptimi;
- mijoz ma’lumotlarini yig‘ish haqida saytda maxfiylik siyosati bormi.

## Konversiya API qaysi biznesga kerak

Kerakligi sotuv qayerda yakunlanishiga bog‘liq: to‘lov saytdan tashqarida bo‘lsa, API foydasi ko‘proq. Quyidagi jadval qaror qilishga yordam beradi.

| Holat | Nima qilish maslahat beriladi |
|---|---|
| Onlayn do‘kon, to‘lov saytda | Pixel bilan birga API: xarid hodisasi yo‘qolmasin |
| Ariza saytda, sotuv telefonda | CRM’dagi «sifatli lid» va «sotuv» bosqichlarini yuborish |
| Faqat Meta lid-formasi | Avval CRM’ga lidlarni yig‘ish, keyin bosqichlarni qaytarish |
| Saytga kam odam kiradi, reklama sinov bosqichida | Pixel yetishi mumkin, API keyinroq |

Shartli misol: oyiga reklamadan 200 ta ariza keladi, 30 tasi sotuvga aylanadi, o‘rtacha chek 1 500 000 so‘m, ya’ni 45 000 000 so‘mlik sotuv telefon orqali yopiladi. Bu sotuvlar qaytarilmasa, algoritm faqat ariza qoldirganlarni ko‘radi va sotib oladiganlarni alohida o‘rganmaydi.

## Dasturchiga beriladigan topshiriq namunasi

Aniq topshiriq ulashni tezlashtiradi va keyingi bahsni kamaytiradi. Matnni nusxalab, o‘zingizga moslang:

- Hodisalar: Lead, Purchase va «sinov darsi» bosqichi.
- Manba: sayt formasi va CRM’dagi bosqich o‘zgarishi.
- Mos kelish ma’lumotlari: telefon (+998 formatida), bo‘lsa email, xeshlangan holda.
- Purchase uchun summa va valyuta: UZS.
- Har bir hodisaga takrorlanmas event_id, Pixel bilan bir xil.
- Xato bo‘lsa, qayta yuborish va jurnalga yozish.
- Kirish kaliti (access token) faqat serverda saqlanadi, sayt kodiga qo‘yilmaydi.

## Ko‘p uchraydigan xatolar

Muammo odatda API’da emas, ma’lumot sifatida bo‘ladi:

- telefon raqami turli ko‘rinishda yozilgani uchun moslik past chiqadi;
- bir xarid Pixel va API’dan turli nom bilan yuborilib, ikki marta sanaladi;
- CRM bosqichi bir hafta kechikib o‘zgartiriladi va hodisa eskirib qoladi;
- sinov hodisalari haqiqiy hisobotga aralashib ketadi.

Ulashdan keyin Events Manager’dagi sinov vositasi bilan har bir hodisani bir marta qo‘lda tekshiring va natijani yozib qo‘ying.

## Savol-javob

### Konversiya API pullikmi?
API’ning o‘zi uchun Meta alohida to‘lov olmaydi, lekin server, integratsiya xizmati yoki dasturchi ishi pul turishi mumkin.

### Pixel’siz faqat API ishlatsa bo‘ladimi?
Texnik jihatdan mumkin, ayniqsa CRM hodisalari uchun. Sayt uchun odatda ikkalasi birga ishlatiladi.

### Lid-forma reklamasiga kerakmi?
Lid Meta ichida yig‘iladi, lekin lid sifati va sotuv haqidagi CRM ma’lumotini qaytarish uchun API foydali.

## Xulosa

Konversiya API — Pixel o‘rnini bosuvchi emas, uni to‘ldiruvchi vosita. Avval qaysi hodisalar muhimligini yozing, keyin ulash yo‘lini tanlang va dublikatlarni tekshiring.

## Shu mavzuda yana
- [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/)
- [Meta oflayn konversiyalar: CRM sotuvlarini reklamaga qaytarish](/blog/meta-oflayn-konversiyalar/)
- [Atributsiya oynasi Meta’da: hisobotdagi natijani qanday o‘qish](/blog/meta-atributsiya-oynasi/)
