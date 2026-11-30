---
title: Meta katalog reklamasi: feed, mahsulot to‘plamlari va retargeting
description: Advantage+ katalog reklamasi qanday ishlaydi: Commerce Manager’da katalog, mahsulot to‘plamlari, feed sifati, retargeting va yangi xaridorlarni topish.
date: 2026-12-01
slug: katalog-reklamasi
type: article
tags: katalog reklamasi, meta ads, onlayn do‘kon, retargeting
key: katalog-reklamasi
rubric: target
---

Onlayn do‘konda yuzlab mahsulot bo‘lsa, har biriga alohida reklama yasash imkonsiz. Katalog reklamasi (Meta’da hozir Advantage+ katalog reklamasi deb ataladi) bu muammoni hal qiladi: siz bitta shablon yasaysiz, Meta esa har bir odamga katalogdagi unga eng mos mahsulotni o‘zi tanlab ko‘rsatadi. Lekin bu vosita «yoqdim — ishladi» tarzida emas, katalog va feed sifatiga to‘liq bog‘liq. Quyida nimani tayyorlash, qanday tuzish va qayerda pul yo‘qotilishini ko‘rib chiqamiz.

## Katalog reklamasi nima va kimga kerak

Oddiy reklamada siz «mana bu ko‘ylak» deysiz. Katalog reklamasida esa «mana bizning 600 ta mahsulotimiz, kimga qaysi biri mos — o‘zing hal qil» deysiz. Meta mahsulot ma’lumotini (rasm, nom, narx, havola) katalogdan oladi va reklamani har bir foydalanuvchi uchun dinamik yig‘adi.

Bu format eng ko‘p foyda beradigan holatlar:

- **Assortiment katta** — taxminan 50 dan ortiq mahsulot, narxlar va zaxira tez-tez o‘zgaradi.
- **Saytda savat va to‘lov bor**, yoki hech bo‘lmasa mahsulot sahifalari va buyurtma tugmasi.
- **Odamlar mahsulotni ko‘rib, keyinroq qaytib sotib oladi** — kiyim, poyabzal, kosmetika, maishiy texnika, mebel aksessuarlari.

Agar sizda 5–10 ta xizmat bo‘lsa va sotuv Direct yoki qo‘ng‘iroq orqali bo‘lsa, katalog reklamasi ko‘pincha ortiqcha murakkablik. Bunday biznesga oddiy [retargeting](/blog/retargeting-qanday-ishlaydi/) va yaxshi kreativlar yetarli.

## Ishga tushirish uchun nima kerak

Katalog reklamasining uchta ustuni bor: katalog, saytdagi hodisalar va ular orasidagi ID mosligi.

| Element | Nima uchun kerak | Tez-tez uchraydigan xato |
|---|---|---|
| Commerce Manager’dagi katalog | Mahsulot ro‘yxati: ID, nom, narx, rasm, havola, mavjudlik | Feed bir marta yuklangan va yangilanmaydi |
| Meta Pixel va Conversions API | ViewContent, AddToCart, Purchase hodisalari | Hodisalar bor, lekin mahsulot ID’si yuborilmaydi |
| ID mosligi | Hodisadagi ID katalogdagi ID bilan bir xil bo‘lishi | Saytda «SKU-123», katalogda «123» |
| Facebook sahifa va reklama kabineti | Reklama shu orqali chiqadi | Katalog boshqa biznes portfolioda qolib ketgan |

Meta’ning dasturchilar hujjatiga ko‘ra, katalog reklamasi uchun [ViewContent, AddToCart va Purchase hodisalari](https://developers.facebook.com/docs/meta-pixel/get-started/advantage-catalog-ads) kerak, ularda `content_ids` yoki `contents` parametri bo‘lishi va bu ID’lar katalogdagi ID’lar bilan mos kelishi shart. Hodisalarni to‘g‘ri sozlash haqida [Meta Pixel va Conversions API](/blog/meta-pixel-conversions-api/) maqolasida batafsil yozganmiz.

Feed formatlari bo‘yicha Meta [XML va CSV/TSV fayllarni](https://developers.facebook.com/docs/marketing-api/advantage-catalog-ads/faq) qabul qiladi. Agar saytingiz Shopify, WooCommerce yoki boshqa tayyor platformada bo‘lsa, odatda tayyor integratsiya bor. O‘zi yozilgan saytda dasturchi feed havolasini yaratadi va Commerce Manager’da uni jadval bo‘yicha (masalan, har kuni) yuklab olishni sozlaysiz.

## Feed sifati: reklama natijasining yarmi shu yerda

Katalog reklamasida kreativni siz emas, feed yasaydi. Shuning uchun feed — bu sizning reklama matningiz va suratingiz.

**Rasm.** Oq fondagi mahsulot surati katalogda yaxshi, lekin lentada «marketplace»ga o‘xshab qoladi. Ko‘p hollarda mahsulotning hayotiy surati yoki ramka qo‘shilgan shablon yaxshiroq ko‘rinadi. Studiyasiz yaxshi surat olish haqida [AI bilan mahsulot fotosi](/blog/ai-mahsulot-fotosi/) maqolasida yozganmiz.

**Nom.** «Ko‘ylak 2245» emas, «Ayollar ko‘ylagi, zig‘ir, 3 rang». Nom reklamada ko‘rinadi va odam aynan shuni o‘qiydi.

**Narx va chegirma.** Agar narx feedda eski bo‘lsa, odam saytda boshqa narxni ko‘radi va ishonch yo‘qoladi. Chegirma bo‘lsa, alohida «sale price» maydonini to‘ldiring.

**Mavjudlik.** Tugagan mahsulot reklamada ko‘rinsa — pul bekorga ketadi. Feed zaxira bilan sinxron yangilanishi kerak.

**Kategoriya va maxsus belgilar.** Mahsulot turi, brend, mavsum, marja darajasi kabi maydonlar keyinchalik mahsulot to‘plamlari yasash uchun kerak bo‘ladi.

### Feedni 10 daqiqada tekshirish ro‘yxati

- Commerce Manager’da xatolar va ogohlantirishlar bo‘limi bo‘sh yoki tushunarli.
- Tasodifiy 10 ta mahsulotni ochib, narx va surat saytdagi bilan bir xilmi — tekshiring.
- Hodisalar bo‘limida «ID mos kelish darajasi» yuqori (katalog va Pixel ID’lari mos).
- Tugagan mahsulotlar «out of stock» holatida.
- Kamida bir xil o‘lchamdagi, toza suratlar.

## Mahsulot to‘plamlari: nimani reklama qilish

Mahsulot to‘plami (product set) — katalog ichidagi filtr: masalan, «narxi 300 ming so‘mdan yuqori», «ayollar kiyimi» yoki «yangi kolleksiya». Butun katalogni bitta to‘plamda reklama qilish oson, lekin har doim ham to‘g‘ri emas.

| To‘plam turi | Qachon kerak | Izoh |
|---|---|---|
| Barcha mahsulotlar | Boshlanish, katalog kichik | Meta o‘zi eng sotiladiganini topadi |
| Bestsellerlar | Byudjet kam, tez natija kerak | Odamlar allaqachon sotib olayotgan mahsulotlar |
| Yuqori marjali | Marja har xil, ROAS bir xil emas | Arzon, kam marjali tovar byudjetni yemasligi uchun |
| Mavsumiy yoki aksiya | Bayram, kolleksiya almashishi | Muddati bilan yoqib-o‘chiriladi |
| Arzon «kirish» mahsulotlari | Yangi xaridorni jalb qilish | Birinchi xariddan keyin qimmatroqqa olib chiqish |

Asosiy qoida: to‘plamni marja va zaxira mantiqi bo‘yicha ajrating, chiroyli kategoriyalar bo‘yicha emas. Agar arzon aksessuar ko‘p sotilib, qimmat mahsulot reklamada ko‘rinmasa — bu Meta’ning aybi emas, to‘plam tuzilmasining natijasi.

## Retargeting va yangi xaridor topish

Katalog reklamasi ikki xil ishlaydi.

**Retargeting.** Mahsulotni ko‘rgan yoki savatga qo‘shib, sotib olmagan odamga aynan o‘sha mahsulot (yoki o‘xshashi) ko‘rsatiladi. Bu eng aniq ssenariy: «siz shu narsani ko‘rdingiz — u hali bor». Odatdagi mantiq:

- savatga qo‘shgan, lekin sotib olmagan — qisqa oyna, bir necha kun;
- mahsulotni ko‘rgan — biroz uzunroq oyna;
- sotib olganlar — istisno qilinadi yoki ularga to‘ldiruvchi mahsulotlar ko‘rsatiladi (cross-sell).

Oyna uzunligini tanlash bo‘yicha batafsil qoidalar [retargeting oynalari](/blog/retargeting-oynalari/) maqolasida.

**Yangi xaridorlarni topish (prospecting).** Bunda Meta sizning mahsulotlaringizga qiziqishi mumkin bo‘lgan, lekin hali saytga kirmagan odamlarga katalogdan mahsulot ko‘rsatadi. Bu keng auditoriyada ishlaydi va [Advantage+ auditoriya](/blog/advantage-plus-auditoriya/) mantiqiga tayanadi. Bu yerda signal muhim: Purchase hodisalari qancha ko‘p va toza bo‘lsa, algoritm shunchalik tez o‘rganadi.

## Shartli misol: byudjet va natijani hisoblash

Shartli misol. Toshkentdagi kiyim onlayn do‘koni, katalogda 420 ta mahsulot, o‘rtacha chek 380 000 so‘m, o‘rtacha marja 35%.

| Ko‘rsatkich | Retargeting | Yangi xaridor |
|---|---|---|
| Oylik byudjet | 6 mln so‘m | 14 mln so‘m |
| Xaridlar | 48 | 52 |
| Bitta xarid narxi | 125 000 so‘m | 269 000 so‘m |
| Tushum | 18,2 mln so‘m | 19,8 mln so‘m |
| ROAS | 3,0 | 1,4 |
| Marja (35%) minus reklama | 0,4 mln so‘m | –7,1 mln so‘m |

Birinchi qarashda yangi xaridor kampaniyasi zarar ko‘rsatadi. Lekin bu yerda [ROAS](/blog/roas-nima/) faqat birinchi xaridni ko‘radi. Agar shu 52 mijozning uchdan biri yil davomida yana ikki marta sotib olsa, takroriy xaridlar qo‘shimcha taxminan 13 mln so‘m tushum beradi. Qaror qoidasi: yangi xaridor kampaniyasini birinchi xarid ROAS’i bilan emas, 3–6 oylik mijoz qiymati bilan baholang, retargetingni esa «arzon ko‘rinadi» deb haddan tashqari kengaytirmang — u allaqachon sotib olmoqchi bo‘lganlarni ham hisobiga yozib oladi.

## Ko‘p uchraydigan xatolar

- **Retargeting byudjeti juda katta.** Auditoriya kichik bo‘lsa, odam bir haftada 15 marta bir xil krossovkani ko‘radi. [Reklama chastotasi](/blog/reklama-chastotasi/) 7 kunda 4–5 dan oshsa, natija tushadi va brend bezovta qiluvchi bo‘lib qoladi.
- **Shablon yo‘q.** Faqat oq fondagi surat va nom — lentada ko‘zga tashlanmaydi. Ramka, narx belgisi yoki «yetkazib berish bepul» yozuvi qo‘shing.
- **Bitta katalog, bir nechta sayt.** Ikki xil domen bir katalogga ulanganda ID’lar chalkashadi.
- **Feed kechikadi.** Narx kechqurun o‘zgaradi, feed esa haftada bir yangilanadi.
- **Faqat katalog reklamasi.** Dinamik format brend hikoyasini aytmaydi. Video va oddiy kreativlar bilan birga ishlatilsa yaxshiroq.

## Savol-javob

### Saytsiz, faqat Instagram do‘kon bilan katalog reklamasi qilsa bo‘ladimi?

Katalogni yaratish mumkin, lekin retargeting va optimizatsiya saytdagi hodisalarga tayanadi. Sayt va Pixel bo‘lmasa, katalog reklamasi o‘z kuchini deyarli yo‘qotadi. Kichik do‘kon uchun avval oddiy mahsulot sahifalari va buyurtma formasi bor sayt yetarli.

### Necha mahsulotdan boshlab katalog reklamasi o‘zini oqlaydi?

Aniq chegara yo‘q. Amaliy qoida: agar 30–50 tadan ko‘p mahsulot bo‘lsa va ularni qo‘lda reklama qilish vaqt olayotgan bo‘lsa — sinab ko‘rishga arziydi. 10 ta mahsulot bilan oddiy karusel ham yetadi.

### Feed qanchalik tez-tez yangilanishi kerak?

Narx va zaxira o‘zgarish tezligiga qarab. Ko‘p do‘konlar uchun kuniga bir marta yetarli, tez aylanadigan assortimentda — kuniga bir necha marta.

### Katalog reklamasi oddiy kreativlarni almashtiradimi?

Yo‘q. U «qaysi mahsulotni ko‘rsatish» masalasini hal qiladi, «nega bizdan olish kerak» degan savolga esa video, sharhlar va taklif javob beradi.

## Xulosa

Katalog reklamasi — katta assortimentli do‘kon uchun eng kuchli vositalardan biri, lekin u toza feed, to‘g‘ri hodisalar va o‘ylangan mahsulot to‘plamlari bo‘lgandagina ishlaydi. Avval katalog va ID mosligini tekshiring, keyin retargetingni ishga tushiring va shundan so‘ng yangi xaridor kampaniyasini mijoz qiymati bilan baholang. Agar katalogingiz va hodisalaringiz qanday holatda ekanini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — biz kabinetingizni ko‘rib, qayerda pul yo‘qolayotganini ko‘rsatamiz.

## Shu mavzuda yana

- [Retargeting: sotib olmaganlarni qanday qaytarish mumkin](/blog/retargeting-qanday-ishlaydi/)
- [Onlayn do‘kon marketingi: Instagram, Telegram va reklamadan sotuv](/blog/onlayn-dokon-marketing/)
- [Kreativ charchashi: reklama qachon «yonadi» va qanday almashtirish](/blog/kreativ-charchashi/)
