---
title: Robots.txt nima: sintaksis, xatolar va tekshirish
description: Robots.txt nima, Disallow va noindex farqi, Google va Yandex qoidalari, butun saytni yoki CSS/JS’ni yopib qo‘yish kabi xavfli xatolar va faylni tekshirish tartibi.
date: 2026-11-30
slug: robots-txt
type: article
tags: robots.txt, SEO, indeksatsiya, texnik SEO
key: robots-txt
rubric: target
---

Robots.txt — bu sayt ildizida turadigan oddiy matnli fayl bo‘lib, qidiruv robotlariga saytning qaysi qismlarini skanerlash mumkin va qaysilarini mumkin emasligini aytadi. U robotlar trafigini boshqarish uchun mo‘ljallangan, sahifani qidiruvdan yashirish uchun emas. Bitta noto‘g‘ri qator butun saytni Google va Yandex’dan uzib qo‘yishi mumkin, shuning uchun bu fayl kichik bo‘lsa ham, unga e’tibor katta. Quyida sintaksis, Disallow va noindex farqi, eng xavfli xatolar va tekshirish tartibi.

## Robots.txt qanday ishlaydi

Robot saytga kelganda birinchi bo‘lib `https://sayt.uz/robots.txt` manzilini so‘raydi. Fayldagi qoidalar faqat o‘sha host, protokol va portga tegishli: `sayt.uz` uchun yozilgan fayl `shop.sayt.uz` subdomeniga ta’sir qilmaydi.

Google’ning rasmiy spetsifikatsiyasidagi asosiy faktlar ([Google Search Central: robots.txt spetsifikatsiyasi](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)):

- Google faylning faqat birinchi 500 KiB qismini o‘qiydi, qolgani e’tiborsiz qoladi;
- fayl odatda 24 soatgacha keshlanadi — o‘zgarish darhol kuchga kirmaydi;
- qo‘llab-quvvatlanadigan maydonlar: `user-agent`, `allow`, `disallow`, `sitemap`; `crawl-delay` kabi boshqa maydonlarni Google qo‘llamaydi;
- yo‘llar katta-kichik harfni farqlaydi; `*` istalgan belgilar ketma-ketligini, `$` URL oxirini bildiradi;
- qoidalar to‘qnashsa, eng aniq (eng uzun yo‘lli) qoida yutadi; teng bo‘lsa, kamroq cheklovchi `allow` qo‘llanadi;
- fayl 4xx xatosini qaytarsa (429 dan tashqari), Google uni yo‘q deb hisoblaydi va hech qanday cheklov qo‘ymaydi; 5xx qaytarsa, skanerlashni 12 soatgacha to‘xtatadi.

Yandex ham faylni ildizda, 500 KB dan oshmagan holda va 200 OK javobi bilan kutadi. U `User-agent`, `Disallow`, `Allow`, `Sitemap` va o‘ziga xos `Clean-param` direktivasini qo‘llaydi; fayl talablarga javob bermasa, sayt indeksatsiya uchun ochiq hisoblanadi ([Yandex Vebmaster: robots.txt](https://yandex.ru/support/webmaster/ru/controlling-robot/robots-txt)).

## Sintaksis: oddiy biznes sayti uchun namuna

Fayl guruhlardan iborat: avval `User-agent` (qaysi robot uchun), keyin shu robot uchun qoidalar. Xizmat ko‘rsatadigan kompaniyaning odatiy fayli taxminan shunday:

- `User-agent: *`
- `Disallow: /admin/`
- `Disallow: /search`
- `Disallow: /*?sort=`
- `Allow: /admin/uploads/`
- `Sitemap: https://sayt.uz/sitemap.xml`

Bu yerda barcha robotlarga admin panel, saytichidagi qidiruv va saralash parametrli URL’lar yopilgan, admin ichidagi yuklangan rasmlar papkasi esa ochiq qoldirilgan (uzunroq yo‘l yutadi). Oxirgi qator xaritani ko‘rsatadi — u haqida [Sitemap.xml nima: sayt xaritasini to‘g‘ri tuzish va yuborish](/blog/sitemap-xml/) maqolasida.

| Yozuv | Ma’nosi |
|---|---|
| `Disallow: /` | Butun saytni yopish |
| `Disallow:` (bo‘sh) | Hech narsa yopilmagan |
| `Disallow: /blog` | `/blog`, `/blog/`, `/blog-yangi` — hammasi yopiladi |
| `Disallow: /blog/` | Faqat `/blog/` papkasi ichidagilar |
| `Disallow: /*.pdf$` | `.pdf` bilan tugaydigan barcha URL’lar |
| `Allow: /katalog/aksiya/` | Yopilgan papka ichida bitta bo‘limni ochish |

## Disallow va noindex: eng ko‘p chalkashtiriladigan farq

Google aniq yozadi: robots.txt sahifani Google’dan chetda saqlash mexanizmi emas. Yopilgan sahifa boshqa saytlardan havola olsa, uning URL’i qidiruvda tavsifsiz chiqishi mumkin ([Google: robots.txt’ga kirish](https://developers.google.com/search/docs/crawling-indexing/robots/intro)). Sahifani indeksdan chiqarish uchun `noindex` (meta-teg yoki HTTP sarlavha) yoki parol kerak.

| Vazifa | To‘g‘ri vosita | Nega |
|---|---|---|
| Sahifa qidiruvda chiqmasin | `noindex` | Robot sahifani o‘qiydi va indeksga olmaydi |
| Robot minglab keraksiz URL’ga vaqt sarflamasin | `Disallow` | Skanerlash yuki kamayadi |
| Maxfiy ma’lumot | Parol, avtorizatsiya | robots.txt ochiq fayl, uni hamma o‘qiy oladi |
| Takroriy sahifa (UTM, filtr) | Kanonik teg, Yandex uchun `Clean-param` | Signallar asosiy sahifaga yig‘iladi |

Eng muhim tuzoq: agar sahifaga `noindex` qo‘yib, uni robots.txt’da ham yopsangiz, robot sahifani o‘qiy olmaydi va `noindex`ni ko‘rmaydi. Natijada URL indeksda qolishi mumkin. **Qaror qoidasi:** avval `noindex` qo‘ying, sahifa indeksdan chiqishini kuting, faqat keyin kerak bo‘lsa Disallow qiling.

Yana bir eslatma: robots.txt hammaga ochiq. `Disallow: /yangi-narxlar-2027/` deb yozsangiz, raqobatchi bu manzilni fayldan o‘qib oladi.

## Eng xavfli xatolar

- **Test saytdan qolgan `Disallow: /`.** Dasturchi ishlab chiqish vaqtida saytni yopadi va ishga tushirishda ochishni unutadi. Eng qimmat xato.
- **CSS va JS’ni yopish.** Google ogohlantiradi: resurslarsiz sahifani tushunish qiyinlashsa, ularni yopmang. Aks holda Google sahifani yaxshi tahlil qila olmaydi.
- **`Disallow: /blog` oxirida slashsiz.** Rejadagidan ko‘proq URL yopiladi.
- **Katta-kichik harf.** `/Katalog/` va `/katalog/` — turli yo‘llar.
- **Har bir robot uchun alohida guruh va umumiy qoidalarni unutish.** Google eng aniq mos keladigan guruhni tanlaydi: `User-agent: Googlebot` guruhi bo‘lsa, `User-agent: *` guruhidagi qoidalar Googlebot uchun ishlamaydi.
- **robots.txt 5xx xatosi.** Server fayl o‘rniga xato qaytarsa, Google skanerlashni to‘xtatadi. Hosting sozlamalarini tekshiring.
- **Boshqa hostlarni unutish.** www, subdomen va test subdomenining har biri o‘z faylini o‘qiydi. Test subdomenini esa robots.txt bilan emas, parol bilan yopgan ma’qul.

## Amaliy misol: ishga tushirishdan keyingi jimlik

*Shartli misol.* Toshkentdagi qurilish materiallari do‘koni yangi saytini dushanba kuni ishga tushirdi. Eski saytdan oyiga 1 800 ta organik tashrif kelardi. Ikki haftadan keyin Search Console’da ko‘rsatishlar 70% ga tushdi, yangi sahifalar indeksga kirmayapti.

| Tekshiruv | Topildi | Tuzatish |
|---|---|---|
| `sayt.uz/robots.txt` | `User-agent: *` va `Disallow: /` | Qatorni olib tashlash |
| Search Console → robots.txt hisoboti | Fayl ishga tushirish kuni yangilangan | Qayta skanerlashni so‘rash |
| Yandex Vebmaster → robots.txt tahlili | Bosh sahifa «taqiqlangan» | Tuzatilgan faylni tekshirish |
| `/assets/` papkasi | CSS va JS ham yopilgan | Disallow’ni o‘chirish |
| Sitemap qatori | Yo‘q | Qo‘shish |

Hisob-kitob (shartli): agar organik tashriflarning 3% i ariza qoldirsa, oyiga 54 ta ariza. Tiklanish uchun 3–4 hafta ketsa, do‘kon taxminan 50 ta arizani yo‘qotadi; o‘rtacha chek 4 mln so‘m va 25% konversiya bo‘lsa, bu 12–13 ta sotuv yoki 50 mln so‘m atrofida. Xulosa: saytni ishga tushirish ro‘yxatida robots.txt tekshiruvi birinchi qatorlarda turishi kerak.

## Qanday tekshirish

- **Brauzerda oching:** `sayt.uz/robots.txt` — fayl bormi, `Disallow: /` yo‘qmi, Sitemap qatori bormi.
- **Search Console → Sozlamalar → robots.txt hisoboti:** Google topgan fayllar, oxirgi tekshiruv sanasi, holat va tahlil xatolari. Tuzatgandan keyin shu yerdan qayta skanerlashni so‘rash mumkin ([Google yordami: robots.txt hisoboti](https://support.google.com/webmasters/answer/6062598)).
- **Search Console → URL tekshiruvi:** muhim sahifa «robots.txt tomonidan bloklangan» deb chiqmayaptimi.
- **Yandex Vebmaster → Instrumentlar → robots.txt tahlili:** istalgan URL ro‘yxatini kiritib, ruxsat yoki taqiqni ko‘rish.
- **Har chorakda:** asosiy 10–20 ta URL’ni tekshirish va natijani Google Sheets’da saqlash.

Search Console’ni ulash — [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/) maqolasida. Texnik sozlamalar saytni ko‘taradigan umumiy tizimning bir qismi, xolos — [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/).

## Afsonalar

- **«robots.txt saytni xakerlardan himoya qiladi».** Yo‘q. Yomon niyatli botlar uni shunchaki e’tiborsiz qoldiradi.
- **«Fayl bo‘lmasa, sayt indekslanmaydi».** Teskarisi: fayl yo‘q bo‘lsa (404), cheklov yo‘q deb hisoblanadi.
- **«Crawl-delay Google’ni sekinlashtiradi».** Google bu maydonni qo‘llamaydi.
- **«Ko‘proq yopsam, qolganlari tezroq ko‘tariladi».** Kichik saytda bu deyarli ta’sir qilmaydi; foydali sahifalarni yopib qo‘yish xavfi esa katta.

## Savol-javob

### Kichik saytga robots.txt umuman kerakmi?

Majburiy emas, fayl bo‘lmasa sayt ochiq hisoblanadi. Lekin admin panel, qidiruv sahifalari va Sitemap qatori uchun kichik fayl foydali. Asosiysi — unda butun saytni yopuvchi qator bo‘lmasin.

### Konstruktorda (Tilda, Wix va boshqalar) faylni qanday o‘zgartiraman?

Ko‘p konstruktorlar faylni avtomatik yaratadi va SEO sozlamalarida tahrirlashga ruxsat beradi (platforma tanlash haqida — [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/)). Aniq menyu platformaga bog‘liq, shuning uchun o‘z platformangiz yordam bo‘limini tekshiring va o‘zgarishdan keyin faylni brauzerda ochib ko‘ring.

### O‘zgarish qachon kuchga kiradi?

Google faylni odatda 24 soatgacha keshlaydi. Muhim tuzatishdan keyin Search Console’dagi robots.txt hisobotidan qayta skanerlashni so‘rang, Yandex Vebmaster’da esa tahlil vositasi bilan tekshiring.

### UTM teglari uchun nima qilish kerak?

Google uchun kanonik teg ishlatiladi. Yandex uchun robots.txt’da `Clean-param` direktivasi bilan qaysi parametrlar e’tiborsiz qolishini ko‘rsatish mumkin.

## Xulosa

Robots.txt — kichik, lekin xavfli fayl. U skanerlashni boshqaradi, indeksatsiyani emas: sahifani qidiruvdan olib tashlash uchun `noindex` kerak, robots.txt emas. Eng katta xavflar — ishga tushirishdan keyin qolgan `Disallow: /`, yopilgan CSS/JS va `noindex` bilan to‘qnashuv. Saytingiz robotlar uchun to‘g‘ri ochiqligini tekshirib bermoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga ariza qoldiring.

## Shu mavzuda yana

- [Sitemap.xml nima: sayt xaritasini to‘g‘ri tuzish va yuborish](/blog/sitemap-xml/)
- [Schema markup nima: mikrorazmetka va rich natijalar 2026](/blog/schema-markup/)
- [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/)
