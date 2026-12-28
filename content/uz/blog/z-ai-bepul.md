---
title: Z AI bepulmi: bepul chat, bepul API modellar va chegaralar
description: Z AI bepulmi: brauzerdagi chat, narxi 0 bo‘lgan GLM Flash API modellari, pullik bo‘lgan narsalar, ma’lumot sozlamasi va to‘lov hisobi so‘mda.
date: 2026-12-23
slug: z-ai-bepul
type: article
tags: Z AI bepul, z.ai, GLM, bepul API, chatbot
key: z-ai-bepul
rubric: biznes
cohort: reach
---

Ha, Z AI ikki yo‘l bilan bepul: [chat.z.ai](https://chat.z.ai) brauzerdagi chat sifatida ochiladi, dasturchilar uchun esa [rasmiy narx jadvalida](https://docs.z.ai/guides/overview/pricing) uchta Flash modeli API orqali bepul ko‘rsatilgan. Kuchli GLM-5 oilasi API’da va kod uchun obuna pullik.

Bu mustaqil qo‘llanma, Z.ai’niki emas. Ma’lumot 2026-yil dekabr holatiga. Manzil, telefon va kompyuter dasturi haqida: [Z AI yuklab olish](/blog/z-ai-yuklab-olish/).

## Ikki xil “bepul”ni ajrating

| Yo‘l | Kimga | Nima bepul | Nima bepul emas |
|---|---|---|---|
| chat.z.ai | oddiy foydalanuvchi | brauzerdagi suhbat | kod obunasi alohida |
| API (dasturchi) | sayt yoki bot yasayotgan | GLM-4.7-Flash, GLM-4.5-Flash, GLM-4.6V-Flash | qolgan modellar, web qidiruv |

Sayt o‘zini GLM-5.3-Flash asosidagi yordamchi deb tanishtiradi. Chat uchun kunlik xabar limiti rasmiy hujjatlarda yozilmagan, shuning uchun “cheksiz” degan gapga tayanmang: chegaraga duch kelsangiz, ekrandagi xabarni o‘qing.

## Bepul API modellari

[Narx jadvalida](https://docs.z.ai/guides/overview/pricing) 1 million token uchun “Free” deb ko‘rsatilganlar:

| Model | Vazifa | Kirish va chiqish |
|---|---|---|
| GLM-4.7-Flash | matn, kod, tarjima | bepul |
| GLM-4.5-Flash | matn, fikrlash, kod | bepul |
| GLM-4.6V-Flash | rasm bilan ishlash | bepul |

Ayrim pullik modellarda “saqlash vaqtincha bepul” degan ustun bor, bu model bepul degani emas. Web Search vositasi ham alohida: har bir so‘rov $0,01. Tezlik va bir vaqtdagi so‘rovlar chegarasi hisobingiz kabinetida ko‘rinadi.

## Sinov: bitta bepul so‘rov

API kalitini kabinetda yaratasiz. Kalitni sayt kodiga yoki umumiy chatga yozmang.

```
curl https://api.z.ai/api/paas/v4/chat/completions \
  -H "Authorization: Bearer $ZAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"glm-4.7-flash","messages":[{"role":"user","content":"Do‘kon uchun 3 ta qisqa e’lon yoz"}]}'
```

O‘zbekcha javobni albatta o‘qib tekshiring: arzon va kichik modellarda grammatika va atamalar xato chiqishi mumkin.

## Ma’lumot sozlamasi: bitta bosishga arziydi

[Maxfiylik siyosatiga](https://docs.z.ai/legal-agreement/privacy-policy) ko‘ra, oddiy (consumer) xizmatda so‘rov va javoblaringiz modelni yaxshilash uchun ishlatilishi mumkin; sozlamalardan yoki user_feedback@z.ai orqali voz kechsa bo‘ladi. API orqali yuborilgan ma’lumotdan model o‘rgatishda foydalanilmaydi (suiiste’molni oldini olish kabi istisnolar bilan). Ma’lumot asosan Singapurda qayta ishlanadi. 18 yoshdan kichiklarga ota-ona ruxsati kerak.

## Level Marketing tajribasi: bepul modelga qaysi ishni berish

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 25 dan ortiq mutaxassis va 200 dan ortiq loyiha. Bizning CRM’imizdagi AI-yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz lidlarni eslatadi.

Maslahatimiz: bepul modelni qoralama ishlariga bering — e’lon variantlari, sarlavha, savol-javob ro‘yxati, matnni qisqartirish. Mijoz ismi, telefoni va shartnomasini bepul chatga tashlamang: kerak bo‘lsa, uydirma ma’lumot bilan sinang. Natijani har doim odam o‘qisin, narx va muddat xatosi reklamada qimmatga tushadi. Bitta so‘rovni ikki marta berib, javoblarni solishtirish ham foydali.

Reklama matnidan keyin ariza kelmasa, muammo odatda boshqa joyda bo‘ladi. [Bepul audit uchun ariza qoldiring](/ariza/).

## Bepul yetmay qolsa

Pullik API’da, masalan, GLM-5.3-Flash 1 million kirish tokeni uchun $0,15, chiqish uchun $0,50 turadi. Kod agentlari uchun GLM Coding Plan oyiga $18 dan boshlanadi ([hujjat](https://docs.z.ai/devpack/overview)); u oddiy chat uchun kerak emas.

Shartli hisob: botingiz oyiga 1 000 so‘rov oladi, har biriga 1 000 kirish va 500 chiqish tokeni. Jami 1 mln kirish va 0,5 mln chiqish: $0,15 + $0,25 = $0,40. Markaziy bankning 23.12.2026 kursida (1 $ ≈ 12 058 so‘m) taxminan 4,8 ming so‘m. Ya’ni kichik bot uchun xarajatni token emas, ishlab chiqish va tekshirish vaqti belgilaydi.

Yana bir eslatma: chatdagi veb-sayt yaratish funksiyasi bilan chiqarilgan saytni Z.ai alohida ruxsatisiz tijoriy maqsadda ishlatib bo‘lmaydi, tarif sotib olish ham o‘zi ruxsat bermaydi ([shartlar](https://docs.z.ai/legal-agreement/terms-of-use)).

## Qaysi ish uchun qaysi yo‘l

| Vazifa | Tanlov |
|---|---|
| Bir martalik matn yoki tarjima | brauzerdagi chat |
| Saytga yordamchi bot sinovi | Flash API |
| Katta loyiha kodida ishlaydigan agent | pullik kod rejasi |
| Mijozlarning shaxsiy ma’lumoti bor ish | avval shartlar va rozilik, keyin vosita tanlanadi |

Chatdan boshlang: javob sifati sizga yoqmasa, API ulashga vaqt sarflashning hojati yo‘q.

## Muammo va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| API pul so‘rayapti | pullik model tanlangan | model nomida “flash” va jadvalda “Free” ekanini tekshiring |
| So‘rov rad etildi | tezlik chegarasi | kutib, so‘rovlarni siyraklashtiring |
| Kalit ishlamaydi | eski yoki boshqa turdagi kalit | standart API kaliti va kod rejasi kaliti alohida |
| Javob sifati past | kichik model | so‘rovga namuna qo‘shing |

Boshqa bepul yordamchilar haqida: [Qwen AI nima](/blog/qwen-biznes-uchun/).

## Savol-javob

### Z AI free tier qancha token beradi?

Flash modellari narx jadvalida bepul; umumiy token miqdori va’da qilinmagan, tezlik chegaralari amal qiladi.

### Z AI free trial bormi?

Flash modellar narx jadvalida muddat ko‘rsatilmagan holda bepul. Kod obunasi uchun alohida bepul sinov topmadik.

### Bepul Z AI bilan bot qilsa bo‘ladimi?

Ha, Flash API bilan sinov boti qilsa bo‘ladi. Ommaviy ishlatishdan oldin shartlarni o‘qing.

### Z AI chatbot o‘zbekcha javob beradimi?

O‘zbekcha yozib sinab ko‘ring; rasmiy sifat kafolati topmadik.

## Shu mavzuda yana

- [Z AI yuklab olish: rasmiy manzil, telefon va kompyuter](/blog/z-ai-yuklab-olish/)
- [DeepSeek biznes uchun: narx, xavfsizlik va 3 ish](/blog/deepseek-biznes-uchun/)
- [Qwen AI nima: bepul chat, o‘zbek tili va ochiq modellar](/blog/qwen-biznes-uchun/)
