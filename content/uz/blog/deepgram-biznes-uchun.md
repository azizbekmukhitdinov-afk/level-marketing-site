---
title: Deepgram nima: narxi, o‘zbek tili va qo‘ng‘iroqlarni matnga
description: Deepgram nima, 2026-yil dekabr narxlari, o‘zbek va rus tilini qo‘llashi, 1 000 daqiqalik qo‘ng‘iroq xarajati hisobi va yozuvlar uchun rozilik qoidalari.
date: 2026-12-12
slug: deepgram-biznes-uchun
type: article
tags: deepgram, nutqni matnga o‘girish, qo‘ng‘iroq tahlili, deepgram api, ai
key: deepgram-biznes-uchun
rubric: sotuv
---

Deepgram — bu AQShdagi Deepgram kompaniyasining nutqni matnga o‘giradigan (speech-to-text), matnni ovozga aylantiradigan va ovozli agent yaratadigan API xizmati. U tayyor ilova emas: dasturchi yoki avtomatlashtirish vositasi orqali ulanadi va audioni yuborib, matn qaytarib oladi. Savdo bo‘limi uchun asosiy foydasi — yuzlab qo‘ng‘iroqni qo‘lda tinglamasdan matn ko‘rinishida tekshirish.

## Deepgram nima va kim uchun

Deepgram 3 qatlamdan iborat: nutqni matnga (Nova-3 modellari va Whisper Large), matnni ovozga (Aura va Flux TTS) hamda ovozli agent (tinglaydi, o‘ylaydi, gapiradi). Biznes egasi uchun eng foydalisi birinchisi.

Narx va til jadvallarini rasmiy sahifadan oldik (2026-yil dekabr holatiga): [deepgram.com/pricing](https://deepgram.com/pricing) va [tillar ro‘yxati](https://developers.deepgram.com/docs/models-languages-overview). Mahsulot tez o‘zgaradi, shartnoma yoki byudjet tuzishdan oldin sahifalarni qayta ochib ko‘ring.

Kimga mos: kuniga 30–50 va undan ko‘p qo‘ng‘iroq qabul qiladigan savdo bo‘limi, o‘quv markazi, klinika call-markazi, video kontent chiqaradigan jamoa. Kimga mos emas: oyiga 20–30 ta qo‘ng‘iroq qiladigan kichik do‘kon — bunda menejer suhbatni o‘zi tinglab chiqa oladi.

## Deepgram narxi qancha (2026-yil dekabr holatiga)

Rasmiy narx sahifasida to‘lov daqiqa bo‘yicha hisoblanadi. Reja nomlari: Pay as you go, Growth va Enterprise.

| Xizmat | Narx |
|---|---|
| Yozuvni matnga (Nova-3, bir tilli) | $0,0043 / daqiqa |
| Yozuvni matnga (Nova-3, ko‘p tilli) | $0,0052 / daqiqa |
| Yozuvni matnga (Whisper Large) | $0,0048 / daqiqa |
| Jonli oqim, Nova-3 bir tilli | $0,0048 / daqiqa |
| Matnni ovozga, Aura-2 | $0,030 / 1 000 belgi |
| Ovozli agent (Standard) | $0,075 / daqiqa |

Yangi hisob uchun $200 bepul kredit yoziladi: sahifada u muddati tugamaydi va karta talab qilinmaydi deyilgan. Bu Nova-3 bir tilli narxida taxminan 46 000 daqiqa degani.

To‘lovni O‘zbekistondan qanday amalga oshirish mumkinligini va xizmat bu yerda barqaror ochilishini rasmiy sahifa tasdiqlamaydi. Avval bepul kredit bilan sinab ko‘ring, to‘lov usulini esa kartangiz bilan alohida tekshiring.

## Deepgram o‘zbek va rus tilini tushunadimi

Rasmiy tillar sahifasiga ko‘ra o‘zbek tili (`uz`, `uz-UZ`) faqat Nova-3 **bir tilli** modelida ko‘rsatilgan. Ko‘p tilli Nova-3 ro‘yxatida u yo‘q, Nova-2 va eski modellarda ham yo‘q. Rus tili (`ru`) Nova-3 ning ikkala variantida bor.

Muhim nuqta: tilning ro‘yxatda borligi sifat yaxshi degani emas. Qo‘ng‘iroqdagi o‘zbek-rus aralash nutq, shahar shevasi, telefon shovqini va ism-familiyalar matnni buzishi mumkin. Shuning uchun faqat o‘z yozuvlaringizda sinov o‘tkazing (pastda qadamma-qadam).

## Deepgram bilan 3 ta biznes vazifa

### 1. Savdo qo‘ng‘iroqlarini matnga o‘girish

Yozuv fayllarini API ga yuborasiz, matnni jadvalga yoki CRM kartasiga yozasiz. Keyin matn ustida ChatGPT, Claude yoki Gemini kabi AI ishlaydi. Deepgram o‘zi tahlil qilmaydi, u faqat “quloq” vazifasini bajaradi. Tahlil g‘oyasi uchun [AI bilan qo‘ng‘iroq tahlili](/blog/ai-qongiroq-tahlili/) maqolamizga qarang.

Tayyor so‘rov namunasi (matn ostiga qo‘yiladi):

```
Quyida sotuv qo‘ng‘irog‘ining matni. Javobni 5 band bilan ber:
1) Mijoz nima so‘radi; 2) menejer narxni aytdimi;
3) e’tiroz bo‘ldimi va qanday javob berildi;
4) keyingi qadam kelishildimi (sana, vaqt);
5) 10 ballik baho va bitta tavsiya.
```

### 2. Videolar uchun subtitr

Reels yoki o‘quv video ovozini matnga aylantirasiz, matnni qo‘lda tuzatasiz va subtitr sifatida qo‘yasiz. Rus tilidagi videolar uchun bu odatda yaxshi ishlaydi. O‘zbekcha videolarda har bir so‘zni tekshirishga tayyor bo‘ling: ism va brend nomlarini odatda tuzatish kerak bo‘ladi.

### 3. Ovozli bot

Ovozli agent narxi daqiqasiga $0,075 dan (Standard), ya’ni 1 000 daqiqa $75. Qo‘ng‘iroqlarga javob beradigan botni yig‘ish uchun matn tushunish, til modeli va ovoz birga ishlaydi. O‘zbek tilida to‘liq ishonchli bot haqida va’da bermaymiz: o‘zbekcha ovoz va tushunishni oldin sinab ko‘rish kerak.

## 1 000 daqiqalik qo‘ng‘iroq qancha turadi (hisob)

Shartli misol: savdo bo‘limi oyiga 1 000 daqiqa yozuvni matnga o‘giradi, kurs shartli 12 500 so‘m = $1.

| Variant | Hisob | Natija |
|---|---|---|
| Nova-3 bir tilli | 1 000 × $0,0043 | $4,30 ≈ 53 750 so‘m |
| Nova-3 ko‘p tilli | 1 000 × $0,0052 | $5,20 ≈ 65 000 so‘m |
| Whisper Large (Deepgram’da) | 1 000 × $0,0048 | $4,80 ≈ 60 000 so‘m |

Real hayot bilan solishtirish: menejer 1 000 daqiqa yozuvni tinglasa, bu 16 soatdan ortiq ish vaqti. Matn bilan esa siz 30 soniyada qidiruv orqali “narx”, “qimmat”, “o‘ylab ko‘ramiz” so‘zlarini topasiz. Matnga o‘girish arzon, qimmat joyi — natijani o‘qiydigan va u bo‘yicha harakat qiladigan odam.

Eslatma: matn ustida AI tahlili (ChatGPT yoki Claude API) alohida to‘lanadi. Uni ham hisobga qo‘shing.

## Level Marketing tajribasi: matnga o‘girilgan nutq nimaga yaraydi

Biz Toshkentdagi marketing agentligimiz: 3 yildan beri ishlaymiz, 50 dan ortiq loyiha va 600 000 dollardan ortiq reklama byudjetini yuritganmiz. Nutqni matnga o‘girishning foydasini o‘z tajribamizda ko‘rganmiz: o‘z reklama videolarimizning taxminan 3 000 tasini matnga aylantirib, hook rate, hold rate va lid narxi bilan solishtirdik. Video uzunligi va hook bo‘yicha qoidalarimiz aynan shu tahlildan chiqqan.

Bundan sotuv bo‘limi uchun xulosa: matn bo‘lsa, taxmin o‘rniga taqqoslash mumkin. Matnni jadvalga qo‘yib, qaysi ibora mijozni ushlab qolganini sanash mumkin.

Ikkinchi tajriba: o‘z CRM tizimimizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlar haqida jamoaga eslatadi. Reklamadan so‘ng lidga 30 daqiqa ichida javob berish qoidasini ham shu uchun qo‘yganmiz: sovigan lid tez yo‘qoladi.

Amaliy qoida: avval qo‘ng‘iroqlarning 20 tasini matnga aylantiring, yo‘qotilgan lidlarning umumiy sababini toping, keyin avtomatlashtiring. Bu reklama raqamlariga ham tegishli. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi ta’limda $1,59, klinikada $0,49 (bular reklama raqamlari, sotuv emas). Arzon lid sotuvga aylanmasa, sabab ko‘pincha qo‘ng‘iroqda.

Sotuv bo‘limingizdagi qo‘ng‘iroqlarni va reklama oqimini birga ko‘rishni istasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Deepgram, Whisper, Yandex SpeechKit va Muxlisa: solishtirish

Mezonlar neutral. Bizning maqolalarimizdagi tekshirilgan ma’lumotga tayaning, aniq narx va tillarni har birining rasmiy sahifasida qayta tekshiring.

| Mezon | Deepgram | Whisper | Yandex SpeechKit | Muxlisa |
|---|---|---|---|---|
| Qanday ishlaydi | bulut API | ochiq model, o‘zingiz yoki API orqali | bulut API | o‘zbek tiliga yo‘naltirilgan xizmat |
| O‘zbek tili | Nova-3 bir tilli ro‘yxatida bor | [maqola](/blog/whisper-ai-biznes-uchun/) | [maqola](/blog/yandex-speechkit-biznes-uchun/) | [maqola](/blog/muxlisa-ai-biznes-uchun/) |
| Narx modeli | daqiqa bo‘yicha | model bepul, server yoki API pullik | maqolaga qarang | maqolaga qarang |
| Sinov | $200 kredit | lokal sinash mumkin | rasmiy sahifadan | rasmiy sahifadan |

Deepgram o‘zi ham Whisper Large ni $0,0048/daqiqaga taklif qiladi, ya’ni bitta API orqali ikkala model bilan sinab ko‘rish mumkin.

## Qo‘ng‘iroq yozuvlari: maxfiylik va rozilik

Yozuv ovozi shaxsiy ma’lumot bo‘lishi mumkin: ism, telefon, manzil, ba’zan karta tafsilotlari. Uni chet el serveriga yuborish oldidan quyidagilarni qiling.

- Mijozga qo‘ng‘iroq yozilishi haqida ogohlantiring va rozilik oling. Qonuniy talablarni [qo‘ng‘iroqni yozib olish va mijoz roziligi](/blog/qongiroqni-yozib-olish-rozilik/) maqolamizda ko‘rib chiqqanmiz.
- Karta raqami, parol, pasport ma’lumotlarini matnga o‘tkazmang: menejerga bunday ma’lumotni suhbat paytida yozuvdan tashqarida olishni o‘rgating.
- Deepgram ma’lumotni qanday saqlashini va o‘chirishini rasmiy hujjatdan o‘qing. Tasdiqlanmagan narsaga tayanmang.
- Matnlarni umumiy chatga emas, yopiq jadvalga yozing va kirishni cheklang.

## Sinov rejasi: 1 soatda

1. Hisob oching va $200 kreditni oling.
2. 20 ta qisqa va 10 ta uzun qo‘ng‘iroqni tanlang (o‘zbekcha, ruscha, aralash).
3. Nova-3 bir tilli (`uz`) va `ru` bilan o‘giring.
4. Matnni tinglab, 10 ta ismni va 10 ta narx/sanani tekshiring.
5. To‘g‘ri chiqqan ulushni hisoblang: agar narx va sana noto‘g‘ri bo‘lsa, tahlilga ishonib bo‘lmaydi.

## Savol-javob

### Deepgram API key bepulmi?

Ro‘yxatdan o‘tganda API kalit yaratiladi, hisobga esa $200 bepul kredit tushadi. Kalit bepul, ishlatilgan daqiqalar kreditdan yechiladi. Kalitni saytga yoki ochiq kodga qo‘ymang: uni faqat serverda saqlang.

### Deepgram Nova-3 nima?

Nova-3 — Deepgram’ning joriy nutqni matnga o‘girish modeli. Rasmiy narx sahifasida u bir tilli va ko‘p tilli variantlarda ko‘rsatilgan. O‘zbek tili faqat bir tilli variantda bor.

### Deepgram O‘zbekistonda ishlaydimi?

Rasmiy hujjatlarda O‘zbekiston haqida cheklov yoki ruxsat yozilmagan, shuning uchun va’da bermaymiz. Bepul kredit bilan o‘zingiz sinab ko‘ring va to‘lov usulini oldindan tekshiring.

### Deepgram o‘rniga nimani tanlash kerak?

Agar asosiy til o‘zbekcha bo‘lsa, [Muxlisa AI](/blog/muxlisa-ai-biznes-uchun/) va [Yandex SpeechKit](/blog/yandex-speechkit-biznes-uchun/) ni ham o‘z yozuvingizda sinab ko‘ring. Sifatni faqat sizning qo‘ng‘iroqlaringiz hal qiladi.

## Xulosa: kimga kerak

Deepgram ko‘p qo‘ng‘iroq qabul qiladigan, dasturchisi yoki avtomatlashtirish vositasi bor jamoaga mos. Narxi past, o‘zbek tili bir tilli modelda bor, ammo sifat va to‘lov O‘zbekiston sharoitida sinab ko‘rilmaguncha noaniq. Reklama sizga lid olib kelayotgan bo‘lsa-yu sotuvga aylanmayotgan bo‘lsa, [lid](/blog/lid-nima/) yo‘lini boshidan oxirigacha ko‘rib beramiz: bepul audit uchun [ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [AI bilan qo‘ng‘iroq tahlili: sotuv bo‘limini nazorat qilish](/blog/ai-qongiroq-tahlili/)
- [Whisper AI nima: nutqni matnga o‘girish, narx va o‘zbek tili](/blog/whisper-ai-biznes-uchun/)
- [Muxlisa AI nima: o‘zbekcha nutqni matnga va ovozga aylantirish](/blog/muxlisa-ai-biznes-uchun/)
