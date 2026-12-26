---
title: Amazon Bedrock nima va qanday ishlatiladi: narx va start
description: Amazon Bedrock nima: AWS orqali tayyor AI modellarni API bilan ishlatish xizmati. Narx mantig‘i, boshlash, bepul kredit va xavfsizlik.
date: 2026-12-26
slug: amazon-bedrock-nima-va-qanday-ishlatiladi
type: article
tags: amazon bedrock, aws, ai modellar, api
key: amazon-bedrock-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Amazon Bedrock — AWS’ning turli kompaniyalar tayyor AI modellarini bitta API orqali ishlatish xizmati. O‘z serveringizda model o‘rnatmaysiz: so‘rov yuborasiz, javob olasiz va foydalanganingiz uchun to‘laysiz. Unda modellarni hujjatlaringizga ulash va agent qurish imkoniyatlari ham bor. Asosan dasturchilar va AWS’da ishlaydigan kompaniyalar uchun.

## Amazon Bedrock nima uchun kerak

U AI’ni mahsulot yoki ichki jarayonga server boshqarmasdan qo‘shish uchun kerak. [Rasmiy sahifada](https://aws.amazon.com/bedrock/) u AI-ilova va agentlarni ishlab chiqarish miqyosida qurish platformasi deb tavsiflanadi. Odatiy vazifalar:

- mijozlarga hujjatlaringiz asosida javob beruvchi chat;
- hisobot va qo‘ng‘iroq matnlarini qisqartirish;
- mahsulot tavsiflari va tarjima qoralamalari;
- ko‘p qadamli ishni bajaradigan agent.

## Asosiy tushunchalar

| Atama | Ma’nosi |
|---|---|
| Model | javob beradigan AI; bir nechta provayderdan |
| Token | matn bo‘lagi, to‘lov birligi |
| Region | so‘rov ishlanadigan AWS mintaqasi |
| Knowledge base | o‘z hujjatlaringizga ulash (RAG) |
| Guardrails | nomaqbul javob va ma’lumotni cheklash |

Hujjatlarga tayanish usuli [RAG nima](/blog/rag-nima/) maqolasida sodda tushuntirilgan.

## Qanday boshlanadi: 6 qadam

1. AWS hisobini oching va ko‘p bosqichli kirishni (MFA) yoqing.
2. IAM’da alohida foydalanuvchi yoki rol yarating, faqat kerakli ruxsat bering.
3. Bedrock konsolida mintaqani tanlang va mavjud modellarni ko‘ring.
4. Sinov maydonida bir nechta real savolni sinang.
5. Budjet ogohlantirishini sozlang.
6. Dasturchi SDK orqali ilovaga ulaydi.

Modellar va funksiyalar barcha mintaqalarda bir xil emas, shuning uchun avval hujjatni tekshiring. Umumiy AWS tushunchalari uchun [AWS nima](/blog/aws-biznes-uchun/) maqolasi foydali.

## Narxi va bepul kredit

To‘lov asosan foydalanishga qarab, matn modellarida token bo‘yicha; har model narxi boshqacha. Aniq raqamni [rasmiy narx sahifasidan](https://aws.amazon.com/bedrock/pricing/) oling. [AWS Free Tier sahifasiga ko‘ra](https://aws.amazon.com/free/), yangi mijozlar 200 dollargacha kredit olishi mumkin: hisob ochilganda 100 dollar, xizmatlarni sinab yana 100 dollargacha; bepul reja 6 oy yoki kredit tugaguncha amal qiladi. Kredit qaysi modellarga qo‘llanishini shartlardan tekshiring.

Shartli hisob: 1 000 ta so‘rov, har biriga 1 500 kirish va 500 chiqish tokeni bo‘lsa, jami 1,5 million kirish va 0,5 million chiqish tokeni bo‘ladi. Har birini o‘z narxiga ko‘paytiring va qo‘shing.

## Level Marketing tajribasi: xarajatni liddan boshlab hisoblang

Level Marketing — Toshkentdagi marketing agentligi; $600 000 dan ortiq reklama byudjetini boshqarganmiz va raqamni har oy mijozga shaxsan tushuntiramiz. Bedrock bo‘yicha xizmat ko‘rsatmaymiz, ammo AI xarajatini reklama xarajati kabi nazorat qilishni tavsiya etamiz.

Reklamada biz «bitta ariza qancha turadi» deb so‘raymiz: kabinetlarimiz bo‘yicha Meta lid formasida elektronika do‘konlarida o‘rtacha $0,39, B2B va ishlab chiqarishda $1,89 — bular reklama raqamlari, sotuv emas. AI’da ham shunday: bitta foydali javob yoki bitta qayta ishlangan ariza qanchaga tushganini hisoblang. Arzon model yetarli bo‘lsa, qimmatini ulamang. Qaysi jarayonga avtomatlashtirish kerakligini birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

Shu hisobni oyning oxirida qayta qiling va rejaga solishtiring: farq katta bo‘lsa, qaysi so‘rov turi ko‘p token yutayotganini jurnaldan toping. Bu hisobni oyiga bir marta yangilang.

## Misol: mahsulot savollariga yordamchi

Shartli misol: Toshkentdagi elektr asboblari do‘koni katalog va kafolat shartlarini yuklaydi. Yordamchi «drel uchun kafolat qancha?» degan savolga faqat hujjatdan javob beradi, topilmasa menejerga uzatadi. Narx va qoldiq 1C yoki jadvaldan olinadi, model o‘ylab topmasin. Ishga tushirishdan oldin 40 ta real savol bo‘yicha sifat tekshiriladi.

## Xavfsizlik

Kirish kalitlarini kodda saqlamang, MFA va minimal ruxsatdan foydalaning, jurnallarni yoqing. Mijozlarning shaxsiy ma’lumotini yuborishdan oldin qaysi mintaqada ishlanishini va mahalliy talabni yurist bilan tekshiring. Modelning javobi xato bo‘lishi mumkin: pul, tibbiy va huquqiy masalada odam tasdig‘i shart.

## Xarajatni nazorat qilishning amaliy usullari

Bulut xizmatida eng katta xavf — kutilmagan hisob. Shuning uchun birinchi kunning o‘zida bir necha qoida o‘rnating. Oylik budjet va 50, 80 va 100 foizda ogohlantirish qo‘ying. Sinov va ishchi muhitni ajrating. Har so‘rovga javob uzunligi chegarasini bering. Takrorlanadigan savollarga javobni keshlang. Suhbat tarixini to‘liq emas, qisqartirib yuboring. Oddiy tasniflash ishiga kichik model, murakkab matnga kattarog‘ini ishlating.

| Belgi | Sabab | Chora |
|---|---|---|
| Hisob to‘satdan oshdi | kalit sizgan yoki tsikl | kalitni o‘chirish, jurnalni ko‘rish |
| Javob juda uzun | chegara yo‘q | max token qo‘yish |
| Bir savol ko‘p chaqiriladi | qayta urinish xatosi | kodni tekshirish |
| Sifat past | noto‘g‘ri model yoki prompt | sinov to‘plamida solishtirish |

## Ishlab chiqarishga chiqarishdan oldin

Kamida bitta kishi mas’ul bo‘lsin: xatolarni kim ko‘radi, mijozga noto‘g‘ri javob ketsa kim tuzatadi va xizmatni kim vaqtincha o‘chiradi. Foydalanuvchiga u AI bilan gaplashayotganini ochiq ayting va istalgan payt odamga o‘tish yo‘lini bering.

## Muqobillar

Google muhitida [Vertex AI (Gemini platform)](/blog/vertex-ai-nima-va-qanday-ishlatiladi/), Microsoft muhitida Microsoft Foundry. Kichik jamoaga model provayderining to‘g‘ridan-to‘g‘ri API’si yoki tayyor chatbot xizmati soddaroq bo‘lishi mumkin. [API nima](/blog/api-nima/) — ulanishning asosiy tushunchasi.

Sinov yakunida foydalanilmayotgan resurs va kalitlarni o‘chiring, budjet ogohlantirishi esa yoqilgan holda qolsin. Qaror va natijani bir sahifada yozib, keyingi loyiha uchun saqlang: nima ishladi, nima ishlamadi va qancha turdi. Shu yozuv keyingi safar model tanlashni ancha tezlashtiradi va bir xil xatoni takrorlashdan saqlaydi.

Hujjatlar yangilanganda bilim bazasini ham qayta yuklang, aks holda yordamchi eski narx yoki eski kafolat shartini aytishi mumkin. Buning uchun mas’ul xodim va oylik tekshiruv kunini belgilang.

## Savol-javob

### Bedrock bepulmi?

To‘liq bepul emas. Yangi AWS mijoziga kredit berilishi mumkin, keyin ishlatganingizga to‘laysiz.

### Model o‘rgatsa bo‘ladimi?

Ayrim modellarda moslashtirish bor, lekin ko‘p vazifada hujjat ulash (RAG) va yaxshi prompt yetadi.

### Dasturchisiz boshlasa bo‘ladimi?

Konsolda sinash mumkin, mahsulotga ulash uchun dasturchi kerak.

### O‘zbek tilida ishlaydimi?

Til sifati modelga bog‘liq. Bir necha modelni bir xil o‘zbekcha savollarda solishtiring.

## Xulosa

Bedrock AWS’da turli modellarni bitta joydan ishlatish yo‘li. Kichik vazifa, budjet chegarasi va sifat testi bilan boshlang. Marketingda qaysi qadamni avtomatlashtirishni bilmasangiz, [bepul auditdan](/ariza/) foydalaning.

## Shu mavzuda yana

- [AWS nima: Free Tier, EC2, S3, Lightsail va hisob nazorati](/blog/aws-biznes-uchun/)
- [RAG nima: AI’ni o‘z hujjatlaringizga ulash usuli](/blog/rag-nima/)
- [API nima: oddiy misollar bilan biznes uchun tushuntirish](/blog/api-nima/)
