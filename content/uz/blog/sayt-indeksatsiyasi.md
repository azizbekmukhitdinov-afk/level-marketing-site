---
title: Sayt indeksatsiyasi: sahifa nega Google’da chiqmaydi
description: Indeksatsiya nima, skanerlangan va indekslangan sahifa farqi, sahifa nega indeksga tushmaydi, URL tekshiruvi va Yandex Webmaster’da qanday tekshirish, muddatlar.
date: 2026-11-30
slug: sayt-indeksatsiyasi
type: article
tags: indeksatsiya, SEO, Google Search Console, Yandex Webmaster
key: sayt-indeksatsiyasi
rubric: target
---

Sayt indeksatsiyasi — bu qidiruv tizimi sahifani topib, o‘qib chiqib, o‘z bazasiga (indeksga) qo‘shish jarayoni. Indeksda yo‘q sahifa qidiruvda umuman chiqmaydi: na birinchi o‘rinda, na o‘ninchi sahifada. Bu maqolada «skanerlandi» va «indekslandi» farqini, sahifa nega indeksga tushmasligining asosiy sabablarini, Google va Yandex’da qanday tekshirishni hamda real muddatlarni ko‘rib chiqamiz.

## Sahifa qidiruvga qanday yo‘l bosadi

Sahifa qidiruv natijasida paydo bo‘lishi uchun bir necha bosqichdan o‘tadi. Har bir bosqichda to‘xtab qolishi mumkin:

| Bosqich | Nima bo‘ladi | Qayerda to‘xtab qoladi |
|---|---|---|
| 1. Topish (discovery) | Robot URL’ni havola yoki sitemap orqali biladi | Sahifaga hech qayerdan havola yo‘q |
| 2. Skanerlash (crawling) | Robot sahifani yuklab oladi | robots.txt’da yopiq, server xato beradi |
| 3. Ishlov berish (rendering) | Matn, havolalar, JavaScript o‘qiladi | Kontent faqat skript orqali va kech yuklanadi |
| 4. Indeksatsiya | Sahifa bazaga qo‘shiladi yoki qo‘shilmaydi | noindex, dublikat, past sifat |
| 5. Reyting | So‘rovga qarab o‘rin beriladi | Raqobat, mavzuga mos kelmaslik |

Ko‘pchilik 5-bosqich (pozitsiya) haqida qayg‘uradi, aslida muammo ko‘pincha 1–4-bosqichlarda bo‘ladi. SEO’ning umumiy mantig‘i — [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/) maqolasida.

## Skanerlandi va indekslandi — farqi nimada

Bu eng ko‘p chalkashtiriladigan narsa. Skanerlash — robot sahifani o‘qidi. Indeksatsiya — Google uni qidiruvda ko‘rsatishga arziydi deb qaror qildi. Google ochiq aytadi: sayt’dagi har bir URL indekslanishini kutmang, Google barcha sahifalarni indeksga qo‘shishni kafolatlamaydi ([Google yordami: Page indexing](https://support.google.com/webmasters/answer/7440203)).

Search Console’dagi **Page indexing** (Sahifalarni indekslash) hisobotida ko‘p uchraydigan holatlar:

| Holat | Ma’nosi | Nima qilish |
|---|---|---|
| Crawled – currently not indexed | Google o‘qidi, lekin indeksga qo‘shmadi | Muhim sahifa bo‘lsa — kontent va havolalarni kuchaytiring |
| Discovered – currently not indexed | URL ma’lum, lekin hali skanerlanmagan | Ko‘pincha sayt yuklamasi yoki navbat; ichki havolalarni tekshiring |
| Duplicate without user-selected canonical | Dublikat, canonical ko‘rsatilmagan, Google boshqasini tanladi | Asosiy URL’ga canonical qo‘ying |
| Duplicate, Google chose different canonical than user | Siz ko‘rsatgan canonical’ni Google qabul qilmadi | Sahifalar haqiqatan bir xilmi — tekshiring |
| Alternate page with proper canonical tag | Variant sahifa to‘g‘ri canonical bilan | Hech narsa, bu normal holat |
| Excluded by ‘noindex’ tag | Sahifada noindex bor | Ataylab qo‘yilganmi — tekshiring |
| Blocked by robots.txt | Skanerlash taqiqlangan | Sahifa kerak bo‘lsa — robots.txt’ni to‘g‘rilang |

Google’ga ko‘ra, «Crawled – currently not indexed» ko‘p uchraydi va har doim ham muammo emas. Lekin xizmat, narx yoki asosiy kategoriya sahifasi shu holatda tursa — bu jiddiy signal. Dublikatlar bilan ishlash — [Canonical teg: dublikat sahifalarni qanday birlashtirish](/blog/canonical-teg/) maqolasida.

## Sahifa nega indeksga tushmaydi: tekshiruv ro‘yxati

Sabablarni texnikdan mazmuniyga qarab tartiblaymiz. Har birini ketma-ket tekshiring:

| Sabab | Qanday aniqlash | Yechim |
|---|---|---|
| noindex meta-teg yoki X-Robots-Tag | URL tekshiruvi, sahifa kodi | Olib tashlash (sayt konstruktorida «qidiruvdan yashirish» belgisi) |
| robots.txt’da yopiq | URL tekshiruvi: «Blocked by robots.txt» | Disallow qoidasini tuzatish |
| Server xatosi (5xx) yoki soft 404 | URL tekshiruvi, Crawl stats | Hosting, sahifa holat kodi |
| Canonical boshqa sahifaga ko‘rsatilgan | URL tekshiruvi: «User-declared canonical» | Canonical’ni o‘ziga yoki to‘g‘ri sahifaga |
| Dublikat kontent | Bir nechta sahifa deyarli bir xil | Birlashtirish yoki matnni noyob qilish |
| Yupqa kontent | 2–3 jumla, shablon matn | Haqiqiy foydali ma’lumot qo‘shish |
| Yetim sahifa | Saytda unga hech qanday havola yo‘q | Menyu, kategoriya yoki maqolalardan havola |
| Yangi sayt | Bir necha kun oldin ishga tushgan | Sitemap yuborish va kutish |
| Kontent JavaScript orqali kech yuklanadi | URL tekshiruvida «Test live URL» → skrinshot | Asosiy matnni HTML’da berish |

**Qaror qoidasi:** sahifa indeksda yo‘q bo‘lsa, avval texnik bloklarni (noindex, robots.txt, holat kodi, canonical) istisno qiling — bu 10 daqiqalik ish. Texnik toza bo‘lsa, demak savol kontent va havolalarda. Kontent bo‘yicha kalit so‘zlar va sahifa mavzusini to‘g‘ri tanlash — [Kalit so‘zlar tanlash: Google Ads va SEO uchun semantik yadro](/blog/kalit-sozlar-tanlash/) maqolasida.

## Google’da qanday tekshirish: URL tekshiruvi

Aniq sahifa uchun asosiy vosita — Search Console’dagi **URL Inspection** (URL tekshiruvi). Yuqoridagi qidiruv qatoriga sahifa manzilini kiritasiz va javob olasiz: sahifa Google’da bormi, oxirgi marta qachon skanerlangan, Google tanlagan canonical qaysi, mobil versiya qanday ko‘rindi.

Amaliy tartib:

1. URL’ni kiriting va holatni o‘qing: «URL is on Google» yoki «URL is not on Google».
2. «Page indexing» bo‘limida sababni ko‘ring.
3. «Test live URL» tugmasi bilan sahifaning hozirgi holatini tekshiring — o‘zgartirish kiritgan bo‘lsangiz, eski ma’lumotga emas, shunga qarang.
4. Hammasi to‘g‘ri bo‘lsa — «Request indexing» (indekslashni so‘rash).

Google qo‘llanmasiga ko‘ra, bitta URL uchun qayta-qayta so‘rov yuborish skanerlashni tezlashtirmaydi, alohida URL’lar uchun kvota bor, skanerlash esa bir necha kundan bir necha haftagacha davom etishi mumkin. Ko‘p sahifa bo‘lsa — sitemap yuborish to‘g‘riroq ([Google: ask Google to recrawl](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)).

Search Console’ni ulash va boshqa hisobotlar — [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/) maqolasida.

`site:sayt.uz` operatori tezkor taxmin beradi, lekin aniq hisob emas. Raqamlarni Search Console va Yandex Webmaster’dan oling.

## Yandex’da qanday tekshirish

Yandex Webmaster’da indeksatsiya uchun bir nechta vosita bor:

| Vosita | Qayerda | Nimani ko‘rsatadi |
|---|---|---|
| Qidiruvdagi sahifalar | Indeksatsiya → Qidiruvdagi sahifalar | Qidiruvdagi va chiqarilgan sahifalar, chiqarish sababi bilan |
| URL holatini tekshirish | Indeksatsiya bo‘limi | Sahifa qidiruvdami, oxirgi skanerlashda qanday javob kodi bo‘lgan |
| Sahifalarni qayta skanerlash | Indeksatsiya → Qayta skanerlash | Robotga sahifani navbatdan tashqari ko‘rish uchun yuborish |
| Muhim sahifalar monitoringi | Indeksatsiya bo‘limi | Tanlangan sahifalar holati o‘zgarsa xabar beradi |

Yandex yordamiga ko‘ra, URL tekshiruvi natijalari kechikishi mumkin: sahifa qidiruvga tez tushgan bo‘lsa ham, Webmaster’dagi ma’lumot odatda bir necha kunda yangilanadi ([Yandex: URL tekshiruvi](https://yandex.ru/support/webmaster/en/service/check-url)). Qayta skanerlash vositasida kunlik limit bor, u har kuni yangilanadi, «so‘rov qayta ishlandi» holati esa sahifa indekslandi degani emas ([Yandex: Reindex pages](https://yandex.com/support/webmaster/en/robot-workings/site-reindex)).

Auditoriyangizning bir qismi, ayniqsa rus tilida qidiradiganlar, Yandex’dan foydalanishi mumkin, shuning uchun ikki tilli saytda ikkala panelni ham ulang. Saytga kelgan trafikni kuzatish uchun — [Yandex Metrika sozlash: hisoblagich, maqsadlar va Vebvizor](/blog/yandex-metrika-sozlash/).

## Shartli misol: 40 sahifali klinika sayti

Toshkentdagi stomatologiya klinikasi sayti, o‘zbek va rus tillarida (shartli misol). Search Console va Yandex Webmaster ma’lumotlari:

| Ko‘rsatkich | Qiymat |
|---|---|
| Saytdagi sahifalar | 40 (20 uz + 20 ru) |
| Google indeksida | 24 |
| «Crawled – currently not indexed» | 9 |
| «Excluded by ‘noindex’ tag» | 5 |
| «Duplicate without user-selected canonical» | 2 |

Tashxis (shartli misol):

- **5 ta noindex** — sayt konstruktoridagi «sahifani qidiruvdan yashirish» belgisi test davrida qo‘yilib, keyin olib tashlanmagan. Tuzatish: belgini olib tashlash va URL tekshiruvida indekslashni so‘rash.
- **9 ta skanerlangan, lekin indekslanmagan** — xizmat sahifalari: «Implant», «Breket», «Oqartirish». Har birida 3 jumla va narx yo‘q. Tuzatish: har bir xizmatga 400–600 so‘zlik noyob matn (kimga mos, bosqichlar, muddat, narx oralig‘i, shifokor), savol-javob va ichki havolalar.
- **2 ta dublikat** — bir xil sahifa `?utm_source=...` bilan ham ochilgan. Tuzatish: canonical o‘ziga.

Kutilgan natija: texnik tuzatishlar bir-ikki hafta ichida ko‘rinadi, kontentga bog‘liq qism esa bir necha haftadan bir-ikki oygacha. 40 tadan 38–40 tasi indeksda bo‘lsa — yaxshi natija; 100% shart emas, masalan «Rahmat» sahifasi indeksda bo‘lmasligi to‘g‘ri.

## Muddatlar: qancha kutish normal

Rasmiy kafolatlangan muddat yo‘q. Mo‘ljal uchun:

| Holat | Mo‘ljal | Qachon xavotirlanish |
|---|---|---|
| Mavjud saytdagi yangi sahifa, ichki havolalar bilan | Bir necha kundan bir-ikki haftagacha | 3–4 haftadan keyin ham yo‘q bo‘lsa |
| Butunlay yangi domen | Bir necha hafta | 1–2 oydan keyin ham bir nechta sahifa |
| Tuzatilgan noindex yoki robots.txt | Bir necha kundan bir necha haftagacha | Qayta skanerlangan, lekin holat o‘zgarmagan |
| Kontent kuchaytirilgan «not indexed» sahifa | Bir necha hafta | 1–2 oydan keyin ham o‘zgarish yo‘q |

Bu jadval Google aytgan «bir necha kundan bir necha haftagacha» oralig‘iga asoslangan mo‘ljal, kafolat emas.

## Keng tarqalgan xatolar va afsonalar

- **«Indekslashni so‘rash» tugmasini har kuni bosish.** Tezlashtirmaydi, kvotani sarflaydi.
- **Barcha sahifalarni indeksga kiritishga urinish.** Savatcha, «Rahmat», qidiruv natijalari sahifalari indeksda kerak emas.
- **Test domenini ochiq qoldirish.** Dasturchining `test.sayt.uz` versiyasi indeksga tushib, asosiy sayt bilan dublikat bo‘ladi.
- **Faqat Google’ni tekshirish.** Rus tilidagi auditoriya uchun Yandex’dagi holat alohida.
- **Indeksatsiyani pozitsiya bilan chalkashtirish.** Indeksda bo‘lish — faqat start. Trafik turlari va ularni o‘lchash — [Trafik turlari: organik, pullik, to‘g‘ridan-to‘g‘ri va AI trafik](/blog/trafik-turlari/).

## Savol-javob

### Sahifa indeksdami — eng tez qanday bilish mumkin?

Search Console’dagi URL tekshiruvi — eng aniq yo‘l. Yandex uchun — Webmaster’dagi URL holatini tekshirish vositasi. `site:` operatori faqat taxminiy natija beradi.

### Yangi sahifani tezroq indeksga kiritish uchun nima qilish kerak?

Sahifaga saytning ko‘p kiriladigan joylaridan (bosh sahifa, menyu, kategoriya) havola bering, sitemap’ga qo‘shing va bir marta indekslashni so‘rang. Yandex uchun qayta skanerlash vositasidan foydalaning. Keyin kuting.

### «Crawled – currently not indexed» — jarimami?

Yo‘q. Bu Google sahifani o‘qigani, lekin hozircha indeksga qo‘shmaganini bildiradi. Muhim sahifa bo‘lsa, uni foydaliroq qiling: noyob matn, aniq javoblar, narxlar, ichki havolalar.

### Sayt konstruktorida yaratilgan sayt yomonroq indekslanadimi?

Konstruktorning o‘zi sabab emas. Lekin konstruktorlarda noindex belgisi, dublikat URL’lar va bo‘sh shablon sahifalar ko‘p uchraydi. Ularni tekshirsangiz, natija boshqa saytlardan farq qilmaydi. Platforma tanlash — [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/).

## Xulosa

Indeksatsiya — SEO’ning birinchi eshigi: indeksda yo‘q sahifa ariza olib kelmaydi. Avval texnik bloklarni istisno qiling, keyin muhim sahifalarni kontent va havolalar bilan kuchaytiring, Google va Yandex panellarini oyiga bir marta ko‘rib chiqing. Saytingiz qanchalik indekslanganini va nimani birinchi navbatda tuzatish kerakligini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Kraul byudjet nima: qachon muhim va uni qanday isrof qilmaslik](/blog/kraul-byudjet/)
- [Canonical teg: dublikat sahifalarni qanday birlashtirish](/blog/canonical-teg/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
