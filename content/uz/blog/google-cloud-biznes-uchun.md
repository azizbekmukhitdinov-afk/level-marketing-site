---
title: Google Cloud nima: konsol, bepul sinov, BigQuery va TTS
description: Google Cloud kichik biznes uchun: Workspace va Google One’dan farqi, $300 sinov va Free Tier, reklama ma’lumotlari uchun BigQuery, Vertex AI, o‘zbekcha TTS tekshiruvi.
date: 2026-12-13
slug: google-cloud-biznes-uchun
type: article
tags: Google Cloud, BigQuery, Vertex AI, Text-to-Speech, bulutli hisob
key: google-cloud-biznes-uchun
rubric: biznes
---

Google Cloud (Google Cloud Platform, GCP) — dasturchilar va kompaniyalar uchun Google’ning bulutli platformasi: serverlar, ma’lumotlar bazalari, ma’lumot tahlili (BigQuery), AI modellar va nutq xizmatlari, ishlatilgan hajm bo‘yicha to‘lanadi. Bu Gmail ham, Drive ham emas. Kichik biznesga u asosan ikki holatda kerak: reklama va sotuv ma’lumotini bir joyda tahlil qilmoqchi bo‘lsangiz yoki dasturchi Google modellari asosida AI funksiya yasayotgan bo‘lsa.

## Google Cloud, Google Workspace va Google One: uchta turli narsa

Uchalasida ham Google logotipi bor va bitta Google akkaunt hammasini ocha oladi, shuning uchun adashtiriladi. Ular turli narsa sotadi:

| Mahsulot | Nima bu | Kim sotib oladi |
|---|---|---|
| Google Workspace | domeningizda korporativ pochta, Drive, Docs, Meet, admin panel | xodimlari bor har qanday kompaniya |
| Google One | shaxsiy Google akkaunt uchun qo‘shimcha xotira va imtiyozlar | alohida odam |
| Google Cloud | infratuzilma va dasturchi xizmatlari, ishlatilgan hajm bo‘yicha to‘lov | dasturchilar, ma’lumot jamoalari, texnik kompaniyalar |

Korporativ pochta va umumiy hujjatlar kerak bo‘lsa, sizga Workspace kerak: [Google Workspace nima: tariflar, 8 xodim narxi va admin](/blog/google-workspace-biznes-uchun/). Telefonda «xotira to‘lgan» yozuvi chiqsa, [Google One nima: tariflar, narx va Workspace’dan farqi (2026)](/blog/google-one-biznes-uchun/) maqolasiga qarang. Google Cloud — uchinchi quti, uni faqat texnik vazifa uchun ochasiz.

## Google Cloud konsoli va hisob-kitob qanday ishlaydi

Google Cloud konsoli (console.cloud.google.com) — loyihalar yaratiladigan veb-panel. Hamma narsa **loyiha**da yashaydi, har bir loyiha to‘lov usuli saqlanadigan **billing akkaunt**ga bog‘lanadi. Ikkita amaliy qoida: billing akkauntni kompaniya nomida saqlang (frilanserning kartasida emas) va pudratchilarga egasi roli o‘rniga cheklangan rolli loyiha kirishini bering.

Faqat ishlatganingizga to‘laysiz: bajarilgan so‘rovlar, saqlangan gigabaytlar, xizmat ko‘rsatilgan so‘rovlar. Bu moslashuvchan, lekin har qanday bulutdagi kabi unutilgan resurs pul sarflashda davom etadi. Xuddi shu voqeaning AWS varianti: [AWS nima: Free Tier, EC2, S3, Lightsail va hisob nazorati](/blog/aws-biznes-uchun/).

## Bepul sinov va Free Tier: joriy shartlar

Bepul bulut imkoniyatlari haqidagi rasmiy sahifaga ([cloud.google.com/free](https://docs.cloud.google.com/free/docs/free-cloud-features)) ko‘ra, 2026-yil dekabr holatiga:

- **Free Trial:** 90 kun amal qiladigan $300 Welcome kredit. Ro‘yxatdan o‘tishda yaroqli to‘lov usuli kerak, lekin sinov davomida pul yechilmaydi. Sinov Google Cloud, Google Maps Platform yoki Firebase’ning pullik foydalanuvchisi bo‘lmaganlar va sinovdan avval foydalanmaganlar uchun.
- **Free Tier (oylik limitlar):** BigQuery — 1 TiB so‘rov va 10 GiB saqlash; Cloud Run — 2 million so‘rov va 360 000 GB-soniya xotira hamda 180 000 vCPU-soniya; Compute Engine — AQShning tanlangan hududlarida bitta e2-micro VM va 30 GB-oy standart disk.

Free Tier limitlari oylik va faqat tanlangan mahsulotlarga tegishli, shuning uchun ro‘yxatdan o‘tgan kuni sahifani tekshiring. Kichik do‘kon uchun oyiga bir terabayt so‘rov juda ko‘p: odatiy marketing jadvalida milliardlab emas, minglab qator bo‘ladi.

## O‘zbekistondan ro‘yxatdan o‘tish va to‘lov

Billing akkaunt ochish va O‘zbekistondan to‘lash mumkinmi — bu Google’ning qo‘llab-quvvatlanadigan mamlakatlar va to‘lov usullari ro‘yxatiga bog‘liq; uni Cloud Billing yordamida va ro‘yxatdan o‘tish paytida tekshiring. Maqola ro‘yxatdan o‘tish, karta bilan to‘lov yoki bepul sinov O‘zbekistondan ishlashiga va’da bermaydi. Faqat o‘z haqiqiy ma’lumotlaringizdan foydalaning, tekshiruvlarni aylanib o‘tishga urinmang va xizmat uchun valyutadagi to‘lov hisobda qanday aks etishini buxgalterdan so‘rang. Ro‘yxatdan o‘tish imkoni bo‘lmasa, odatiy muqobil — mahalliy hosting yoki sizdan to‘lov qabul qiladigan boshqa provayder.

## Marketologlar aslida nimadan foydalanadi: BigQuery

Google hujjatlarida BigQuery ma’lumotlarni saqlash va tahlil qilish uchun to‘liq boshqariladigan, AI’ga tayyor platforma sifatida ta’riflanadi. Oddiy so‘zlar bilan: juda katta va juda tez jadvallar ombori, unga SQL orqali savol berasiz. Marketologlar reklama xarajati, lid va sotuvni bir joyga yig‘ish uchun foydalanadi, shunda «qaysi manba to‘lovchi mijoz olib keladi?» savoliga uchta skrinshot o‘rniga bitta javob bo‘ladi.

Hujjatda yana aytilishicha, Gemini in BigQuery insaytlar yaratish va SQL hamda Python kod yozishga yordam berishi mumkin ([docs.cloud.google.com/bigquery](https://docs.cloud.google.com/bigquery/docs/introduction)). BigQuery Data Transfer Service qo‘llab-quvvatlanadigan manbalardan ma’lumot yuklashni avtomatlashtiradi; reklama akkauntlaringiz uchun qaysi konnektorlar borligini biror narsa rejalashtirishdan oldin joriy ro‘yxatdan tekshiring.

Oddiy sxema: reklama xarajati har kuni yuklanadi, lidlar CRM’dan keladi, natijani Looker Studio hisoboti o‘qiydi. Hisobotni [Looker Studio’da biznes egasi uchun hisobot: qadamma-qadam](/blog/looker-studio-hisobot/) bo‘yicha yig‘ing. Dasturchi yoki AI yozishi kerak bo‘lgan birinchi so‘rov:

```sql
SELECT source, SUM(cost) AS cost, COUNT(lead_id) AS leads,
       SAFE_DIVIDE(SUM(cost), COUNT(lead_id)) AS cost_per_lead
FROM marketing.leads_daily
WHERE date >= DATE_SUB(CURRENT_DATE(), INTERVAL 30 DAY)
GROUP BY source
ORDER BY cost_per_lead;
```

Promptlar va xatolarni tekshirish: [SQL so‘rovlar uchun neyroset: 8 prompt va xatolarni tekshirish](/blog/sql-sorovlar-uchun-neyroset/).

## Google Cloud AI: Vertex AI, Gemini API va Text-to-Speech

Google Cloud dasturchilar uchun AI xizmatlarini taklif qiladi: Google modellari asosida ilova yaratish platformasi sifatida Vertex AI va Gemini API. Modelni shunchaki sinab ko‘rmoqchi bo‘lsangiz, Google AI Studio yengilroq kirish: [Google AI Studio: biznes uchun nima va qanday foydalanish](/blog/google-ai-studio/). Foydalanuvchilari bor ilova uchun yo‘lni dasturchi tanlaydi, joriy narxlarni o‘qiydi, kalit va ma’lumotlarni boshqaradi; xarajat nazorati tamoyillari: [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/).

### Google Cloud Text-to-Speech va «google cloud tts»

Cloud Text-to-Speech matnni API orqali ovozga aylantiradi. Odamlar uni Reels yoki telefon menyusini o‘zbekcha ovozlashtirish umidida qidiradi. Ovozlar va tillarning rasmiy ro‘yxatida ([docs.cloud.google.com/text-to-speech](https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types)) 2026-yil dekabr holatiga o‘zbek tili ovozlar orasida ko‘rsatilmagan, rus, turk va ukrain tillari esa bor. O‘zbekcha ovozlashtirish uchun [O‘zbekcha matnni ovozga aylantirish: xizmatlar va test](/blog/ozbekcha-matnni-ovozga-aylantirish/) maqolasidagi xizmatlarni va [ElevenLabs biznes uchun: ovoz, dublyaj va klonlash qoidalari](/blog/elevenlabs-biznes-uchun/) qoidalarini solishtiring. To‘lashdan oldin doimo namunani tinglang.

### Google Cloud Skills Boost

Google Cloud Skills Boost — kurslar va amaliy laboratoriyali Google’ning o‘quv platformasi. U konsolda ishlaydigan dasturchi yoki analitikka mos; katalogi va har bir kursning bepul yoki pullikligini uning o‘z saytidan o‘qing.

## Byudjet ogohlantirishlari: ortiqcha to‘lamaslik

Cloud Billing hujjatida ochiq aytilgan: faqat ogohlantiradigan byudjet foydalanish yoki xarajatni avtomatik cheklamaydi. Odatiy bo‘yicha ogohlantirishlar byudjetning 50%, 90% va 100% da ishga tushadi, prognozga asoslangan ogohlantirish qo‘shish mumkin; bildirishnomalar billing administratorlariga emailga boradi, dasturiy bildirishnomalarni Pub/Sub orqali yuborish mumkin ([byudjetlar qo‘llanmasi](https://docs.cloud.google.com/billing/docs/how-to/budgets)). Birinchi kun chek-listi:

1. Billing akkauntda kichik summaga byudjet yarating.
2. Kamida ikkita email qo‘shing, ularning biri egasiniki bo‘lsin.
3. Har maqsad uchun bitta loyiha, aniq nom bilan.
4. Test resurslarni o‘sha kuni o‘chiring.
5. Birinchi oyda billing hisobotini haftada bir ko‘ring.

## Level Marketing tajribasi: ma’lumot reklamani lid bilan bog‘lasagina foydali

Level Marketing — Toshkentdagi 3 yillik agentlik, 25+ mutaxassis. 200+ loyihada Meta reklama kabinetlarida 700 000 dollardan ortiq byudjetni boshqarganmiz, egasi javob olishi kerak bo‘lgan savol esa bitta zanjirga keladi: reklama, lid, qo‘ng‘iroq, sotuv. BigQuery kabi ombor faqat shu zanjirni yopishga yordam bersagina qurishga arziydi.

- Avval savolni, keyin vositani tanlang. «Qaysi manba to‘lovchi mijoz olib keladi» reklama xarajati, lid manbasi va sotuv statusini talab qiladi; «nechta lid» ancha kamini talab qiladi va jadvalga sig‘adi.
- Manba teglarini birinchi kundan izchil yuriting, shunda ma’lumotlarni keyin birlashtirish mumkin.
- Sotuv tomonini qo‘shing. O‘z CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi; ma’lumotlaringizga ham shu mantiq tegishli: qo‘ng‘iroq statusi yo‘q lid tugallanmagan satr.
- Jadval yoki Looker Studio bilan boshlang, omborga faqat jadval endi ochilmay qolganda o‘ting.

Biz raqamlarni o‘z materialimizda o‘rganamiz: o‘zimizning taxminan 3 000 ta reklama videomizni matnga o‘girdik, hook rate, hold rate va lid narxini solishtirdik, hook va video uzunligi qoidalarimiz shu solishtirishdan kelib chiqqan. Oylik hisobotimiz mijoz ofisida shaxsan taqdim etiladi, 6 bosqichli jarayonimiz esa B nuqtasi bo‘yicha hisobot bilan tugaydi. Reklamangiz va lid yo‘liga tashqaridan qarashni istasangiz, bepul audit so‘rang: [ariza qoldiring](/ariza/).

## Shartli misol: BigQuery kerakmi?

Shartli misol: klinika ikki kanalda oyiga 20 000 000 so‘m reklamaga sarflaydi va oyiga taxminan 600 ta lid oladi. 600 qatorli jadval va kunlik xarajat Google Sheets’ga sig‘adi, BigQuery’ning Free Tier’i (1 TiB so‘rov) esa umuman tegilmaydi. Ombor bir nechta reklama akkaunti, CRM eksporti va ularni har kuni avtomatik birlashtirish zarur bo‘lganda o‘zini oqlay boshlaydi. Raqamlar hisob uchun o‘ylab topilgan.

## Savol-javob

### Google Cloud bepulmi?

Qisman. Rasmiy sahifada 90 kunlik $300 sinov krediti va tanlangan mahsulotlar uchun oylik Free Tier tasvirlangan; undan oshganiga ishlatilgan hajm bo‘yicha to‘lanadi.

### Google Cloud Console nima?

Loyihalar yaratish, xizmatlarni yoqish va billingni kuzatish uchun veb-panel. Dasturchilar unda ishlaydi; egasiga u hisob va kirishni nazoratda ushlash uchun kerak.

### Google Cloud Text-to-Speech o‘zbek tilini qo‘llaydimi?

Rasmiy ovozlar ro‘yxatida 2026-yil dekabr holatiga o‘zbek ovozi ko‘rsatilmagan; loyihani unga tayanib rejalashtirishdan oldin ro‘yxatni yana tekshiring.

### Reklama ma’lumotlarim uchun BigQuery’dan foydalansam bo‘ladimi?

Ha, dasturchi yuklashni sozlasa. Avval jadval va Looker Studio yetarli emasmi, shuni tekshiring.

## Xulosa

Google Cloud — texnik vazifalar uchun asboblar qutisi, korporativ pochta yoki saqlash o‘rnini bosmaydi. Uni aniq vazifa, ogohlantirishli byudjet va kompaniyaga tegishli billing bilan oching. Level Marketing’ning bepul auditi reklamadan lidgacha zanjiringizga ma’lumotlar ombori umuman kerak-kerakmasligini ko‘rsatishi mumkin.

## Shu mavzuda yana

- [Google Workspace nima: tariflar, 8 xodim narxi va admin](/blog/google-workspace-biznes-uchun/)
- [Google AI Studio: biznes uchun nima va qanday foydalanish](/blog/google-ai-studio/)
- [Firebase nima: Spark va Blaze narxi, push-xabar va analitika](/blog/firebase-biznes-uchun/)
