---
title: Google AI Studio bepulmi: nima tekin va limit qayerda tugaydi
description: Google AI Studio bepul nima beradi: tekin modellar va ovoz, rasm hamda video cheklovi, API kalit, limitni ko‘rish joyi va ma’lumotlardan foydalanish (dekabr 2026).
date: 2026-12-23
slug: google-ai-studio-bepul
type: article
tags: Google AI Studio, bepul tarif, Gemini API, API kalit, limit
key: google-ai-studio-bepul
rubric: biznes
cohort: reach
---

Ha, Google AI Studio bepul: [aistudio.google.com](https://aistudio.google.com) da mavjud hududlarda, jumladan O‘zbekistonda, foydalanish uchun pul olinmaydi. Ammo hamma model tekin emas. Gemini Helium va Hydrogen matn modellari hamda ovoz yaratish bepul, rasm, video va musiqa modellari esa pullik obuna yoki kalit talab qiladi.

Bu Google sahifasi emas, mustaqil qo‘llanma. Ma’lumotlar 2026-yil dekabr holatiga, Google hujjatlaridan olingan.

## Google AI Studio bepul tarifida nima bor

| Imkoniyat | Bepul | Izoh |
|---|---|---|
| Matn: Gemini Helium, Hydrogen, Flash modellari | ha | kunlik kvota «kamtarona» |
| Matndan nutq (TTS) | ha | 3.8 Flash TTS va Flash-Lite TTS |
| Jonli ovozli suhbat (Live) | ha | alohida Live modellar |
| Gemini Neon va Carbon | yo‘q | Pro/Ultra obunasi yoki pullik kalit |
| Rasm (Nano Banana) | yo‘q | Pro/Ultra yoki pullik kalit |
| Video (Gemini Omni) | yo‘q | bepul tarifda mavjud emas |
| Musiqa (Lyria) | yo‘q | Pro/Ultra yoki pullik kalit |

Manbalar: [obuna bo‘yicha ruxsatlar](https://ai.google.dev/gemini-api/docs/google-ai-plans) va [API narxlari](https://ai.google.dev/gemini-api/docs/pricing). Google hisoblash uchun «modest quota» deydi va aniq sonni jadval qilib bermaydi.

## Bepul limit qancha va qayerda ko‘rinadi

Limit uchta o‘lchovda hisoblanadi: daqiqadagi so‘rovlar (RPM), daqiqadagi kirish tokenlari (TPM) va kunlik so‘rovlar (RPD). Ulardan bittasi oshsa ham, so‘rov rad etiladi. Limit **kalitga emas, loyihaga** beriladi: bir loyihada uchta kalit ochsangiz, kvota ko‘paymaydi. Kunlik hisob Tinch okeani vaqti bilan yarim tunda yangilanadi.

Sizning loyihangizdagi aniq raqamlar [AI Studio limitlar sahifasida](https://aistudio.google.com/rate-limit) ko‘rinadi. Internetdagi «kuniga falon ming so‘rov» degan jadvallarga ishonmang: Google modellar bo‘yicha doimiy jadval e’lon qilmaydi ([limit hujjati](https://ai.google.dev/gemini-api/docs/rate-limits)).

## Bepul ovoz va video: nima chiqadi

**Ovoz generatori.** AI Studio’da TTS modellari bepul tarifda bor, shuning uchun reklama ssenariysi qoralamasini eshitib ko‘rsa bo‘ladi. O‘zbekcha talaffuzni har safar o‘zingiz tinglang. Ovozni reklamaga qo‘yish qoidalari: [AI ovoz reklamada](/blog/ai-ovoz-reklamada/).

**Video.** «AI Studio free video generator» deb qidirsangiz, umidingiz boshqacha bo‘lib chiqadi: hozir Gemini Omni video modeli bepul tarifda yo‘q. Video uchun bepul yo‘llar alohida: [Veo 3 bepul](/blog/veo-3-bepul/).

**Rasm.** Nano Banana AI Studio’da pullik, lekin Gemini ilovasida bepul limit ichida ishlaydi: [Nano Banana bepul](/blog/nano-banana-bepul/).

## Bepul API kalit nima uchun yetadi

API kalitini AI Studio’da karta kiritmasdan olasiz va bepul tarifda Gemini modellarini o‘z botingizga ulab sinaysiz. Ba’zi loyihalardan Google qo‘shimcha tasdiqlash so‘rashi mumkin. Kalit parol kabi: ochiq kodga, skrinshotga yoki chatga yozmang.

Sinov uchun yetadi, mijozlar bilan jonli ishlash uchun esa yetmasligi mumkin: limit kamayishi yoki o‘zgarishi mumkin. To‘lovli tarifga o‘tish billing akkaunt ulash bilan boshlanadi.

## Level Marketing tajribasi: bepul sinovda nimani o‘lchash kerak

Level Marketing Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Biz o‘zimizning 3 000 ga yaqin reklama videomizni matnga o‘girib, hook, ushlab turish va lid narxini solishtirganmiz. Shundan kelib chiqqan maslahat: AI chiqargan matnni «chiroyli» bahosida qoldirmang.

Bepul kvotada shunday sinov qiling: bitta mahsulot uchun 3 xil kirish jumlasi yozdiring, ularni kichik byudjetda reklamada sinang va har birining lid narxini yozib boring. Qaysi ko‘rsatma yaxshi natija bergan bo‘lsa, shuni saqlang. Mijoz telefonlari yoki shartnomalarni bu sinovga yuklamang. AI bilan yozilgan e’lonlaringizni birgalikda baholashimiz uchun [bepul auditga ariza qoldiring](/ariza/).

## Ma’lumotlaringiz bepul tarifda nima bo‘ladi

Eng muhim cheklov pul emas. [Google shartlariga](https://ai.google.dev/gemini-api/terms) ko‘ra, bepul xizmatda yuborgan matningiz va javoblar Google mahsulotlarini yaxshilash uchun ishlatiladi, ularni odam ko‘rib chiqishi mumkin (avval akkaunt va kalitdan ajratiladi). Google maxfiy va shaxsiy ma’lumot yubormaslikni so‘raydi. EEA, Shveytsariya va Buyuk Britaniyada tartib boshqacha, O‘zbekiston bu ro‘yxatda yo‘q.

Akkauntga faol billing ulangan bo‘lsa, AI Studio’dagi foydalanish ham pullik xizmat hisoblanadi va so‘rovlar mahsulotni yaxshilash uchun ishlatilmaydi. API shartlariga ko‘ra, API’dan 18 yoshdan foydalaniladi.

## Talabalar uchun bepulmi

AI Studio’ning o‘zida alohida talaba tarifi ko‘rsatilmagan. Obuna jadvalida faqat Free, AI Pro va AI Ultra bor, ya’ni AI Studio kvotasini oshirish Pro va Ultra’ga bog‘liq. O‘zbekistonlik talabalarga e’lon qilingan AI Plus taklifi haqida [Gemini bepul](/blog/gemini-bepul/) maqolasida o‘qing; u AI Studio uchun Pro huquqini bermaydi.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| «429» yoki limit xatosi | daqiqalik yoki kunlik kvota tugagan | kuting yoki so‘rovni qisqartiring |
| Model tanlanmaydi | u pullik | Helium yoki Hydrogen bilan ishlang |
| Javob uzilib qoladi | juda uzun fayl yoki suhbat | yangi suhbat oching |
| Kvota hali bor, baribir rad | limit loyiha bo‘yicha | boshqa vosita shu loyihani ishlatayotganini tekshiring |

## Pullik tarif qachon arziydi

Bitta xodim kuniga bir necha marta limitga urilsa yoki mijoz ma’lumoti bilan ishlash kerak bo‘lsa, billing haqida o‘ylang. Avval xarajat chegarasini (spend cap) qo‘ying. Obunalar va narxlar: [Gemini narxi](/blog/gemini-narxi/). Alohida ilova yo‘qligi haqida: [Google AI Studio yuklab olish](/blog/google-ai-studio-yuklab-olish/).

## Soxta takliflar

«Cheksiz AI Studio» deb sotilayotgan kalitlar va akkauntlar xavfli: kalit egasi yozishmalaringizni ko‘rishi va hisobni bloklashi mumkin. Faqat o‘z Google akkauntingizda o‘z loyihangizni oching.

## Savol-javob

### Google AI Studio bepulmi yoki pullik?

Saytda foydalanish bepul, ayrim modellar va API’ning kengroq hajmi pullik.

### Google AI Studio bepul API kalit beradimi?

Ha, bepul tarifda kalit olish mumkin; limitlar AI Studio’da ko‘rinadi.

### AI Studio’da bepul video yaratsa bo‘ladimi?

Hozir bepul tarifda Gemini Omni video modeli yo‘q.

### Bepul limit qachon yangilanadi?

Kunlik so‘rov limiti Tinch okeani vaqti bilan yarim tunda yangilanadi.

## Shu mavzuda yana

- [Google AI Studio: biznes uchun nima va qanday foydalanish](/blog/google-ai-studio/)
- [Gemini bepul: nimalar tekin, limitlari va talabalar uchun](/blog/gemini-bepul/)
- [Google AI Studio yuklab olish: ilova bormi, qanday ochiladi](/blog/google-ai-studio-yuklab-olish/)
