---
title: Test uchun tanlama hajmi: qancha tashrif va lid kerak
description: Test uchun tanlama hajmi: A/B testga qancha tashrif, bosish yoki lid kerak, tezkor jadval, Google Sheets formulasi, test muddati va byudjetini hisoblash, shartli misollar.
date: 2026-11-30
slug: test-uchun-tanlama-hajmi
type: article
tags: tanlama hajmi, A/B test, test muddati, marketing tahlili
key: test-uchun-tanlama-hajmi
rubric: biznes
---

**Tanlama hajmi** — bu test natijasiga ishonish uchun har bir variant qancha tashrif, bosish yoki lid olishi kerakligi. U testdan oldin hisoblanadi va uch narsaga bog‘liq: hozirgi konversiya, siz ushlamoqchi bo‘lgan farq hajmi va qancha ishonch kerakligi. Bu maqolada tezkor jadval, bitta formula va test muddati hamda byudjetini hisoblashni ko‘rsatamiz.

## Nega oldindan hisoblash kerak

Ko‘pchilik testni «bir hafta aylantiramiz, ko‘ramiz» deb boshlaydi. Natijada ikki xil xato chiqadi. Birinchisi — test juda qisqa bo‘ladi va tasodifiy farq «g‘olib» deb e’lon qilinadi. Ikkinchisi — haqiqiy farq bor edi, lekin ma’lumot kam bo‘lgani uchun ko‘rinmadi va yaxshi g‘oya tashlab yuborildi.

Tanlama hajmini oldindan bilish uchta savolga javob beradi:

- bu testni o‘tkazish umuman mumkinmi (trafik yetadimi);
- qancha kun kerak;
- qancha pul ketadi.

Agar javob «4 oy va 60 mln so‘m» bo‘lsa, testni boshlamasdan boshqa yo‘l tanlaysiz — bu ham tejamkorlik. Natijani qanday o‘qish haqida — [statistik ahamiyatlilik](/blog/statistik-ahamiyatlilik/) maqolasida.

## Tanlama hajmiga nima ta’sir qiladi

| Omil | Nima degani | Tanlamaga ta’siri |
|---|---|---|
| Hozirgi konversiya | A variantdagi joriy ko‘rsatkich, masalan 5% | Konversiya qancha past bo‘lsa, shuncha ko‘p trafik kerak |
| Minimal muhim farq | Siz ushlamoqchi bo‘lgan eng kichik o‘sish, masalan +20% | Farq ikki baravar kichik bo‘lsa, tanlama taxminan to‘rt baravar katta |
| Ishonch darajasi | Odatda 95% (p < 0,05) | 99% talab qilinsa, tanlama sezilarli oshadi |
| Quvvat | Haqiqiy farq bo‘lsa, uni sezish ehtimoli, odatda 80% | 90% quvvat uchun ~35% ko‘proq ma’lumot kerak |

Eng muhim xulosa: kichik farqlarni ushlash juda qimmat. +5% o‘sishni isbotlash uchun +20% ga nisbatan taxminan 16 baravar ko‘p ma’lumot kerak.

## Tezkor formula

95% ishonch va 80% quvvat uchun keng tarqalgan yaqinlashtirish:

**Har bir variantga n ≈ 16 × p × (1 − p) ÷ d²**

Bu yerda p — hozirgi konversiya (ulushda, masalan 0,05), d — ushlamoqchi bo‘lgan mutlaq farq (5% dan 6% ga o‘sish uchun d = 0,01).

Google Sheets’da: A2 da konversiya, B2 da nisbiy o‘sish (masalan 0,2) bo‘lsa, formula:

=ROUNDUP(16*A2*(1-A2)/(A2*B2)^2)

Natija — **bitta variant** uchun. Ikki variantli testda umumiy trafik ikki baravar ko‘p.

## Tezkor jadval: bitta variantga qancha kerak

Raqamlar yuqoridagi formula bo‘yicha hisoblangan va yaxlitlangan (95% ishonch, 80% quvvat):

| Hozirgi konversiya | +10% farqni ushlash | +20% farqni ushlash | +50% farqni ushlash |
|---|---|---|---|
| 2% (tashrifdan arizaga, sovuq trafik) | 78 400 | 19 600 | 3 100 |
| 5% (tashrifdan arizaga, iliq trafik) | 30 400 | 7 600 | 1 200 |
| 10% (bosishdan arizaga, lid-forma) | 14 400 | 3 600 | 580 |
| 20% (arizadan sotuvga) | 6 400 | 1 600 | 260 |

Jadvalni qanday o‘qish: konversiyasi 5% bo‘lgan lending sahifada +20% farqni ushlash uchun har bir variantga 7 600 tashrif kerak, ya’ni ikki variantga 15 200. Arizadan sotuvga o‘tish 20% bo‘lsa va siz sotuv skriptining ikki variantini sinasangiz, +50% farqni ushlash uchun har bir variantga 260 ariza kerak.

Yana bir foydali tekshiruv — konversiyalar soni. 7 600 tashrif × 5% = 380 ariza har bir variantda. Qo‘pol qoida: +20% kabi farqlar uchun har bir variantda bir necha yuz konversiya kerak; 30–50 ta konversiya bilan faqat juda katta farqlarni ko‘rish mumkin.

## Test muddatini hisoblash

**Muddat (kun) = (tanlama × variantlar soni) ÷ kunlik trafik**

Keyin ikki qoidani qo‘llang:

- **To‘liq haftalarga yaxlitlang.** Dushanba va shanba auditoriyasi turlicha. 11 kun emas, 14 kun.
- **Minimum 7 kun, maksimum taxminan 4–6 hafta.** Uzoqroq testda mavsum, narxlar, raqobatchilar o‘zgaradi va kreativ charchaydi — [kreativ charchashi](/blog/kreativ-charchashi/) maqolasiga qarang.

## Shartli misol: lending sahifa testi

Shartli misol. Mebel do‘koni lending sahifaning ikki variantini sinamoqchi: hozirgi sahifa va narx kalkulyatori qo‘shilgan sahifa.

- Hozirgi konversiya (tashrifdan arizaga): 5%.
- Minimal muhim farq: +20% (5% dan 6% ga). Bundan kichik o‘sish qayta dizayn xarajatini oqlamaydi.
- Tanlama: har bir variantga 7 600, jami 15 200 tashrif.
- Kunlik trafik: 800 tashrif. Muddat: 15 200 ÷ 800 = 19 kun, yaxlitlab **3 hafta**.
- Byudjet: o‘rtacha bosish narxi 1 500 so‘m bo‘lsa, 15 200 × 1 500 = **22,8 mln so‘m**. Bu pul baribir reklamaga ketadi, test uni faqat ikki sahifaga bo‘ladi.

Endi kichik biznes misoli. Klinika kuniga 10 ta ariza oladi va qo‘ng‘iroq skriptining ikki variantini sinamoqchi. Arizadan yozilishga o‘tish 20%. +50% farq uchun har bir variantga 260 ariza, jami 520 ta — 52 kun. +20% farq uchun esa 3 200 ariza — deyarli bir yil. Xulosa: bu yerda faqat katta farqlarni sinash mantiqli, mayda o‘zgarishlarni esa test qilmasdan, sifat nazorati orqali joriy qilish kerak.

## Trafik yetmasa nima qilish kerak

- **Kattaroq o‘zgarishlarni sinang.** Tugma rangi emas, taklif, narx, format yoki butunlay boshqa sahifa. Katta farq kichik tanlama bilan ko‘rinadi.
- **Voronkaning yuqoriroq bosqichini o‘lchang.** Bosishdan arizaga konversiya sotuvdan ko‘ra ko‘p hodisa beradi. Lekin sotuvni xavfsizlik ko‘rsatkichi sifatida kuzating.
- **Ko‘rsatishlar arzon.** CTR testida bazaviy CTR 1% bo‘lsa, +20% farq uchun har bir variantga taxminan 39 600 ko‘rsatish kerak — bu ko‘p reklama kabinetlarida bir-ikki kunda yig‘iladi. Lekin CTR sotuv emas: [CTR nima](/blog/ctr-nima/) maqolasida sababini yozganmiz.
- **Variantlar sonini kamaytiring.** Har bir qo‘shimcha variant trafikni bo‘ladi. To‘rtta emas, ikkita.
- **90% ishonchga rozi bo‘ling**, lekin faqat qaytarish oson bo‘lgan qarorlarda.

## Hisob uchun raqamlarni qayerdan olish

Formulaga ikkita raqam kerak: hozirgi konversiya va kunlik trafik. Ularni taxmin qilmang, oxirgi 4–8 haftalik haqiqiy ma’lumotdan oling:

| Raqam | Qayerdan olinadi | Nimaga e’tibor berish |
|---|---|---|
| Kunlik tashriflar | Yandex Metrika yoki GA4 | Botlar va o‘z xodimlaringiz tashriflarini chiqarib tashlang |
| Bosishlar va ko‘rsatishlar | Reklama kabineti | Faqat test qilinadigan kampaniya yoki auditoriya bo‘yicha |
| Arizalar | CRM | Dublikat va spamni olib tashlang |
| Arizadan sotuvga o‘tish | CRM | Sotuv tsikli uzun bo‘lsa, kamida bir oylik kechikish bilan hisoblang |

Hozirgi konversiya haftadan-haftaga keskin sakrasa (masalan, 3% dan 7% gacha), avval sababini toping: o‘lchov buzilgan bo‘lishi yoki trafik manbalari aralashgan bo‘lishi mumkin. Beqaror bazaviy ko‘rsatkich ustida qurilgan test ishonchli natija bermaydi.

## Test rejasini qanday qayd etish

Boshlashdan oldin testlar jurnaliga bitta qator yozing: gipoteza, asosiy ko‘rsatkich, hozirgi konversiya, minimal muhim farq, har bir variantga tanlama, muddat, byudjet va xulosa chiqariladigan sana. Bu yozuv testni oldinroq to‘xtatish yoki natija yoqmaganda uzaytirish vasvasasidan himoya qiladi. Agar test davomida nimadir buzilsa (sayt ishlamay qoldi, narx o‘zgardi), test «sanab tugatilmaydi», balki qaytadan boshlanadi.

## Ko‘p uchraydigan xatolar

- Tanlama hajmini testdan keyin «moslashtirish»: natija yoqmasa, yana bir hafta qo‘shish. Bu soxta g‘oliblar yo‘li.
- Nisbiy va mutlaq farqni chalkashtirish: 5% dan +20% — bu 6%, 25% emas.
- Bitta variantga hisoblangan sonni umumiy deb o‘ylash va testni ikki baravar qisqa qilish.
- Trafikni teng bo‘lmagan holda bo‘lish: platforma bir variantga 80% byudjet bersa, test sekinlashadi va natijalar solishtirib bo‘lmaydi. Kreativ testlarini to‘g‘ri tashkil qilish — [reklama kreativlari uchun A/B test](/blog/kreativlar-ab-test/).
- Konversiyani noto‘g‘ri sanash: dublikat arizalar va spam tanlamani «ko‘paytiradi». Nimani konversiya deb hisoblash — [konversiya nima](/blog/konversiya-nima/).

## Savol-javob

### Onlayn kalkulyatorlar boshqa son beradi — qaysi biri to‘g‘ri?

Kalkulyatorlar aniqroq formulalardan foydalanadi va natija bir necha foizga farq qilishi mumkin. Rejalashtirish uchun bu farq muhim emas: tartib bir xil bo‘lsa, 7 600 yoki 7 900 qaroringizni o‘zgartirmaydi.

### Testni oldinroq to‘xtatsa bo‘ladimi, agar farq juda katta bo‘lsa?

Agar g‘olib ham, mag‘lub ham juda aniq bo‘lsa va pul yonayotgan bo‘lsa, yomon variantni o‘chirish mumkin. Lekin «g‘olib aniqlandi» degan xulosani rejadagi tanlamagacha kutib chiqaring.

### Bir nechta test parallel o‘tkazsa bo‘ladimi?

Ha, agar ular turli auditoriyada yoki voronkaning turli joylarida bo‘lsa. Bitta sahifada ikkita test aralashsa, natijalar bir-biriga ta’sir qiladi.

### Tanlama hajmi sotuv bo‘limiga ham tegishlimi?

Ha. Skript, narx taklifi yoki qayta qo‘ng‘iroq vaqtini sinashda arizalar tanlama bo‘ladi. Jadvaldagi 20% qatori aynan shu holat uchun.

## Xulosa

Tanlama hajmi testni boshlashdan oldin javob beradi: bu test mumkinmi, qancha vaqt va pul ketadi. Hozirgi konversiyani va minimal muhim farqni yozing, formulani qo‘llang, muddatni to‘liq haftalarga yaxlitlang. Level Marketing strategiya bosqichida reja tuzadi va har oy hisobotda uni fakt bilan solishtiradi. Qaysi testlar sizning trafikingizga mos kelishini bilish uchun bepul auditga yoziling.

## Shu mavzuda yana

- [Statistik ahamiyatlilik: p-value oddiy tilda va soxta g‘oliblar](/blog/statistik-ahamiyatlilik/)
- [Marketing gipotezalari: ICE baholash, test rejasi va jurnal](/blog/marketing-gipotezalari/)
- [Reklama kreativlari uchun A/B test: qanday o‘tkaziladi](/blog/kreativlar-ab-test/)
