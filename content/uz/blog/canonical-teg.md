---
title: Canonical teg: dublikat sahifalarni qanday birlashtirish
description: Canonical URL nima, dublikatlar qayerdan chiqadi (UTM, filtrlar, http/https, www), rel=canonical va redirekt farqi, Google va Yandex qoidalari, keng tarqalgan xatolar.
date: 2026-11-30
slug: canonical-teg
type: article
tags: canonical, dublikat sahifalar, SEO, redirekt, texnik SEO
key: canonical-teg
rubric: target
---

Canonical URL — bu bir xil yoki deyarli bir xil kontentli bir nechta manzil ichidan qidiruv tizimi asosiy deb hisoblaydigan versiya. `rel="canonical"` tegi esa sahifa kodidagi belgi bo‘lib, u qidiruv tizimiga «shu sahifaning asosiy manzili mana bu» deb aytadi. Bu maqolada dublikatlar qayerdan paydo bo‘lishi, canonical va 301 redirektni qachon ishlatish, Google va Yandex qoidalari, saytingizda qanday tekshirish va eng ko‘p uchraydigan xatolarni ko‘rib chiqamiz.

## Canonical nima uchun kerak

Odam uchun `sayt.uz/narxlar/` va `sayt.uz/narxlar/?utm_source=instagram` — bir sahifa. Qidiruv robotlari uchun esa bu ikki xil URL. Bunday variantlar ko‘payganda uchta muammo chiqadi:

- **Signallar bo‘linadi.** Havolalar va boshqa signallar bitta sahifaga emas, uning bir nechta nusxasiga tarqaladi.
- **Qidiruvda noto‘g‘ri versiya chiqadi.** Masalan, UTM’li yoki saralash parametrli manzil.
- **Skanerlash isrof bo‘ladi.** Robot bir xil kontentni qayta-qayta o‘qiydi. Bu katta saytlar uchun ayniqsa muhim — [Kraul byudjet nima: qachon muhim va uni qanday isrof qilmaslik](/blog/kraul-byudjet/).

Google dublikatlarni o‘zi ham aniqlaydi va bittasini canonical deb tanlaydi. Canonical tegi bu tanlovga sizning ishtirokingiz: qaysi versiya asosiy ekanini o‘zingiz ko‘rsatasiz.

Teg sahifaning `head` qismida turadi va to‘liq manzilni ko‘rsatadi, masalan: `<link rel="canonical" href="https://sayt.uz/narxlar/">`. Ko‘pchilik sayt konstruktorlari va CMS’lar uni avtomatik qo‘yadi — muhimi, to‘g‘ri qo‘yganini tekshirish.

## Dublikatlar qayerdan chiqadi

O‘zbekistondagi kichik biznes saytlarida eng ko‘p uchraydigan manbalar:

| Manba | Misol | Odatdagi yechim |
|---|---|---|
| UTM va reklama parametrlari | `/narxlar/?utm_source=telegram` | Canonical toza URL’ga |
| http va https | `http://sayt.uz/` va `https://sayt.uz/` | 301 https’ga |
| www va www’siz | `www.sayt.uz` va `sayt.uz` | 301 bitta variantga |
| Oxiridagi `/` | `/kontakt` va `/kontakt/` | 301 bitta variantga |
| Filtr va saralash | `/divanlar/?sort=narx` | Canonical kategoriyaga yoki robots.txt |
| Bir mahsulot bir nechta kategoriyada | `/erkaklar/krossovka-x/` va `/sport/krossovka-x/` | Bitta asosiy URL va canonical |
| Chop etish yoki AMP versiyasi | `/maqola/?print=1` | Canonical asl sahifaga |
| Test yoki eski domen | `test.sayt.uz` | Yopish yoki 301 |

Muhim: tilga ko‘ra versiyalar (uz, ru, en) dublikat emas. Har bir til versiyasi o‘ziga canonical bo‘ladi. Google qo‘llanmasi ham hreflang ishlatilganda canonical’ni shu tildagi sahifaga ko‘rsatishni tavsiya qiladi.

UTM-belgilarning o‘zi haqida — [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/).

## Canonical, redirekt va sitemap: qaysi signal qanchalik kuchli

Google’ning rasmiy qo‘llanmasida dublikatlarni birlashtirish usullari kuchiga ko‘ra ajratilgan ([Google Search Central: consolidate duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)):

| Usul | Google bahosi | Foydalanuvchi nima ko‘radi | Qachon ishlatish |
|---|---|---|---|
| 301 redirekt | Kuchli signal | Avtomatik asosiy sahifaga o‘tadi | Dublikat sahifa endi kerak emas: http, www, eski URL |
| rel=canonical | Kuchli signal | Variant sahifa ochiq qoladi | Variant foydalanuvchiga kerak: UTM, filtr, kategoriya varianti |
| Sitemap’ga kiritish | Kuchsiz signal | Hech narsa o‘zgarmaydi | Qo‘shimcha signal sifatida, asosiy usul o‘rniga emas |

**Qaror qoidasi:** variant sahifa foydalanuvchi uchun mavjud bo‘lishi kerakmi? Yo‘q bo‘lsa — 301 redirekt. Ha bo‘lsa (masalan, UTM’li havola reklama hisobotlari uchun, saralangan ro‘yxat xaridor uchun) — rel=canonical.

Google qo‘llanmasidagi yana bir nechta qoida:

- Canonical’da nisbiy emas, **to‘liq (absolyut) manzil** ishlating.
- Canonical sahifaning o‘zida ham **o‘ziga ishora qiluvchi** canonical bo‘lsin.
- Bitta sahifa uchun turli usullar bilan **turli canonical** ko‘rsatmang.
- Canonical’lash uchun robots.txt va noindex ishlatmang: robots.txt bilan yopilgan sahifadagi canonical’ni Google ko‘rmaydi, noindex esa sahifani qidiruvdan butunlay olib tashlaydi.
- Ichki havolalarni dublikatga emas, canonical URL’ga qo‘ying.
- Google boshqa muammo bo‘lmasa, HTTP o‘rniga HTTPS versiyani canonical sifatida afzal ko‘radi; noto‘g‘ri SSL sertifikat va HTTPS’dan HTTP’ga redirektlar buni buzadi.

## Yandex canonical’ni qanday tushunadi

Yandex canonical’ni buyruq emas, **tavsiya** sifatida qabul qiladi va ayrim hollarda e’tiborsiz qoldiradi ([Yandex Webmaster yordami: canonical](https://yandex.ru/support/webmaster/en/robot-workings/canonical)). Yandex yordamida ko‘rsatilgan qoidalar:

| Qoida | Nima degani |
|---|---|
| Bir domen ichida | Boshqa domen yoki subdomenga ko‘rsatilgan canonical hisobga olinmaydi |
| To‘liq manzil | `https://sayt.uz/narxlar/` kabi absolyut URL |
| Kontent o‘xshash bo‘lsin | Sahifalar sezilarli farq qilsa, canonical e’tiborsiz qoladi |
| Canonical sahifa ochiq bo‘lsin | Redirekt qiladigan yoki indeksdan yopilgan manzilga ko‘rsatmang |
| Bitta canonical | Bir nechta canonical yoki canonical zanjirlari ishlamaydi |

Parametrli dublikatlar uchun Yandex robots.txt’dagi `Clean-param` direktivasini ham taklif qiladi ([Yandex: Clean-param](https://yandex.ru/support/webmaster/en/robot-workings/clean-param)). Yandex yordamiga ko‘ra, `utm_source`, `utm_medium`, `utm_campaign` kabi ba’zi kuzatuv parametrlarini Yandex o‘zi olib tashlaydi.

## Shartli misol: Instagram orqali sotadigan mebel do‘koni sayti

Mebel do‘koni sayti (shartli misol): 120 mahsulot, 12 kategoriya, reklama Instagram va Telegram’dan UTM’li havolalar bilan keladi. Search Console’da quyidagi manzaraga duch kelindi:

| Ko‘rsatkich | Qiymat |
|---|---|
| Foydali sahifalar | ~150 |
| Google bilgan URL’lar | ~640 |
| «Duplicate without user-selected canonical» | 210 |
| «Duplicate, Google chose different canonical than user» | 35 |
| Qidiruvda UTM’li manzil bilan chiqayotgan sahifalar | 6 |

Sabablar va tuzatishlar (shartli misol):

| Muammo | Nima topildi | Tuzatish |
|---|---|---|
| UTM’li URL’lar | Canonical umuman yo‘q | Barcha sahifalarga o‘ziga canonical |
| www va www’siz ikkalasi ochiladi | Redirekt sozlanmagan | 301 www’siz https versiyaga |
| Mahsulot 2–3 kategoriyada, har birida o‘z URL’i | 120 mahsulot ~300 URL bo‘lib ketgan | Har mahsulotga bitta asosiy URL, qolganlari canonical bilan |
| Canonical bosh sahifaga | Shablonda barcha mahsulotlarda `https://sayt.uz/` | Shablon tuzatildi, har sahifa o‘ziga |
| Sitemap’da dublikatlar | Sitemap barcha kategoriya variantlarini o‘z ichiga olgan | Faqat canonical URL’lar qoldirildi |

To‘rtinchi qator alohida e’tiborga loyiq: barcha sahifalarda canonical bosh sahifaga ko‘rsatilishi — eng xavfli xato. U Google’ga «saytda faqat bitta sahifa bor» deydi. Odatda Google bunday noto‘g‘ri signalni sezib, o‘zi boshqa canonical tanlaydi — aynan shuning uchun «Google chose different canonical» holati paydo bo‘lgan.

Kutilgan natija: bir-ikki oy ichida Google bilgan URL’lar soni foydali sahifalar soniga yaqinlashadi, qidiruvda UTM’li manzillar yo‘qoladi. Aniq muddat sayt hajmi va skanerlash chastotasiga bog‘liq.

## Saytingizda qanday tekshirish

**1. Sahifa kodida.** Brauzerda sahifani oching, kodni ko‘rish (Ctrl+U yoki Cmd+Option+U) va «canonical» so‘zini qidiring. Manzil to‘liq, https, to‘g‘ri sahifaga ko‘rsatilganmi — tekshiring. Bitta sahifada faqat bitta canonical bo‘lishi kerak.

**2. Google Search Console’da.** URL tekshiruvida ikki maydonni solishtiring: «User-declared canonical» (siz ko‘rsatgan) va «Google-selected canonical» (Google tanlagan). Ular mos kelmasa — signallar qarama-qarshi. Page indexing hisobotida «Duplicate without user-selected canonical» va «Duplicate, Google chose different canonical than user» holatlarini ko‘ring. Hisobotlar bilan ishlash — [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/).

**3. Yandex Webmaster’da.** **Indeksatsiya → Qidiruvdagi sahifalar** bo‘limida chiqarilgan sahifalar ro‘yxatini oching: canonical bo‘lmagan deb chiqarilgan sahifalar shu yerda ko‘rinadi.

**4. Redirektlarni tekshirish.** `http://`, `www.` va oxirida `/` siz variantlarni brauzerga kiriting — barchasi bitta manzilga bir qadamda o‘tishi kerak.

Indeksatsiya holatlari va ularning ma’nosi batafsil — [Sayt indeksatsiyasi: sahifa nega Google’da chiqmaydi](/blog/sayt-indeksatsiyasi/).

## Keng tarqalgan xatolar

- **Barcha sahifalarda canonical bosh sahifaga.** Shablon xatosi, eng xavflisi.
- **Nisbiy manzil** (`/narxlar/`) yoki **http** versiyaga canonical https saytda.
- **Canonical 404, redirekt yoki noindex sahifaga.** Signal qarama-qarshi bo‘ladi.
- **Bir sahifada ikki canonical** — masalan, biri shablondan, biri SEO plaginidan.
- **Canonical va sitemap, ichki havolalar bir-biriga zid.** Canonical A’ga ko‘rsatadi, sitemap va menyu esa B’ga.
- **Turli kontentni canonical bilan «birlashtirish».** Har xil xizmat sahifalarini bitta sahifaga canonical qilish — sahifalar farq qilsa, Google va Yandex buni e’tiborsiz qoldirishi mumkin, foydali sahifalar esa qidiruvdan chiqib ketish xavfi bor.
- **Til versiyalarini bir-biriga canonical qilish.** Ruscha sahifa o‘zbekchaga canonical bo‘lsa, ruscha versiya qidiruvdan yo‘qolishi mumkin.

## Savol-javob

### Canonical bo‘lsa, 301 redirekt kerak emasmi?

Ular turli vazifani bajaradi. http/https va www kabi texnik dublikatlar uchun 301 to‘g‘riroq — foydalanuvchi ham, robot ham bitta manzilga keladi. Variant sahifa ochiq qolishi kerak bo‘lganda (UTM, filtr) — canonical.

### Canonical — buyruqmi yoki tavsiya?

Google uni kuchli signal deb ataydi, lekin yakuniy canonical’ni boshqa signallarni ham hisobga olib o‘zi tanlaydi. Yandex uni ochiq tavsiya deb ataydi. Shuning uchun canonical, redirektlar, sitemap va ichki havolalar bir yo‘nalishda bo‘lishi kerak.

### UTM’li havolalar SEO’ga zarar beradimi?

Canonical to‘g‘ri qo‘yilgan bo‘lsa, odatda yo‘q. Muammo canonical yo‘q bo‘lganda va UTM’li havolalar saytning ichida ishlatilganda chiqadi. UTM faqat tashqi havolalar va reklama uchun.

### Kichik 10 sahifali saytda canonical kerakmi?

Ha, oddiy shaklda: har sahifada o‘ziga ishora qiluvchi canonical va http/www uchun 301 redirekt. Bu bir martalik ish va reklama UTM’lari qo‘shilganda dublikatlardan himoya qiladi. Sayt yasash bosqichida buni talab qiling — [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/).

## Xulosa

Canonical — qidiruv tizimiga saytingizning qaysi manzili asosiy ekanini aytish usuli. Texnik dublikatlarni 301 bilan yoping, foydalanuvchiga kerak variantlarni canonical bilan birlashtiring va barcha signallar bir yo‘nalishda ekanini Search Console va Yandex Webmaster’da tekshiring. Saytingizda dublikatlar qancha va ular qidiruvga qanday ta’sir qilayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Sayt indeksatsiyasi: sahifa nega Google’da chiqmaydi](/blog/sayt-indeksatsiyasi/)
- [Kraul byudjet nima: qachon muhim va uni qanday isrof qilmaslik](/blog/kraul-byudjet/)
- [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/)
