---
title: Google News nima va qanday ishlatiladi: saytni chiqarish
description: Google News nima: yangiliklar xizmati va qidiruvdagi yangilik bloklari. Saytingiz unga qanday tushadi, news sitemap namunasi, qoidalar va natijani kuzatish.
date: 2026-12-26
slug: google-news-nima-va-qanday-ishlatiladi
type: article
tags: seo, google news, yangiliklar, sayt
key: google-news-nima-va-qanday-ishlatiladi
rubric: target
cohort: biz2
---

Google News — bu Google’ning yangiliklar xizmati: u internetdan yangilik deb aniqlangan materiallarni yig‘ib, lentada va qidiruvdagi yangilik bloklarida ko‘rsatadi. Saytni unga kiritish uchun alohida ariza shart emas: Google mos kontentni avtomatik topadi. Lekin qoidalarga rioya qilish talab etiladi va chiqish kafolatlanmaydi.

## Google News kimlar uchun foydali

Muntazam yangilik beradigan nashrlar, soha portallari, kompaniyaning voqea va e’lonlar bo‘limi uchun. Har hafta bitta maqola chiqaradigan do‘kon saytidan yangilik manbasi sifatida ko‘p narsa kutmang. Toshkentdagi qurilish kompaniyasi obyekt topshirilishi, tenderlar yoki soha qoidalari haqida o‘z vaqtida yozsa, bu yangilik sifatida ko‘rilishi mumkin.

## Qayerda ko‘rinadi

| Joy | Nima ko‘rsatadi |
|---|---|
| Google News ilovasi va sayti | mavzu bo‘yicha lentalar |
| Qidiruvdagi «Top stories» | dolzarb so‘rovlar uchun yangiliklar |
| Google News Showcase | ishtirokchi nashrlar uchun alohida format |

[Google’ning yordam sahifasiga](https://support.google.com/news/publisher-center/answer/9607025) ko‘ra, natijalar internetdan yangilik deb avtomatik aniqlangan mos kontentdan olinadi. Reyting esa avtomatik tizimlar ishi.

## Saytni tayyorlash: ro‘yxat

1. Har maqolada muallif ismi va e’lon sanasi ko‘rinsin.
2. «Biz haqimizda», aloqa va tahririyat ma’lumotlari ochiq bo‘lsin.
3. Sarlavha mazmunga mos bo‘lsin, shov-shuvli aldov bo‘lmasin.
4. Har yangilik alohida barqaror manzilga ega bo‘lsin.
5. Reklama va tahririy material aniq ajratilsin.
6. [Schema markup](/blog/schema-markup/) bilan Article turini belgilang.
7. Telefonda tez va qulay ochilsin.

Publisher Center akkaunti Google News’da chiqish uchun majburiy emas va o‘zi kiritishni kafolatlamaydi.

## News sitemap

Yangiliklar ko‘p chiqadigan sayt uchun alohida [news sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap) foydali. Unda faqat oxirgi ikki kunda yaratilgan maqolalar bo‘ladi, bitta faylda 1000 tagacha `news:news` elementi. Namuna (manzil va nom shartli):

```xml
<url>
  <loc>https://example.uz/yangiliklar/yangi-filial/</loc>
  <news:news>
    <news:publication>
      <news:name>Namuna Biznes</news:name>
      <news:language>uz</news:language>
    </news:publication>
    <news:publication_date>2026-12-26</news:publication_date>
    <news:title>Namuna kompaniyasi yangi filial ochdi</news:title>
  </news:news>
</url>
```

Nashr nomi Google News’dagi maqolalaringizdagi nom bilan aynan mos bo‘lishi kerak. Oddiy sitemap tuzish [sitemap maqolasida](/blog/sitemap-xml/) bor.

## Level Marketing tajribasi: yangilik va ariza

Level Marketing — Toshkentdagi marketing agentlik, 30 dan ortiq brend bizga ishongan, jamoada 25 dan ziyod mutaxassis bor. Yangilik chiqarish o‘zi mijoz olib kelmaydi: o‘quvchi keyin nima qilishini ham o‘ylash kerak.

Shuning uchun maslahatimiz: yangilik ostida aniq keyingi qadam bo‘lsin — xizmat sahifasi, obuna yoki ariza. Uni reklama bilan adashtirmaslik uchun alohida blokda qo‘ying. Natijani bir ko‘rsatkich bilan emas, reja va haqiqatni solishtirib baholang: biz 6 bosqichli jarayonda strategiya tuzib, oxirida hisobot beramiz. Kelgan arizaga tez javob berish ham muhim; o‘zimiz lidga 30 daqiqa ichida javob berishga intilamiz. Saytingiz va reklamangiz bog‘liqligini tekshirib ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

Sotuv jamoasi e’londan xabardor bo‘lsin: yangilikni o‘qib qo‘ng‘iroq qilgan odam bir xil javob eshitishi kerak.

## Natijani qanday kuzatish

[Google Search Console](/blog/google-search-console/)’da Google News bo‘yicha samaradorlik hisoboti saytingizda mos kontent ko‘rsatilayotganini eng aniq aytadi. Ko‘rishlar, bosishlar va sahifalarni ko‘ring. Hisobot bo‘sh bo‘lsa, avval indeksatsiya, texnik xatolar va qoidalarga muvofiqlikni tekshiring.

## Google News va Discover farqi

News — yangiliklar xizmati, [Discover](/blog/google-discover-nima-va-qanday-ishlatiladi/) esa qiziqishlarga qarab tuziladigan shaxsiy lenta va unda eski foydali maqolalar ham chiqadi. Saytingiz yangilik bermasa ham Discover’da ko‘rinishi mumkin; yangilik portali esa ikkalasida ham ishlashi mumkin.

## Yangilik yozish tuzilmasi

Kompaniya yangiligi ham o‘quvchiga qisqa va aniq bo‘lishi kerak. Ko‘chirib olsa bo‘ladigan shablon:

| Qism | Nima yoziladi | Namuna (shartli) |
|---|---|---|
| Sarlavha | kim va nima qildi | «Namuna klinikasi Chilonzorda yangi filial ochdi» |
| Birinchi abzats | nima, qayerda, qachon | filial manzili va ish boshlagan sana |
| Ahamiyat | o‘quvchiga nima beradi | qabul vaqti, yo‘nalishlar |
| Iqtibos | mas’ul shaxs fikri | ism va lavozim bilan |
| Ma’lumot | kompaniya haqida 2 jumla | faoliyat turi, aloqa |

Raqam va sanani tekshiring, tasdiqlanmagan da’voni («eng yaxshi», «birinchi») yozmang. Xato topilsa, maqolani tuzating va o‘zgarish sanasini ko‘rsating.

## Ko‘p uchraydigan xatolar

- Har bir aksiya «yangilik» deb e’lon qilinadi.
- Sana yo‘q yoki eski maqola sanasi sun’iy yangilanadi.
- Boshqa saytdan matn ko‘chiriladi.
- Muallif va tahririyat ma’lumoti yashirin.
- Homiylik materiali belgilanmaydi.
- Sarlavha mazmundan kuchliroq va’da beradi.

Bu xatolar o‘quvchi ishonchini kamaytiradi va qoidalar bo‘yicha muammo keltirib chiqarishi mumkin.

## Kichik nashr uchun haftalik tartib

Dushanba — Search Console’dagi News hisoboti va indekslanmagan sahifalar. Hafta davomida — faktlar tekshirilgan 2–3 ta material, har birida aniq manba. Juma — sitemap’da oxirgi ikki kunlik maqolalar turganini tekshirish. Oy oxirida esa qaysi mavzular o‘qilganini va ulardan saytga, arizaga qancha odam o‘tganini solishtiring. Muhimi — son emas, ishonchli va foydali material. Bir kunda o‘nta yuzaki xabardan bitta aniq, manbali maqola o‘quvchiga ko‘proq foyda beradi.

## Savol-javob

### Google News’ga qo‘shilish pullikmi?

Yo‘q, mos kontent uchun alohida to‘lov talab qilinmaydi.

### Kompaniya blogi ham tushadimi?

Bo‘lishi mumkin, agar material haqiqatan yangilik xarakterida bo‘lib, qoidalarga mos kelsa. Kafolat yo‘q.

### Press-reliz joylashtirsa bo‘ladimi?

Bo‘ladi, lekin uni reklama matni emas, faktlar bilan yozilgan xabar qiling. Homiylik materiali ochiq belgilansin.

### Yangilik o‘zbek tilida bo‘lsa, muammo bo‘ladimi?

News sitemap’da nashr tili ko‘rsatiladi, o‘zbek tili uchun `uz` kodi ishlatiladi. Har til uchun alohida sahifa va to‘g‘ri til belgisi bo‘lsin, aralash matn yozmang. Ko‘rsatilishni esa baribir Search Console hisobotidan tekshirasiz.

## Xulosa

Avval muallif, sana, aloqa va halol sarlavhani tartibga keltiring, so‘ng news sitemap qo‘ying va Search Console hisobotini kuzating. Saytdan ariza kam bo‘lsa, [bepul auditdan](/ariza/) boshlang.

Bugundan boshlash uchun oxirgi uchta yangiligingizda muallif, sana va manba borligini tekshiring. Kamchilik topilsa, uni shu kunning o‘zida tuzatib qo‘ying.

## Shu mavzuda yana

- [Google Discover nima va qanday ishlatiladi: saytlar uchun](/blog/google-discover-nima-va-qanday-ishlatiladi/)
- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [Sitemap.xml nima: sayt xaritasini to‘g‘ri tuzish va yuborish](/blog/sitemap-xml/)
