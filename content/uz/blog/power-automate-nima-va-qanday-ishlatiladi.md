---
title: Power Automate nima va qanday ishlatiladi: flow yaratish
description: Power Automate nima va qanday ishlatiladi: flow turlari, rasmiy narxlar, birinchi avtomatlashtirish bosqichlari va Toshkentdagi biznes uchun misol.
date: 2026-12-26
slug: power-automate-nima-va-qanday-ishlatiladi
type: article
tags: Power Automate, avtomatlashtirish, Microsoft, biznes
key: power-automate-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Power Automate — bu Microsoft’ning takroriy ishlarni avtomatlashtiradigan xizmati: u ilovalarni bog‘lab, ma’lum voqea yuz berganda amallarni o‘zi bajaradi. Masalan, shaklga yangi ariza tushsa, jadvalga yozadi, mas’ulga xabar yuboradi. Kod yozmasdan boshlash mumkin.

## Power Automate nima uchun kerak

U odam har kuni qo‘lda qiladigan «ko‘chirdim, yubordim, eslatdim» ishlarini kamaytirish uchun kerak. Jarayon qoidaga bo‘ysunsa (agar X bo‘lsa, Y qil), uni flow ga aylantirish mumkin. Qaror talab qiladigan yoki har safar boshqacha bo‘ladigan ishlar esa odamda qolgani ma’qul.

[Microsoft Learn hujjatiga](https://learn.microsoft.com/en-us/power-automate/flow-types) ko‘ra, boshlash uchun ish yoki o‘quv Microsoft pochtasi bilan ro‘yxatdan o‘tiladi. Shaxsiy pochta bilan imkoniyatlar boshqacha bo‘lishi mumkin.

## Power Automate flow turlari

| Tur | Nima qiladi | Qachon mos |
|---|---|---|
| Cloud flow | voqea, tugma yoki jadval bo‘yicha ishlaydi | pochta, jadval, xabar, tasdiqlash |
| Desktop flow | kompyuter va saytdagi harakatlarni takrorlaydi | API’si yo‘q eski dasturlar |
| Generative actions (preview) | niyatni yozasiz, tizim harakatlarni tanlaydi | tajriba uchun |

«Preview» belgisi funksiya hali o‘zgarishi mumkinligini bildiradi, uni muhim jarayonga tayanch qilib qo‘ymang.

## Power Automate narxi qancha

[Rasmiy narx sahifasi](https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing/) bo‘yicha (2026-yil dekabr holatiga), yillik to‘lovda:

| Tarif | Narx | Asosiy imkoniyat |
|---|---|---|
| Bepul sinov | 30 kun | cloud flow va standart konnektorlar |
| Premium | foydalanuvchiga oyiga 15 AQSh dollari | cloud va attended desktop flow |
| Process | botga oyiga 150 dollar | unattended desktop flow |
| Hosted Process | botga oyiga 215 dollar | Microsoft beradigan virtual mashina bilan |

Microsoft narxlar ma’lumot uchun ekanini va haqiqiy narx farq qilishi mumkinligini yozgan. O‘zbekistondan kartangiz bilan to‘lash imkonini xarid bosqichida tekshiring. Microsoft 365 obunangiz bo‘lsa, ichida nima borligini [Microsoft 365 biznes tariflari](/blog/microsoft-365-biznes-uchun/) bo‘yicha ko‘ring.

## Birinchi flow qanday yaratiladi

1. Jarayonni bitta gapda yozing: «Shakl to‘ldirilsa, menejerga xabar».
2. Power Automate portaliga ish pochtasi bilan kiring.
3. Trigger (boshlovchi voqea) tanlang.
4. Harakatlar qo‘shing: jadvalga qator, xabar yuborish.
5. Sinov ma’lumoti bilan ishga tushiring.
6. Xatolar tarixini ko‘ring va egasini tayinlang.

Ko‘p ishlatiladigan juftlik — [Google Forms](/blog/google-forms-biznes-uchun/) o‘rniga Microsoft Forms, Excel va Teams. Aniq konnektor nomlarini portaldagi ro‘yxatdan tekshiring.

## Level Marketing tajribasi: lid javobini avtomatlashtirish

Level Marketing — Toshkentdagi marketing agentligi; 3 yillik ish davomida 200 dan ortiq loyiha bilan ishlaganmiz va lidga 30 daqiqa ichida javob berishni o‘z qoidamiz deb bilamiz. Kechikkan javob reklamaga sarflangan pulni bekor ketkazadi, shuning uchun avtomatlashtirishning birinchi nomzodi odatda «yangi ariza → mas’ulga xabar → javob muddati»dir.

Kabinetlarimiz bo‘yicha o‘quv sohasida o‘rtacha lid narxi 1,59 dollar, mebel va interyerda 4,39 dollar. Bunday narxda javobsiz qolgan har lid aniq pul. Maslahatimiz: flow menejerning o‘rnini bosmasin, u faqat eslatib tursin va 30 daqiqadan keyin javob bo‘lmasa rahbarga ko‘tarsin. Arizalaringiz yo‘lini birga tekshirishni istasangiz, [bepul auditga yoziling](/ariza/). Flow ishga tushgach, ikki hafta davomida birinchi javobgacha o‘tgan o‘rtacha vaqtni yozib boring: aynan shu raqam avtomatlashtirish foyda berdimi yoki yo‘qmi, aniq ko‘rsatadi.

## Toshkentdagi biznes uchun misol: ariza va eslatma

Misol shartli. Til markazi kuniga 25 ariza oladi. Hozir administrator ularni daftarga ko‘chiradi. Flow bilan: shakl → Excel jadvaliga qator → Teams’da filial administratoriga xabar → bir kundan keyin holat bo‘sh bo‘lsa eslatma.

Vaqt tejamini o‘zingiz hisoblang (shartli):

| Ko‘rsatkich | Qiymat |
|---|---|
| Bir arizaga qo‘l mehnati | 3 daqiqa |
| Kuniga 25 ariza | 75 daqiqa |
| 26 ish kunida | 32,5 soat |
| Soatlik xarajat 25 000 so‘m | 812 500 so‘m oyiga |

Formula: tejam = daqiqa × arizalar × ish kunlari ÷ 60 × soatlik xarajat. Undan litsenziya va sozlash vaqtini ayiring.

## Qanday tayyorlanish va nimadan ehtiyot bo‘lish

- Avval jarayonni qog‘ozda chizing; [biznes jarayon shabloni](/blog/biznes-jarayon-nima/) yordam beradi.
- Har flow ga egasi va zaxira odamni yozing: xodim ketsa, flow uning hisobida qolib ketishi mumkin.
- Mijoz pasporti, karta raqami kabi ma’lumotni keraksiz joyga ko‘chirmang.
- Trigger o‘zini o‘zi qayta chaqirmasligini tekshiring, aks holda cheksiz aylanish bo‘ladi.
- Haftada bir marta xato jurnalini oching.

## Qanday muqobillar bor

Microsoft ekotizimida bo‘lmasangiz, [Zapier AI](/blog/zapier-ai-biznes-uchun/) yoki Google muhitida Google Apps Script mos kelishi mumkin. Kodsiz boshlanadigan retseptlar [biznesni AI bilan avtomatlashtirish](/blog/biznesni-ai-bilan-avtomatlashtirish/) maqolasida. Tanlovda eng muhimi: jamoangiz har kuni ishlatadigan ilovalar qaysi.

## Flow tavsifi uchun tayyor shablon

Yaratishdan oldin quyidagini to‘ldiring va jamoa bilan kelishing:

> **Flow nomi:** Yangi ariza xabari
> **Egasi va zaxira odam:** …
> **Trigger:** shakl to‘ldirildi
> **Harakatlar:** jadvalga qator qo‘shish, administratorga xabar yuborish
> **Xato bo‘lsa:** kimga xabar boradi
> **Qanday ma’lumot o‘tadi:** ism, telefon, filial
> **Qanday o‘lchaymiz:** birinchi javobgacha vaqt

Shablon to‘ldirilmasa, jarayon hali aniq emas degani — avval uni odam bilan aniqlang.

## Ko‘p uchraydigan xatolar

- Hamma narsani bitta ulkan flow ga yig‘ish: xato qaysi bosqichda bo‘lganini topish qiyin.
- Sinovni haqiqiy mijozlarga xabar yuborib o‘tkazish.
- Konnektor tarifini tekshirmaslik va keyin kutilmagan litsenziya talabiga duch kelish.
- Jadval ustunini o‘zgartirib, flow buzilganini kech bilish.

Har chorakda flow ro‘yxatini ko‘rib, keraksizlarini o‘chiring.

## Savol-javob

### Power Automate bepulmi?

30 kunlik sinov bor. Doimiy ishlash uchun tarif yoki Microsoft 365 obunangiz imkoniyatlari kerak — ulanmalar turiga qarab farq qiladi.

### Dasturlashni bilish shartmi?

Oddiy flow uchun yo‘q. Murakkab shartlar va API chaqiriqlari uchun texnik bilim yordam beradi.

### Telegram’ga xabar yubora oladimi?

Konnektorlar ro‘yxatini va ularning tarifini portalda tekshiring; bo‘lmasa, HTTP so‘rovi orqali bot API ishlatiladi, bunga dasturchi maslahati kerak bo‘ladi.

### Desktop flow nimaga kerak?

API’si bo‘lmagan dasturda bosish va yozish harakatlarini takrorlash uchun.

## Xulosa

Power Automate takroriy, qoidali ishlarda vaqt tejaydi. Bitta kichik jarayondan boshlang, egasini belgilang va natijani soatlarda o‘lchang. Arizalar reklamadan kelyapti-yu, yo‘qolib ketayotgan bo‘lsa, [bepul audit](/ariza/) yo‘lni birga ko‘rib chiqadi.

## Shu mavzuda yana

- [Biznesni AI bilan avtomatlashtirish: 6 ta kodsiz retsept](/blog/biznesni-ai-bilan-avtomatlashtirish/)
- [Zapier AI nima: agentlar, narx va lid → jadval → xabar zanjiri](/blog/zapier-ai-biznes-uchun/)
- [Microsoft 365 nima: biznes tariflari, bepul veb va Copilot](/blog/microsoft-365-biznes-uchun/)
