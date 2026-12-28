---
title: Promptda kontekst va cheklovlar qanday yoziladi: shablon
description: Promptda kontekst va cheklovlar qanday yoziladi: 5 savollik kontekst, aniq cheklov jadvali, Toshkentdagi o‘quv markazi misoli va nusxalash uchun tayyor shablon.
date: 2026-12-27
slug: promptda-kontekst-va-cheklovlar-qanday-yoziladi
type: article
tags: prompt, kontekst, cheklov, sun’iy intellekt
key: promptda-kontekst-va-cheklovlar-qanday-yoziladi
rubric: biznes
cohort: biz3
---

Promptda kontekst va cheklovlar alohida yoziladi: kontekst — model bilmaydigan holat (kim, nima, kimga, nima uchun), cheklov — javob chiqmasligi kerak bo‘lgan chegaralar (uzunlik, til, taqiqlangan va’dalar, manbasiz raqam). Kontekstni faktlar bilan, cheklovni esa tekshirsa bo‘ladigan jumla bilan yozing: «qisqaroq» emas, «80 so‘zdan oshmasin».

## Kontekstga nima kiradi

Kontekst — yangi xodimga birinchi kuni aytadigan ma’lumotlaringiz. Besh savol ko‘p vazifani qoplaydi:

1. Biz kimmiz va nima sotamiz?
2. Matn yoki javob kim uchun va u hozir qaysi bosqichda?
3. Bu natija qayerda ishlatiladi: sayt, Telegram, qo‘ng‘iroq skripti?
4. Nima allaqachon sinab ko‘rilgan va nima yoqmagan?
5. Muvaffaqiyat qanday ko‘rinadi?

Ortiqcha tarix kerak emas. Javobni o‘zgartirmaydigan ma’lumot promptni uzaytiradi va muhim jumlani ko‘mib yuboradi. Uzun hujjat qo‘shsangiz, uni alohida belgilab qo‘ying va undan nima olish kerakligini yozing.

## Cheklovlar turlari va yozilishi

Cheklov aniq va o‘lchanadigan bo‘lsa ishlaydi. Quyidagi jadvalda zaif va kuchli variantlar berilgan.

| Cheklov turi | Zaif yozilishi | Kuchli yozilishi |
|---|---|---|
| Uzunlik | Qisqa yoz | 3 ta abzas, har biri 40 so‘zgacha |
| Til | Oddiy tilda | O‘zbek lotin, inglizcha atamasiz |
| Fakt | Yolg‘on yozma | Faqat quyida berilgan narx va sanalarni ishlat |
| Va’da | Ehtiyot bo‘l | Natija, daromad yoki «100%» kafolatini yozma |
| Format | Chiroyli qil | Jadval: savol, javob, keyingi qadam |
| Noma’lum | Aniq bo‘l | Ma’lumot yetmasa, o‘ylab topma, savol ber |

«Qilma» turidagi cheklov yonida «buning o‘rniga nima qil»ni ham yozing. «Narx o‘ylab topma» o‘rniga «narx berilmagan bo‘lsa, [narxni qo‘ying] deb qoldir» deyish foydaliroq: bo‘sh joyni keyin o‘zingiz ko‘rasiz.

## To‘liq misol: o‘quv markazi

Quyidagi shartli misolda Toshkentdagi ingliz tili markazi Telegram uchun e’lon tayyorlayapti.

**Kontekst:** markaz Chilonzorda, kattalar uchun kechki guruhlar ochilyapti. O‘quvchi — ishlaydigan odam, avval kursni yarmida tashlagan. Birinchi darsga bepul kelib ko‘rish mumkin.

**Vazifa:** Telegram kanaliga e’lon yoz.

**Cheklovlar:** 90 so‘zgacha; narx yozma; «bir oyda gapirasiz» kabi va’da yo‘q; bitta harakatga chaqiriq; emoji 2 tadan oshmasin.

**Shartli natija:** «Ishdan keyin ingliz tili: kattalar uchun kechki guruh, Chilonzorda. Avval boshlab, davom ettira olmagan bo‘lsangiz, birinchi darsga shunchaki kelib ko‘ring — bepul. Guruhdagi dars vaqtini bilish uchun “kechki” deb yozing.»

Natijani har bir cheklov bo‘yicha alohida tekshiring: so‘z soni, narx yo‘qligi, va’da yo‘qligi, chaqiriq soni.

## Level Marketing tajribasi: kontekstni brifdan oling

Level Marketing Toshkentdagi marketing agentligi; 3 yillik faoliyatimizda 200 dan ortiq loyiha bo‘ldi. Ish jarayonimiz 6 qadamdan iborat va birinchisi — brif, ya’ni «A nuqta». AI bilan ishlashda ham shu tartibni maslahat beramiz: prompt yozishdan oldin hozirgi holat va maqsadni bir varaqqa yozib oling, keyin har so‘rovga shu varaqdan kerakli qismni ko‘chiring.

Cheklovlar uchun auditoriya hududi muhim. Reklama kabinetlarimiz bo‘yicha ta’lim sohasida forma orqali lidning o‘rtacha narxi Toshkentda $1,27, viloyatlarda $2,13. Bu reklama raqami, sotuv emas; lekin undan bitta amaliy xulosa chiqadi: promptda «O‘zbekiston bo‘ylab» bilan «faqat Toshkent» farqini yozing, chunki matndagi manzil, dars vaqti va taklif shunga bog‘liq. [Bepul audit](/ariza/) so‘rasangiz, shu «A nuqta»ni birga ko‘rib chiqamiz.

## Nusxalash uchun shablon

```
KONTEKST
Biz: [kompaniya, shahar, mahsulot]
O‘quvchi: [kim, qaysi bosqichda, nimadan xavotirda]
Ishlatiladigan joy: [kanal/sahifa/qo‘ng‘iroq]
Berilgan faktlar: [narx, sana, manzil — bo‘lmasa yozilmaydi]

VAZIFA
[bitta aniq ish]

CHEKLOVLAR
Uzunlik: [..]
Til va ohang: [..]
Yozilmasin: [va’da, raqobatchi nomi, manbasiz raqam]
Yetishmasa: o‘ylab topma, savol ber

FORMAT
[ro‘yxat / jadval / variantlar soni]
```

## Ko‘p uchraydigan xatolar

Birinchi xato — bir-biriga zid talablar: «batafsil tushuntir» va «50 so‘z». Ikkinchisi — o‘nlab taqiq ichida asosiy vazifaning yo‘qolishi; eng muhim uchtasini qoldiring. Uchinchisi — suhbat cho‘zilganda eski cheklovning unutilishi: muhim shartni yakuniy so‘rovda takrorlang. To‘rtinchisi — mijoz ma’lumotlarini kontekstga to‘liq qo‘shish; bunday holda avval [ma’lumotlarni yashirib oling](/blog/hujjatni-ai-ga-yuklashdan-oldin-malumotlarni-yashirish/).

Promptning qolgan qismlari — [rol](/blog/promptda-rol-nima-uchun-beriladi/), vazifa va namuna — [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/) maqolasida.

## Yomon promptni bosqichma-bosqich tuzatish

Quyidagi shartli misol kontekst va cheklov qanday qo‘shilishini ko‘rsatadi. Boshlang‘ich so‘rov: «Mijozga eslatma yoz». Model kim uchun, nima haqida va qanday ohangda yozishni bilmaydi.

| Bosqich | Nima qo‘shildi | Javobda nima o‘zgaradi |
|---|---|---|
| 1 | «Stomatologiya klinikasi, mijoz ertangi qabulga yozilgan» | Matn aniq vaziyatga bog‘lanadi |
| 2 | «Telegram orqali, 40 so‘zgacha» | Uzun kirish yo‘qoladi |
| 3 | «Tashxis va narxni yozma» | Ortiqcha va nozik ma’lumot chiqmaydi |
| 4 | «Kelolmasa, vaqtni ko‘chirishni taklif qil» | Aniq keyingi qadam paydo bo‘ladi |

Har bosqichda bitta narsa qo‘shing: shunda qaysi jumla natijani yaxshilaganini ko‘rasiz. Oxirgi variantni saqlab, ism va vaqtni o‘zgaruvchi qilib qoldiring.

## Yuborishdan oldin qisqa tekshiruv

Promptni jo‘natishdan oldin to‘rt savolga «ha» deb javob bera olishingiz kerak. Notanish odam shu matnni o‘qib, natija kim uchunligini tushunadimi? Har bir cheklovni javobga qarab «bajarildi» yoki «bajarilmadi» deb belgilasa bo‘ladimi? Narx, sana va manzil qayerdan olingani aniqmi? Ma’lumot yetmasa, model nima qilishi yozilganmi? Bittasiga «yo‘q» chiqsa, o‘sha qatorni to‘ldiring — bu javobni qayta-qayta tuzatishdan tez ishlaydi. Jamoada prompt yozadiganlar bir nechta bo‘lsa, shu to‘rt savolni umumiy shablonning oxiriga qo‘shib qo‘ying.

## Savol-javob

### Kontekst qancha uzun bo‘lishi kerak?

Javobga ta’sir qiladigan hamma narsa sig‘adigan darajada. Oddiy e’lon uchun 4–5 jumla, hisobot yoki reja uchun bir necha abzas yetishi mumkin.

### Model cheklovni buzsa, nima qilaman?

Qaysi shart buzilganini aniq ayting: «ikkinchi abzas 40 so‘zdan uzun, faqat shuni qisqartir». Butun promptni qayta yozish shart emas.

### Cheklovni boshida yozaymi yoki oxirida?

Ikkalasi ham ishlaydi. Uzun hujjat bo‘lsa, vazifa va cheklovlarni hujjatdan keyin yana bir marta qisqa takrorlash qulay.

## Xulosa

Kontekst modelga vaziyatni, cheklov esa chegarani beradi. Ikkalasini tekshirsa bo‘ladigan jumlalar bilan yozsangiz, javobni «yoqdi–yoqmadi» emas, band bo‘yicha baholaysiz.

## Shu mavzuda yana

- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
- [Prompt nima: tuzilishi, namunalar va tez-tez xatolar](/blog/prompt-nima/)
- [ChatGPT uchun promptlar: formula va 40 ta tayyor prompt](/blog/chatgpt-uchun-promptlar/)
