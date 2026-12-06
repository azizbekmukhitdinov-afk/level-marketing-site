---
title: Rentabellik nima: formulasi va so‘mda hisoblash misoli
description: Rentabellik nima, formulasi va darajasi qanday aniqlanadi: bitta korxona misolida 6 ko‘rsatkich so‘mda, Excel formulalari va foydani oshirish jadvali.
date: 2026-12-06
slug: rentabellik-nima
type: article
tags: rentabellik, rentabellik formulasi, foyda, moliya, biznes
key: rentabellik-nima
rubric: biznes
---

Rentabellik — bu foydaning shu foydani olish uchun ishlatilgan pulga nisbati, foizda. Formula bitta: foyda ÷ baza × 100%. Baza sifatida tushum, xarajat, aktiv yoki o‘z kapitalingiz olinadi. Masalan, 100 mln so‘m tushumdan 8 mln so‘m sof foyda qolsa, sotuv rentabelligi 8%: har 1 000 so‘m savdodan 80 so‘m sizniki.

## Rentabellik formulasi: olti xili bitta jadvalda

Bitta korxonaning rentabelligi bir vaqtda 8% ham, 24% ham bo‘lishi mumkin, chunki baza har xil. Shuning uchun foiz eshitsangiz, birinchi savol: «nimaga nisbatan?»

| Ko‘rsatkich | Formula | Qaysi savolga javob beradi |
|---|---|---|
| Yalpi marja | (tushum − tannarx) ÷ tushum | Narx va xarid to‘g‘rimi? |
| Operatsion rentabellik | operatsion foyda ÷ tushum | Biznesning kundalik ishi foyda beradimi? |
| Sotuv rentabelligi (ROS) | sof foyda ÷ tushum | Har 1 000 so‘m savdodan menga qancha qoladi? |
| Mahsulot rentabelligi | operatsion foyda ÷ to‘liq xarajat | Sarflangan har 1 000 so‘m qancha qaytaradi? |
| Aktivlar rentabelligi (ROA) | sof foyda ÷ o‘rtacha aktivlar | Uskuna va zaxira pul ishlayaptimi? |
| O‘z kapitali rentabelligi (ROE) | sof foyda ÷ o‘z kapitali | Mening pulim shu yerda turgani ma’qulmi? |

O‘rtacha aktiv: (davr boshi + davr oxiri) ÷ 2. Barcha raqam bitta davrniki bo‘lsin: yillik foyda oylik tushumga bo‘linmaydi. Yalpi, operatsion va sof foyda farqi [foyda turlari](/blog/foyda-turlari/) maqolasida yozilgan.

## Rentabellik darajasi qanday aniqlanadi: to‘liq misol

**Shartli misol:** Toshkentdagi mebel sexi, bir yil, mln so‘m.

| Qator | Summa |
|---|---|
| Tushum | 1 200 |
| Mahsulot tannarxi | 780 |
| **Yalpi foyda** | **420** |
| Ijara, maoshlar, reklama va boshqalar | 270 |
| **Operatsion foyda** | **150** |
| Kredit foizi va soliqlar | 54 |
| **Sof foyda** | **96** |
| O‘rtacha aktivlar (uskuna 260, zaxira 220, mijozlar qarzi 80, pul 40) | 600 |
| Shundan o‘z kapitali | 400 |
| Qarz mablag‘i | 200 |

Endi hisoblaymiz:

- Yalpi marja: 420 ÷ 1 200 = **35%**
- Operatsion rentabellik: 150 ÷ 1 200 = **12,5%**
- Sotuv rentabelligi: 96 ÷ 1 200 = **8%**
- Mahsulot rentabelligi: 150 ÷ (780 + 270) = 150 ÷ 1 050 = **14,3%**
- Aktivlar rentabelligi: 96 ÷ 600 = **16%**
- O‘z kapitali rentabelligi: 96 ÷ 400 = **24%**

### 8% qanday qilib 16% va 24% ga aylandi

Aktivlar bir yilda ikki marta aylandi: 1 200 ÷ 600 = 2. Shuning uchun 8% × 2 = 16%. Keyin kredit ta’siri qo‘shildi: 600 mln aktivning atigi 400 mlni sizniki, 600 ÷ 400 = 1,5. Natija: 16% × 1,5 = 24%.

Demak, rentabellikni uchta richag boshqaradi: savdodan qoladigan foiz, aktiv aylanishi va qarz ulushi. Uchinchisi xavfli: savdo tushsa, kredit foizi kamaymaydi.

## Rentabellikni hisoblash: Excel yoki Google Sheets shabloni

Oltita katakni to‘ldiring: B2 — tushum, B3 — tannarx, B4 — operatsion xarajat, B5 — foiz va soliqlar, B6 — o‘rtacha aktivlar, B7 — o‘z kapitali. Keyin formulalarni nusxalang va natijani foiz formatiga o‘tkazing.

| Ko‘rsatkich | Formula | Misoldagi javob |
|---|---|---|
| Yalpi marja | `=(B2-B3)/B2` | 35% |
| Operatsion rentabellik | `=(B2-B3-B4)/B2` | 12,5% |
| Sotuv rentabelligi | `=(B2-B3-B4-B5)/B2` | 8% |
| Mahsulot rentabelligi | `=(B2-B3-B4)/(B3+B4)` | 14,3% |
| ROA | `=(B2-B3-B4-B5)/B6` | 16% |
| ROE | `=(B2-B3-B4-B5)/B7` | 24% |

## Rentabellik ko‘rsatkichi nechchi bo‘lsa yaxshi

Hamma biznesga mos yagona «yaxshi foiz» yo‘q, chunki pul turlicha aylanadi:

- **Oziq-ovqat va ulgurji savdo.** Sotuv rentabelligi past, lekin tovar tez aylanadi. ROA’ga qarang.
- **Xizmat: salon, agentlik, o‘quv markazi.** Aktiv kam, asosiy xarajat — odamlar. Operatsion rentabellikka qarang.
- **Ishlab chiqarish.** Uskunada katta pul turadi. ROA va mahsulot rentabelligi muhim.
- **Loyihali ish: qurilish, mebel buyurtma.** Har bir buyurtma alohida hisoblanadi, o‘rtacha raqam zararli buyurtmani yashiradi.

Begona jadval o‘rniga uchta taqqoslash qiling. Birinchisi — o‘zingizning o‘tgan davringiz ([benchmark nima](/blog/benchmark-nima/) maqolasida qanday yig‘ish yozilgan). Ikkinchisi — shu pulni bankka qo‘yganda olinadigan foiz: ROE undan past bo‘lsa, siz tekin tavakkal qilyapsiz. Uchinchisi — kredit foizi: ROA undan past bo‘lsa, yangi qarz foydani kamaytiradi.

### Egasining maoshini qo‘shing

Yuqoridagi sexda egasi o‘ziga maosh yozmagan. Shu ishni yollangan direktor oyiga 6 mln so‘mga qilsa, yiliga 72 mln bo‘ladi. 96 − 72 = 24 mln, ROE esa 24 ÷ 400 = **6%** (soliqlarsiz, soddalashtirilgan hisob). 24% ko‘ringan natijaning asosiy qismi kapital daromadi emas, egasining mehnati ekan.

## Foizga aldanmang: uchta mahsulot misoli

Rentabelligi eng yuqori mahsulot eng ko‘p pul olib keladigani bo‘lishi shart emas. Shartli misol, qandolat sexi:

| Mahsulot | Narx | To‘liq xarajat | Foyda, 1 dona | Rentabellik | Oyiga, dona | Oylik foyda |
|---|---|---|---|---|---|---|
| Pechenye, quti | 60 000 | 42 000 | 18 000 | **42,9%** | 50 | 0,9 mln |
| Tort | 200 000 | 160 000 | 40 000 | **25%** | 100 | 4 mln |
| Non | 4 000 | 3 400 | 600 | **17,6%** | 12 000 | **7,2 mln** |

Foiz bo‘yicha qaror qilsangiz, nonni to‘xtatasiz va oylik 12,1 mln foydaning 7,2 mlnini yo‘qotasiz. Qoida: assortimentdan chiqarishdan oldin foizni emas, foiz × hajmni ko‘ring. Reklamaga esa ko‘pincha yuqori foizli mahsulot qo‘yiladi: undan mijoz narxini qoplash oson.

## Rentabellikni qanday oshirish mumkin

Eng tez richag odatda narx, eng qimmat xato esa chegirma. O‘sha mebel sexida bitta narsani o‘zgartirib ko‘ramiz, qolgani joyida (mln so‘m):

| O‘zgarish | Tushum | Operatsion foyda | Rentabellik |
|---|---|---|---|
| Hozir | 1 200 | 150 | 12,5% |
| Narx +3%, hajm o‘zgarmadi | 1 236 | 186 | 15% |
| Tannarx −5% | 1 200 | 189 | 15,8% |
| Operatsion xarajat −10% | 1 200 | 177 | 14,8% |
| Sotuv hajmi +10% | 1 320 | 192 | 14,5% |
| Hammaga 5% chegirma, hajm o‘zgarmadi | 1 140 | 90 | **7,9%** |

Jadvaldan uch xulosa chiqadi.

1. Narxni 3% oshirish xarajatni 10% qisqartirishdan ko‘proq foyda beradi va hech kimni bo‘shatish shart emas.
2. 5% chegirma foydaning 40%ini oladi: 150 dan 90 ga. Chegirma berishdan oldin [marja va ustama](/blog/marja-va-ustama/) jadvaliga qarang.
3. Hajm +10% ham yaxshi natija beradi, lekin faqat ijara va maosh o‘smasa. Yangi xodim kerak bo‘lsa, [zararsizlik nuqtasi](/blog/zararsizlik-nuqtasi/) ham suriladi.

Aktivlarni unutmang: zaxirani 220 dan 160 mln ga tushirsangiz, foyda o‘zgarmasa ham ROA 96 ÷ 540 = 17,8% bo‘ladi va kassaga 60 mln qaytadi.

### Narx oshsa, qancha mijozni yo‘qotish mumkin

Narxni oshirishdan qo‘rqsangiz, chegarani hisoblang. Sexda doimiy xarajat 270 mln, hozirgi yalpi foyda 420 mln. Narx 3% oshsa, o‘sha hajmda yalpi foyda 456 mln bo‘ladi. Demak, 420 ÷ 456 = 92,1%: hajm **7,9%**gacha kamaysa ham, foyda hozirgidan past tushmaydi. Yuz mijozdan yettitasi ketsa ham yutasiz.

Chegirmada hisob teskari. 5% chegirmadan keyin o‘sha hajmda yalpi foyda 360 mln qoladi, 420 ÷ 360 = 1,167. Foydani shunchaki joyida saqlash uchun hajm **16,7%** oshishi kerak. Aksiyani boshlashdan oldin o‘zingizdan so‘rang: sex shuncha ko‘p buyurtmani ulgurtira oladimi?

## Hisoblashda ko‘p uchraydigan xatolar

- **Tushum o‘rniga kassaga tushgan pulni olish.** Oldindan to‘lov hali tushum emas, nasiyaga sotilgan tovar esa allaqachon tushum.
- **Amortizatsiyani unutish.** Dastgoh eskiradi; u hisobga kirmasa, rentabellik sun’iy yuqori chiqadi.
- **Egasining shaxsiy xarajatini biznesga yozish.** Uydagi remont sex rentabelligini pasaytiradi va qaror noto‘g‘ri bo‘ladi.
- **Bitta yaxshi oyga qarab xulosa qilish.** Kamida uch oyni yonma-yon qo‘ying.
- **QQSli va QQSsiz summalarni aralashtirish.** QQS to‘lovchisi bo‘lsangiz, tushumni ham, xarajatni ham soliqsiz oling.

## Rentabellik, marja, ustama va ROI farqi

| Tushuncha | Bo‘linuvchi | Bo‘luvchi | 100%dan oshadimi |
|---|---|---|---|
| Marja | narx − tannarx | narx | Yo‘q |
| Ustama | narx − tannarx | tannarx | Ha |
| Mahsulot rentabelligi | foyda | to‘liq xarajat | Ha |
| Sotuv rentabelligi | sof foyda | tushum | Odatda yo‘q |
| ROI | foyda | kiritilgan sarmoya | Ha |

Mahsulot rentabelligi ustamaga o‘xshaydi, lekin undan qat’iyroq: ijara, maosh va reklama ham hisobga kirgan.

## Savol-javob

### Rentabellik bilan foydaning farqi nima?

Foyda — summa, rentabellik — samara. 50 mln so‘m foyda 200 mln kapital bilan olinsa 25%, 2 mlrd bilan olinsa 2,5%. Summa bir xil, biznes esa ikki xil.

### Rentabellik manfiy chiqsa nima qilish kerak?

Avval qaysi qatordan minus boshlanganini toping. Yalpi marja manfiy bo‘lsa, ko‘proq sotish zararni oshiradi: narx yoki [tannarx](/blog/tannarx-hisoblash/)ni o‘zgartiring. Yalpi marja musbat, operatsion manfiy bo‘lsa, hajm yetmayapti yoki doimiy xarajat ortiqcha.

### Rentabellikni qanchada bir hisoblash kerak?

Sotuv va mahsulot rentabelligini har oy, ROA va ROE’ni har chorak yoki yilda bir marta. Mavsumiy biznesda oyni o‘tgan oy bilan emas, o‘tgan yilning shu oyi bilan solishtiring.

### Reklama xarajati qayerga kiradi?

Operatsion xarajatga. Shuning uchun reklama kuchaygan oyda operatsion rentabellik tushishi mumkin, bu hali zarar degani emas: mijozlar keyingi oylarda ham xarid qiladi. Reklamaning o‘z qaytimini alohida [ROMI](/blog/romi-hisoblash/) bilan o‘lchang.

## Xulosa

Rentabellik — foyda ÷ baza. Oyiga bir marta olti katakni to‘ldiring, o‘z o‘tgan davringiz va pul narxi bilan solishtiring, qaror qilishdan oldin foizni hajmga ko‘paytiring. Reklama xarajati rentabellikni pasaytiryaptimi yoki oshiryaptimi, aniq bilmasangiz, Level Marketing bepul auditda raqamlaringizni birga ko‘rib chiqadi.

## Shu mavzuda yana

- [Marja va ustama: farqi, formulalar va hisoblash jadvali](/blog/marja-va-ustama/)
- [Zararsizlik nuqtasi: dona va so‘mda hisoblash, reklama byudjeti](/blog/zararsizlik-nuqtasi/)
- [Foyda va zarar hisoboti (P&L): tadbirkor uchun qo‘llanma](/blog/foyda-va-zarar-hisoboti/)
