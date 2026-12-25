---
title: Webhook nima: oddiy tushuntirish, misol va sozlash
description: Webhook nima, API so‘rovidan nimasi farq qiladi va lidni CRM hamda Telegram’ga darhol yetkazish uchun uni qanday sozlash mumkin — misol va jadval bilan.
date: 2026-12-25
slug: webhook-nima
type: article
tags: webhook, integratsiya, avtomatlashtirish, CRM, API
key: webhook-nima
rubric: biznes
cohort: biz
---

Webhook — bu bir dasturda voqea sodir bo‘lganda u boshqa dasturning manziliga avtomatik yuboradigan HTTP so‘rov. Ya’ni siz «yangi ariza bormi?» deb so‘rab turmaysiz: ariza tushgan zahoti xizmatning o‘zi ma’lumotni sizga jo‘natadi. Shu sababli webhook integratsiyalarning eng tez va tejamkor usullaridan biri hisoblanadi.

## Webhook qanday ishlaydi

Webhook uch qismdan iborat: voqea, manzil va ma’lumot. Siz qabul qiluvchi tizimda maxsus havola (URL) olasiz va uni yuboruvchi xizmat sozlamalariga qo‘yasiz. Voqea ro‘y berganda (masalan, saytdagi forma to‘ldirildi) yuboruvchi shu havolaga so‘rov jo‘natadi, odatda JSON formatida.

So‘rov ichidagi ma’lumot taxminan shunday ko‘rinadi:

| Maydon | Misol (shartli) | CRM’da qayerga tushadi |
|---|---|---|
| name | Dilnoza | Kontakt ismi |
| phone | +998 90 000 00 00 | Telefon |
| source | meta_lid_formasi | Lid manbasi |
| created_at | 2026-12-25T10:15:00 | Yaratilgan vaqt |

Qabul qiluvchi tizim «200» javobini qaytarsa, yuboruvchi ma’lumot yetib borgan deb hisoblaydi.

## Webhook va API so‘rovi farqi

Farq tashabbus kimdan chiqishida. Oddiy API so‘rovida siz xizmatdan ma’lumot so‘raysiz, webhook’da xizmat sizga o‘zi aytadi.

| Belgi | API so‘rovi (polling) | Webhook |
|---|---|---|
| Kim boshlaydi | Sizning tizimingiz | Manba xizmat |
| Kechikish | So‘rov oralig‘igacha | Odatda soniyalar |
| Yuklama | Bo‘sh so‘rovlar ko‘p | Faqat voqea bo‘lganda |
| Talab | Kalit va jadval | Ochiq HTTPS manzil |

Token, limit va xarajat haqida [AI API biznes uchun](/blog/ai-api-biznes-uchun/) maqolasida batafsil yozilgan.

## Biznesda webhook misollari

Eng ko‘p uchraydigan vazifa — arizani yo‘qotmaslik. Meta lid formasi yoki sayt formasi webhook orqali CRM’ga, undan Telegram guruhga xabar boradi. To‘lov tizimlari to‘lov tasdiqlanganini, do‘kon platformalari yangi buyurtmani xuddi shunday bildiradi. Telegram botlari ham xabarlarni webhook orqali olishi mumkin: [Telegram Bot API hujjatiga](https://core.telegram.org/bots/api#setwebhook) ko‘ra (2026-yil dekabr holatiga) manzil HTTPS bo‘lishi, port 443, 80, 88 yoki 8443 bo‘lishi kerak, va webhook yoqilganda getUpdates usuli ishlamaydi.

Kod yozmasdan ulash uchun konnektor xizmatlardan foydalanish mumkin, masalan [Albato](/blog/albato-biznes-uchun/) Meta lid formasini CRM va Telegram bilan bog‘laydi.

## Level Marketing tajribasi: arizaga javob tezligi

Biz Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz va 50 dan ortiq loyihada qatnashganmiz. Meta lid formalari bilan ishlaganda bir qoidaga amal qilamiz: lidga 30 daqiqa ichida javob berilishi kerak. Ariza CRM’ga qo‘lda ko‘chirilsa, bu muddat tez buziladi — shuning uchun avtomatik uzatish marketingning o‘zi kabi muhim.

O‘quv markazlari bo‘yicha reklama kabinetlarimizda lid narxi o‘rtacha 1,59 dollar, ya’ni javobsiz qolgan har bir ariza uchun pul allaqachon sarflangan. CRM’imizdagi AI yordamchi qo‘ng‘iroq qilinmagan lidlar haqida jamoaga eslatib turadi. Maslahatimiz: webhook’ni ulagandan keyin har hafta bitta sinov arizasi yuboring va u qancha vaqtda menejer qo‘liga yetganini yozib boring. Reklama va arizalar yo‘lini birga ko‘rib chiqishni istasangiz, [bepul auditga yoziling](/ariza/).

## Webhook’ni sozlash tartibi va xatolar

Sozlash odatda besh qadamdan iborat:

1. Qabul qiluvchi tizimda webhook manzilini yarating.
2. Manzilni yuboruvchi xizmatda «webhook URL» maydoniga qo‘ying.
3. Sinov yozuvini yuboring va qaysi maydonlar kelganini ko‘ring.
4. Har bir maydonni CRM ustuniga moslang.
5. Xatoliklar jurnalini yoqing va takroriy yozuvlarni tekshiring.

Ko‘p xatolar uch sababdan: manzil HTTPS emas; so‘rov qayta yuborilganda CRM’da dubl paydo bo‘ladi; maxfiy kalit tekshirilmaydi va begona odam soxta ariza yuborishi mumkin. Shuning uchun so‘rovda maxfiy token (secret) bo‘lsa, uni albatta tekshiring va manzilni ochiq joyda e’lon qilmang. CRM tanlashda webhook qo‘llab-quvvatlashini [CRM qanday ishlashi](/blog/crm-tanlash/) bo‘yicha maqola bilan solishtiring.

## Webhook’ni joriy etishdan oldin tekshiruv ro‘yxati

Ulashdan oldin javoblarni yozib qo‘ysangiz, keyin vaqt tejaladi.

| Savol | Nega muhim |
|---|---|
| Qaysi voqea webhook yuboradi? | Keraksiz voqealar CRM’ni to‘ldirib yuboradi |
| Qaysi maydonlar majburiy? | Telefon bo‘lmasa, lidning foydasi kam |
| Xato bo‘lsa kim xabar oladi? | Uzilish bir necha kun sezilmasligi mumkin |
| Dublni qanday aniqlaysiz? | Odatda telefon raqami bo‘yicha |
| Zaxira yo‘li bormi? | Uzilishda arizalarni qo‘lda olish mumkin bo‘lsin |

Mas’ul xodimni ham belgilang: integratsiya o‘z-o‘zidan ishlaydi degan fikr ko‘pincha yo‘qotilgan arizalarga olib keladi.

## Webhook va xavfsizlik

Ochiq manzilga kim xohlasa so‘rov yuborishi mumkin, shuning uchun himoyani boshidan o‘ylang. Manzilni taxmin qilib bo‘lmaydigan qiling, maxfiy tokenni tekshiring va kelgan maydonlarni (telefon formati, matn uzunligi) filtrlang. Lid ma’lumoti shaxsiy ma’lumot hisoblanadi, shuning uchun uni jurnalga to‘liq yozib qo‘ymang va faqat kerakli xodimlarga oching. Konnektor xizmatidan foydalansangiz, u ma’lumotni qayerda va qancha saqlashini shartlaridan o‘qing.

## Qisqa lug‘at

Sozlashda quyidagi so‘zlar uchraydi. Endpoint — so‘rovni qabul qiluvchi manzil. Payload — so‘rov ichidagi ma’lumot. Secret — yuboruvchini tasdiqlash uchun kalit. Retry — xato bo‘lganda qayta yuborish. Bu atamalarni bilsangiz, dasturchi yoki xizmat yordamiga savolni aniq berasiz.

## Savol-javob

### Webhook uchun dasturchi kerakmi?

Tayyor integratsiya yoki konnektor bo‘lsa, ko‘pincha yo‘q. Maxsus mantiq (filtr, hisob-kitob) kerak bo‘lsa, dasturchi yordami foydali.

### Webhook ishlamayotganini qanday bilaman?

Yuboruvchi xizmat jurnalida javob kodini ko‘ring. 200 dan boshqa kod — qabul tomonda muammo. Sinov yozuvi bilan qayta tekshiring.

### Webhook ma’lumotni saqlab qoladimi?

Yo‘q, u faqat yetkazadi. Ma’lumot qabul qiluvchi bazada saqlanishi kerak, aks holda xato paytida yo‘qolishi mumkin.

## Xulosa

Webhook voqea bo‘lganda ma’lumotni darhol yuboradi va menejer arizani kutib o‘tirmaydi. Avval bitta eng muhim yo‘lni — formadan CRM’gacha — ulang va sinov bilan tekshiring.

## Shu mavzuda yana

- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [Albato nima: Meta lid formasidan CRM va Telegram’gacha, narxi](/blog/albato-biznes-uchun/)
- [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/)
