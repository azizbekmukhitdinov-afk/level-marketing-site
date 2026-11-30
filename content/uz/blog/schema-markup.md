---
title: Schema markup nima: mikrorazmetka va rich natijalar 2026
description: Schema markup (mikrorazmetka) nima, LocalBusiness, Organization, Product va Article qachon kerak, 2026-yilda Google’da qaysi rich natijalar qoldi va qanday tekshiriladi.
date: 2026-11-30
slug: schema-markup
type: article
tags: schema.org, mikrorazmetka, SEO, rich natijalar, JSON-LD
key: schema-markup
rubric: target
---

Schema markup (mikrorazmetka) — bu sahifa kodiga qo‘shiladigan strukturalangan ma’lumot bo‘lib, qidiruv tizimlariga sahifada nima borligini aniq tilda aytadi: bu kompaniya, uning manzili va ish vaqti; bu mahsulot va uning narxi; bu maqola va uning muallifi. U schema.org lug‘atiga asoslanadi va Google ham, Yandex ham uni tushunadi. Mikrorazmetka o‘zi pozitsiyani oshirmaydi, lekin sahifaning qidiruvda boyroq ko‘rinishiga (rich natija) imkon beradi. Muhimi — 2026-yilda bu ro‘yxat o‘zgardi, va ba’zi eski «hiylalar» endi ishlamaydi.

## Mikrorazmetka qanday ishlaydi

Odam sahifada «Ish vaqti: 9:00–20:00» yozuvini ko‘radi va tushunadi. Robot uchun bu shunchaki matn. Mikrorazmetka shu ma’lumotni mashina o‘qiydigan formatda takrorlaydi: `openingHours`, `telephone`, `address` kabi xususiyatlar bilan.

Google uchta formatni qo‘llaydi: JSON-LD, Microdata va RDFa; tavsiya etilgani — JSON-LD, chunki u sahifa kodidan alohida `script` blokida turadi va uni boshqarish oson. Google siyosatining asosiy qoidalari ([Google: strukturalangan ma’lumot siyosati](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)):

- sahifada o‘quvchiga ko‘rinmaydigan kontentni belgilamang;
- strukturalangan ma’lumot sahifa kontentining haqiqiy aksi bo‘lishi kerak;
- aldovchi belgilash taqiqlangan, buzilganda qo‘lda chora (manual action) qo‘llanadi va sahifa rich natija huquqini yo‘qotadi;
- to‘g‘ri belgilash ham rich natija ko‘rsatilishiga kafolat bermaydi.

Yandex ham schema.org lug‘atini tushunadi, qo‘llamaydigan turlarni esa shunchaki o‘tkazib yuboradi; tekshirish uchun Vebmaster’da «Mikrorazmetka validatori» bor ([Yandex Vebmaster: Schema.org](https://yandex.ru/support/webmaster/ru/schema-org/intro-schema-org)).

## 2026-yilda Google’da nima qoldi

So‘nggi ikki yilda Google qidiruv natijalarini soddalashtirib, kam ishlatiladigan ko‘rinishlarni olib tashladi. 2025-yil iyunida yetti tur (jumladan, kurs ma’lumoti, taxminiy maosh, maxsus e’lon) bosqichma-bosqich o‘chirilishi e’lon qilindi ([Google Search Central blogi, 2025-yil iyun](https://developers.google.com/search/blog/2025/06/simplifying-search-results)), noyabrda esa yana bir guruh ([2025-yil noyabr](https://developers.google.com/search/blog/2025/11/update-on-our-efforts)). Biznes uchun eng sezilarli o‘zgarish: Google hujjatlariga ko‘ra, **FAQ rich natijasi 2026-yil 7-maydan boshlab qidiruvda ko‘rsatilmaydi** ([Google: FAQPage hujjati](https://developers.google.com/search/docs/appearance/structured-data/faqpage)).

Google’ning qidiruv galereyasida hozir ham qo‘llab-quvvatlanadigan turlar orasida biznes uchun eng muhimlari ([Google: qidiruv galereyasi](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)):

| Tur | Kimga kerak | Nima beradi |
|---|---|---|
| Organization | Har qanday kompaniya | Logotip, rasmiy ma’lumotlar, brend tushunilishi |
| Local business | Ofis, klinika, do‘kon, restoran | Ish vaqti, manzil, telefon — bilim paneli va xaritalar uchun |
| Product | Onlayn do‘kon | Narx, mavjudlik, sharhlar snippetda |
| Article | Blog, yangiliklar | Sarlavha, sana, muallif, rasm to‘g‘ri tushuniladi |
| Breadcrumb | Ko‘p bo‘limli sayt | Sahifa joylashuvi |
| Event | Tadbir, master-klass | Sana va joy |
| Video | Video kontentli sahifa | Video natijalarda ko‘rinish |
| Review snippet | Boshqalar haqida sharh yozadigan sayt | Yulduzchalar (cheklovlar bilan) |

**Yulduzchalar haqida muhim cheklov:** agar baholanayotgan kompaniya o‘zi haqidagi sharhlarni o‘zi boshqarsa (o‘z saytiga o‘z sharhlarini, hatto Google yoki Facebook vidjeti orqali qo‘ysa), LocalBusiness yoki Organization belgilangan sahifalar yulduzchali snippetga loyiq emas ([Google: Review snippet](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)). Ya’ni klinika o‘z saytida o‘ziga 5 yulduz qo‘yib, qidiruvda yulduzcha olmaydi. Sharhlar uchun to‘g‘ri joy — [Google Biznes Profili: kompaniyani Google xaritaga qo‘shish](/blog/google-biznes-profil/).

## LocalBusiness: biznes uchun minimal to‘plam

Google hujjatiga ko‘ra, LocalBusiness uchun majburiy xususiyatlar faqat ikkita: `name` va `address`. Tavsiya etilganlari: `telephone`, `url`, `geo`, `openingHoursSpecification`, `priceRange` va boshqalar ([Google: Local business](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

| Xususiyat | Misol qiymat | Tekshiruv |
|---|---|---|
| `@type` | `Dentist` (LocalBusiness’ning aniqroq turi) | schema.org’dagi eng mos tur |
| `name` | Klinika nomi | Saytdagi va Google profildagidek |
| `address` | Ko‘cha, Toshkent, indeks, `UZ` | Xaritalardagi manzil bilan bir xil |
| `telephone` | `+998 71 000-00-00` (shartli) | Saytdagi raqam bilan bir xil |
| `openingHoursSpecification` | Du–Sha, 9:00–20:00 | Bayramlarda yangilash |
| `geo` | Kenglik va uzunlik | Xaritadagi pin bilan mos |
| `url`, `logo`, `sameAs` | Sayt, logotip, Instagram va Telegram havolalari | Ishlaydigan havolalar |

Asosiy qoida — saytdagi, Google profilidagi, Yandex Xaritalaridagi va mikrorazmetkadagi nom, manzil va telefon bir xil bo‘lsin. Ziddiyatli ma’lumot tizimlarni chalkashtiradi.

## Amaliy misol: stomatologiya va onlayn do‘kon

*Shartli misol.* Toshkentdagi stomatologiya klinikasining saytida 12 sahifa bor: bosh sahifa, 8 ta xizmat, narxlar, shifokorlar va kontaktlar. Saytdagi SEO plagini barcha sahifalarga FAQPage va o‘z sharhlari bilan AggregateRating qo‘ygan, LocalBusiness esa yo‘q.

| Muammo | Nima qilindi | Taxminiy vaqt |
|---|---|---|
| Plagin 12 sahifaga FAQPage qo‘ygan, savollar sahifada ko‘rinmaydi | Ko‘rinmaydigan belgilash olib tashlandi | 1 soat |
| O‘z sharhlariga AggregateRating | Olib tashlandi, sharhlar Google profilda yig‘iladi | 30 daqiqa |
| LocalBusiness yo‘q | Bosh sahifa va kontaktlarga `Dentist` qo‘shildi | 2 soat |
| Organization yo‘q | Logotip va `sameAs` bilan qo‘shildi | 30 daqiqa |
| Maqolalarda sana yo‘q | Article belgilash va ko‘rinadigan sana | 1 soat |

Jami 5 soatlik ish. Rich Results Test’da xatolar 14 tadan 0 ga tushdi. Bu yerda halol bo‘lish kerak: bunday tozalash o‘zi trafikni kafolatlamaydi, u xavfni (qo‘lda chora) olib tashlaydi va Google’ga klinika haqidagi ma’lumotni aniq beradi.

Ikkinchi holat — 300 mahsulotli maishiy texnika do‘koni. Bu yerda Product belgilash eng katta foyda beradi: narx (`price`, `priceCurrency: UZS`), mavjudlik va ko‘rinadigan sharhlar. *Shartli hisob:* oyiga 20 000 ko‘rsatish va 2% CTR bilan 400 ta bosish bo‘lsa, CTR 2,5% ga ko‘tarilganda 500 ta bosish bo‘ladi — qo‘shimcha 100 ta tashrif reklamaga pul to‘lamasdan. Lekin bu o‘sish kafolatlanmaydi, uni Search Console’da 2–3 oy davomida tekshirish kerak.

## Qanday tekshirish

- **Rich Results Test** (search.google.com/test/rich-results): sahifa Google rich natijalariga mos keladimi, qaysi xatolar va ogohlantirishlar bor.
- **Schema Markup Validator** (validator.schema.org): schema.org sintaksisi bo‘yicha umumiy tekshiruv, Google’ga xos bo‘lmagan turlar uchun ham.
- **Yandex Vebmaster → Mikrorazmetka validatori:** Yandex nimani ko‘rayotganini tekshirish.
- **Search Console:** rich natija hisobotlari (masalan, mahsulotlar, breadcrumbs) — qancha sahifa yaroqli, qanchasida xato; «Qo‘lda choralar» bo‘limi bo‘sh bo‘lishi kerak.
- **Google Sheets:** sahifa turi → kerakli belgilash → holat jadvali; har oy yangilang.

Xarita va robots.txt to‘g‘ri bo‘lmasa, mikrorazmetka yordam bermaydi: robot sahifaga yetib bormasa, belgilashni ham o‘qimaydi — [Sitemap.xml nima: sayt xaritasini to‘g‘ri tuzish va yuborish](/blog/sitemap-xml/).

## Qaror qoidalari

- Har bir saytga: Organization (bosh sahifa) + jismoniy manzil bo‘lsa LocalBusiness.
- Do‘konga: har bir mahsulot sahifasiga Product, narx sahifadagi narx bilan bir xil.
- Blogga: Article, ko‘rinadigan sana va muallif bilan.
- FAQPage: Google’da alohida ko‘rinish kutmang; savol-javob bo‘limi foydalanuvchi uchun foydali bo‘lsa, sahifada qoldiring.
- Hech qachon: ko‘rinmaydigan kontent, o‘ylab topilgan reyting, sahifada yo‘q narx.

AI javoblarida ko‘rinish uchun ham aniq, tuzilgan ma’lumot foydali, lekin u yerda hal qiluvchi omil — kontentning o‘zi; batafsil [Neyrotarmoqlarda ko‘rinish (GEO): AI javoblarida qanday chiqish](/blog/neyrotarmoqlarda-korinish-geo/) va [Google AI Mode va AI Overviews: biznes sayti uchun nima o‘zgaradi](/blog/google-ai-mode/) maqolalarida.

## Afsonalar

- **«Mikrorazmetka — reyting omili».** Google uni sahifani tushunish va ko‘rinish uchun ishlatadi; to‘g‘ridan-to‘g‘ri pozitsiya oshishini kutmang.
- **«FAQ belgilash snippetni kattalashtiradi».** 2026-yildan Google’da bu ko‘rinish yo‘q.
- **«Ko‘proq tur — yaxshiroq».** Sahifada yo‘q narsani belgilash — siyosat buzilishi.
- **«O‘z sharhlarimizga yulduzcha qo‘yamiz».** LocalBusiness va Organization uchun bu yaroqsiz.

## Savol-javob

### Mikrorazmetkani dasturchisiz qo‘shsa bo‘ladimi?

Ha, ko‘p CMS va konstruktorlarda SEO plaginlari yoki maxsus maydonlar bor, JSON-LD blokini qo‘lda qo‘yish ham mumkin. Har o‘zgarishdan keyin Rich Results Test bilan tekshiring. Umumiy SEO tizimi haqida — [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/).

### Eski FAQ belgilashni o‘chirish kerakmi?

Google’da u endi ko‘rinish bermaydi. Agar savollar sahifada ko‘rinsa va to‘g‘ri bo‘lsa, belgilash zarar qilmaydi; agar plagin ko‘rinmaydigan savollarni belgilagan bo‘lsa — olib tashlang.

### Natija qancha vaqtda ko‘rinadi?

Google sahifani qayta skanerlab, ma’lumotni qayta ishlagandan keyin. Muddat kafolatlanmaydi; URL tekshiruvi orqali qayta indeksatsiyani so‘rash mumkin.

### Bir sahifada bir nechta tur bo‘ladimi?

Ha, masalan bosh sahifada Organization va LocalBusiness, mahsulot sahifasida Product va Breadcrumb. Asosiysi — har biri sahifadagi ko‘rinadigan kontentga mos bo‘lsin.

## Xulosa

Schema markup — saytingiz haqidagi faktlarni qidiruv tizimlariga aniq tilda aytish usuli. 2026-yilda uning foydasi Organization, LocalBusiness, Product, Article va boshqa qo‘llab-quvvatlanadigan turlarda; FAQ snippetlari va o‘z-o‘ziga qo‘yilgan yulduzchalar esa endi ish bermaydi. Halol, ko‘rinadigan kontentga mos belgilash va muntazam tekshiruv — asosiy qoida. Saytingiz mikrorazmetkasini tekshirib berishimizni istasangiz, Level Marketing’ning bepul auditiga ariza qoldiring.

## Shu mavzuda yana

- [Google Biznes Profili: kompaniyani Google xaritaga qo‘shish](/blog/google-biznes-profil/)
- [Robots.txt nima: sintaksis, xatolar va tekshirish](/blog/robots-txt/)
- [Neyrotarmoqlarda ko‘rinish (GEO): AI javoblarida qanday chiqish](/blog/neyrotarmoqlarda-korinish-geo/)
