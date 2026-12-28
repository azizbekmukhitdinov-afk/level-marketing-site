---
title: Uzun PDF shartnomadan sana va summalarni ajratib olish
description: Uzun PDF shartnomadan sana va summalarni ajratib olish: faylni tayyorlash, AI uchun tayyor prompt, natija jadvali, tekshiruv usuli va maxfiylik qoidasi.
date: 2026-12-27
slug: uzun-pdf-shartnomadan-sana-va-summalarni-ajratib-olish
type: article
tags: shartnoma, PDF, sun’iy intellekt, hujjat
key: uzun-pdf-shartnomadan-sana-va-summalarni-ajratib-olish
rubric: biznes
cohort: biz3
---

Uzun PDF shartnomadan sana va summalarni ajratib olish uchun avval fayldagi matn o‘qilishini tekshiring (skan bo‘lsa, matn tanish kerak), keyin AI’ga har bir sana va summani band raqami hamda asl iqtibos bilan jadvalga chiqarishni buyuring. Har qatorni hujjatning o‘zidan solishtirmasdan ishlatmang.

## Avval faylni tayyorlang

PDF ikki xil bo‘ladi: matnli (so‘zni belgilab nusxalash mumkin) va skan (rasm). Skanda AI yoki boshqa dastur harflarni tanishi kerak, bu yerda 0 va 8, 1 va 7 adashishi mumkin. Sahifalar qiyshiq yoki muhr matn ustida bo‘lsa, qayta skanerlang. Shartnomaning barcha ilovalari va qo‘shimcha kelishuvlarini yig‘ing: oxirgi o‘zgarish ko‘pincha alohida hujjatda turadi.

## Nimani ajratib olish kerak

| Ma’lumot turi | Misol | Nega muhim |
|---|---|---|
| Sanalar | imzolangan, kuchga kirish, tugash | Muddatni o‘tkazib yubormaslik |
| Nisbiy muddat | «hisob kelgandan 5 bank kuni ichida» | Aniq sana hisoblanishi kerak |
| Summa | umumiy, bo‘lib to‘lash, avans | Byudjet va hisob-kitob |
| Jarima va penya | kunlik foiz, chegara | Xavf |
| Avtomatik uzaytirish | ogohlantirish muddati | Keraksiz uzaytirishni oldini olish |

## Tayyor prompt

```
Quyidagi shartnomadan barcha sana, muddat va pul summalarini ajrat.
Jadval: turi | qiymat | valyuta | band raqami | sahifa | asl iqtibos.
Nisbiy muddatni sana deb hisoblama: shartini o‘z holicha yoz.
Matnda yo‘q yoki o‘qib bo‘lmasa, «aniq emas» de, taxmin qilma.
Bir-biriga zid sana yoki summalarni alohida ro‘yxatda ko‘rsat.
Raqam va so‘z bilan yozilgan summalar mos kelmasa, belgila.
```

«Asl iqtibos» ustuni tekshirishni bir necha barobar tezlashtiradi: hujjatda qidirib topasiz.

## Natija namunasi (shartli misol)

| Turi | Qiymat | Band | Iqtibos |
|---|---|---|---|
| Tugash sanasi | 31.12.2027 | 8.1 | «2027-yil 31-dekabrgacha amal qiladi» |
| Avans | 15 000 000 so‘m | 3.2 | «umumiy summaning 30 foizi» |
| Penya | 0,1% kuniga | 6.4 | «har bir kechiktirilgan kun uchun» |
| Uzaytirish | 30 kun oldin xabar | 8.3 | «aks holda bir yilga uzayadi» |

Iqtibos foizni aytadi, summa esa hisoblangan: hisobni alohida tekshiring (15 000 000 = 50 000 000 so‘mning 30%).

## Uzun hujjatlar bilan ishlash

Juda katta faylni bo‘limlarga ajrating: rekvizitlar, to‘lov, muddatlar, javobgarlik. Har bo‘limda bir xil prompt ishlating, oxirida jadvallarni birlashtiring. Modelga «hamma bo‘limni ko‘rdingmi, qaysi sahifalar o‘qilmadi?» deb so‘rang. Bir xil turdagi hujjat ko‘p bo‘lsa, ustunlarni hammasida bir xil qoldiring.

## Nisbiy muddatlarni taqvimga aylantirish

Eng ko‘p unutiladigan muddatlar aniq sana bilan yozilmaganlari. Ular uchun jadvalga «boshlanish hodisasi» ustunini qo‘shing: hisob-faktura kelgan kun, tovar qabul qilingan kun, ish topshirilgan kun. Hodisa ro‘y berganda xodim sanani kiritadi va muddat formula bilan hisoblanadi.

| Shartnomadagi ibora | Hodisa | Hisob |
|---|---|---|
| «5 bank kuni ichida to‘lanadi» | hisob kelgan kun | ish kunlarini sanang, dam olish va bayramlar kirmaydi |
| «10 kalendar kunida yetkaziladi» | avans tushgan kun | sana plyus 10 kun |
| «30 kun oldin xabar beriladi» | tugash sanasi | tugash sanasi minus 30 kun |

Bank kuni va kalendar kunini aralashtirmang: shartnomada qaysi biri yozilganini iqtibosdan tekshiring. Excel va Sheets’da ish kunlarini hisoblaydigan funksiya bor, lekin mahalliy bayramlar ro‘yxatini o‘zingiz kiritasiz.

## Ikkinchi nazorat prompti

Birinchi jadvaldan keyin yangi so‘rov bering: «Shu jadvalni shartnoma matni bilan qayta solishtir. Tushib qolgan sana yoki summani, noto‘g‘ri band raqamini va iqtibosi matnda yo‘q qatorlarni alohida sanab ber». Ayniqsa oxirgi band muhim: model ba’zan iqtibosni ham o‘ziga moslab yozadi. Shuning uchun iqtibosni hujjatda qidirib topish — eng ishonchli tekshiruv.

## Level Marketing tajribasi: muddat eslatmaga aylanmasa, foydasi yo‘q

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishonadi, 200 dan ortiq loyiha. O‘z CRM tizimimizdagi AI yordamchi qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatib turadi: ma’lumot yozib qo‘yilgani emas, o‘z vaqtida eslatilgani ishlaydi.

Strategiyada rejani natija bilan solishtirishga odatlanganmiz, shartnomalarda ham shunday qarang: yozilgan muddat va amalda bajarilgan sana yonma-yon tursin.

Shartnomalarga ham shu tamoyilni qo‘llang: ajratilgan har sanaga mas’ul va taqvim eslatmasi qo‘ying, ayniqsa tugash va ogohlantirish muddatlariga. Pudratchilar bilan shartnomada hisobot sanasi va to‘lov tartibi aniq yozilishini ham maslahat beramiz. Marketing xizmati shartnomasi va natijani qanday o‘lchash haqida bepul auditda gaplashamiz: [ariza qoldiring](/ariza/).

Bu eslatmalar kim dam olishda bo‘lsa ham ko‘rinadigan umumiy taqvimda tursin, shaxsiy telefonda emas.

## Tekshiruv: uch qadam

1. Har bir summani hujjatdan iqtibos bo‘yicha topib solishtiring.
2. Jadvalda yo‘q sanalarni qidirish uchun hujjatdan «20», «kun», «oy» so‘zlarini qo‘lda qidiring.
3. Raqam va so‘z bilan yozilgan summalarni yonma-yon o‘qing.

Tahlil va xatarli bandlar boshqa vazifa: [AI bilan shartnoma tekshirish](/blog/ai-bilan-shartnoma-tekshirish/) maqolasida va huquqshunos bilan.

## Maxfiylik

Shartnomada rekvizit, pasport va narxlar bo‘ladi. Kompaniya ruxsat bergan xizmatdan foydalaning, shaxsiy ma’lumotlarni yashiring va ma’lumot ishlash shartlarini o‘qing. Hamkor maxfiylik shartini imzolagan bo‘lsa, faylni uchinchi tomonga yuklash mumkinligini tekshiring.

## Kim nima uchun javob beradi

Ish taqsimoti oldindan yozilsin: hujjatni kim yuklaydi, jadvalni kim solishtiradi, eslatmalarni kim qo‘yadi. Bir kishi ham yuklab, ham tasdiqlasa, xato ko‘zdan qochishi oson. Tekshirilgan sana yonida kim va qachon tekshirgani yozib qo‘yilsa, bir yildan keyin ham jadvalga ishonish mumkin bo‘ladi.

## Excel’ga o‘tkazish

Jadvalni CSV shaklida so‘rang va sana formatini bitta ko‘rinishda saqlang (masalan, 2027-12-31). Keyin filtr bilan yaqin 60 kunda tugaydigan shartnomalarni ko‘rasiz. PDF ichidagi jadvallarni ko‘chirishga doir usullar [PDF uchun neyroset](/blog/pdf-uchun-neyroset/) maqolasida.

## Ko‘p uchraydigan xatolar

Ilovalarni unutish; eski tahrirni yuklash; nisbiy muddatni sana deb yozish; valyutani ko‘rsatmaslik; jadvalni tekshirmasdan buxgalteriyaga berish.

## Savol-javob

### AI skan shartnomani o‘qiy oladimi?
Ko‘p xizmatlar rasmdagi matnni taniydi, lekin sifati pastligida raqamlarni adashtiradi. Summalarni albatta hujjatdan tekshiring.

### Natijaga huquqiy asos sifatida tayansa bo‘ladimi?
Yo‘q. Bu ishchi ro‘yxat. Nizo yoki katta summa bo‘lsa, huquqshunosga murojaat qiling.

### Ko‘p shartnomani birdan ishlasa bo‘ladimi?
Bo‘ladi, lekin har bir fayldan namuna qatorlarni tekshiring va jadvalda fayl nomini alohida ustun qiling.

## Xulosa

Toza fayl, iqtibosli jadval va odam tekshiruvi shartnoma muddatlarini nazorat qilishni osonlashtiradi. Ish jarayonlaringizni tartibga solmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [AI bilan shartnoma tekshirish: xavfli bandlar, yuristga savollar](/blog/ai-bilan-shartnoma-tekshirish/)
- [PDF uchun neyroset: savol-javob, tarjima va jadvalni Excelga](/blog/pdf-uchun-neyroset/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
