---
title: Ko‘p tilli sayt va hreflang: o‘zbek, rus va ingliz versiyasi
description: Saytni uz/ru/en tillarida qanday qurish kerak, Google va Yandex to‘g‘ri versiyani ko‘rsatishi uchun: alohida URL, hreflang, x-default, lotin yoki kirill va xatolar.
date: 2026-12-01
slug: kop-tilli-sayt-hreflang
type: article
tags: seo, ko‘p tilli sayt, hreflang, o‘zbek tili
key: kop-tilli-sayt-hreflang
rubric: target
---

O‘zbekistonda bir tilli sayt talabning bir qismini yo‘qotadi: kimdir o‘zbekcha qidiradi, kimdir ruscha, xorijiy hamkorlar esa inglizcha. Lekin saytda uch til bo‘lishi — bu shapkadagi «UZ / RU / EN» tugmasi emas, balki qidiruv tizimi tushunishi va kerakli odamga ko‘rsatishi kerak bo‘lgan uchta sahifalar to‘plami. Ushbu maqolada manzillarni qanday tuzish, hreflang qanday ishlashi, lotin va kirill masalasini qanday hal qilish va eng ko‘p uchraydigan xatolarni ko‘rib chiqamiz.

## Asosiy qoida: bir til — bir URL

Qidiruv tizimi saytning «rejimlarini» emas, manzillarni indekslaydi. Agar til cookie yoki skript orqali URL o‘zgarmasdan almashsa, Google faqat bitta versiyani ko‘radi. [Google’ning ko‘p mintaqali saytlar bo‘yicha qo‘llanmasida](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) aniq yozilgan: har bir til versiyasi uchun alohida URL kerak, tilni cookie, brauzer sozlamalari yoki IP orqali aniqlash tavsiya etilmaydi. Googlebot Accept-Language sarlavhasini yubormaydi, shuning uchun «aqlli» avtomatik til aniqlash ko‘pincha uchta versiyadan ikkitasini undan yashiradi.

Manzil tuzilmasi variantlari:

| Tuzilma | Misol | Afzalligi | Kamchiligi |
|---|---|---|---|
| Papkalar | site.uz/ru/, site.uz/en/ | Bitta domen, barcha havolalar kuchi birga, qo‘llab-quvvatlash oson | Shablonlarni ehtiyotkorlik bilan sozlash kerak |
| Subdomenlar | ru.site.uz | Turli platformalarda saqlash mumkin | Foydalanuvchi bu til yoki davlat ekanini tushunmaydi; ish ko‘proq |
| Alohida domenlar | site.uz va site.com | Aniq ajratish | Qimmat, har bir domen alohida o‘sadi |
| Parametrlar | site.uz/?lang=ru | Dasturchi uchun oson | Google tavsiya qilmaydi |

Kichik va o‘rta biznes uchun deyarli har doim eng yaxshi tanlov — bitta domendagi papkalar. Asosiy tilni ildizda (site.uz/) qoldirib, qolganlarini /ru/ va /en/ papkalariga chiqarish mumkin. Bizning saytimiz ham shunday tuzilgan.

## Hreflang qanday ishlaydi

Hreflang — qidiruv tizimiga ishora: «bu sahifaning boshqa tildagi versiyasi bor, mana uning manzili». Google undan foydalanuvchiga natijalarda to‘g‘ri versiyani ko‘rsatish uchun foydalanadi. Muhim: belgilashning o‘zi sahifa tilini aniqlamaydi. [Google hujjatlariga](https://developers.google.com/search/docs/specialty/international/localized-versions) ko‘ra, tizim tilni hreflang yoki lang atributidan emas, matnning o‘zidan aniqlaydi.

Google hujjatlaridagi asosiy talablar:

- **Uchta teng usul.** Head’dagi link teglari, HTTP sarlavhalari yoki sitemap.xml. Bittasini tanlang — uchalasida takrorlashning foydasi yo‘q.
- **Har bir versiya o‘zini va qolganlarini ko‘rsatadi.** Havolalar to‘plami sahifaning barcha til versiyalarida bir xil bo‘ladi.
- **Qaytuvchi havolalar majburiy.** Agar A sahifa B’ga ishora qilsa-yu, B A’ga ishora qilmasa, teglar e’tiborsiz qoldiriladi.
- **To‘liq manzillar.** Protokol bilan: https://site.uz/ru/uslugi/, /ru/uslugi/ emas.
- **Til kodlari ISO 639-1 bo‘yicha.** uz, ru, en. Mintaqa defis orqali qo‘shiladi (ru-UZ), yozuv ham (uz-Cyrl). Tilsiz faqat davlat kodini ishlatib bo‘lmaydi.
- **x-default.** Siz qo‘llab-quvvatlamaydigan tildagilar uchun zaxira versiya — odatda bosh sahifa yoki til tanlash sahifasi.

Xizmat sahifasi uchun blok misoli — bu to‘rt qator uchala versiyaning head qismida turadi:

- `<link rel="alternate" hreflang="uz" href="https://site.uz/xizmatlar/">`
- `<link rel="alternate" hreflang="ru" href="https://site.uz/ru/uslugi/">`
- `<link rel="alternate" hreflang="en" href="https://site.uz/en/services/">`
- `<link rel="alternate" hreflang="x-default" href="https://site.uz/xizmatlar/">`

Yandex ham hreflang’ni qo‘llab-quvvatlaydi, ammo [Yandex Vebmaster yordam bo‘limiga](https://yandex.ru/support/webmaster/yandex-indexing/locale-pages.html) ko‘ra faqat sahifadagi teglar orqali — Sitemap’dagi til versiyalarini endi hisobga olmaydi. Shuning uchun ikkala qidiruv tizimi ham muhim bo‘lgan O‘zbekiston bozori uchun eng ishonchli yo‘l — head’dagi link teglari.

## Canonical va hreflang: adashtirmang

Ko‘p uchraydigan xato — rus va ingliz versiyalarida canonical’ni «asosiy» deb o‘zbek sahifasiga qo‘yish. Shunda siz qidiruv tizimiga «bu sahifa dublikat, boshqasini indeksla» deysiz. Natijada tarjimalar indeksdan chiqib ketadi. Qoida oddiy: har bir til versiyasining canonical’i o‘ziga ishora qiladi, tillar orasidagi bog‘liqlikni esa hreflang tasvirlaydi. Teg haqida batafsil — [Canonical teg: dublikat sahifalarni qanday birlashtirish](/blog/canonical-teg/) maqolasida.

## Tarjima yoki har bir til uchun alohida matn

Hreflang texnik vazifani hal qiladi, lekin tarjimani foydali qilmaydi. Turli tillardagi so‘rovlar so‘zlar bilan emas, xulq bilan farq qiladi. Toshkentdagi rusiyzabon mijoz kirillda «remont konditsionerov tsena» deb yozadi, o‘zbekzabon mijoz — «konditsioner tamirlash», ko‘pincha xatolar va tutuq belgisisiz, xorijlik esa «aircon service Tashkent» deb qidiradi. Bu uchta turli semantika.

Ishlaydigan yondashuv:

- **Tuzilma va faktlarni bir xil saqlang** — narxlar, xizmatlar, manzillar, kafolatlar.
- **Sarlavhalar, title va iboralarni shu tildagi so‘rovlarga moslang.** Kalit so‘zlarni qanday yig‘ish haqida [kalit so‘zlar tanlash](/blog/kalit-sozlar-tanlash/) maqolasida yozganmiz.
- **Mashina tarjimasi — faqat qoralama.** AI ishni tezlashtiradi, lekin ona tili egasi bo‘lgan muharrir shart; jarayon haqida — [AI bilan tarjima: biznes matnlarini o‘zbek, rus, ingliz tiliga](/blog/ai-bilan-tarjima/) maqolasida.
- **Faqat menyuni tarjima qilmang.** Google alohida ogohlantiradi: agar faqat shapka va tugmalar tarjima qilingan, asosiy matn esa boshqa tilda bo‘lsa, bu foydalanuvchi uchun yomon tajriba. Bunday sahifalarni umuman indeksatsiyaga ochmagan ma’qul.

## O‘zbek versiyasi uchun lotin yoki kirill

Bu aynan O‘zbekistonda qabul qilinadigan qaror. Rasmiy alifbo — lotin, ammo auditoriyaning bir qismi hali ham kirillda o‘qiydi va qidiradi, so‘rovlar esa aralash. Foydalanuvchilar xulqi haqida batafsil — [Qidiruvda o‘zbek tili: lotin, kirill va rus so‘rovlari](/blog/lotin-kirill-qidiruv/) maqolasida.

| Vaziyat | Qaror |
|---|---|
| Kichik biznes, kontentga byudjet cheklangan | Faqat lotin, qo‘shimcha rus versiyasi |
| 40 yoshdan katta auditoriya, viloyatlar, davlat sektori, tibbiyot | Kirill versiyasini alohida til sifatida ko‘rib chiqish |
| Kirill versiyasi bor | Alohida URL va hreflang’da uz-Latn hamda uz-Cyrl kodlari |
| «Uchib turgan» avtomatik transliteratsiya | Qilmang: foydasiz ikkita bir xil versiya va dublikat xavfi |

Bizning qoidamiz: o‘zbek tilining uchinchi versiyasi faqat siz uni asosiylari kabi — narxlarni va yangi sahifalarni yangilab — qo‘llab-quvvatlashga tayyor bo‘lsangiz ma’noga ega. O‘tgan yilgi narxlar bilan tashlab qo‘yilgan kirill versiyasi uning yo‘qligidan ko‘ra ko‘proq zarar qiladi.

## Shartli misol: har bir versiya qancha turadi

Shartli misol. Toshkentdagi klinika, rus tilida 20 ta xizmat sahifasi. O‘zbek va ingliz versiyalarini qo‘shishga qaror qilindi.

| Xarajat moddasi | O‘zbekcha | Inglizcha |
|---|---|---|
| 20 sahifani tarjima va moslashtirish | 20 × 150 000 = 3 000 000 so‘m | 20 × 120 000 = 2 400 000 so‘m |
| Til bo‘yicha semantika yig‘ish | 1 500 000 so‘m | 1 000 000 so‘m |
| Oylik yangilanishlar | Muharrirning 2–3 soati | 1 soat |

Agar o‘zbek versiyasi yarim yildan keyin, aytaylik, qidiruvdan oyiga 300 ta tashrif bersa va konversiya 2% bo‘lsa, bu oyiga 6 ta ariza. Klinikaning o‘rtacha cheki bilan bunday sarmoya bir necha oyda qoplanadi. Xuddi shu klinikaning ingliz versiyasi esa bir necha tashrif berishi mumkin — uni faqat haqiqatan xorijlik bemorlarni qabul qilsangiz qilish kerak. Qaror «bo‘lsin» deb emas, talabga qarab qabul qilinadi.

## Ko‘p uchraydigan xatolar

- **Brauzer tili yoki IP bo‘yicha avtomatik yo‘naltirish.** Rus tilidagi telefoni bor foydalanuvchi o‘zbek sahifasini ocholmaydi, Googlebot esa faqat bitta versiyani ko‘radi. Yo‘naltirish o‘rniga — har bir sahifada ko‘zga tashlanadigan til almashtirgich.
- **Almashtirgich bosh sahifaga olib boradi.** «Implantatsiya» sahifasidagi odam RU’ni bosadi va bosh sahifaga tushadi. Almashtirgich boshqa tildagi aynan shu sahifaga olib borishi kerak.
- **Hreflang’da qaytuvchi havolalar yo‘q.** Yangi rus sahifasi qo‘shildi, o‘zbek sahifasiga esa teg yozilmadi — bog‘liqlik ishlamaydi.
- **Nisbiy manzillar va kodlardagi xatolar.** «uz-UZ» mumkin, ammo tilsiz «UZ» yoki «uz» o‘rniga «ua» — xato.
- **Sahifalar to‘plami har xil.** Ruscha 40 sahifa, o‘zbekcha 12 ta, qolganlari 404 ga olib boradi. Tarjima bo‘lmasa, mavjud bo‘lmagan manzilga hreflang qo‘ymang.
- **Tillarsiz bitta sayt xaritasi.** Barcha versiyalar sitemap’da borligiga va robots.txt’da ochiqligiga ishonch hosil qiling.

## Hammasi ishlayotganini qanday tekshirish

- **Search Console.** /ru/ va /en/ papkalari bo‘yicha indeksatsiya hisoboti va alohida sahifalar URL tekshiruvi — batafsil [Google Search Console qo‘llanmasida](/blog/google-search-console/).
- **Manba kodi.** 3–5 sahifani oching va hreflang bloki barcha versiyalarda bir xil ekanini, barcha manzillar 200 kodi bilan javob berishini tekshiring.
- **Qidiruv natijalari.** Kompaniya nomini o‘zbekcha va ruscha qidiring — natijalarda kerakli til versiyasi chiqishi kerak.
- **Metrika va GA4.** Trafikni papkalar bo‘yicha ajrating: qaysi versiya haqiqatan ariza keltirayotgani ko‘rinadi.

## Savol-javob

### Faqat o‘zbek va rus tili bo‘lsa, hreflang kerakmi?

Ha. Ikki til uchun ham u qidiruv tizimiga kerakli versiyani ko‘rsatishga yordam beradi. Usiz Google ko‘pincha o‘zi tushunadi, lekin o‘zbekzabon foydalanuvchiga rus sahifasini ko‘rsatishi mumkin va aksincha.

### Bitta sahifani birdaniga ikki tilda qilsa bo‘ladimi?

Bo‘ladi, lekin SEO uchun bu zaif yechim: sahifa birorta so‘rovlar to‘plamiga aniq tushmaydi, o‘qish ham noqulay. Google tarjimalarni bitta sahifada yonma-yon joylashtirishni tavsiya qilmaydi.

### Mintaqani, masalan ru-UZ ni ko‘rsatish kerakmi?

Agar sayt faqat O‘zbekiston uchun ishlasa, til kodlari yetarli: uz, ru, en. Mintaqa turli davlatlar uchun turli versiyalar bo‘lganda kerak, masalan Qozog‘iston uchun alohida narxlar.

### Yangi til versiyalari trafik olishi uchun qancha vaqt kerak?

Indeksatsiya bir necha kundan bir necha haftagacha davom etadi, pozitsiyalar esa oylab o‘sadi. 3–6 oyga mo‘ljal qiling va Search Console hisobotlarini kuzatib boring.

## Xulosa

Ko‘p tilli sayt har bir tilning o‘z manzillari, to‘laqonli kontenti va to‘g‘ri hreflang bog‘lami bo‘lsa, canonical esa u bilan ziddiyatga kirmasa ishlaydi. Haqiqiy talab bor ikki tildan boshlang, uchinchisini esa qo‘llab-quvvatlashga tayyor bo‘lganingizda qo‘shing. Saytingizning til versiyalari to‘g‘ri sozlanganini bilmoqchi bo‘lsangiz, Level Marketing’dan bepul audit buyurtma qiling — har bir til bo‘yicha indeksatsiya, hreflang va semantikani tekshiramiz.

## Shu mavzuda yana

- [Qidiruvda o‘zbek tili: lotin, kirill va rus so‘rovlari](/blog/lotin-kirill-qidiruv/)
- [Canonical teg: dublikat sahifalarni qanday birlashtirish](/blog/canonical-teg/)
- [Sahifa ichki optimallashtirish: 25 bandli SEO ro‘yxat](/blog/sahifa-ichki-optimallashtirish/)
