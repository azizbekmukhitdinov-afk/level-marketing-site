---
title: ChatGPT API kalitini olish va xavfsiz saqlash: 6 qadam
description: ChatGPT API kalitini olish va xavfsiz saqlash: OpenAI platformasida kalit yaratish, oylik limit, avto to‘ldirishni nazorat qilish va sizib chiqsa nima qilish.
date: 2026-12-27
slug: chatgpt-api-kalitini-olish-va-xavfsiz-saqlash
type: article
tags: OpenAI, API kalit, xavfsizlik, sun’iy intellekt
key: chatgpt-api-kalitini-olish-va-xavfsiz-saqlash
rubric: biznes
cohort: biz3
---

ChatGPT API kalitini olish uchun OpenAI API platformasida hisob ochasiz, to‘lov balansini to‘ldirasiz, loyiha kaliti yaratasiz va uni muhit o‘zgaruvchisi yoki parol menejerida saqlaysiz. ChatGPT obunasi API uchun to‘lov emas. Kalit — pul sarflaydigan parol, shuning uchun limit va nazorat shart.

## API kalit ChatGPT obunasidan nimasi bilan farq qiladi

ChatGPT ilovasi obunasi va API alohida hisoblanadi: API’da ishlatilgan miqdorga qarab balansdan pul yechiladi. Kalit dasturingizga (bot, jadval, n8n) modelga so‘rov yuborish huquqini beradi. Umumiy tushuncha uchun [API kalit nima](/blog/api-kalit-nima/) maqolasi.

OpenAI’ning [qo‘llab-quvvatlanadigan davlatlar ro‘yxatida](https://developers.openai.com/api/docs/supported-countries) 2026-yil dekabr holatiga O‘zbekiston bor. Karta qabul qilinishini to‘lov sahifasida tekshiring.

## Kalitni olish qadamlari

Kalit olish bir necha daqiqalik ish.

1. platform.openai.com da hisob oching va ikki bosqichli tasdiqni yoqing.
2. Loyiha (project) yarating, masalan «Telegram bot».
3. Billing bo‘limida balans to‘ldiring. Yordam sahifalarida ko‘rsatilgan eng kichik xarid 5 dollar, sukut bo‘yicha 10 dollar; joriy qiymatni to‘lov oynasida tekshiring.
4. API Keys sahifasida loyiha kalitini yarating, ruxsatlarini toraytiring, iloji bo‘lsa amal muddati qo‘ying.
5. Kalitni darhol parol menejeriga yoki server sozlamasiga ko‘chiring.
6. Kichik so‘rov bilan tekshiring va Usage sahifasida sarfni ko‘ring.

[OpenAI yordam sahifasiga](https://help.openai.com/en/articles/8264644-how-can-i-set-up-prepaid-billing) ko‘ra (2026-yil dekabr holatiga) sotib olingan kreditlar bir yildan keyin kuyadi va odatda qaytarilmaydi, shuning uchun keraklidan ortiq to‘ldirmang. Avtomatik to‘ldirish sozlash paytida yoqilgan bo‘lishi mumkin — istamasangiz o‘chiring.

## Sarfni cheklash

Ogohlantirish pulni to‘xtatmaydi, qat’iy limit kerak. OpenAI [tavsiyasi](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety): tashkilot yoki loyiha uchun oylik limit qo‘yib, uni majburiy (hard enforcement) qiling. Majburiy limit kerakli so‘rovlarni ham to‘xtatishi va ozgina oshib ketishi mumkin, chunki u bir zumda ishlamaydi.

| Choralar | Nimadan himoya qiladi |
|---|---|
| Oylik majburiy limit | sizib chiqqan kalit katta hisob qilishidan |
| Har loyihaga alohida kalit | bitta xato hammasini to‘xtatishidan |
| Ruxsatni toraytirish | ortiqcha amallardan |
| Amal muddati | unutilgan eski kalitdan |
| IP ro‘yxati (server bo‘lsa) | boshqa joydan foydalanishdan |

Kichik biznes uchun shartli misol: oyiga 20 dollar limit, 70 foizda ogohlantirish, haftada bir marta Usage sahifasini ko‘rish.

## Kalitni qayerda saqlash

Kalit kodda yoki jadval katagida turmaydi. Server yoki kompyuterda `OPENAI_API_KEY` muhit o‘zgaruvchisi, jamoada parol menejeri, n8n’da credential ishlatiladi. Brauzer yoki telefon ilovasi ichiga kalit qo‘ymang: uni foydalanuvchi ko‘rib oladi. So‘rovni o‘z serveringiz orqali yuboring.

Xodimlarga bitta kalitni bermang. OpenAI kalitni bo‘lishishni qo‘llab-quvvatlamaydi: har kimni hisobga a’zo sifatida taklif qilib, alohida kalit bering. Parol menejeri haqida [Bitwarden](/blog/bitwarden-biznes-uchun/) misol bo‘la oladi.

## Xarajatni oldindan taxmin qilish

Model matnni tokenlarga bo‘lib hisoblaydi, kiruvchi va chiquvchi tokenlar narxi alohida bo‘ladi. Shu sabab uzun ko‘rsatma va katta suhbat tarixi har so‘rovda qayta to‘lanadi. Aniq tarifni faqat rasmiy narx sahifasidan oling.

Hisoblash formulasi: oylik xarajat = so‘rovlar soni × (kiruvchi token × kiruvchi narx + chiquvchi token × chiquvchi narx). Shartli misol: oyiga 2 000 so‘rov, har biri taxminan 1 000 kiruvchi va 300 chiquvchi token bo‘lsa, jami 2 million kiruvchi va 600 ming chiquvchi token chiqadi. Shu ikki raqamni tanlagan modelingiz narxiga ko‘paytiring va ustiga zaxira qo‘shing. Birinchi haftadan keyin taxminni haqiqiy sarf bilan solishtiring.

## Jamoada kalit tartibi

Kim kalit yarata olishi, qaysi loyiha uchun ekanligi va qachon bekor qilinishi yozilsin. Sinov va ishchi loyihani ajrating: sinovda limit kichik, ishchida esa nazorat kuchli bo‘ladi. Kalit nomiga vazifa va sanani kiriting, masalan «telegram-bot-2027-01», shunda ro‘yxatda notanish kalit darhol ko‘rinadi.

## Level Marketing tajribasi: kalit ham pul, ham mijoz ma’lumoti

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri bozorda, 25 dan ortiq mutaxassis va 200 dan ortiq loyiha. Reklama kabinetlarida $700 000 dan ortiq byudjetni boshqarganmiz va pul bilan bog‘liq kirishlarda bitta qoidani foydali deb bilamiz.

Maslahatimiz: har bir kirishning egasi, limiti va o‘chirish sanasi yozilgan bitta ro‘yxat yuriting. Frilanser yoki xodim ketganda ro‘yxatdagi kalitlarni o‘sha kuni bekor qiling. Kalit ulangan botga mijoz telefoni tushsa, endi bu faqat hisob emas, shaxsiy ma’lumot ham.

CRM imizda qo‘ng‘iroqlarni tekshiradigan AI yordamchi bor; har qanday AI ulanishida nima yuborilayotganini odam bilishi kerak deb hisoblaymiz. Reklama va avtomatlashtirish zanjirini ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Kichik jamoa uchun bu ro‘yxat oddiy jadval bo‘lishi mumkin: kalit nomi, qaysi loyiha, kim yaratgan, limit, oxirgi tekshirilgan sana. Jadvalga kalitning o‘zi yozilmaydi.

## Kalit sizib chiqsa nima qilish

Darhol harakat qiling, kutish qimmatga tushadi.

1. API Keys sahifasida yangi kalit yarating, dasturlarga qo‘ying va eskisini bekor qiling.
2. Usage sahifasida notanish sarfni tekshiring.
3. Kalit tushgan joyni (GitHub, chat, skrinshot) topib o‘chiring, lekin o‘chirish yetarli emas: kalit baribir bekor qilinsin.
4. Notanish faollikni OpenAI yordam xizmatiga xabar qiling, to‘liq kalitni yubormang.
5. Sababni yozib qo‘ying va qoidani tuzating.

## Ko‘p uchraydigan xatolar

Kalitni kod bilan birga GitHub’ga yuklash; bitta kalitni hamma joyda ishlatish; limitsiz avtomatik to‘ldirishni yoqib qo‘yish; frilanserga shaxsiy kalitingizni berish. Frilanserni loyihaga a’zo qiling va ish tugagach chiqaring. Narx va token hisobini [AI API xarajatlari](/blog/ai-api-biznes-uchun/) maqolasida o‘qing.

## Birinchi sinovdan keyingi tekshiruv

Bir haftadan so‘ng Usage sahifasini oching: sarf kutilganidan yuqorimi, qaysi loyiha va model ko‘proq ishlatgan? Farq katta bo‘lsa, so‘rov takrorlanib qolgan sikl yoki juda uzun suhbat tarixini qidiring.

## Savol-javob

### Kalit bepulmi?

Kalit yaratish bepul, so‘rovlar esa balansdan to‘lanadi.

### Kalit qayta ko‘rsatiladimi?

Yaratilganda darhol saqlab oling; ko‘rsatilmasa, yangisini yarating.

### Kalit bilan ChatGPT’ning o‘zidan foydalansa bo‘ladimi?

Yo‘q, kalit dasturlar uchun. ChatGPT ilovasi alohida obuna bilan ishlaydi.

### Bepul muqobil bormi?

Sinov uchun [Gemini API](/blog/gemini-api-ni-bepul-sinab-korish/) da bepul daraja mavjud.

## Xulosa

Alohida loyiha, tor ruxsat, majburiy limit va xavfsiz saqlash — to‘rt narsa ko‘p xatarni yopadi. Avtomatlashtirishni qaysi jarayondan boshlashni bilmasangiz, bepul auditdan boshlang.

## Shu mavzuda yana

- [API kalit nima: qayerdan olinadi va qanday himoyalanadi](/blog/api-kalit-nima/)
- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/)
