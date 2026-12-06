---
title: Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi
description: Sayt tezligi reklama natijasiga qanday ta’sir qiladi: pul to‘langan bosishlar qayerda yo‘qoladi, PageSpeed Insights’ni o‘qish, rasm, hosting va skriptlar, ustuvorlik ro‘yxati.
date: 2026-11-30
slug: sayt-tezligi
type: article
tags: sayt tezligi, PageSpeed Insights, reklama, konversiya, lid narxi
key: sayt-tezligi
rubric: target
---

Sayt tezligi — bu odam havolani bosganidan sahifani ko‘rib, u bilan ishlay boshlaguncha o‘tgan vaqt. Tadbirkor uchun bu texnik mavzu emas, balki pul masalasi: reklamada har bir bosish uchun to‘laysiz, sahifa ochilishini kutmay ketgan odam esa shunchaki yo‘qotilgan pul. Bu maqolada sekin sayt lidlarni qanday «yeyishini» raqamlar bilan hisoblaymiz, PageSpeed Insights natijasini o‘qishni o‘rganamiz va tuzatishlarni qaysi tartibda qilish kerakligini ko‘rib chiqamiz.

## Pul qayerda yo‘qoladi: bosishdan arizagacha

Reklamadan saytgacha bo‘lgan yo‘l to‘rt bosqichdan iborat:

- **1.** Odam reklamani bosdi — siz to‘ladingiz.
- **2.** Sahifa yuklandi va odam uni ko‘rdi.
- **3.** Odam taklifni o‘qib, formani topdi.
- **4.** Ariza yubordi.

Tezlik birinchi va ikkinchi bosqich orasidagi farqni belgilaydi. Bosish hisoblanadi, lekin sahifa ochilmaguncha odam orqaga qaytsa, u hech qachon taklifingizni ko‘rmaydi. Meta reklama kabinetida bu farqni ko‘rsa bo‘ladi: «havola bosishlari» (link clicks) va «landing sahifa ko‘rishlari» (landing page views). Ikkinchisi — sahifa haqiqatda yuklangan holatlar. Meta bu ko‘rsatkichni [2017-yilda joriy qilgan](https://about.fb.com/news/2017/06/better-understand-interactions/), ishlashi uchun saytda Meta pikseli o‘rnatilgan bo‘lishi kerak.

Bosishlar va ko‘rishlar orasidagi katta farq — sekin sahifaning birinchi belgisi. Bosish narxi haqida — [CPC nima](/blog/cpc-nima/) maqolasida.

## Shartli misol: bir xil byudjet, ikki xil sahifa

Raqamlar shartli misol. Toshkentdagi o‘quv markazi Instagram reklamasiga oyiga 4 000 000 so‘m sarflaydi, bosish narxi 1 000 so‘m.

| Ko‘rsatkich | Sekin sahifa (mobil LCP ~6 s) | Tez sahifa (mobil LCP ~2 s) |
|---|---|---|
| Byudjet | 4 000 000 so‘m | 4 000 000 so‘m |
| Bosishlar | 4 000 | 4 000 |
| Sahifa ochilmasdan chiqib ketganlar | 35% | 10% |
| Sahifani ko‘rganlar | 2 600 | 3 600 |
| Ko‘rganlardan ariza (konversiya) | 4% | 4% |
| Arizalar | 104 | 144 |
| Lid narxi (CPL) | 38 462 so‘m | 27 778 so‘m |

Taklif, dizayn va reklama bir xil, farq faqat tezlikda. Natijada bir xil pulga 40 ta ariza ko‘p va lid narxi taxminan 28% arzon. Aslida farq bundan ham katta bo‘lishi mumkin, chunki sekin saytda forma ham sekin ishlaydi va qolganlar konversiyasi ham pasayadi. Lid narxi qanday shakllanishi — [lid narxi (CPL)](/blog/lid-narxi-cpl-qanday-kamaytirish/) maqolasida.

O‘zingizning raqamlaringiz uchun formula oddiy: **yo‘qotilgan arizalar = bosishlar × (chiqib ketish ulushining farqi) × konversiya**. Misolda: 4 000 × 0,25 × 0,04 = 40.

## PageSpeed Insights natijasini qanday o‘qish

[PageSpeed Insights](https://pagespeed.web.dev/) — Google’ning bepul asbobi. Sahifa manzilini kiritasiz va ikki qismli hisobot olasiz. Ularning farqi [rasmiy hujjatda](https://developers.google.com/speed/docs/insights/v5/about) tushuntirilgan:

| Qism | Nima ko‘rsatadi | Nimaga qarash kerak |
|---|---|---|
| Real foydalanuvchilar tajribasi (yuqori) | Oxirgi 28 kunlik real Chrome foydalanuvchilari ma’lumoti | Core Web Vitals bahosi o‘tdimi, LCP, INP, CLS qaysi zonada |
| Ishlashni tashxislash (pastki) | Bitta laboratoriya testi va 0–100 ball | Ball, LCP, Total Blocking Time, CLS va tavsiyalar ro‘yxati |
| Imkoniyatlar va diagnostika | Aniq sabablar: katta rasmlar, bloklovchi skriptlar | Qaysi fayl qancha vaqt olayotgani |

Laboratoriya bali: 90 va undan yuqori — yaxshi, 50–89 — yaxshilash kerak, 50 dan past — yomon. Lekin ball maqsad emas, u tashxis vositasi. Eng muhim qatorlar — LCP (asosiy kontent qachon ko‘rindi) va Total Blocking Time (brauzer qancha vaqt band bo‘lib, bosishga javob bera olmadi). Me’yorlar va dala ma’lumotlari haqida batafsil — [Core Web Vitals](/blog/core-web-vitals/) maqolasida.

Uch qoida: har doim **Mobil** tabini oching; bosh sahifani emas, **reklama yuboriladigan sahifani** tekshiring; testni 2–3 marta takrorlang, chunki laboratoriya natijasi har safar biroz farq qiladi.

## Sekinlikning uch asosiy sababi

### Rasmlar

Kichik biznes saytlarida eng ko‘p uchraydigan sabab. Telefondan olingan 4–6 MB’lik surat to‘g‘ridan-to‘g‘ri saytga qo‘yiladi, ekranda esa u 400 piksel kenglikda ko‘rinadi. Yechim: rasmni kerakli o‘lchamga kesish, WebP yoki AVIF formatiga o‘tkazish, birinchi ekrandan pastdagi rasmlarni «lazy» yuklash. Bosh banner uchun 150–250 KB odatda yetarli.

### Hosting

Arzon umumiy hosting yoki serveri juda uzoqda joylashgan hosting birinchi javobni kechiktiradi. Belgisi: PageSpeed’da server javob vaqti haqida ogohlantirish. Yechim: tezroq tarif, keshlash, CDN. Konstruktorda yasalgan saytda hostingni tanlay olmaysiz, lekin shablon va kontentni yengillashtirish mumkin.

### Skriptlar va vidjetlar

Har bir chat, analitika kodi, piksel, xarita yoki Instagram lentasi vidjeti brauzer ishini oshiradi. Ko‘pincha bitta kod ikki marta o‘rnatilgan yoki eski reklama tizimining pikseli hali ham turibdi. Yechim: hammasini ro‘yxatga olish, keraksizini o‘chirish va qolganini bitta [Google Tag Manager](/blog/google-tag-manager/) orqali boshqarish.

## Ustuvorlik ro‘yxati

Tartib «ta’siri katta va arzon» tamoyili bo‘yicha:

| № | Nima qilish | Qanday tekshirish | Taxminiy vaqt |
|---|---|---|---|
| 1 | Reklama sahifasining mobil LCP’sini o‘lchash | PageSpeed Insights, Mobil tab | 10 daqiqa |
| 2 | Birinchi ekrandagi rasmni siqish va WebP’ga o‘tkazish | Rasm hajmi 250 KB dan kam | 1 soat |
| 3 | Slayderni bitta statik banner bilan almashtirish | LCP elementi o‘zgardi | 1 soat |
| 4 | Ikkilangan va keraksiz skriptlarni o‘chirish | Tag Assistant yoki DevTools tarmoq tabi | 2 soat |
| 5 | Pastdagi rasmlarni lazy yuklash | Diagnostika ro‘yxatida rasmlar ogohlantirishi yo‘q | 1 soat |
| 6 | Rasm va bannerlarga o‘lcham berish | CLS 0,1 dan past | 1 soat |
| 7 | Shriftlarni 1–2 taga qisqartirish | Yuklanadigan fayllar soni | 1 soat |
| 8 | Hostingni yoki keshlashni yaxshilash | Server javob vaqti | 1 kun |
| 9 | Forma va telefon tugmasini haqiqiy telefonda sinash | Mobil internetda ariza yuborish | 15 daqiqa |
| 10 | Bir oydan keyin bosish va ko‘rishlar farqini qayta solishtirish | Meta kabineti | 15 daqiqa |

Ko‘pincha 2–6-bandlar bir kunda bajariladi va asosiy yutuqni beradi. Hosting va shablonni o‘zgartirish — keyingi bosqich.

## Agar sayt tez ishlamasa, nima qilish kerak

Saytni tezda tuzatib bo‘lmasa, reklamani to‘xtatish shart emas. Variantlar:

- **Instagram ichidagi lid-forma.** U ilova ichida ochiladi va sayt tezligiga bog‘liq emas. Taqqoslash — [instant forma yoki xabarlar](/blog/instant-forma-yoki-xabarlar/) maqolasida.
- **Bitta yengil landing sahifa.** Butun saytni emas, reklama uchun bitta sahifani tez qilish ancha arzon. Tuzilmasi — [landing sahifa](/blog/landing-sahifa/) maqolasida.
- **Google Ads uchun:** sifat balida «landing sahifa tajribasi» komponenti bor ([Google Ads yordami](https://support.google.com/google-ads/answer/2404197)). Sahifa foydali va qulay bo‘lsa, bu komponent uchun yaxshi. Batafsil — [Google Ads sifat bali](/blog/google-ads-sifat-balli/) maqolasida.

## Qanday kuzatish

- **Har oy PageSpeed Insights** — reklama sahifalari uchun mobil LCP, Total Blocking Time va CLS’ni Google Sheets’ga yozing.
- **Meta kabinetida** havola bosishlari va landing sahifa ko‘rishlari ustunlarini yonma-yon qo‘ying va nisbatni kuzating. Nisbat birdan pasaysa — saytda nimadir o‘zgargan.
- **Haqiqiy telefonda test.** Ofis Wi-Fi’dan emas, mobil internetdan, eski telefondan reklama havolasini oching va ariza yuboring.
- **Search Console** Core Web Vitals hisobotida yomon URL guruhlarini kuzating.

## Qaror qoidalari

- **Bosishlarning ko‘rishlarga aylanishi past bo‘lsa — avval tezlik, keyin kreativ.** Yaxshi reklama sekin sahifani qutqarmaydi.
- **Mobil LCP 4 soniyadan ko‘p bo‘lsa, byudjetni oshirmang.** Avval sahifani tuzating, aks holda yo‘qotishni ko‘paytirasiz.
- **Yangi vidjet qo‘shishdan oldin «tezlikka qanchaga tushadi?» deb so‘rang.**
- **Saytni tuzatish bir haftadan ko‘p vaqt olsa, vaqtincha lid-forma yoki yengil landingga o‘ting.**

## Keng tarqalgan xatolar

- **Faqat bosh sahifani tekshirish**, reklama esa boshqa sahifaga olib boradi.
- **Ofis kompyuteri va tez internetda «hammasi tez» deb xulosa qilish.**
- **Ballni 100 ga yetkazishga haftalar sarflash**, holbuki 70 dan 90 ga chiqishning o‘zi yetarli bo‘lishi mumkin.
- **Rasmlarni tekshirmasdan yangi banner yuklash** — bir surat butun ishni bekor qiladi.
- **Konversiyani o‘lchamaslik.** Tezlik oshdi, lekin arizalar soni kuzatilmasa, foydani ko‘rsatib bo‘lmaydi. Konversiyani hisoblash — [konversiya nima](/blog/konversiya-nima/) maqolasida.

## Savol-javob

### Qanday tezlik «yetarli»?

Mo‘ljal sifatida Google’ning LCP me’yorini oling: real foydalanuvchilarda 2,5 soniyagacha. Undan keyin tezlikni oshirishdan ko‘ra taklif va forma ustida ishlash ko‘proq foyda beradi.

### Konstruktorda yasalgan sayt tez bo‘lishi mumkinmi?

Ha, agar shablon yengil bo‘lsa va rasmlar to‘g‘ri tayyorlangan bo‘lsa. Ko‘p muammo konstruktorning o‘zidan emas, katta rasmlar va ortiqcha vidjetlardan keladi.

### Tezlik SEO uchun ham muhimmi?

Ha, lekin asosiy omil emas. Google yaxshi sahifa tajribasini tavsiya qiladi, ammo kontent va so‘rovga moslik birinchi o‘rinda. Reklama uchun esa tezlik to‘g‘ridan-to‘g‘ri pulga ta’sir qiladi.

### Meta kabinetida landing sahifa ko‘rishlari ko‘rinmayapti, nega?

Bu ko‘rsatkich saytda Meta pikseli o‘rnatilgan va ishlayotgan bo‘lsa hisoblanadi. Pikselni tekshiring va ustunni hisobotga qo‘shing.

## Xulosa

Sekin sayt — reklama byudjetidagi ko‘rinmas teshik: bosishlar uchun to‘laysiz, lekin odamlarning bir qismi taklifingizni ko‘rmay ketadi. Rasmlarni siqish, slayder va ortiqcha skriptlardan voz kechish ko‘pincha bir kunlik ish va lid narxini sezilarli kamaytiradi. Reklamangiz qayerda pul yo‘qotayotganini bilish uchun Level Marketing’ning bepul auditiga yoziling — reklama kabineti, sayt tezligi va arizalar yo‘lini birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Core Web Vitals: LCP, INP va CLS oddiy tilda](/blog/core-web-vitals/)
- [Landing sahifa: ariza olib keladigan tuzilma](/blog/landing-sahifa/)
- [Konversiya nima: formulasi, hisoblash va oddiy misollar](/blog/konversiya-nima/)
