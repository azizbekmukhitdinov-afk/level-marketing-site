---
title: Rive nima va qanday ishlatiladi: interaktiv animatsiya
description: Rive nima: interaktiv animatsiya va interfeys yaratish vositasi. State machine, tariflar, bepul eksport cheklovi, Lottie bilan farqi va dasturchi brifi.
date: 2026-12-26
slug: rive-nima-va-qanday-ishlatiladi
type: article
tags: animatsiya, rive, ui dizayn, ilova
key: rive-nima-va-qanday-ishlatiladi
rubric: video
cohort: biz2
---

Rive — bu interaktiv grafika va animatsiya yaratish vositasi: unda rasm chiziladi, harakat qo‘shiladi va foydalanuvchi harakatiga javob beradigan mantiq quriladi. Tayyor fayl sayt, mobil ilova yoki o‘yinda ishlaydi. Bepul tarif bor, lekin bepul eksportda Rive ekrani (splash screen) ko‘rinadi.

## Rive nima uchun kerak

Oddiy animatsiya faqat o‘ynaydi, Rive’dagi esa holatga qarab o‘zgaradi: tugma ustiga borilganda, matn kiritilganda, xato bo‘lganda. [Rasmiy tarif sahifasi](https://rive.app/pricing) interfeys, harakat va o‘yinlar mobil, desktop, web, konsol, televizor va transportda ishlashini yozadi.

| Vazifa | Misol |
|---|---|
| Login personaji | parol yozilganda ko‘zini yumadi |
| Tugma holatlari | bosish, yuklanish, muvaffaqiyat |
| Onboarding | foydalanuvchiga qadam ko‘rsatish |
| O‘yin elementlari | ball va mukofot animatsiyasi |
| Ma’lumot panellari | qiymatga qarab o‘zgaradigan ko‘rsatkich |

## State machine oddiy tilda

State machine — holatlar va ular orasidagi o‘tishlar xaritasi. Masalan, ariza tugmasi: «kutish» → «bosildi» → «yuborilmoqda» → «tayyor» yoki «xato». Dasturchi faqat hodisani uzatadi, animatsiyani dizayner boshqaradi. Shu bois murakkab interfeys animatsiyasi uchun kod kamayadi.

## Rive va Lottie farqi

| Mezon | Rive | [Lottie](/blog/lottiefiles-nima-va-qanday-ishlatiladi/) |
|---|---|---|
| Interaktivlik | ichki holat mantiqi | asosan tayyor animatsiya |
| Fayl | `.riv` | JSON yoki `.lottie` |
| Qachon tanlash | javob qaytaradigan interfeys | sodda ikonka va belgi |
| Tayyor kutubxona | bor, lekin kichikroq ekotizim | juda katta |

## Tariflar

[Rasmiy sahifada](https://rive.app/pricing) (2026-yil dekabr holatiga): Free — 0 $, eksport fayllarida splash screen, 3 ta hamkorlik fayli; Cadet — o‘rin uchun oyiga 9 $, splash screen’siz eksport, 3 o‘ringacha; Voyager — 32 $, kutubxonalar va ko‘proq imkoniyat. Yirik daromadli kompaniyalar uchun alohida Enterprise. Yillik yoki oylik to‘lovga qarab narx farq qilishi mumkin — sotib olishdan oldin ko‘ring. O‘zbekiston kartasi haqida rasmiy ma’lumot topmadik.

## Qanday boshlanadi

1. Akkaunt oching va tayyor namunani o‘rganing.
2. Vektor shakl chizing yoki import qiling.
3. Timeline’da oddiy harakat yarating.
4. State machine’da ikki holat va bitta o‘tish qo‘shing.
5. `.riv` faylni eksport qiling.
6. Dasturchi rasmiy runtime orqali loyihaga ulaydi.
7. Telefonda va sekin internetda tekshiring.

## Dasturchi va dizayner uchun brif

> Ekran: ariza shakli. Holatlar: bo‘sh, to‘ldirilmoqda, yuborilmoqda, muvaffaqiyat, xato. Har holat matni: ___. Fayl hajmi chegarasi: ___. Platforma: web va Android. Harakatni kamaytirish rejimida statik ko‘rinish bo‘lsin.

Bunday jadval loyihadagi anglashilmovchilikni kamaytiradi: dizayner qaysi holatlarni chizishni, dasturchi qaysi hodisalarni ulashni biladi.

## Level Marketing tajribasi: interfeys va ariza

Level Marketing — Toshkentdagi marketing agentlik, 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishongan. Sayt va ilovani biz ariza nuqtai nazaridan ko‘ramiz: odam shaklni to‘ldirib yubora oladimi.

Rive bo‘yicha natija raqamlarini keltirmaymiz. Maslahatimiz: animatsiyani ariza yo‘lini tushuntirish uchun ishlating va uni qisqa qiling. Yangi ko‘rinishni joriy qilganda oldingi holat bilan arizalar sonini solishtiring; bizda ish rejasi va haqiqiy natija doim yonma-yon qo‘yiladi. Arizadan keyin kim va qachon bog‘lanishini ko‘rsating — lidga 30 daqiqada javob berishga intilish yaxshi qoida. Saytingizdagi ariza yo‘lini ko‘rib chiqishni istasangiz, [bepul auditga yoziling](/ariza/).

Sinovni kichik boshlang: bitta ekran, bitta animatsiya va aniq ko‘rsatkich. Natija bo‘lmasa, sodda variantga qaytish oson bo‘lsin. Qarorni did bo‘yicha emas, raqam bo‘yicha qiling.

## Ko‘p uchraydigan xatolar

Har bir elementni harakatlantirish, xato holatini unutish, fayl hajmiga e’tibor bermaslik va bepul tarifdagi splash screen’ni ishga tushirishdan oldin sezmaslik. Tijorat loyihasida tarif shartlarini avval o‘qing.

Animatsiya sahifa tezligiga ta’sir qiladi; [Core Web Vitals](/blog/core-web-vitals/) ko‘rsatkichlarini oldin va keyin o‘lchang.

## Misol: onlayn do‘kon savatchasi

Vaziyat shartli. Toshkentdagi onlayn do‘kon «savatga qo‘shish» tugmasini jonlantirmoqchi. Holatlar jadvali:

| Holat | Foydalanuvchi ko‘radi | Keyingi holat |
|---|---|---|
| Kutish | «Savatga qo‘shish» | bosilganda yuklanmoqda |
| Yuklanmoqda | aylanayotgan belgi | javobga qarab |
| Qo‘shildi | galochka va «Qo‘shildi» | 2 soniyadan so‘ng kutish |
| Xato | «Qayta urinib ko‘ring» | bosilganda yuklanmoqda |

Server javobi kechiksa nima bo‘lishini ham oldindan yozing: odam bir tugmani ikki marta bosib, ikkita buyurtma berib qo‘ymasin.

## Qachon Rive kerak emas

Faqat bir marta o‘ynaydigan oddiy belgi uchun CSS animatsiyasi yoki Lottie yetadi. Jamoada Rive’ni ulaydigan dasturchi bo‘lmasa, qo‘shimcha kutubxona loyihani murakkablashtiradi. Interfeys kamdan-kam o‘zgarsa ham, o‘rganishga sarflangan vaqt oqlanmasligi mumkin. Avval eng ko‘p bosiladigan bitta elementni tanlab, sinov loyihasida tekshiring.

## Xarajatni rejalash: shartli misol

Uchta o‘rinli jamoa Cadet tarifini tanlasa, oyiga 3 × 9 $ = 27 $ bo‘ladi (rasmiy sahifadagi o‘rin narxi asosida, to‘lov shartlari o‘zgarishi mumkin). Bunga dizayner va dasturchi ish vaqti qo‘shiladi, ko‘pincha u tarif narxidan ancha katta bo‘ladi. Shuning uchun qarorni obuna narxiga emas, umumiy ish hajmiga qarab qiling.

## Topshirishdan oldin

Dizayner `.riv` faylni, holatlar nomlari ro‘yxatini va dasturchi uzatishi kerak bo‘lgan hodisalarni bir hujjatda bersin. Dasturchi eski telefonda, sekin internetda va ekran o‘quvchi bilan tekshirsin: animatsiya matn o‘rnini bosmasin, xato haqidagi yozuv ham ko‘rinsin. Qabul qilingach, fayl versiyasini saqlang.

## Savol-javob

### Rive bepulmi?

Bepul tarif bor; splash screen’siz eksport pullik tarifda.

### Dasturlash bilish shartmi?

Dizayn qismi uchun emas, loyihaga ulash uchun dasturchi kerak bo‘ladi.

### Lottie o‘rniga Rive kerakmi?

Faqat interaktiv mantiq kerak bo‘lsa. Oddiy belgi uchun Lottie yetarli.

### Rive fayli qaysi platformalarda ishlaydi?

Rasmiy sahifada mobil, desktop, web, konsol, televizor va transport tizimlari sanab o‘tilgan. Har bir platforma uchun runtime alohida ulanadi, shu bois qaysi qurilmalarda kerakligini brifda yozing. Ilovangizda allaqachon bo‘lgan animatsiya kutubxonalari bilan moslikni dasturchi oldindan tekshirsin, aks holda ilova hajmi ortib ketishi mumkin.

### Jamoaga qanday tarqatish kerak?

Akkaunt kompaniyaniki bo‘lsin, dizaynerlarga alohida o‘rin bering. Fayl nomlari va versiyalarini bir xil qoidada yuriting.

## Xulosa

Rive javob qaytaradigan interfeys animatsiyasi uchun kuchli vosita: holatlarni oldindan yozing, tarif cheklovini tekshiring va natijani o‘lchang. [Bepul auditdan](/ariza/) boshlang.

Boshlash uchun bitta tugmaning barcha holatlarini qog‘ozga yozib chiqing: shunda ish hajmi va Rive kerakligi ko‘rinadi. Bu varaqni keyin qabul qilishda tekshiruv ro‘yxati sifatida ham ishlatasiz. Har bir band yoniga mas’ul odamni yozing.

## Shu mavzuda yana

- [LottieFiles nima va qanday ishlatiladi: yengil animatsiya](/blog/lottiefiles-nima-va-qanday-ishlatiladi/)
- [Spline nima va qanday ishlatiladi: saytga 3D qo‘shish](/blog/spline-nima-va-qanday-ishlatiladi/)
- [Core Web Vitals: LCP, INP va CLS oddiy tilda](/blog/core-web-vitals/)
