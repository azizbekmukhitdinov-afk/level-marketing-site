---
title: Benchmark nima: o‘z tarixingizdan me’yor qanday tuziladi
description: Benchmark nima: nega birovning o‘rtacha CTR va CPL ko‘rsatkichi zaif yo‘riqnoma, o‘z tarixingizdan mediana va kvartillar bilan benchmark tuzish, shartli misol va qoidalar.
date: 2026-11-30
slug: benchmark-nima
type: article
tags: benchmark, CPL, CTR, marketing tahlili, reklama hisoboti
key: benchmark-nima
rubric: biznes
---

**Benchmark** — bu ko‘rsatkichingizni solishtirish uchun ishlatiladigan me’yor: «bizda CPL 45 ming so‘m — bu yaxshimi yoki yomonmi?» degan savolga javob beradigan nuqta. Ko‘pchilik bunday me’yorni internetdagi «sohada o‘rtacha CTR» yoki tanishining reklama natijasidan oladi. Bu maqolada nega birovning o‘rtacha ko‘rsatkichi zaif yo‘riqnoma ekanini va o‘z tarixingizdan ishonchli benchmarkni qanday qurishni ko‘rsatamiz.

## Benchmark turlari

| Tur | Qayerdan olinadi | Kuchli tomoni | Zaif tomoni |
|---|---|---|---|
| Tashqi «sanoat o‘rtachasi» | Maqolalar, hisobotlar, platforma sharhlari | Tarix bo‘lmaganda boshlang‘ich mo‘ljal | Boshqa bozor, boshqa chek, boshqa lid ta’rifi |
| Tanishlar va raqobatchilar raqami | Suhbat, chatlar | Bozorga yaqin | Tekshirib bo‘lmaydi, ko‘pincha yaxshi oylar aytiladi |
| Ichki tarixiy | O‘z kabinetingiz va CRM | Sizning taklif, auditoriya va o‘lchovingiz | Kamida 6 oylik toza ma’lumot kerak |
| Ichki kanallararo | Meta va Google, Toshkent va viloyatlar | Byudjetni qayerga o‘tkazishni ko‘rsatadi | Kanallar voronkada turli rol o‘ynaydi |
| Unit-ekonomikadan maqsad | Marja, chek, sotuvga o‘tish | Pul jihatdan chegarani beradi | «Odatiy holat»ni ko‘rsatmaydi |

Eng foydali juftlik — ichki tarixiy benchmark (biz uchun nima normal) va unit-ekonomikadan maqsad (biz qancha to‘lay olamiz).

## Nega birovning o‘rtacha CTR va CPL’i zaif yo‘riqnoma

### Boshqa chek, boshqa iqtisod

Shartli misol: 40 ming so‘mlik lid narxi 3 mln so‘mlik implant xizmati uchun ajoyib, 35 ming so‘mlik qahva yetkazish uchun esa halokat. «O‘rtacha CPL» bu farqni yashiradi. Lid narxining o‘zi haqida batafsil — [lid narxi (CPL)](/blog/lid-narxi-cpl-qanday-kamaytirish/).

### Lid har kimda boshqacha sanaladi

Bir biznesda lid — telefon raqami qoldirilgan lid-forma, boshqasida — Telegram’dagi birinchi xabar, uchinchisida — haqiqiy qo‘ng‘iroq. Bir xil nom ostida uch xil narsa solishtiriladi.

### O‘rtacha ko‘rsatkich taqsimotni yashiradi

«O‘rtacha CTR 1,2%» degani hamma 1,2% oladi degani emas. Bir necha juda yaxshi kampaniya o‘rtachani tortib ketadi, ko‘pchilik esa undan past. O‘rtachadan ko‘ra mediana va oraliq (qaysi diapazonda «oddiy» natijalar yotadi) muhimroq. CTR qanday o‘qilishi haqida — [CTR nima](/blog/ctr-nima/).

### Geografiya, mavsum va sana

Toshkent va viloyatlar, dekabr va avgust, o‘tgan yil va bu yil — reklama auktsioni narxi har birida turlicha. Ikki yil oldingi xorijiy hisobotdagi raqam bugungi O‘zbekiston bozori haqida deyarli hech narsa aytmaydi. Bozordagi narxlar haqida umumiy tasavvur uchun — [target reklama narxi O‘zbekistonda](/blog/target-reklama-narxi-ozbekistonda/).

### Kim raqamini e’lon qiladi

Odamlar yaxshi natijalari bilan bo‘lishadi, yomonlari bilan emas. Ochiq manbalardagi «o‘rtacha» ko‘pincha eng yaxshi holatlarga siljigan bo‘ladi.

## O‘z benchmarkingizni qurish: 5 qadam

- **1.** Ko‘rsatkichlarni tanlang: CTR, bosish narxi, CPL, sifatli lid ulushi, liddan sotuvga o‘tish, mijoz jalb qilish narxi. Oxirgisi haqida — [mijoz jalb qilish narxi (CAC)](/blog/mijoz-jalb-qilish-narxi-cac/).
- **2.** Oxirgi 6–12 oy uchun oylik ma’lumotni kanal bo‘yicha yig‘ing: reklama kabinetidan xarajat va bosishlar, CRM’dan lidlar va sotuvlar.
- **3.** Ma’lumotni tozalang: o‘lchov buzilgan haftalar, test kampaniyalari, katta aksiya oylarini belgilang.
- **4.** Har bir ko‘rsatkich uchun mediana, pastki kvartil (Q1) va yuqori kvartil (Q3) ni hisoblang.
- **5.** Zonalarni belgilang va mavsumiy oylarni alohida ko‘ring.

Google Sheets formulalari (B2:B13 — 12 oylik qiymatlar):

| Nima | Formula |
|---|---|
| Mediana | =MEDIAN(B2:B13) |
| Pastki kvartil (Q1) | =QUARTILE(B2:B13,1) |
| Yuqori kvartil (Q3) | =QUARTILE(B2:B13,3) |
| Anomaliya chegarasi | =Q3+1,5*(Q3-Q1) |

## Shartli misol: 12 oylik CPL’dan benchmark

Shartli misol. Ta’lim markazining Meta reklamasidagi oylik CPL (ming so‘m): 38, 42, 35, 51, 47, 40, 44, 39, 62, 45, 41, 48.

- O‘rtacha: 44,3 ming so‘m.
- Mediana: 43 ming so‘m.
- Q1: 39,75 ming, Q3: 47,25 ming so‘m.
- Kvartillararo oraliq: 7,5 ming. Anomaliya chegarasi: 47,25 + 1,5 × 7,5 ≈ 58,5 ming so‘m.

Endi zonalar:

| Zona | CPL (ming so‘m) | Nima qilish kerak |
|---|---|---|
| Yashil | 39,75 dan past | Nima ishlaganini yozib oling va takrorlang |
| Normal | 39,75–47,25 | Rejadagi ishni davom ettiring |
| Sariq | 47,25–58,5 | Kreativ, auditoriya va saytni tekshiring |
| Qizil | 58,5 dan yuqori | Darhol sababini toping: o‘lchov, auktsion, taklif |

62 ming so‘mlik oy qizil zonaga tushadi. Agar bu o‘quv yili boshlanishi oldidan raqobat kuchaygan mavsum bo‘lsa, keyingi yil shu oy uchun alohida mavsumiy benchmark qo‘yiladi. Agar sabab o‘lchovdagi xato bo‘lsa, bu oy hisobdan chiqariladi.

E’tibor bering: «sohada o‘rtacha CPL 25 ming» degan maqolaga qarab bu markaz o‘zini yomon deb hisoblashi mumkin edi. Aslida uning o‘z tarixi barqaror va keyingi qadam — CPL’ni emas, liddan sotuvga o‘tishni yaxshilash bo‘lishi mumkin.

## Benchmark va maqsad — bir narsa emas

Benchmark «biz uchun nima odatiy»ni ko‘rsatadi. Maqsad esa «biz qancha to‘lay olamiz»ni ko‘rsatadi va u unit-ekonomikadan chiqadi.

Shartli misol davomi: kurs narxi 1,2 mln so‘m, yalpi marja 40% — bir sotuvdan 480 ming so‘m qoladi. Liddan sotuvga o‘tish 15%. Zararsiz CPL = 480 000 × 15% = 72 ming so‘m. Mediana 43 ming — bu chegaradan ancha past, demak reklamani kengaytirishga joy bor. Hisob tafsilotlari — [unit-ekonomika](/blog/unit-ekonomika/) maqolasida.

Qoida: agar benchmark zararsiz chegaraga yaqin bo‘lsa, muammo reklamada emas, iqtisodda — narx, marja yoki sotuv bo‘limida.

## Benchmarkni oylik hisobotda qanday ko‘rsatish

Benchmark faqat hisobotda har oy ko‘rinsa ishlaydi. Har bir asosiy ko‘rsatkich yonida uchta raqam turishi kifoya:

| Ko‘rsatkich | Shu oy | Mediana (12 oy) | Zona | Izoh |
|---|---|---|---|---|
| CPL, ming so‘m | 46 | 43 | Normal | Yangi kreativlar sinovda |
| Sifatli lid ulushi | 58% | 64% | Sariq | Auditoriya kengaytirildi |
| Liddan sotuvga o‘tish | 16% | 15% | Normal | O‘zgarish yo‘q |

Bunday jadval bahsni «raqam yaxshimi?» savolidan «nima o‘zgardi va nima qilamiz?» savoliga o‘tkazadi. Sariq yoki qizil zonadagi har bir qator uchun aniq harakat va mas’ul shaxs yoziladi. Jadvaldagi raqamlar shartli misol.

## Tashqi benchmark qachon foydali

- **Yangi biznes, tarix yo‘q.** Birinchi 1–2 oy uchun qo‘pol mo‘ljal sifatida, keyin o‘z ma’lumotingiz bilan almashtiring.
- **O‘lchovni tekshirish.** Agar CTR 15% yoki lid narxi 2 ming so‘m chiqsa, bu «mo‘jiza» emas, ehtimol o‘lchov xatosi yoki bot trafik.
- **Kanal tanlash.** Ichki ma’lumot bo‘lmagan yangi kanalni boshlashdan oldin taxminiy byudjet uchun.

## Ko‘p uchraydigan xatolar

- O‘rtachani mediana o‘rniga ishlatish: bitta yomon oy butun me’yorni buzadi.
- Turli kanallarni bitta benchmarkka aralashtirish: qidiruv va ijtimoiy tarmoq reklamasining lid narxi tabiatan turlicha.
- Benchmarkni yangilamaslik: har chorakda oxirgi 12 oy bo‘yicha qayta hisoblang.
- Kichik o‘zgarishga vahima: oydan-oyga 5–10% tebranish normal. Farq haqiqiymi yoki tasodifiymi — [statistik ahamiyatlilik](/blog/statistik-ahamiyatlilik/) maqolasidagi usul bilan tekshiring.
- Faqat reklama ko‘rsatkichlariga benchmark qo‘yish: liddan sotuvga o‘tish va javob tezligisiz CPL yarim haqiqat.

## Savol-javob

### Benchmark uchun qancha tarix kerak?

Ideal holatda 12 oy — shunda mavsum ham ko‘rinadi. Minimum — 6 oy. Undan kam bo‘lsa, haftalik ma’lumot bilan ishlang va zonalarni kengroq qo‘ying.

### Raqobatchining natijasini qanday bilsa bo‘ladi?

Ishonchli usul yo‘q va u kerak ham emas: raqobatchining chek, marja va sotuv bo‘limi sizniki emas. O‘z unit-ekonomikangiz bilan solishtirish ancha foydali.

### Benchmarkni agentlik bilan KPI sifatida yozsa bo‘ladimi?

Ha, ichki tarixiy benchmark — shartnomadagi KPI uchun yaxshi asos, chunki u sizning real holatingizdan chiqadi, internetdagi raqamdan emas.

### Qaysi ko‘rsatkichga birinchi bo‘lib benchmark qo‘yish kerak?

CPL va liddan sotuvga o‘tishga. Ikkalasi birga mijoz jalb qilish narxini beradi — bu pulga eng yaqin juftlik.

## Xulosa

Birovning o‘rtacha CTR yoki CPL’i boshqa bozor, chek va lid ta’rifidan olingan va sizga deyarli hech narsa aytmaydi. O‘z 6–12 oylik tarixingizdan mediana va kvartillar bilan benchmark quring, unit-ekonomikadan maqsad chiqaring va har chorakda yangilang. Level Marketing har oy mijoz ofisida hisobot taqdim etadi va unda natijalar reja va o‘tgan davrlar bilan solishtiriladi. O‘z me’yoringizni aniqlash uchun bepul auditga yoziling.

## Shu mavzuda yana

- [Unit-ekonomika: reklamaga qancha to‘lash mumkinligini qanday bilish](/blog/unit-ekonomika/)
- [KPI nima: KPI tizimi, turlari, formulasi va tayyor jadval](/blog/kpi-nima/)
- [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/)
