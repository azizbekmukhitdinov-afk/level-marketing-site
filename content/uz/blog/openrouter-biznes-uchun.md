---
title: OpenRouter nima: yuzlab AI modelga bitta API, narx va komissiya
description: OpenRouter nima, kreditlar va komissiya qanday ishlaydi, bepul modellar limiti, chatbot yoki n8n uchun arzon model tanlash va ma’lumot siyosati sozlamalari.
date: 2026-12-11
slug: openrouter-biznes-uchun
type: article
tags: OpenRouter, AI API, n8n, chatbot, AI narxi
key: openrouter-biznes-uchun
rubric: biznes
---

OpenRouter — bu yuzlab AI modelga (OpenAI, Anthropic, Google, DeepSeek va boshqalar) bitta API kaliti va bitta hisob orqali ulanadigan xizmat. Siz kredit to‘ldirasiz, so‘rovni yuborasiz, model nomini o‘zgartirsangiz bo‘ldi: boshqa kod kerak emas. Narxni model egasi belgilaydi, OpenRouter markup qo‘shmaydi, lekin kredit to‘ldirishda komissiya oladi.

## OpenRouter nima va u oddiy ChatGPT obunasidan nimasi bilan farq qiladi

ChatGPT yoki Claude obunasi — odam uchun chat oynasi, oylik to‘lov bilan. OpenRouter esa dasturlar uchun: chatbotingiz, n8n jarayoningiz yoki ichki skriptingiz modelga so‘rov yuboradi, siz esa sarflangan tokenlar uchun to‘laysiz. Token nima va API qanday hisoblanishi haqida [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/) maqolasida yozganmiz, bu yerda faqat OpenRouter’ning o‘ziga xosligini ko‘ramiz.

Asosiy g‘oya: bitta “eshik”. Bugun arzon modeldan boshlaysiz, ertaga sifat yetmasa, kodda faqat model nomini almashtirasiz. Alohida OpenAI, Anthropic va Google hisobi, alohida to‘lov va kalitlar kerak emas.

## OpenRouter qanday ulanadi: OpenRouter API key va birinchi so‘rov

Hisob ochgach, kaliti (OpenRouter API key) yaratasiz. Tizim OpenAI kutubxonasi bilan mos: faqat manzilni almashtirasiz.

```
base_url = https://openrouter.ai/api/v1
Authorization: Bearer <OPENROUTER_API_KEY>
```

Model nomlari “kompaniya/model” ko‘rinishida yoziladi. Rasmiy hujjatlar [openrouter.ai/docs/quickstart](https://openrouter.ai/docs/quickstart)da. Kalitni hech kimga bermang va mijozga ko‘rinadigan kodga qo‘ymang: kalit sizning kreditingizga ulangan. Kalit bilan bog‘liq xavfsizlik qoidalari uchun alohida server o‘zgaruvchisidan foydalaning.

O‘zbekistondan ishlash haqida: biz OpenRouter’ning O‘zbekistonda ochilishi yoki to‘lov usullari bo‘yicha rasmiy bayonot topa olmadik. Saytga kira olishingiz va to‘lov o‘tishini bepul hisobda o‘zingiz tekshiring; “albatta ishlaydi” demaymiz.

## OpenRouter qanday to‘lanadi va komissiya qancha

OpenRouter’ning rasmiy savol-javob sahifasiga ko‘ra (2026-yil dekabr holatiga):

| Savol | Javob |
|---|---|
| Karta bilan kredit to‘ldirish komissiyasi | 5,5%, minimum 0,80 dollar |
| Kripto bilan | 5%, minimum yo‘q |
| Komissiya qo‘shiladimi | Ha, kredit summasi ustiga qo‘shiladi |
| Foydalanilmagan kredit | To‘ldirgandan keyin 24 soat ichida qaytarilishi mumkin, komissiya qaytmaydi |
| Kredit muddati | Bir yil o‘tgach tugatilishi mumkin |
| Model narxi | Token uchun, odatda 1 million token hisobida |

Misol: 10 dollar kredit uchun kartadan 10,80 dollar yechiladi. Kam to‘ldirishda minimum 0,80 dollar komissiya sezilarli bo‘ladi, shuning uchun juda kichik summalarni tez-tez to‘ldirish o‘rniga bir oyga yetadigan summani oling. Hozirgi shartlarni [OpenRouter FAQ](https://openrouter.ai/docs/faq)dan tekshiring, chunki komissiya o‘zgarishi mumkin.

“Bring your own key” (BYOK) deb nomlanuvchi variant ham bor: o‘z provayder kalitingizni ulaysiz. Rasmiy FAQ’ga ko‘ra, pullik hisobda oyiga 25 000 dollargacha bepul, undan oshgani uchun 5% olinadi. Kichik biznesga bu kamdan-kam kerak.

## Nega chatbot yoki n8n jarayoni bor biznes OpenRouter’dan foydalanadi

Uchta amaliy sabab:

1. **Modelni almashtirish bir qator o‘zgartirish.** Mijoz bilan chatda arzon model, hisobot tuzishda kuchli model.
2. **Bitta hisob va bitta balans.** Hisob-kitob oddiy, xarajatni bir joydan ko‘rasiz.
3. **Zaxira variant.** Rasmiy hujjat OpenRouter avtomatik fallback bilan ishlashini aytadi, ya’ni bir provayder uzilsa, so‘rov boshqasiga o‘tishi mumkin. Sozlamalarini hujjatdan o‘qing, biz bu yerda aniq parametr nomlarini va’da qilmaymiz.

[n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/) maqolasidagi jarayonda “AI” bloki aynan shu manzilga ulanadi. Misol: sayt formasidan lid keladi, n8n so‘rovni OpenRouter orqali arzon modelga yuboradi, u lidni toifalaydi (“issiq”, “sovuq”, “spam”), natija CRM’ga tushadi.

## Har vazifaga arzon model: shartli hisob

Shartli misol (narxlar taxminiy, haqiqiy narxni openrouter.ai/models sahifasida ko‘ring). Bizda Telegram yoki sayt chati bor: oyiga 3 000 suhbat, har birida ≈ 1 500 kirish tokeni va ≈ 300 chiqish tokeni.

- Kirish: 3 000 × 1 500 = 4,5 mln token; chiqish: 3 000 × 300 = 0,9 mln token.
- Arzon kichik model (shartli: kirish 0,15, chiqish 0,60 dollar/1 mln): 4,5 × 0,15 + 0,9 × 0,60 ≈ 1,2 dollar.
- Kuchli katta model (shartli: kirish 3, chiqish 15 dollar/1 mln): 4,5 × 3 + 0,9 × 15 = 27 dollar.

Farq ≈ 22 baravar. Shuning uchun qoida: oddiy toifalash, qisqa javob, tarjima uchun kichik model; murakkab tahlil va uzun matn uchun katta model. Birinchi variantni 50 ta real suhbatda sinab ko‘ring: yetarli bo‘lsa, katta modelga pul to‘lamang.

| Vazifa | Model sinfi |
|---|---|
| Lidni toifalash, spam filtri | kichik/arzon |
| FAQ asosidagi mijoz javobi | kichik, kerak bo‘lsa o‘rta |
| Shartnoma yoki hisobotni tahlil | katta, odam tekshiradi |
| Uzun hisobotni qisqartirish | o‘rta |

Modellar orasida DeepSeek kabi arzon variantlar ham bor; ularning maxfiylik jihatlari haqida [DeepSeek biznes uchun: narx, xavfsizlik va 3 ish](/blog/deepseek-biznes-uchun/) maqolasini o‘qing.

## OpenRouter bepul modellar: openrouter/free va limitlar

“Openrouter free models” va “openrouter/free” so‘rovlari bepul sinov haqida. Rasmiy FAQ’ga ko‘ra: kredit sotib olmagan hisobda bepul modellarga kuniga 50 so‘rov; kamida 10 kredit sotib olgan hisobda kuniga 1 000 so‘rov. “openrouter/free” — avtomatik ravishda bepul modelni tanlaydigan yo‘riqchi.

Bepul modellar test uchun yaxshi, lekin mijoz bilan ishlaydigan chatbot uchun tavsiya etmaymiz: ro‘yxat o‘zgaradi, tezlik va barqarorlik kafolatlanmaydi, bepul modellarda ma’lumot siyosati boshqacha bo‘lishi mumkin (quyida).

## Level Marketing tajribasi: AI’ni jarayonga qanday ulaymiz

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida boshqarilgan 700 000 dollardan ortiq byudjet. Reklama raqamlari bilan har kuni ishlagani uchun biz “model va narx”ni ham reklama kabi sinaymiz: kichik tajriba, o‘lchov, keyin kengaytirish.

Nima ishlashi haqida amaliy xulosa. Biz o‘z reklama videolarimizning 3 000 ga yaqinini matnga aylantirib, hook, ushlab turish va lid narxini solishtirganmiz. Maslahatimiz: oddiy va takrorlanuvchi vazifalar (matnni tozalash, guruhlash, tipik savollarga javob) odatda arzonroq modelga mos keladi, kuchli model esa yakuniy tahlil uchun kerak. Buni o‘z savollaringizda sinab ko‘ring.

O‘z CRM’imizda ham AI yordamchi bor: u sotuv qo‘ng‘iroqlarining sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Bizning tajribamizdagi ikkita qoida API bilan ishlashga ham mos:

| Qoida | Nima uchun |
|---|---|
| Javob tezligi muhim: lidga 30 daqiqa ichida javob beramiz | AI chatbot yoki toifalash shu birinchi javobni tezlashtiradi, lekin odam o‘rnini bosmaydi |
| Natijani odam tekshiradi | Model xato qilsa ham, mijozga noto‘g‘ri gap yetib bormasligi kerak |

Shu sababli mijozlarga ham avval kichik pilot, keyin kengaytirishni tavsiya qilamiz: xarajat oldindan ko‘rinadi, xavf kichik bo‘ladi. Chatbot yoki lid jarayoningizga AI ulashni rejalashtirsangiz, sxemani birga ko‘rib chiqamiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Ma’lumot siyosati: OpenRouter’da maxfiylikni qanday sozlash

Rasmiy FAQ’ga ko‘ra, sukut bo‘yicha OpenRouter faqat metama’lumotni (vaqt, model, token soni) yozadi, so‘rov va javob matnini saqlash faqat siz ruxsat bersangiz. Ruxsat bersangiz, narxga 1% chegirma beriladi. Lekin eng muhimi, modellarni provayderlar ishlatadi, shuning uchun uch toifa bor:

- **ZDR (zero data retention):** ishlov berilgandan keyin so‘rov va javob odatda saqlanmaydi;
- **Safety Retention:** faqat suiste’molni oldini olish uchun saqlanishi mumkin, o‘qitishda ishlatilmaydi;
- **Retention and Training:** provayder siyosatiga ko‘ra saqlanishi va o‘qitishda ishlatilishi mumkin.

Maxfiylik sozlamalarida yoki guardrail’larda “faqat ZDR” rejimini tanlash mumkin. Agar sozlamangiz bilan mos provayder topilmasa, so‘rov xato bilan qaytadi, jim ravishda yuborilmaydi. Mijoz telefonlari, shartnomalar va maoshlar uchun “faqat ZDR”ni yoqing yoki ularni umuman kiritmang. Qoidalar: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).

## OpenRouter’ni ishga tushirish: 6 qadam

- **1.** Hisob oching va bepul modellarda test qiling.
- **2.** Vazifani yozing: nima kiradi, nima chiqadi, oyiga qancha so‘rov.
- **3.** 3 ta model tanlang: arzon, o‘rta, kuchli.
- **4.** Har biriga 50 ta real misol bering va javoblarni qo‘lda baholang.
- **5.** Minimal summa (bir oyga yetadigan) kredit to‘ldiring va kalitga limit qo‘ying.
- **6.** Maxfiylik sozlamasini (ZDR) yoqing, haftada bir marta xarajatni ko‘ring.

## Kimga kerak, kimga kerak emas

- **Kerak:** chatbot, n8n, ichki skript, bir nechta model sinashi kerak bo‘lgan jamoa.
- **Kerak emas:** faqat odam yozadigan chat uchun (oddiy obuna yetadi); maxfiy ma’lumot bilan ishlab, siyosatni tekshira olmaydigan jamoa.
- **Xarajat nazorati:** [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/).

## Savol-javob

### OpenRouter nima?

Yuzlab AI modelga bitta API orqali kirish beradigan xizmat. Narxni model egasi belgilaydi, OpenRouter kredit to‘ldirishda komissiya oladi.

### OpenRouter bepulmi?

Bepul modellar bor: kredit sotib olmasangiz kuniga 50 so‘rov, kamida 10 kredit sotib olsangiz 1 000 so‘rov (rasmiy FAQ). Qolgan modellar pullik.

### OpenRouter O‘zbekistondan ishlaydimi?

Rasmiy tasdiqni topmadik. Hisob ochib, saytga kirish va to‘lovni o‘zingiz sinab ko‘ring.

### OpenRouter orqali yuborilgan ma’lumot saqlanadimi?

Sukut bo‘yicha so‘rov matni yozilmaydi, lekin provayderga bog‘liq. Maxfiy ma’lumot uchun faqat ZDR rejimini yoqing.

## Xulosa

OpenRouter — modelni oson almashtiriladigan, narx nazorat qilinadigan yagona eshik. Eng katta foyda: oddiy vazifalarni arzon modelga berish. Tartib: vazifa, 3 model, 50 real misol, kichik kredit, ZDR. Jarayoningizga AI ulashni birga rejalashtirish uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/)
