---
title: Gemma AI nima: ochiq modellar, hajmlari va biznes uchun 3 ish
description: Gemma AI nima, Google ochiq modellari, 2026-yil dekabr holatiga Gemma 4 va Apache 2.0 litsenziyasi, qaysi kompyuterga qaysi hajm mos, Gemini bilan farqi va 3 ta amaliy ish.
date: 2026-12-11
slug: gemma-ai-biznes-uchun
type: article
tags: Gemma, ochiq modellar, lokal AI, Ollama, Google AI
key: gemma-ai-biznes-uchun
rubric: biznes
---

Gemma — Google tomonidan chiqarilgan ochiq AI modellar oilasi. «Ochiq» degani: modelni yuklab olib, o‘z kompyuteringizda yoki serveringizda ishga tushirasiz, so‘rovlar Google’ga ketmaydi. Gemini esa Google’ning yopiq xizmati: u faqat bulutda ishlaydi. Gemma shaxsiy hujjatlar, mijoz so‘rovlari va oflayn ishlash kerak bo‘lgan joyda foydali.

## Gemma nima va Gemini bilan farqi

Gemma — Google DeepMind modellari. Ular Gemini texnologiyalariga asoslangan, lekin alohida, yuklab olinadigan va hajmi kichikroq modellar sifatida chiqariladi. Rasmiy [DeepMind sahifasida](https://deepmind.google/models/gemma) 2026-yil dekabr holatiga eng so‘nggi avlod — Gemma 4 (2026-yil aprelda e’lon qilingan) deb ko‘rsatilgan; avvalgi avlodlar: Gemma 3, 3n va 270M hajmli Gemma 3.

| Mezon | Gemma | Gemini |
|---|---|---|
| Qayerda ishlaydi | sizning kompyuter, server, telefon | Google serverlari |
| Narx | modelning o‘zi bepul, kompyuter va elektr sizniki | bepul tarif va pullik obuna |
| Maxfiylik | ma’lumot qurilmada qoladi | ma’lumot xizmatga yuboriladi |
| Aql darajasi | kichik hajmda cheklangan | odatda kuchliroq |
| Sozlash | texnik ishni talab qiladi | brauzer yetarli |

Qoida: kuchli, qulay javob kerak bo‘lsa — [Gemini](/blog/gemini-dan-foydalanish/); ma’lumot tashqariga chiqmasligi kerak bo‘lsa yoki internetsiz ishlash kerak bo‘lsa — Gemma.

## «Ochiq vazn» (open weights) nimani anglatadi

Modelning «vazni» — o‘rganish natijasida hosil bo‘lgan sonlar to‘plami. Ular fayl sifatida tarqatiladi, shu fayl bilan model sizning qurilmangizda ishlaydi. «Ochiq vazn» degani manba o‘qish va o‘qitish ma’lumotlari ham ochiq degani emas, faqat tayyor model faylini yuklab olish mumkin.

**Litsenziya.** Google ochiq manbali blogida Gemma 4 modellari Apache 2.0 litsenziyasi ostida chiqarilgani aytilgan; bu avvalgi avlodlardan farq qiladi, ular Google’ning o‘z Gemma shartlari bilan tarqatilgan edi. Apache 2.0 odatda tijorat foydalanishiga ruxsat beradi, lekin to‘liq matn va aynan yuklab olayotgan model litsenziyasini o‘zingiz tekshiring. Eski avlodlar (Gemma 3) uchun shartlar boshqacha bo‘lishi mumkin. Bu yuridik maslahat emas.

## Gemma hajmlari va qaysi kompyuterga mos

Rasmiy ma’lumotga ko‘ra Gemma 4 hajmlari: E2B va E4B (telefon va kichik qurilmalar uchun), katta modellar 26B va 31B (shaxsiy kompyuterlar uchun); sahifada 12B variant ham tilga olingan. Aniq ro‘yxat o‘zgarishi mumkin, tanlashdan oldin yuklab olish sahifasini tekshiring.

Quyidagi jadval — **taxminiy qoida**, aniq ko‘rsatkich emas. Siqilgan (4 bitli) modelning xotira ehtiyoji taxminan parametrlar soniga mutanosib va ustiga bir necha gigabayt qo‘shiladi.

| Hajm | Qayerda ishlaydi (taxminan) | Nimaga yaraydi |
|---|---|---|
| E2B / E4B | zamonaviy telefon, 8 GB li noutbuk | qisqa matn, tasnif, oddiy savol |
| 12B | 16 GB xotirali noutbuk | hujjat xulosasi, yozuv |
| 26B / 31B | 32 GB va ko‘proq xotira yoki kuchli videokarta | murakkab tahlil, uzun matn |

Kichik model tez, lekin xato qiladi; katta model aqlliroq, lekin sekin va kompyuter talab qiladi. Boshlashdan oldin [lokal AI modellar](/blog/lokal-ai-modellar/) maqolasidagi xarajat hisobini ko‘ring.

## Gemma’ni qanday ishga tushirish

DeepMind sahifasida Gemma ishlaydigan platformalar sanalgan: Ollama, LM Studio, Hugging Face, Kaggle, Google AI Edge va boshqalar; Gemma 4 31B’ni Google AI Studio’da brauzerda ham sinab ko‘rish mumkin. Texnik bo‘lmagan egasi uchun uch yo‘l:

1. **Google AI Studio** — o‘rnatish yo‘q, brauzerda sinash; lekin bu bulut, ma’lumot Google’ga boradi.
2. **LM Studio** — oddiy ilova: model katalogidan tanlaysiz, yuklaysiz, chat oynasida yozasiz. Batafsil: [LM Studio maqolasi](/blog/lm-studio-biznes-uchun/).
3. **Ollama** — buyruq satri orqali; dasturchi bilan ishlash qulay. Batafsil: [Ollama maqolasi](/blog/ollama-biznes-uchun/).

Maslahat: avval eng kichik modelni o‘rnating va o‘z 10 ta haqiqiy so‘rovingizda sinang; yoqsa, kattasiga o‘ting.

## O‘zbek va rus tillari sifati

Rasmiy sahifa va blogda Gemma 4 qo‘llab-quvvatlaydigan tillar ro‘yxati topilmadi, shuning uchun o‘zbek tili sifati haqida va’da bermaymiz. Umumiy tajriba: kichik modellar rus tilida o‘rtacha, o‘zbek tilida (ayniqsa lotin va kirill aralash matnda) ko‘pincha zaifroq. Xulosa: o‘zbekcha mijoz xabarlarini 20 ta namunada sinab ko‘ring; tasnif ishi odatda matn yozishdan osonroq bo‘ladi.

## Biznes uchun 3 ta amaliy ish

### 1. Maxfiy hujjatlarning xulosasi

Shartnoma, narx ro‘yxati, ichki tartib — bularni bulut chatiga yuklamaslik kerak bo‘lishi mumkin. Lokal Gemma bilan hujjat qurilmadan chiqmaydi. Prompt shabloni:

```
Quyidagi shartnomadan faqat shularni chiqar:
1) tomonlar, 2) summa va muddat, 3) jarima bandi, 4) bekor qilish shartlari.
Matnda yo‘q narsani o‘ylab topma, «topilmadi» deb yoz.
[matn]
```

Natijani har doim hujjat bilan solishtiring; yuridik qarorni model qabul qilmaydi.

### 2. Kelgan so‘rovlarni oflayn tasniflash

Sotuv bo‘limiga kunlik 100–300 xabar keladi: narx so‘rovi, shikoyat, hamkorlik, spam. Kichik model ularni toifaga ajratib, javob ustuvorligini belgilaydi.

```
Xabarni bitta toifaga ajrat: NARX, BUYURTMA, SHIKOYAT, HAMKORLIK, SPAM.
Faqat toifa nomini yoz. Xabar: [matn]
```

### 3. Telefondagi yordamchi

E2B/E4B kichik modellari telefonda internetsiz qisqa matn tuzish, tarjima va qoralama uchun yaraydi. Kuchli analitika emas, lekin yo‘lda tez yordam sifatida foydali.

## Tasniflash misoli: shartli hisob

Bu **shartli misol**. Do‘kon kuniga 200 ta xabar oladi, menejer har birini o‘qib toifalaydi, bunga 30 soniya sarflaydi: 200 × 30 = 6 000 soniya, ya’ni 100 daqiqa.

Gemma xabarni 1–2 soniyada toifalaydi. Menejer faqat «SHIKOYAT» va noaniq javoblarni ko‘radi (aytaylik, 25 %): 50 xabar × 30 soniya = 25 daqiqa. Tejalgan vaqt kuniga ≈75 daqiqa. Ish haqi soatiga 25 000 so‘m deb olsak (shartli), kuniga ≈31 000 so‘m, oyiga 26 ish kunida taxminan 800 000 so‘m. Kompyuter allaqachon bo‘lsa, qo‘shimcha litsenziya puli yo‘q; dasturchi sozlashi uchun esa bir martalik xarajat bo‘ladi. Modelning xatosini tekshirish uchun har haftada 20 xabarni qo‘lda solishtiring.

## Level Marketing tajribasi: AI va lidlar bilan ishlash

Level Marketing — Toshkentdagi marketing agentligi: 3 yil bozorda, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta kabinetlarida 700 000 dollardan ortiq reklama byudjeti. 30 dan ortiq brend bizga ishonadi.

Lidlar bilan ishlashda ikki narsani doim ko‘ramiz. Birinchisi — tezlik: bizda lidga 30 daqiqa ichida javob berish qoidasi bor, chunki javob kechikkan sari ariza sovib boradi. Ikkinchisi — nazorat: o‘zimizning CRM’imizda AI yordamchi bor, u sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlar haqida jamoaga eslatadi. Bundan o‘quvchi uchun amaliy xulosa: AI ishni qo‘ng‘iroq qilmaydi, u faqat kim qolib ketganini ko‘rsatadi.

Shu sababli Gemma kabi lokal modelni mijoz xabarlarini toifalash yoki hujjatlardan xulosa chiqarish uchun oling, lekin javob berishni va qaror qabul qilishni odamga qoldiring. Biz o‘z ishimizni 6 qadamda yuritamiz: brif va A nuqta, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta. AI shu zanjirning bitta joyida yordam beradi, uni almashtirmaydi.

Amaliy maslahat: modelni ishga tushirishdan oldin jamoa bilan uchta narsani kelishib oling. Kim natijani haftada bir marta tekshiradi? Qaysi turdagi xabar hech qachon modelga berilmaydi (masalan, pasport yoki karta ma’lumotlari)? Model adashganda mijozga kim uzr so‘raydi? Shu uch javob bo‘lmasa, eng yaxshi model ham tartib keltirmaydi.

| Vazifa | Kim bajaradi | AI roli |
|---|---|---|
| Xabarni toifalash | Model | to‘liq, haftada tekshiruv |
| Mijozga javob | Menejer | qoralama |
| Narx va shartnoma | Menejer | faqat xulosa |

Reklama va lidlar tizimini birga ko‘rib chiqish uchun bepul audit: [ariza qoldiring](/ariza/).

## Boshlash uchun tekshiruv ro‘yxati

- Maqsadni bitta jumlada yozing: «kunlik 200 ta xabarni toifalash».
- 20 ta haqiqiy namunani (shaxsiy ma’lumotsiz) tayyorlang va to‘g‘ri toifasini qo‘lda belgilang.
- Eng kichik modelda sinang, aniqlikni foizda hisoblang (to‘g‘ri javoblar / 20).
- Aniqlik 90 % dan past bo‘lsa, kattaroq modelga o‘ting yoki promptni qisqartiring.
- Javobgar odamni va haftalik tekshiruv kunini belgilang.
- Litsenziya matnini saqlab qo‘ying.

Bu jarayon bir kunga yetadi va kompyuter yoki dasturchiga pul sarflashdan oldin g‘oya ishlashini ko‘rsatadi.

## Cheklovlar va xavflar

- **Xato va to‘qima.** Kichik model fakt o‘ylab topishi mumkin; muhim raqam va shartlarni asl matndan tekshiring.
- **Texnik ish.** Kompyuter, yangilanish va sozlash kerak; kimdir javobgar bo‘lsin.
- **Xavfsizlik.** Lokal model internetga chiqmaydi, lekin kompyuterning o‘zi himoyalangan bo‘lishi, fayllarga ruxsat cheklangan bo‘lishi kerak. Qanday ma’lumotni qaysi xizmatga yuborish haqida [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasiga qarang.
- **Litsenziya.** Aynan olayotgan model uchun shartlarni o‘qing; avlodlar bo‘yicha farq qiladi.
- **Aniqlik.** Rasm va kod bilan ishlashda ham xato bo‘ladi; natijani tekshirmasdan reklamaga qo‘ymang.

## Kimga kerak, kimga kerak emas

Kerak: maxfiy hujjatlari bor kompaniya, so‘rovlarni tasniflaydigan sotuv bo‘limi, dasturchisi bor jamoa. Kerak emas: «bir tugmada» kuchli matn kerak bo‘lgan, kompyuteri zaif, texnik yordami yo‘q egasi; unga bulut xizmati yaqinroq.

## Savol-javob

### Gemma bepulmi?

Modelni yuklab olish bepul, lekin kompyuter va elektr sizniki. 2026-yil dekabr holatiga Gemma 4 Apache 2.0 ostida chiqarilgan; litsenziya matnini o‘zingiz tekshiring.

### Gemma o‘zbek tilida ishlaydimi?

Rasmiy qo‘llab-quvvatlanadigan tillar ro‘yxatini topa olmadik. O‘zbekcha o‘z matnlaringizda sinab ko‘ring, ayniqsa kichik hajmlarda xato ko‘p bo‘lishi mumkin.

### Gemma’ni telefonda ishlatsa bo‘ladimi?

Ha, E2B va E4B kichik modellari telefon va kichik qurilmalar uchun mo‘ljallangan, lekin imkoniyatlari cheklangan.

### Gemma Gemini’dan yaxshimi?

Boshqa maqsad uchun: Gemma — maxfiylik va nazorat, Gemini — qulaylik va kuch. Ularni almashtirish emas, to‘ldirish kerak.

## Xulosa

Gemma — maxfiy ma’lumot va oflayn ish uchun yaxshi vosita, lekin u sozlash va tekshiruv talab qiladi. Eng kichik modeldan boshlang, 10 ta haqiqiy so‘rovda sinang va faqat shundan keyin kattasiga o‘ting. Reklama va lidlarni tartibga solish kerak bo‘lsa, Level Marketing’ning bepul auditi yordam beradi.

## Shu mavzuda yana

- [Ollama nima: o‘z kompyuteringizda AI, modellar va talablar](/blog/ollama-biznes-uchun/)
- [LM Studio nima: ofis uchun oflayn AI, Ollama va Bionic farqi](/blog/lm-studio-biznes-uchun/)
- [Lokal AI modellar: biznesga qachon kerak va qancha turadi](/blog/lokal-ai-modellar/)
