---
title: Sitemap.xml nima: sayt xaritasini to‘g‘ri tuzish va yuborish
description: Sitemap.xml nima, unga qaysi sahifalar kiradi, lastmod qanday ishlaydi, Google va Yandex’ga qanday yuboriladi hamda uz/ru/en sayt uchun hreflang xaritasi.
date: 2026-11-30
slug: sitemap-xml
type: article
tags: sitemap, SEO, indeksatsiya, Google Search Console, Yandex Vebmaster
key: sitemap-xml
rubric: target
---

Sitemap.xml — bu saytdagi qidiruvda chiqishi kerak bo‘lgan sahifalar ro‘yxati bo‘lib, qidiruv robotlari uchun maxsus XML formatda yoziladi. U Google va Yandex’ga «mana bu manzillar bor, ular muhim va oxirgi marta shu kuni yangilangan» deb aytadi. Sitemap saytni yuqoriga ko‘tarmaydi, lekin yangi va chuqurda yotgan sahifalarni robot tezroq va to‘liqroq topishiga yordam beradi. Quyida — unga nima kiradi, nima kirmaydi, qanday yuboriladi va uch tilli sayt uchun qanday tuziladi.

## Sitemap qanday ishlaydi

Qidiruv robotlari sahifalarni ikki yo‘l bilan topadi: havolalar bo‘ylab yurib va sizning ro‘yxatingizdan. Sitemap — ikkinchi yo‘l. Har bir yozuv odatda ikkita narsadan iborat: `<loc>` — sahifaning to‘liq manzili va `<lastmod>` — asosiy kontent oxirgi marta o‘zgargan sana.

Google’ning rasmiy qo‘llanmasidagi asosiy qoidalar ([Google Search Central: sitemap tuzish](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)):

- bitta faylda ko‘pi bilan 50 000 ta URL yoki siqilmagan holda 50 MB; kattaroq saytda xarita bir nechta faylga bo‘linadi va ular sitemap index faylida jamlanadi;
- fayl UTF-8 kodirovkasida, manzillar to‘liq (https:// bilan);
- Google `<priority>` va `<changefreq>` teglarini e’tiborsiz qoldiradi;
- `<lastmod>` faqat doimiy va tekshirsa bo‘ladigan darajada aniq bo‘lsa ishlatiladi;
- sitemap yuborish — bu faqat ishora: Google uni yuklab olishga yoki ishlatishga kafolat bermaydi.

Demak sitemap — «iltimos, shularni ko‘rib chiqing» degan xat, buyruq emas. Sahifa indeksga tushadimi-yo‘qmi, uning sifati, takroriyligi va ichki havolalari hal qiladi. SEO’ning umumiy mantig‘i — [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/) maqolasida.

## Sitemap’ga nima kiradi va nima kirmaydi

Eng ko‘p uchraydigan xato — xaritaga «hammasini» tiqish. Xarita faqat siz qidiruvda ko‘rmoqchi bo‘lgan, kanonik sahifalardan iborat bo‘lishi kerak.

| Sahifa turi | Sitemap’ga kiritilsinmi | Sabab |
|---|---|---|
| Xizmat, mahsulot, kategoriya sahifalari | Ha | Asosiy qidiruv kirish nuqtalari |
| Blog maqolalari | Ha | Yangi kontent tezroq topiladi |
| Bosh sahifa, «Biz haqimizda», kontaktlar | Ha | Brend so‘rovlari uchun |
| UTM yoki filtr parametrli URL (`?utm_source=...`) | Yo‘q | Takroriy sahifa, kanonik emas |
| Saytichidagi qidiruv natijalari | Yo‘q | Cheksiz, past qiymatli sahifalar |
| «Rahmat» sahifasi, savat, shaxsiy kabinet | Yo‘q | Qidiruvdan kelish uchun emas |
| `noindex` qo‘yilgan sahifa | Yo‘q | Ziddiyatli signal |
| robots.txt’da yopilgan sahifa | Yo‘q | Robot uni baribir o‘qiy olmaydi |
| Redirect qiladigan (301) yoki 404 sahifa | Yo‘q | Faqat yakuniy, ishlaydigan manzil |

**Qaror qoidasi:** sahifa xaritaga kirishi uchun uchta shart bajarilishi kerak — u 200 kodini qaytaradi, `noindex` yo‘q va kanonik manzil aynan o‘zi. Bittasi bajarilmasa — xaritadan olib tashlang. robots.txt bilan sitemap bir-biriga zid bo‘lmasligi kerak; bu haqda batafsil [Robots.txt nima: sintaksis, xatolar va tekshirish](/blog/robots-txt/) maqolasida.

## lastmod: qachon foyda, qachon zarar

Google’ning tavsiyasiga ko‘ra, `<lastmod>` asosiy kontent, strukturalangan ma’lumot yoki havolalar sezilarli o‘zgarganda yangilanadi. Footerdagi yil yoki «ko‘rishlar soni» o‘zgarishi sezilarli o‘zgarish hisoblanmaydi.

Ko‘p konstruktor va plaginlar har kuni barcha sahifalarga bugungi sanani qo‘yadi. Natijada lastmod hech narsani anglatmay qoladi va Google unga ishonmay qo‘yishi mumkin. To‘g‘ri yondashuv: sana faqat matn, narx, rasm yoki tuzilma o‘zgarganda yangilansin.

## Google va Yandex’ga yuborish

Xaritani yuborishning ikki asosiy yo‘li bor va ikkalasini ham ishlatgan ma’qul.

| Usul | Google | Yandex |
|---|---|---|
| Vebmaster paneli | Search Console → «Sitemaps» hisoboti | Yandex Vebmaster → «Indeksatsiya» → «Sitemap fayllari» |
| robots.txt’dagi qator | `Sitemap: https://sayt.uz/sitemap.xml` | Xuddi shu qator |
| «Ping» so‘rovi | 2023-yildan beri ishlamaydi | — |

Google ping endpoint’ini 2023-yilda bekor qilishini e’lon qilgan, chunki yuborilganlarning aksariyati spam bo‘lgan ([Google Search Central blogi](https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping)). Shuning uchun eski plaginlardagi «Google’ga ping yuborish» funksiyasiga tayanmang.

Yandex yordam bo‘limiga ko‘ra, qo‘shilgan fayl navbatga tushadi va robot uni ikki hafta ichida yuklaydi; o‘zgargan faylni qayta qo‘shish shart emas, robot yangilanishlarni o‘zi tekshiradi. Interfeysdan qayta skanerlashni so‘rasangiz, ma’lumot uch kun ichida yuklanadi ([Yandex Vebmaster: Sitemap](https://yandex.ru/support/webmaster/ru/indexing-options/sitemap)). Search Console’ni ulash tartibi — [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/) maqolasida.

## Uch tilli sayt uchun sitemap (uz/ru/en)

O‘zbekistondagi ko‘p saytlar uch tilda ishlaydi: `/`, `/ru/`, `/en/`. Bunday saytda har bir til versiyasi alohida URL bo‘lib xaritaga kiradi va ularni bir-biriga hreflang orqali bog‘lash mumkin. Google sitemap ichida buni `xhtml:link` elementlari bilan qilishga ruxsat beradi ([Google: lokallashtirilgan versiyalar](https://developers.google.com/search/docs/specialty/international/localized-versions)):

- har bir `<url>` blokida o‘sha sahifaning **barcha** til versiyalari, jumladan o‘zi ham ko‘rsatiladi;
- havolalar o‘zaro bo‘lishi shart: agar uz sahifa ru’ga ishora qilsa-yu, ru sahifa uz’ga ishora qilmasa, teglar e’tiborsiz qoldiriladi;
- til kodlari ISO 639-1 bo‘yicha: `uz`, `ru`, `en`; `x-default` — foydalanuvchi tiliga mos versiya bo‘lmaganda ko‘rsatiladigan sahifa.

Bitta xizmat sahifasi uchun blok taxminan shunday ko‘rinadi:

- `<loc>https://sayt.uz/xizmatlar/</loc>`
- `<xhtml:link rel="alternate" hreflang="uz" href="https://sayt.uz/xizmatlar/"/>`
- `<xhtml:link rel="alternate" hreflang="ru" href="https://sayt.uz/ru/uslugi/"/>`
- `<xhtml:link rel="alternate" hreflang="en" href="https://sayt.uz/en/services/"/>`

Xuddi shu uch qator ru va en sahifalarning bloklarida ham takrorlanadi. Agar maqola faqat bitta tilda bo‘lsa, unga hreflang qo‘yish shart emas — mavjud bo‘lmagan tarjimaga ishora qilmang.

## Amaliy misol: 120 sahifali mebel do‘koni sayti

*Shartli misol.* Toshkentdagi mebel do‘konining saytida 40 ta mahsulot, 8 ta kategoriya, 20 ta maqola va 5 ta xizmat sahifasi bor — jami 73 ta foydali sahifa, uch tilda 219 ta URL. Plagin yaratgan xaritada esa 1 140 ta URL topildi.

| Nima topildi | URL soni | Harakat |
|---|---|---|
| Rang/narx filtrlari (`?color=`, `?price=`) | 610 | Xaritadan olib tashlash, kanonik kategoriyaga |
| Teg va arxiv sahifalari | 190 | Olib tashlash, keraksizlarini `noindex` |
| http:// va www bilan takrorlar | 95 | Faqat https, bitta host |
| Eski, 404 qaytaradigan mahsulotlar | 26 | O‘chirish yoki 301 redirect |
| Foydali sahifalar (uz/ru/en) | 219 | Qoladi, hreflang bilan |

Tozalashdan keyin xaritada 219 ta URL qoldi. Search Console’dagi indeksatsiya hisobotida «yuborilgan, lekin indekslanmagan» qatori shunchalik qisqardi va ish faqat haqiqiy muammoli sahifalarga qoldi. E’tibor bering: bu yerda sitemap pozitsiyani oshirmadi — u signalni tozaladi va qaysi sahifa haqiqatan muammoli ekanini ko‘rinadigan qildi.

## Amalda qanday tekshirish

- **Brauzerda oching:** `sayt.uz/sitemap.xml` ochiladimi, ichida https bilan to‘liq manzillar bormi.
- **Search Console → Sitemaps:** holat «Muvaffaqiyatli», topilgan URL soni sizning hisobingizga yaqinmi.
- **Search Console → Sahifalar (indeksatsiya):** filtrdan faqat sitemap URL’larini tanlang va «indekslanmagan» sabablarini o‘qing.
- **Yandex Vebmaster → Sitemap fayllari:** xatolar va oxirgi yuklash sanasi.
- **Google Sheets:** xaritani import qilib, har bir URL uchun holat kodi va kanonikni tekshiring; 200 bo‘lmagan har bir qator — tuzatish uchun vazifa.

Sayt qaysi platformada qurilganiga qarab xarita avtomatik yoki qo‘lda yaratiladi; platformani tanlash haqida — [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/).

## Keng tarqalgan xatolar va afsonalar

- **«Sitemap yuborsam, sayt yuqoriga chiqadi».** Yo‘q. U topishga yordam beradi, reytingga emas.
- **priority’ni 1.0 qilib qo‘yish.** Google bu tegni o‘qimaydi.
- **Xaritada `noindex` sahifalar.** Robotga bir vaqtda «ko‘r» va «indeksga olma» deyish.
- **Har kuni yangilanadigan lastmod.** Signal qadrsizlanadi.
- **Sayt ko‘chirilgandan keyin eski domen manzillari.** Xarita faqat joriy domen va protokolni ko‘rsatsin.
- **Mikrorazmetka o‘rniga xarita.** Sitemap sahifa nima haqida ekanini tushuntirmaydi; buning uchun [Schema markup nima: mikrorazmetka va rich natijalar 2026](/blog/schema-markup/) kerak.

## Savol-javob

### Kichik saytga sitemap kerakmi?

Google’ning yozishicha, saytda taxminan 500 tagacha sahifa bo‘lsa va barcha muhim sahifalarga bosh sahifadan havolalar orqali yetib borish mumkin bo‘lsa, xarita shart bo‘lmasligi mumkin. Lekin xarita bepul, avtomatik yaratiladi va Search Console’da indeksatsiyani kuzatishni osonlashtiradi. Shuning uchun 10 sahifali saytga ham qo‘yish ma’qul.

### Rasmlar uchun alohida sitemap kerakmi?

Google rasm, video va yangiliklar uchun kengaytmalarni qo‘llab-quvvatlaydi. Agar mahsulot rasmlari Google Rasmlar qidiruvidan trafik keltirishi muhim bo‘lsa (masalan, mebel yoki kiyim), rasm kengaytmasi foydali. Xizmat ko‘rsatadigan kompaniyaga odatda oddiy xarita yetarli.

### Yandex uchun alohida xarita kerakmi?

Yo‘q, bitta fayl ikkala qidiruv tizimiga ham xizmat qiladi. Uni robots.txt’dagi `Sitemap:` qatori orqali ko‘rsating va ikkala vebmaster panelida ham qo‘shing.

### Yangi maqola qancha vaqtda indeksga tushadi?

Aniq muddat yo‘q va hech kim kafolat bera olmaydi. Tezlashtirish uchun yangi sahifaga mavjud sahifalardan ichki havola qo‘ying va Search Console’dagi URL tekshiruvi orqali indeksatsiyani so‘rang.

## Xulosa

Sitemap — saytning qidiruv tizimlari uchun «mundarijasi». U faqat kanonik, ishlaydigan, `noindex`siz sahifalardan iborat bo‘lsa, lastmod halol yangilansa va robots.txt hamda vebmaster panellari orqali yuborilsa, foyda beradi. Uch tilli saytda hreflang bilan bog‘langan xarita til versiyalari chalkashmasligiga yordam beradi. Saytingiz xaritasi, indeksatsiyasi va qidiruvdagi ko‘rinishini tekshirib berishimizni istasangiz, Level Marketing’ning bepul auditiga ariza qoldiring.

## Shu mavzuda yana

- [Robots.txt nima: sintaksis, xatolar va tekshirish](/blog/robots-txt/)
- [Schema markup nima: mikrorazmetka va rich natijalar 2026](/blog/schema-markup/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
