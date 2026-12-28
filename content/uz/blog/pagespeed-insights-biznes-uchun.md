---
title: PageSpeed Insights nima: hisobotni o‘qish va 5 tuzatish
description: PageSpeed Insights nima, laboratoriya va haqiqiy foydalanuvchi ma’lumoti farqi, LCP, INP va CLS rasmiy chegaralari, 5 ta tuzatish va landing misoli.
date: 2026-12-13
slug: pagespeed-insights-biznes-uchun
type: article
tags: pagespeed insights, sayt tezligi, core web vitals, landing sahifa, lighthouse
key: pagespeed-insights-biznes-uchun
rubric: target
---

PageSpeed Insights (PSI) — bu Google’ning bepul xizmati: sahifa manzilini kiritasiz, u sahifani telefon va kompyuter uchun tekshiradi va nimani tuzatish kerakligini ro‘yxat qilib beradi. Reklama yo‘naltiradigan landing uchun u muhim, chunki sekin sahifa pulli bosishni lidga aylantirmaydi. Quyida hisobotni 10 daqiqada o‘qish, rasmiy chegaralar va 5 ta eng foydali tuzatish.

## PageSpeed Insights nima va qayerda ochiladi

Xizmatni Google yuritadi, u brauzerda pagespeed.web.dev manzilida ochiladi. Rasmiy hujjatga ko‘ra ([developers.google.com/speed/docs/insights/v5/about](https://developers.google.com/speed/docs/insights/v5/about)), PSI sahifa ishlashini mobil va desktop qurilmalar uchun tahlil qiladi va uni yaxshilash bo‘yicha tavsiyalar beradi. Dastur o‘rnatish shart emas: manzilni qo‘yib «Analyze» tugmasini bosasiz.

«PageSpeed Insights Google» yoki «PageSpeed Insights checker» deb qidirganlar aynan shu sahifani izlaydi. «PageSpeed Insights API» dasturchilar uchun: natijani avtomatik olish va ko‘p sahifani ketma-ket tekshirish uchun hujjatlar developers.google.com’da bor. Oddiy tadbirkorga API kerak emas, brauzer yetarli.

### PageSpeed Insights va Lighthouse farqi nima

«PageSpeed Insights Lighthouse» deb ham yozishadi. Qisqa javob: Lighthouse — o‘lchaydigan vosita, PSI esa uni Google muhitida ishga tushirib, ustiga haqiqiy foydalanuvchilar ma’lumotini qo‘shadi. Rasmiy hujjatda aytilishicha, PSI laboratoriya qismida Lighthouse’dan foydalanadi. Lighthouse’ni o‘z kompyuteringizda ishga tushirsangiz, natija sizning internetingizga bog‘liq bo‘ladi. Shuning uchun ikki xil joyda olingan raqamlarni bir-biri bilan solishtirmang.

### Sun’iy intellekt haqida

Rasmiy hujjatda PSI’da AI funksiyalari ko‘rsatilmagan. Tavsiyalar ro‘yxatini ChatGPT, Claude yoki Gemini’ga qo‘yib «buni dasturchiga oddiy tilda vazifa qilib yoz» deb so‘rash mumkin. Faqat sahifa manzili va hisobot matnini yuboring, parol va maxfiy kodni emas.

## Laboratoriya va haqiqiy foydalanuvchi ma’lumoti: eng ko‘p adashiladigan joy

PSI hisobotida ikki xil ma’lumot bor, ular ko‘pincha bir-biriga zid ko‘rinadi.

| | Laboratoriya (Lab) | Haqiqiy foydalanuvchi (Field, CrUX) |
|---|---|---|
| Manba | Lighthouse: sahifa sun’iy muhitda ochiladi | Chrome User Experience Report: haqiqiy foydalanuvchilar |
| Davr | bir martalik test | oxirgi 28 kun |
| Nima uchun kerak | nima buzilganini topish | haqiqatda qanday ekanini bilish |
| Mobil sinov | o‘rta darajali Moto G4 va mobil tarmoq taqlidi | haqiqiy qurilmalar |

Rasmiy hujjatga ko‘ra, agar sahifa bo‘yicha ma’lumot yetarli bo‘lmasa, PSI butun saytning (origin) ma’lumotini ko‘rsatadi; u ham yetarli bo‘lmasa, haqiqiy foydalanuvchi ma’lumoti umuman chiqmaydi. Shuning uchun yangi yoki kichik saytda «Field» bo‘limi bo‘sh bo‘ladi. Bu xato emas, trafik kam. Bunday holda laboratoriya raqamiga tayanasiz va tezlikni telefondan o‘zingiz ham tekshirasiz.

Laboratoriya testi Google infratuzilmasidan o‘tkaziladi, ya’ni Toshkentdagi haqiqiy telefondagi holat bilan aynan bir xil emas. Shu sababli sahifani oddiy mijoz kabi mobil internetda oching.

## Mobil va desktop: qaysi biriga qarash kerak

Mobil sinovda Lighthouse o‘rta darajali Moto G4 telefonini va mobil tarmoqni taqlid qiladi, desktop sinovda esa simli aloqali kompyuterni. Shuning uchun mobil ball deyarli doim pastroq chiqadi. Reklamadan keladigan odamlarning ko‘pi telefondan kiradi, shuning uchun qaror mobil raqam bo‘yicha qabul qilinadi. Desktop ball yaxshi bo‘lib, mobil yomon bo‘lsa, muammo bor deb hisoblang.

## Ball nima bildiradi va Core Web Vitals chegaralari

Hujjatga ko‘ra, ishlash bali (performance score) 90–100 oralig‘ida yaxshi, 50–89 da yaxshilash kerak, 0–49 da yomon hisoblanadi. Lekin qarorni ball emas, uchta ko‘rsatkich beradi. Rasmiy chegaralar web.dev’da ([LCP](https://web.dev/articles/lcp), [INP](https://web.dev/articles/inp), [CLS](https://web.dev/articles/cls)):

| Ko‘rsatkich | Nimani o‘lchaydi | Yaxshi | Yaxshilash kerak | Yomon |
|---|---|---|---|---|
| LCP (Largest Contentful Paint) | eng katta elementning (odatda bosh rasm yoki sarlavha) yuklanishi | ≤ 2,5 s | 2,5–4 s | > 4 s |
| INP (Interaction to Next Paint) | tugma bosilgandan keyingi javob | ≤ 200 ms | 200–500 ms | > 500 ms |
| CLS (Cumulative Layout Shift) | sahifa elementlarining siljishi | ≤ 0,1 | 0,1–0,25 | > 0,25 |

Sahifa «o‘tdi» hisoblanishi uchun foydalanuvchi ko‘rishlarining 75-persentilida uchala ko‘rsatkich ham yaxshi bo‘lishi kerak ([web.dev/articles/vitals](https://web.dev/articles/vitals)). Mobil va desktop alohida baholanadi. Batafsil: [Core Web Vitals: LCP, INP va CLS oddiy tilda](/blog/core-web-vitals/).

## PageSpeed Insights hisobotini 10 daqiqada qanday o‘qish kerak

1. **0–1 daqiqa.** Landing manzilini kiriting va «Mobile» yorlig‘ini tanlang.
2. **1–3.** «Discover what your real users are experiencing» qismini ko‘ring. Ma’lumot bo‘lsa, LCP, INP va CLS ning 75-persentil qiymatlarini yozib oling.
3. **3–5.** Laboratoriya ko‘rsatkichlarini yozing: LCP, CLS, Total Blocking Time. Ballni emas, shu raqamlarni.
4. **5–8.** «Opportunities» va «Diagnostics» ro‘yxatini oching. Eng yuqoridagi 2–3 tavsiyani oling, qolganiga hozircha tegmang.
5. **8–10.** Har tuzatishdan keyin testni qayta o‘tkazing. Bitta natija tebranishi mumkin, shuning uchun 2–3 marta o‘lchab o‘rtachasini yozing.

Daftarchaga oddiy jadval yuriting: sana, LCP, CLS, ball, nima o‘zgartirildi. Ikki haftadan keyin qaysi tuzatish ish bergani ko‘rinadi.

## Eng ko‘p natija beradigan 5 tuzatish

| № | Tuzatish | Nima beradi | Qanday qilinadi |
|---|---|---|---|
| 1 | Rasmlar | LCP kamayadi | rasmni sahifa kengligiga moslab kichraytirish, WebP, siqish |
| 2 | Shriftlar | yuklanish va siljish kamayadi | 1–2 ta shrift, kerakli og‘irliklar, tizim shrifti |
| 3 | Uchinchi tomon skriptlari va piksellar | INP va blokirovka kamayadi | keraksiz chatbot, vidjet, eski analitikani olib tashlash |
| 4 | Xosting | server javobi tezlashadi | sifatli xosting, kesh, CDN |
| 5 | Lazy load | pastdagi rasmlar keyin yuklanadi | faqat ekrandan pastdagi rasmlarga yoqing |

**Rasmlar.** Landing sekin bo‘lishining eng keng tarqalgan sababi: telefondan olingan 3–5 MB lik rasm bosh ekranga qo‘yilgan. Rasmni ko‘rsatiladigan o‘lchamga keltiring va WebP formatiga o‘tkazing. Amaliy yo‘l: [TinyPNG nima: bepul limit, WebP va 18 MB dan 2 MB gacha misol](/blog/tinypng-biznes-uchun/).

**Shriftlar.** Har bir shrift og‘irligi (oddiy, qalin, kursiv) alohida fayl. Dizaynerning 5–6 ta fayli saytni sekinlatadi. Ikkita og‘irlik odatda yetarli. Shrift tanlash haqida: [Google Fonts nima: litsenziya, o‘zbek harflari va shrift juftligi](/blog/google-fonts-biznes-uchun/).

**Uchinchi tomon skriptlari.** Har bir chat-vidjet, eski hisoblagich, ishlatilmayotgan analitika brauzerni band qiladi va tugma bosilganda javobni sekinlashtiradi (INP). Pikselni olib tashlamang: reklama uning ma’lumotiga tayanadi. Ortiqcha skriptlarni olib tashlang. O‘rnatish tartibi: [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/).

**Xosting.** Agar tavsiyalarda «server javob vaqti» birinchi o‘rinda tursa, rasm va shriftni tuzatish ko‘p yordam bermaydi. Bu holda xostingni almashtirish yoki keshni yoqish haqida dasturchi bilan gaplashing.

**Lazy load.** Ekrandan pastdagi rasmlar uchun foydali. Lekin ekrandagi birinchi (bosh) rasmni «kechiktirib yuklash» LCP’ni yomonlashtirishi mumkin, chunki rasm yuklanmaguncha LCP hisoblanmaydi. Joriy tavsiyani web.dev’da tekshirib oling. Umumiy kontekst: [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/).

## Level Marketing tajribasi: tezlik tekshiruvi reklama byudjetini qanday saqlaydi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha va Meta reklama kabinetlarida $700 000 dan ortiq byudjet boshqarilgan. Reklamachi nuqtai nazaridan qoida oddiy: reklama bosishni sotib oladi, lidni esa sahifa beradi. Shuning uchun byudjetni oshirishdan oldin sahifani tekshirish eng arzon qadam.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lid-forma reklamalari, 2026-yil noyabrgacha) sohaga qarab farq qiladi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob-uskuna do‘konlari | $0,39 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Ko‘chmas mulk va qurilish | $2,02 |

Bu reklama raqamlari, sotuv emas. Ulardan bitta xulosa chiqadi: Toshkent auditoriyasi ko‘pchilik sohada butun mamlakatdan qimmatroq, masalan asbob do‘konlarida $0,68 ga qarshi $0,45. Auditoriya qimmat bo‘lgan joyda har bir yo‘qolgan bosish ham qimmat turadi, shuning uchun sekin landing aynan Toshkentga reklama berayotganlarni qattiqroq uradi.

Amaliy maslahat: yangi landingni yoqishdan oldin uni o‘z telefoningizda mobil internetda oching va PSI’da mobil testni 2–3 marta o‘tkazing. Sahifa 2–3 soniyada ko‘rinmasa, reklamani hali yoqmang. Formani ham tekshiring: lid yo‘qotishning katta qismi sahifaga kirgandan keyin sodir bo‘ladi. Mijozga 30 daqiqa ichida javob berish ham shu mantiqning davomi: tez sahifa va tez javob birga ishlaydi.

Elektronika do‘konlari bo‘yicha ommaviy keysimiz: [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/). Landingingiz tezligi yoki reklamangiz natijasi tushunarsiz bo‘lsa, [bepul audit uchun ariza qoldiring](/ariza/).

## Misol: landing «oldin» va «keyin» (shartli)

Bu shartli misol, haqiqiy mijoz emas. Reklamadan keladigan landing, mobil laboratoriya testi:

| Ko‘rsatkich | Oldin | Keyin |
|---|---|---|
| Bosh rasm hajmi | 4,2 MB | 180 KB |
| LCP | 5,8 s | 2,3 s |
| CLS | 0,24 | 0,04 |
| Uchinchi tomon skriptlari | 9 ta | 4 ta |
| Ball | 38 | 81 |

O‘zgarishlar: bosh rasm WebP formatiga o‘tkazilib, o‘lchami kamaytirildi; shriftlar 4 tadan 2 taga tushirildi; ishlatilmayotgan chat-vidjet va eski hisoblagich olib tashlandi; rasmlarga aniq balandlik berildi (CLS uchun). Rasmiy hujjatga ko‘ra, o‘lchami noma’lum rasm va videolar sahifa siljishining keng tarqalgan sababi, chunki brauzer ular uchun joyni oldindan ajrata olmaydi.

Endi reklama hisobi. $500 byudjet va sahifaga 1 000 ta o‘tish bo‘lsin. Sekin sahifada 25 % tashrifchi kutmay chiqib ketsa, 250 ta o‘tish behuda: ya’ni $125 ga yaqin pul hech kimga ko‘rsatilmagan sahifaga ketgan. Tezlashgach bu ulush 10 % ga tushsa, yo‘qotish 100 tagacha kamayadi, ya’ni 150 ta qo‘shimcha odam formaga yetib boradi. Formaga yetganlarning konversiyasi o‘zgarmasa ham, lid soni 750 dan 900 gacha o‘sadi. Raqamlar shartli, lekin mantiq aniq: tezlik bosish narxini emas, lid narxini o‘zgartiradi.

## Nega 100 ball maqsad emas

100 ball maqsad emas, chunki ball laboratoriya sharoitidagi bitta test, haqiqiy mijoz esa boshqa qurilma va tarmoqda. Reklama landingi uchun maqsad: haqiqiy telefonda sahifa 2–3 soniyada ko‘rinadi va forma ishlaydi. Ball 100 ga yetsin deb piksel, forma yoki muhim blokni olib tashlasangiz, lid ham yo‘qoladi.

Qaror jadvali:

| Holat | Qaror |
|---|---|
| Ball 90+ va LCP ≤ 2,5 s | tezlikka vaqt sarflamang, matn va taklifni yaxshilang |
| Ball 50–89, LCP 2,5–4 s | 2–3 ta tuzatish qiling (rasm, skript) |
| Ball < 50 yoki LCP > 4 s | reklamani to‘xtating va sahifani tuzating |
| Field bo‘sh | laboratoriya + telefondagi o‘z testingiz |

Matn, taklif va forma tezlikdan kam muhim emas: tez, lekin tushunarsiz sahifa ham lid bermaydi. Tuzilma haqida: [Landing sahifa: ariza olib keladigan tuzilma](/blog/landing-sahifa/). Google Search Console’da ham sahifa tajribasi ko‘rsatkichlari ko‘rinadi: [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/).

## Eng ko‘p uchraydigan xatolar

- **Faqat ballga qarash.** Ball bitta raqam, qaror esa LCP, CLS va INP bo‘yicha qabul qilinadi.
- **Faqat bosh sahifani tekshirish.** Reklama boshqa manzilga olib borsa, aynan o‘sha landingni tekshiring.
- **Bitta o‘lchovga ishonish.** Natija tebranadi; 2–3 ta test o‘rtachasini oling.
- **Pikselni «tezlik uchun» olib tashlash.** Pikselsiz reklamani optimallash qiyinlashadi; ortiqcha skriptlarni olib tashlang, pikselni emas.
- **Tuzatishlarni bir vaqtda qilish.** Besh narsani birdan o‘zgartirsangiz, qaysisi ish berganini bilmaysiz.

## Savol-javob

### PageSpeed Insights bepulmi?

Rasmiy hujjatlarda PSI foydalanish uchun to‘lov ko‘rsatilmagan va u brauzerda pagespeed.web.dev manzilida ochiladi. Joriy shartlarni saytning o‘zida tekshiring.

### Nega «Field data» yo‘q?

Kichik yoki yangi sahifada haqiqiy foydalanuvchi ma’lumoti yetarli to‘planmaydi. PSI avval butun sayt (origin) ma’lumotiga o‘tadi, u ham yetmasa, haqiqiy ma’lumot ko‘rsatilmaydi. Laboratoriya raqamlaridan foydalaning.

### Mobil va desktop ballari nega farq qiladi?

Mobil sinov o‘rta darajali telefon va mobil tarmoqni taqlid qiladi, desktop esa simli aloqani. Reklamadan kelganlar ko‘proq telefonda, shuning uchun mobil raqamga qarang.

### Ball har safar boshqacha chiqsa nima qilish kerak?

Laboratoriya natijasi tebranishi mumkin. 2–3 marta o‘lchab o‘rtachasini oling va ball o‘rniga LCP va CLS ga qarang.

## Xulosa

PageSpeed Insights bepul va oddiy: manzil kiriting, mobil testni oching, LCP, INP va CLS ni o‘qing, 2–3 tuzatish qiling va qayta o‘lchang. 100 ball emas, telefondagi tezlik va ishlaydigan forma muhim. Landingingiz reklama pulini yeyayotganini bilmasangiz, Level Marketing’ning bepul auditiga ariza qoldiring.

## Shu mavzuda yana

- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
- [TinyPNG nima: bepul limit, WebP va 18 MB dan 2 MB gacha misol](/blog/tinypng-biznes-uchun/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
