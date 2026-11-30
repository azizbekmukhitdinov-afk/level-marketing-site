---
title: Kraul byudjet nima: qachon muhim va uni qanday isrof qilmaslik
description: Kraul byudjet — Google saytingizda skanerlay oladigan va skanerlashni xohlaydigan URL’lar to‘plami. Qachon muhim, filtrlar va dublikatlar uni qanday yeydi, qanday tekshirish.
date: 2026-11-30
slug: kraul-byudjet
type: article
tags: kraul byudjet, SEO, Google Search Console, indeksatsiya, onlayn do‘kon
key: kraul-byudjet
rubric: target
---

Kraul byudjet (crawl budget) — bu Google saytingizda ma’lum vaqt ichida skanerlay oladigan va skanerlashni xohlaydigan URL’lar to‘plami. Oddiy tilda: Googlebot saytingizga qancha «vaqt va kuch» ajratadi va uni qaysi sahifalarga sarflaydi. Bu maqolada kraul byudjet qachon haqiqatan muhimligini, kichik saytlar uchun nega ko‘pincha muammo emasligini, onlayn do‘konlarda filtr va dublikatlar uni qanday yeb qo‘yishini hamda Search Console’da qanday tekshirishni ko‘rib chiqamiz.

## Kraul byudjet qanday ishlaydi

Google’ning rasmiy qo‘llanmasiga ko‘ra, kraul byudjet ikki qismdan iborat ([Google Search Central: crawl budget](https://developers.google.com/crawling/docs/crawl-budget)):

| Qism | Nima degani | Nimaga bog‘liq |
|---|---|---|
| Skanerlash quvvati chegarasi (crawl capacity limit) | Googlebot serverni ortiqcha yuklamasdan qancha so‘rov yubora oladi | Server tezligi va barqarorligi; xatolar ko‘paysa, chegara pasayadi |
| Skanerlash talabi (crawl demand) | Google saytingizni qanchalik skanerlashni «xohlaydi» | Sayt hajmi, yangilanish chastotasi, sahifalar sifati va ommabopligi |

Ya’ni byudjet ikki tomondan cheklanadi: server ko‘tara oladigan yuk va Google’ning qiziqishi. Sekin, tez-tez 5xx xato beradigan server — kam skanerlanadi. Sahifalari bir-birini takrorlaydigan, sifatsiz sayt — Google’da kam qiziqish uyg‘otadi.

Muhim nuqta: skanerlash indeksatsiya kafolati emas. Google sahifani o‘qib chiqib, baribir indeksga qo‘shmasligi mumkin. Bu farq haqida batafsil — [Sayt indeksatsiyasi: sahifa nega Google’da chiqmaydi](/blog/sayt-indeksatsiyasi/) maqolasida.

## Kimga muhim, kimga emas

Google qo‘llanmasi o‘zini kimga mo‘ljallanganini ochiq aytadi: taxminan 1 milliondan ortiq noyob sahifasi bo‘lib, haftada bir marta yangilanadigan katta saytlar; 10 mingdan ortiq sahifasi bo‘lib, har kuni tez o‘zgaradigan o‘rta saytlar; hamda Search Console’da ko‘p URL «Discovered – currently not indexed» holatida turgan saytlar. Google bu raqamlar aniq chegara emasligini ham ta’kidlaydi.

O‘zbekistondagi biznes uchun amaliy xulosa:

| Sayt turi | Odatdagi hajm | Kraul byudjet muammo bo‘ladimi |
|---|---|---|
| Xizmat sayti (klinika, o‘quv markazi, agentlik) | 10–100 sahifa | Deyarli hech qachon |
| Landing sahifa | 1–5 sahifa | Yo‘q |
| Blog yoki media | 200–5 000 sahifa | Kamdan-kam, texnik xato bo‘lsa |
| Onlayn do‘kon, filtrlar bilan | Mahsulot kam bo‘lsa ham, URL o‘n minglab | Ha, filtrlar nazoratsiz bo‘lsa |
| Marketpleys, e’lonlar sayti | Yuz minglab URL | Ha, doimiy ish |

**Qaror qoidasi:** saytingizda bir necha yuz sahifa bo‘lsa va yangi sahifalar bir-ikki hafta ichida indeksga tushsa — kraul byudjet haqida o‘ylamang. Kuchingizni kontent sifati va [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/) maqolasidagi asosiy ishlarga sarflang. Agar URL soni sahifalar sonidan o‘nlab marta ko‘p bo‘lsa — demak, byudjet isrof bo‘lyapti.

## Byudjetni nima yeb qo‘yadi

Kraul byudjet muammosi deyarli har doim «sahifalar ko‘p» emas, balki «keraksiz URL’lar ko‘p» degani. Asosiy manbalar:

- **Filtr va saralash parametrlari.** `?color=qora&size=42&sort=narx` kabi kombinatsiyalar. 5 ta filtr, har birida 6 ta qiymat — nazariy jihatdan minglab variant, har biri alohida URL.
- **Dublikatlar.** http va https, www va www’siz, oxirida `/` bor va yo‘q, UTM-belgili havolalar. Ularni birlashtirish — [Canonical teg: dublikat sahifalarni qanday birlashtirish](/blog/canonical-teg/) mavzusi.
- **Soft 404.** Mahsulot tugagan, sahifa «topilmadi» deb yozadi, lekin server 200 kodi qaytaradi. Google bunday sahifalarni qayta-qayta skanerlaydi.
- **Uzun redirekt zanjirlari.** A → B → C → D: har bir qadam — alohida so‘rov.
- **Cheksiz sahifalar.** Kalendar, «keyingi sahifa» havolalari oxiri yo‘q, sessiya ID’lari URL ichida.
- **Sekin server.** Javob vaqti oshsa, Google skanerlash tezligini o‘zi kamaytiradi.

Google rasmiy tavsiyalari ham shu yo‘nalishda: dublikatlarni birlashtirish, skanerlash kerak bo‘lmagan URL’larni robots.txt orqali yopish, soft 404’larni tuzatish, o‘chirilgan sahifalar uchun 404 yoki 410 qaytarish, sitemap’ni yangilab turish va uzun redirekt zanjirlaridan qochish.

## Noindex va robots.txt: tez-tez uchraydigan chalkashlik

Ko‘pchilik keraksiz filtr sahifalariga `noindex` qo‘yib, «byudjetni tejadim» deb o‘ylaydi. Google qo‘llanmasi aksini aytadi: noindex sahifasini Google baribir so‘raydi, keyin uni tashlab yuboradi — ya’ni skanerlash vaqti sarflanadi. Skanerlanishi kerak bo‘lmagan URL’lar uchun robots.txt’dagi `Disallow` ishlatiladi.

| Vosita | Skanerlashni to‘xtatadimi | Indeksdan chiqaradimi | Qachon ishlatish |
|---|---|---|---|
| robots.txt Disallow | Ha | Kafolat yo‘q | Cheksiz filtrlar, saralash, ichki qidiruv natijalari |
| meta noindex | Yo‘q | Ha | Sahifa ochiq qolsin, lekin qidiruvda chiqmasin |
| rel=canonical | Vaqt o‘tib kamaytirishi mumkin | Signalni asosiy URL’ga yig‘adi | Dublikat va variantlar |
| 301 redirekt | Eski URL’ni asta-sekin | Ha, yangisiga o‘tkazadi | Sahifa ko‘chganda |
| 404 / 410 | Vaqt o‘tib kamayadi | Ha | Sahifa butunlay o‘chirilganda |

Yana bir ehtiyot nuqta: Google robots.txt’ni «byudjetni vaqtincha boshqa sahifalarga bo‘shatish» uchun ishlatmaslikni aytadi — u faqat sayt skanerlash quvvati chegarasiga yetib turgan holatdagina qayta taqsimlanadi.

Filtrlangan sahifalar bo‘yicha Google’ning alohida qo‘llanmasi bor ([faceted navigation](https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation)). Undagi asosiy g‘oyalar: indeks kerak bo‘lmagan filtr URL’larini robots.txt orqali yopish yoki filtrlarni URL fragmenti (`#`) orqali qilish; filtrlar tartibi doim bir xil bo‘lishi; natija bo‘lmagan filtr kombinatsiyasi uchun 404 qaytarish. Canonical ham yordam beradi, lekin qo‘llanmaga ko‘ra bu yo‘l kamroq samarali.

## Shartli misol: 900 mahsulotli onlayn do‘kon

Toshkentdagi poyabzal do‘koni sayti (shartli misol). Ma’lumotlar:

| Ko‘rsatkich | Qiymat |
|---|---|
| Mahsulotlar | 900 |
| Kategoriyalar | 30 |
| Foydali sahifalar jami (mahsulot + kategoriya + blog) | ~1 000 |
| Filtrlar har kategoriyada | o‘lcham, rang, brend, narx, saralash |
| Google bilgan URL’lar (Search Console bo‘yicha) | ~38 000 |
| Kuniga skanerlash so‘rovlari | ~2 500 |
| Shundan parametrli URL’lar ulushi | ~75% |

Hisob: kuniga 2 500 so‘rovning taxminan 1 875 tasi filtr va saralash sahifalariga ketadi, foydali sahifalarga esa ~625 ta qoladi. Yangi kolleksiya qo‘shilsa, Google unga navbat bilan yetib keladi — yangi mahsulotlar qidiruvda haftalab kechikadi.

Nima qilindi (shartli misol):

1. Saralash (`?sort=`) va ikki va undan ortiq filtr birikmasi robots.txt orqali yopildi.
2. Bitta filtrli, talabi bor sahifalar (masalan, «erkaklar krossovkasi 42») alohida toza URL va matn bilan qoldirildi — ular kalit so‘zlar bo‘yicha foydali.
3. Tugagan mahsulotlar: o‘xshash mahsulotga 301 yoki haqiqiy 404, soft 404 o‘rniga.
4. Ichki havolalar faqat toza (canonical) URL’larga qo‘yildi.
5. Sitemap’da faqat foydali ~1 000 sahifa qoldirildi.

Kutilgan natija: bir-ikki oy ichida parametrli URL ulushi kamayib, ko‘proq so‘rov mahsulot va kategoriyalarga ketadi. Aniq raqamlar har bir saytda turlicha, shuning uchun o‘zgarishni oyma-oy Crawl stats’da kuzatish kerak.

## Search Console’da qanday tekshirish

Google’da asosiy vosita — **Crawl stats** (Skanerlash statistikasi) hisoboti. U Search Console’da **Sozlamalar** (tishli g‘ildirak) → **Crawl stats** orqali ochiladi va faqat ildiz darajasidagi resurslar uchun mavjud: Domen resursi yoki `https://sayt.uz/` kabi URL-prefiks ([Google yordami: Crawl Stats](https://support.google.com/webmasters/answer/9679690)).

Hisobotda nimaga qarash kerak:

| Ko‘rsatkich | Qaraladigan narsa | Xavf belgisi |
|---|---|---|
| Total crawl requests | Umumiy dinamika | Keskin tushish yoki keraksiz URL’lar hisobiga sakrash |
| Average response time | Server javob vaqti | Barqaror o‘sish |
| Host status | robots.txt, DNS, server ulanishi | Yashil bo‘lmagan holat |
| By response | 200, 301, 404, 5xx ulushi | 5xx va redirektlar ko‘payishi |
| By purpose | Discovery (yangi) va Refresh (qayta) | Discovery juda kam bo‘lsa, yangi sahifalar topilmayapti |
| Googlebot type | Smartphone, Desktop va boshqalar | Kutilmagan bot turlari ulushi |

Qo‘shimcha ravishda **Page indexing** hisobotida «Discovered – currently not indexed» soni o‘sayotganini kuzating. Search Console bilan umumiy ishlash — [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/) maqolasida.

Yandex’da o‘xshash ma’lumot **Indeksatsiya → Skanerlash statistikasi** bo‘limida: robot qaysi sahifalarni aylanib chiqqani va server javob kodlari ([Yandex Webmaster yordami](https://yandex.com/support/webmaster/en/service/site-indexing)). Yandex uchun parametrli dublikatlarga qarshi robots.txt’da `Clean-param` direktivasi bor — u keraksiz parametrlarni e’tiborsiz qoldirishni buyuradi ([Yandex: Clean-param](https://yandex.ru/support/webmaster/en/robot-workings/clean-param)).

Agar server loglariga kirish bo‘lsa — eng aniq manba ular: qaysi bot, qaysi URL’ga, qancha marta kelganini to‘g‘ridan-to‘g‘ri ko‘rasiz. Oddiy usul: bir haftalik logni Google Sheets’ga yuklab, URL’larni «parametrli / parametrsiz» deb guruhlash.

## Keng tarqalgan xatolar va afsonalar

- **«Kraul byudjetni oshirish uchun Google’ga yozish kerak».** Bunday tugma yo‘q. Byudjetga server tezligi, sayt sifati va ommabopligi orqali ta’sir qilinadi.
- **«Ko‘p sahifa = ko‘p trafik».** Avtomatik yaratilgan filtr sahifalari trafik emas, isrof keltiradi.
- **Hamma narsani robots.txt’da yopish.** CSS va JS fayllarni yopsangiz, Google sahifani to‘g‘ri ko‘ra olmaydi.
- **Noindex’ni byudjet vositasi deb bilish.** Yuqorida aytilganidek, noindex sahifasi baribir skanerlanadi.
- **Kichik saytda kraul byudjetni ayblash.** 50 sahifali sayt indeksga tushmasa, sabab deyarli har doim boshqa: dublikat, sifat, texnik blok yoki havolalar yo‘qligi.

## Savol-javob

### Kraul byudjetni qanday ko‘paytirish mumkin?

To‘g‘ridan-to‘g‘ri sozlama yo‘q. Amaliy yo‘l: serverni tezlashtirish va 5xx xatolarni yo‘qotish, keraksiz URL’larni yopish, foydali sahifalarga ichki havolalar berish va sayt sifatini oshirish. Shunda Google bir xil «byudjet»ni foydaliroq sarflaydi.

### 100 sahifali xizmat sayti uchun bu kerakmi?

Odatda yo‘q. Bunday saytda muhimrog‘i — har bir sahifa noyob bo‘lishi, to‘g‘ri sarlavha, tezlik va sitemap. Agar sahifalar baribir indeksga tushmasa, sababini indeksatsiya hisobotidan qidiring.

### Crawl stats’da so‘rovlar keskin tushdi — bu jarimami?

Shart emas. Avval Host status va server javob vaqtini tekshiring: server sekinlashsa yoki xato bersa, Google skanerlashni o‘zi kamaytiradi. Robots.txt yaqinda o‘zgartirilganmi — buni ham tekshiring.

### Reklama UTM-belgilari kraul byudjetni yeydimi?

Agar UTM’li havolalar saytning ichida yoki ochiq joylarda tarqalib ketsa, Google ularni alohida URL sifatida topishi mumkin. UTM’ni faqat reklama va tashqi havolalarda ishlating, canonical’ni to‘g‘ri qo‘ying. UTM haqida — [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/).

## Xulosa

Kraul byudjet — katta saytlar va filtrli onlayn do‘konlar muammosi. Kichik xizmat saytida uni optimallashtirish o‘rniga sifat va indeksatsiyaga e’tibor bering. Do‘koningizda URL soni sahifalar sonidan ko‘p marta ortiq bo‘lsa — filtrlarni tartibga solish, dublikatlarni birlashtirish va Crawl stats’ni oyma-oy kuzatish vaqti keldi. Saytingiz qaysi holatda ekanini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — mutaxassislar texnik holat va trafik manbalarini ko‘rib, nimadan boshlashni aytib beradi.

## Shu mavzuda yana

- [Sayt indeksatsiyasi: sahifa nega Google’da chiqmaydi](/blog/sayt-indeksatsiyasi/)
- [Canonical teg: dublikat sahifalarni qanday birlashtirish](/blog/canonical-teg/)
- [Onlayn do‘kon marketingi: Instagram, Telegram va reklamadan sotuv](/blog/onlayn-dokon-marketing/)
