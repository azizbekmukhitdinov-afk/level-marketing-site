---
title: Statistik ahamiyatlilik: p-value oddiy tilda va soxta g‘oliblar
description: Statistik ahamiyatlilik nima: p-value oddiy tilda, Google Sheets’da hisoblash, shartli misol, soxta g‘olib tuzoqlari va reklama testida qaror qabul qilish qoidalari.
date: 2026-11-30
slug: statistik-ahamiyatlilik
type: article
tags: statistik ahamiyatlilik, p-value, A/B test, marketing tahlili
key: statistik-ahamiyatlilik
rubric: biznes
---

**Statistik ahamiyatlilik** — bu ikki variant orasidagi farq tasodif emas, balki haqiqiy ekanini qanchalik ishonch bilan aytish mumkinligini ko‘rsatadigan tekshiruv. Reklama yoki sayt testida B varianti A’dan yaxshiroq natija bersa, avval «bu omadmi yoki haqiqiy ustunlikmi?» degan savolga javob berish kerak. Bu maqolada formulasiz qo‘rquvsiz tushuntiramiz: p-value nima, uni Google Sheets’da qanday hisoblash, va eng qimmat xato — soxta g‘olibni qanday ushlash.

## Nega bu masala tadbirkorga kerak

Har bir test — pul. Ikkita kreativga 2–3 mln so‘m sarflab, «B yaxshi ekan» deb butun byudjetni unga o‘tkazasiz. Agar farq tasodifiy bo‘lsa, keyingi oyda natija o‘rtachaga qaytadi va siz «reklama yomonlashdi» deb yangi sabab qidira boshlaysiz. Aslida hech narsa yomonlashmagan — g‘olib boshidan soxta edi.

Tanga misoli bilan tushuntiramiz. Tangani 10 marta tashlasangiz, 7 marta «gerb» chiqishi mumkin. Bu tanga buzuq degani emas — kichik sonlarda tasodif katta og‘ish beradi. 1000 marta tashlab 700 «gerb» chiqsa, endi tangaga shubha qilish o‘rinli. Reklama testi ham shunday: kam ma’lumotda katta farq ham hech narsani isbotlamaydi.

## p-value oddiy tilda

**p-value** — agar variantlar orasida aslida hech qanday farq bo‘lmaganida, siz ko‘rgan (yoki undan ham katta) farq tasodifan chiqish ehtimoli.

- p = 0,30 — bunday farq tasodifan 30% holatda chiqadi. Ishonchli emas.
- p = 0,05 — tasodifan 5% holatda chiqadi. Marketingda odatiy chegara.
- p = 0,01 — tasodifan 1% holatda chiqadi. Kuchli signal.

Muhim nozik joy: p-value «B yaxshiroq bo‘lish ehtimoli» emas va farq qanchalik katta ekanini ham o‘lchamaydi. Bu haqda Amerika statistika assotsiatsiyasining p-value bo‘yicha [rasmiy bayonoti](https://doi.org/10.1080/00031305.2016.1154108) (2016) aniq yozgan: p-value gipotezaning to‘g‘ri bo‘lish ehtimolini o‘lchamaydi va qaror faqat 0,05 chegarasiga qarab qabul qilinmasligi kerak.

| p-value | Oddiy tilda | Amaliy qaror |
|---|---|---|
| 0,20 dan yuqori | Farq tasodifga juda o‘xshaydi | G‘olib yo‘q, testni davom ettiring yoki kattaroq o‘zgarish sinang |
| 0,05–0,20 | Ishora bor, isbot yo‘q | Ma’lumot yig‘ishni davom ettiring, xulosa chiqarmang |
| 0,01–0,05 | Odatiy chegaradan o‘tdi | G‘olibni qabul qilish mumkin, farq hajmini tekshiring |
| 0,01 dan past | Kuchli signal | G‘olibni masshtablang, keyingi testga o‘ting |

## Shartli misol: ikki kreativ, bitta savol

Shartli misol. Ta’lim markazi ikki kreativni sinadi, har biri 2000 bosish oldi:

| | Bosishlar | Arizalar | Konversiya |
|---|---|---|---|
| A kreativ | 2000 | 60 | 3,0% |
| B kreativ | 2000 | 80 | 4,0% |

B 33% yaxshiroq ko‘rinadi. Tekshiramiz (ikki ulush uchun z-test):

- **1.** Umumiy konversiya: (60 + 80) ÷ 4000 = 3,5%.
- **2.** Standart xato: √(0,035 × 0,965 × (1/2000 + 1/2000)) ≈ 0,0058.
- **3.** z = (0,04 − 0,03) ÷ 0,0058 ≈ 1,72.
- **4.** p-value ≈ 0,085.

Xulosa: 8,5% ehtimol bilan bunday farq tasodifan ham chiqishi mumkin edi. Bu «B yomon» degani emas — hali yetarli ma’lumot yo‘q. Endi testni davom ettirdik va har bir variant 4000 bosishga yetdi, konversiyalar o‘sha 3% va 4% darajasida qoldi. Standart xato ≈ 0,0041, z ≈ 2,43, p ≈ 0,015. Endi farqni ishonch bilan qabul qilish mumkin.

E’tibor bering: konversiyalar o‘zgarmadi, faqat ma’lumot ko‘paydi. Statistik ahamiyatlilik — farq hajmi va ma’lumot miqdorining birgalikdagi natijasi. Qancha ma’lumot kerakligini oldindan hisoblash uchun [test uchun tanlama hajmi](/blog/test-uchun-tanlama-hajmi/) maqolasini o‘qing.

## Google Sheets’da qanday hisoblash

Kalkulyator kerak emas — bitta jadval yetarli. B va C ustunlarda bosishlar va arizalar bo‘lsin:

| Katak | Nima | Formula |
|---|---|---|
| B2, C2 | A: bosishlar, arizalar | qo‘lda kiritiladi |
| B3, C3 | B: bosishlar, arizalar | qo‘lda kiritiladi |
| D2 | Umumiy ulush | =(C2+C3)/(B2+B3) |
| E2 | Standart xato | =SQRT(D2*(1-D2)*(1/B2+1/B3)) |
| F2 | z | =(C3/B3-C2/B2)/E2 |
| G2 | p-value | =2*(1-NORM.S.DIST(ABS(F2),TRUE)) |

Bu formula konversiya, CTR yoki arizadan sotuvga o‘tish kabi «ha/yo‘q» ko‘rsatkichlari uchun ishlaydi. Har bir guruhda kamida 10–15 tadan hodisa (ariza, sotuv) bo‘lmasa, natijaga umuman ishonmang. Konversiyani to‘g‘ri hisoblash bo‘yicha batafsil: [konversiya nima](/blog/konversiya-nima/).

## Soxta g‘oliblar: 5 ta tuzoq

### Kichik sonlar

Shartli misol: 200 bosishda A 6 ta, B 11 ta ariza oldi. «B 83% yaxshiroq!» — lekin p ≈ 0,21. Bunday farq har beshinchi holatda tasodifan chiqadi. Kichik sonlardagi foizlar eng ko‘p aldaydi.

### Har kuni qarab, birinchi «yashil» kunda to‘xtatish

Agar natijani har kuni ochib, p 0,05 dan pastga tushgan birinchi kunda testni to‘xtatsangiz, soxta g‘olib ehtimoli 5% dan ancha oshib ketadi: tasodifiy tebranish bir kun albatta chegaradan o‘tadi. Qoida: tanlama hajmi va muddatni oldindan belgilang va faqat oxirida xulosa qiling.

### Ko‘p variant bir vaqtda

10 ta kreativni sinab, eng yaxshisini «g‘olib» desangiz, hatto barchasi bir xil bo‘lsa ham kamida bittasi tasodifan ajralib chiqishi ehtimoli taxminan 40% (1 − 0,95¹⁰). Variantlar ko‘p bo‘lsa, chegarani qattiqroq qiling (masalan, 0,01) yoki g‘olibni alohida qayta test bilan tasdiqlang.

### Segmentlarni titkilash

Umumiy natijada farq yo‘q, lekin «25–34 yoshli ayollarda, Samarqandda, seshanba kuni B yutdi». Yetarlicha segmentga bo‘lsangiz, qayerdadir albatta «g‘olib» topiladi. Segment gipotezasi testdan oldin yozilgan bo‘lsagina hisobga olinadi.

### Statistik, lekin amaliy emas

Katta trafikda 3,00% va 3,05% orasidagi farq ham ahamiyatli bo‘lishi mumkin. Lekin bu farq lid narxini bir necha yuz so‘mga o‘zgartiradi, xolos. Har doim ikki savol bering: farq haqiqiymi (p-value) va u pul jihatdan muhimmi (farq hajmi).

## Qaysi ko‘rsatkichda ahamiyatlilikni tekshirish kerak

Bir xil test turli ko‘rsatkichlarda turlicha natija beradi. Hodisa qancha kam bo‘lsa, ahamiyatlilikka yetish shuncha qiyin, lekin pulga shuncha yaqin:

| Ko‘rsatkich | Hodisalar soni | Pulga yaqinligi | Qachon asosiy qilish |
|---|---|---|---|
| CTR | Ko‘p (minglab bosish) | Uzoq | Faqat kreativning e’tibor tortishini sinasangiz |
| Bosishdan arizaga konversiya | O‘rtacha | Yaqin | Ko‘pchilik reklama testlari uchun |
| Sifatli lid ulushi | Kam | Juda yaqin | Oyiga yuzlab ariza bo‘lsa |
| Arizadan sotuvga o‘tish | Juda kam | Eng yaqin | Katta biznes yoki uzoq test |

Amaliy yondashuv: asosiy ko‘rsatkichni ariza bo‘yicha tanlang, sotuvni esa «xavfsizlik ko‘rsatkichi» sifatida kuzating. Agar B ko‘proq ariza berib, sotuvga o‘tish keskin tushsa, u g‘olib emas.

## Ahamiyatlilik va pul: qanday birlashtirish

Ahamiyatlilik «farq haqiqiymi?» degan savolga javob beradi, lekin «u qancha turadi?» degan savolga emas. Shuning uchun har bir xulosaga oddiy pul hisobini qo‘shing: joriy byudjetda lid narxi yoki tushum qanchaga o‘zgaradi. Shartli misol: oyiga 20 mln so‘m byudjet va 1 500 so‘mlik bosish narxida konversiyaning 3% dan 4% ga o‘sishi taxminan 13 300 bosishdan oyiga 133 ta qo‘shimcha ariza beradi. Bu raqam har qanday p-value’dan tushunarliroq va g‘olibni masshtablash kerakmi, degan qarorga yordam beradi.

## Qaror qoidalari

- Testdan oldin yozing: gipoteza, asosiy ko‘rsatkich, minimal muhim farq, tanlama hajmi, muddat. Shablon — [marketing gipotezalari](/blog/marketing-gipotezalari/) maqolasida.
- Asosiy ko‘rsatkich — pulga eng yaqin, lekin yetarli hodisa beradigan ko‘rsatkich: ariza yoki sifatli lid, ko‘pincha CTR emas.
- p < 0,05 va farq amaliy muhim bo‘lsa — g‘olibni qabul qiling.
- p > 0,05 bo‘lsa — «farq topilmadi» deb yozing. Bu ham natija: arzonroq yoki oddiyroq variantni qoldiring.
- Muhim qarorlarni (narx, sayt dizayni) qayta test bilan tasdiqlang.
- Test bir to‘liq hafta yoki undan ko‘p davom etsin: hafta kunlari auditoriyasi turlicha.

Kreativ testlarini amalda qanday tashkil qilish haqida — [reklama kreativlari uchun A/B test](/blog/kreativlar-ab-test/).

## Savol-javob

### Reklama kabinetidagi test natijasiga ishonsa bo‘ladimi?

Platformalarning o‘z test vositalari foydali, lekin ular optimizatsiya maqsadidagi hodisalarni sanaydi. Agar sizga sotuv muhim bo‘lsa, CRM’dagi arizalar va sotuvlar bo‘yicha xuddi shu hisobni o‘zingiz qilib ko‘ring.

### 95% ishonch shartmi, 90% yetmaydimi?

90% chegara ham ishlatiladi, lekin soxta g‘olib ehtimoli ikki baravar oshadi. Qaytarish arzon bo‘lgan qarorlar uchun (kreativ almashtirish) 90% ga rozi bo‘lish mumkin, qimmat qarorlar uchun (narx, yangi sayt) 95% yoki undan yuqori kerak.

### Test ahamiyatli chiqmadi — pul bekor ketdimi?

Yo‘q. Siz «bu o‘zgarish katta farq bermaydi» degan bilimni oldingiz. Bu keyingi safar kichik tafsilotlarni emas, kattaroq farqlarni (taklif, narx, format) sinash kerakligini ko‘rsatadi.

### Kichik biznes bunga umuman yetadimi?

Ha, agar test sonini kamaytirib, har birini kattaroq qilsangiz. Oyiga 100 ta ariza oladigan biznes yarim foizlik farqlarni ushlay olmaydi, lekin ikki baravarlik farqlarni bemalol aniqlaydi.

## Xulosa

Statistik ahamiyatlilik «B yaxshi ko‘rinadi» va «B haqiqatan yaxshi» orasidagi farqni ko‘rsatadi. Tanlama hajmini oldindan belgilang, oxirida bir marta xulosa qiling va p-value bilan birga farqning pul qiymatiga qarang. Level Marketing har oy mijoz ofisida taqdim etiladigan hisobotda reja va faktni solishtiradi. Sizning testlaringiz qanchalik ishonchli ekanini bilish uchun bepul auditga yoziling.

## Shu mavzuda yana

- [Test uchun tanlama hajmi: qancha tashrif va lid kerak](/blog/test-uchun-tanlama-hajmi/)
- [Reklama kreativlari uchun A/B test: qanday o‘tkaziladi](/blog/kreativlar-ab-test/)
- [Marketing gipotezalari: ICE baholash, test rejasi va jurnal](/blog/marketing-gipotezalari/)
