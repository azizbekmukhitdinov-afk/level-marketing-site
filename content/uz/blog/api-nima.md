---
title: API nima: oddiy misollar bilan biznes uchun tushuntirish
description: API nima: dasturlar bir-biri bilan qanday gaplashadi, turlari, so‘rov va javob misoli, sayt, CRM va to‘lov integratsiyasida foydasi hamda xavfsizlik.
date: 2026-12-25
slug: api-nima
type: article
tags: API, integratsiya, CRM, biznes
key: api-nima
rubric: biznes
cohort: biz
---

API (Application Programming Interface) — bu bir dasturning boshqa dasturdan ma’lumot so‘rashi yoki buyruq berishi uchun belgilangan qoidalar to‘plami. Masalan, saytdagi ariza API orqali CRM’ga o‘zi tushadi, onlayn do‘kon esa to‘lov xizmatidan to‘lov o‘tganini shu yo‘l bilan biladi. Odam ko‘rmaydi, dasturlar gaplashadi.

## API qanday ishlaydi

Restoran misolini o‘ylang: mijoz taom tanlaydi, ofitsiant buyurtmani oshxonaga olib boradi va tayyor taomni qaytaradi. API — ofitsiant: u so‘rovni qabul qiladi, ruxsatni tekshiradi va javob qaytaradi. Sizga oshxona ichini bilish shart emas.

Veb API’da so‘rov odatda manzil (URL), amal turi va ma’lumotdan iborat:

| Amal | Ma’nosi | Misol |
|---|---|---|
| GET | ma’lumot olish | mahsulot qoldig‘ini ko‘rish |
| POST | yangi yozuv yaratish | yangi ariza qo‘shish |
| PUT / PATCH | o‘zgartirish | holatni «to‘langan» qilish |
| DELETE | o‘chirish | eskirgan yozuvni o‘chirish |

## So‘rov va javob misoli

Javob ko‘pincha JSON shaklida keladi — bu o‘qish oson bo‘lgan matnli tuzilma. Shartli misol: saytdan CRM’ga yangi mijoz.

`POST /api/leads` so‘rovi bilan yuboriladi:

`{"name": "Aziza", "phone": "+998901234567", "source": "instagram"}`

Server javobi:

`{"id": 1542, "status": "created"}`

Agar telefon raqami noto‘g‘ri bo‘lsa, server xato kodi va sababini qaytaradi. 2 bilan boshlanadigan kodlar (masalan, 200) muvaffaqiyatni, 4 bilan boshlanadiganlari so‘rovdagi xatoni, 5 bilan boshlanadiganlari server muammosini bildiradi.

## API turlari

- **Ochiq (public)**: tashqi dasturchilar foydalanishi mumkin, ko‘pincha kalit bilan.
- **Hamkorlar uchun**: kelishilgan kompaniyalarga.
- **Ichki**: kompaniya o‘z tizimlarini bog‘laydi.

Texnik uslub bo‘yicha REST eng keng tarqalgan, GraphQL va boshqalar ham bor. Webhook — teskari yo‘l: hodisa sodir bo‘lganda tizim o‘zi sizning manzilingizga xabar yuboradi. Masalan, to‘lov o‘tishi bilan do‘kon xabardor bo‘ladi.

## Biznesda API qayerda kerak

| Vazifa | Nima ulanadi | Foydasi |
|---|---|---|
| Arizalar | reklama shakli va CRM | qo‘lda ko‘chirish yo‘q |
| To‘lov | sayt va to‘lov tizimi | holat o‘zi yangilanadi |
| Ombor | do‘kon va hisob tizimi | qoldiq to‘g‘ri |
| Xabar | CRM va Telegram bot | eslatma o‘zi boradi |
| AI | o‘z tizimingiz va model | javob qoralamasi |

Telegram orqali ariza olishni boshlash uchun [Telegram bot yaratish](/blog/telegram-bot-yaratish/) maqolasi qulay. AI modellarini API orqali ulash va narx nazorati [alohida maqolada](/blog/ai-api-biznes-uchun/).

## Level Marketing tajribasi: ariza yo‘qolmasligi

Biz — Level Marketing, Toshkentdagi 3 yillik agentlik. O‘z CRM tizimimizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlar haqida jamoaga eslatadi. Bunday vositalar ishlashi uchun arizalar va qo‘ng‘iroqlar bitta joyda to‘planishi kerak, aks holda eslatishga ma’lumot bo‘lmaydi.

Maslahatimiz: integratsiyani eng ko‘p qo‘lda ko‘chiriladigan joydan boshlang, odatda bu reklama arizalarining jadvalga yozilishi. Ariza kelgach 30 daqiqa ichida javob berish qoidasini belgilang va tizimga shu vaqtni kuzatishni qo‘shing. Reklama va arizalar oqimingizni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Oylik hisobotni mijoz ofisiga borib taqdim etamiz; arizalar qayerda qayd etilishi aniq bo‘lmasa, bunday suhbat ma’nosini yo‘qotadi: manbasi yozilmagan ariza bo‘yicha qaysi reklama ishlaganini aytib bo‘lmaydi. Shuning uchun integratsiyada manba maydonini albatta qo‘shing. Keyin ulanishni har bir o‘zgarishdan so‘ng qayta sinang.

## API integratsiyani buyurtma qilishdan oldin

1. Qaysi ikki tizim bog‘lanadi va qaysi maydonlar ko‘chadi.
2. Ikkala tizimda API bormi va tarifda ochiqmi.
3. So‘rovlar soni limiti qancha.
4. Xato bo‘lsa kim xabar oladi va ma’lumot qanday tiklanadi.
5. Kalitlar kimda va qanday saqlanadi.
6. Integratsiyani keyin kim qo‘llab-quvvatlaydi.

## Xavfsizlik

API kaliti — parol singari. Uni ochiq kod, chat yoki skrinshotga qo‘ymang, faqat serverda saqlang, keraklisidan ortiq ruxsat bermang va xodim ketganda yangilang. Mijoz ma’lumoti uzatilsa, shifrlangan (HTTPS) ulanish va qonun talablari shart: [shaxsga doir ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/). Oddiy qilib aytganda, API kaliti — dasturning «shaxsiy guvohnomasi».

## Misol: o‘quv markazida ariza yo‘li

Shartli misol bilan ko‘raylik. Markaz reklamadan oyiga 300 ta ariza oladi, har birini administrator jadvalga qo‘lda ko‘chiradi va bunga 2 daqiqa ketadi:

| Ko‘rsatkich | Qo‘lda | API orqali |
|---|---|---|
| Oyiga ketgan vaqt | 300 × 2 = 600 daqiqa (10 soat) | nazorat uchun 1 soat |
| Kechikish | keyingi kungacha cho‘zilishi mumkin | bir necha soniya |
| Xato raqam | ko‘chirishda paydo bo‘ladi | shakldagi tekshiruv ushlaydi |

Administrator soati 25 000 so‘m bo‘lsa, tejaladigan vaqt taxminan 225 000 so‘m. Asosiy foyda esa pulda emas: mijozga tezroq qo‘ng‘iroq qilinadi. Integratsiya narxini shu ikki foyda bilan solishtiring.

## Integratsiya usullari

- **Tayyor ulagich**: CRM’ning o‘zida reklama yoki messenjer ulanishi bo‘ladi, sozlash yetadi.
- **Kodsiz vositalar**: n8n, Make kabi xizmatlar qadamlarni chizma ko‘rinishida bog‘laydi.
- **Dasturchi yozgan kod**: murakkab shartlar, pul va katta hajm uchun.

Avval tayyor ulagich bor-yo‘qligini tekshiring: u eng arzon va barqaror yo‘l. Kodsiz vosita tanlasangiz, hisob kimning nomida ochilgani va ssenariy to‘xtasa kim xabar olishini yozib qo‘ying. Har qanday usulda avval sinov ma’lumoti bilan tekshirib, keyin haqiqiy arizalarni ulang.

## API hujjatini qanday o‘qish

Dasturchiga topshirishdan oldin ham hujjatni ko‘zdan kechirish foydali. To‘rt narsani qidiring: kirish usuli (kalit yoki token), mavjud amallar ro‘yxati, so‘rov limiti va narx, hamda xato kodlari. Sinov muhiti (sandbox) bor-yo‘qligini ham tekshiring: u haqiqiy pul va mijozlarga tegmasdan sinashga imkon beradi. Oxirgi yangilanish sanasiga qarang — eskirgan hujjat va to‘xtatilayotgan versiya keyin qo‘shimcha ish keltiradi.

## Savol-javob

### API va sayt farqi nimada?

Sayt odam uchun sahifa ko‘rsatadi, API esa dasturga ma’lumot beradi.

### API uchun dasturchi shartmi?

Oddiy ulanishlar uchun kodsiz vositalar yetishi mumkin. Murakkab yoki pul bilan bog‘liq oqimlar uchun dasturchi tavsiya etiladi.

### API bepulmi?

Xizmatga bog‘liq: ba’zilari tekin limit beradi, boshqalari so‘rov yoki oy uchun haq oladi. Rasmiy tarifni tekshiring.

### Limit tugasa nima bo‘ladi?

Server so‘rovni rad etadi yoki kutishni so‘raydi. Tizim qayta urinish va ogohlantirishni bilishi kerak.

## Xulosa

API dasturlarni bog‘lab, qo‘lda ishni kamaytiradi. Bitta og‘riqli joydan boshlang, kalitlarni himoya qiling. Jarayonni rejalash uchun [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Ochiq kodli AI model nima: open-weight farqi va tanlash](/blog/ochiq-kodli-ai-model-nima/)
