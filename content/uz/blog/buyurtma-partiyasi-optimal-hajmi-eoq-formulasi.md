---
title: EOQ formulasi: buyurtma partiyasining optimal hajmi
description: EOQ formulasi: buyurtma partiyasining optimal hajmini hisoblash, so‘mda ishlangan misol, qayta buyurtma nuqtasi va tipik xatolar.
date: 2026-12-27
slug: buyurtma-partiyasi-optimal-hajmi-eoq-formulasi
type: article
tags: EOQ, buyurtma hajmi, zaxira, logistika formulasi
key: buyurtma-partiyasi-optimal-hajmi-eoq-formulasi
rubric: sotuv
cohort: biz3
---

EOQ (economic order quantity) — buyurtma berish va tovarni saqlash xarajatlari yig‘indisi eng kam bo‘ladigan partiya hajmi. Formulasi: EOQ = √(2 × D × S / H), bu yerda D — yillik talab, S — bitta buyurtma xarajati, H — bir dona tovarni bir yil saqlash xarajati.

## EOQ formulasidagi belgilar

| Belgi | Nima | Birlik |
|---|---|---|
| D | Yillik talab | dona |
| S | Bitta buyurtmani rasmiylashtirish va yetkazish xarajati (partiya hajmiga bog‘liq bo‘lmagan qismi) | so‘m |
| H | Bir donani bir yil saqlash | so‘m |

H ni odatda dona narxining foizi sifatida olishadi: omborga ijara, sug‘urta, shikastlanish va tovarda qotib qolgan pul narxi. Barcha qiymatlar bitta davr va bitta birlikda bo‘lishi shart.

## So‘mda misol

Shartli misol: yillik talab 2 400 dona, bitta buyurtma xarajati 150 000 so‘m, dona narxi 40 000 so‘m, saqlash xarajati narxning 20 %, ya’ni H = 8 000 so‘m.

1. 2 × 2 400 × 150 000 = 720 000 000.
2. 720 000 000 / 8 000 = 90 000.
3. √90 000 = 300 dona.

Demak, har safar 300 dona buyurtma qilinadi: yiliga 2 400 / 300 = 8 marta.

## Nima uchun aynan 300

Turli partiyalar uchun yillik xarajatni solishtiring. Buyurtma xarajati = D / Q × S, saqlash xarajati = Q / 2 × H.

| Partiya Q | Buyurtma, so‘m | Saqlash, so‘m | Jami, so‘m |
|---|---|---|---|
| 100 | 3 600 000 | 400 000 | 4 000 000 |
| 200 | 1 800 000 | 800 000 | 2 600 000 |
| 300 | 1 200 000 | 1 200 000 | 2 400 000 |
| 400 | 900 000 | 1 600 000 | 2 500 000 |
| 600 | 600 000 | 2 400 000 | 3 000 000 |

Eng kam summa 300 donada, va ikki xarajat tenglashadi. Atrofda egri chiziq yassi: 400 dona bor-yo‘g‘i 100 000 so‘m qimmat, shuning uchun qutiga yoki transportga mos qiymatga yaxlitlash mumkin.

## Qayta buyurtma nuqtasi

EOQ «qancha» savoliga javob beradi, «qachon»ga esa qayta buyurtma nuqtasi: kunlik talab × yetkazish kuni + xavfsizlik zaxirasi. Yiliga 300 ish kuni bo‘lsa, kuniga 8 dona; yetkazish 20 kun, zaxira 50 dona bo‘lsa: 8 × 20 + 50 = 210 dona. Qoldiq 210 ga tushganda 300 dona buyurtma qiling. Zaxirani hisoblash [Xavfsizlik zaxirasi nima: formulasi va hisoblash](/blog/xavfsizlik-zaxirasi-nima/) maqolasida.

## Miqdor chegirmasi bo‘lsa

Yetkazib beruvchi 600 dona va undan ortiqqa 3 % chegirma bersa, umumiy yillik xarajatni qayta hisoblang. Yillik xarid 2 400 × 40 000 = 96 000 000 so‘m, chegirma 2 880 000 so‘m tejaydi. Narx 38 800 bo‘lganda H = 7 760; 600 donada saqlash 2 328 000, buyurtma 600 000, jami 2 928 000. EOQ variantidan 528 000 so‘m qimmat, lekin chegirma bilan sof foyda 2 880 000 − 528 000 = 2 352 000 so‘m. Demak chegirma foydali — agar pul va ombor yetsa.

## Level Marketing tajribasi: talab raqamini qayerdan olish

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 600 000 dollardan ortiq reklama budjetini boshqarganmiz. Reklama kabinetlarimiz bo‘yicha elektronika va asbob do‘konlarida o‘rtacha lid narxi 0,39 dollar, muddatli to‘lov bilan 0,16–0,47 dollar oralig‘ida. Bu ariza narxi, sotuv emas.

EOQdagi D o‘tgan yil sotuvidan olinadi, lekin reklama boshlasangiz talab o‘zgaradi. Maslahatimiz: aksiya yoki yangi kampaniyadan oldin formulani eski D bilan emas, rejalangan sotuv bilan qayta hisoblang va birinchi partiyani ehtiyotkor oling. Bizning 6 bosqichli jarayonimizda reja va fakt solishtiriladi — xuddi shu odat ombor hisobiga ham foydali. Keys sifatida [iComfort keysi](/blog/keys-icomfort/) bilan tanishing. Reklama va zaxira rejasini birga ko‘rish uchun [bepul auditga yoziling](/ariza/).

## Model taxminlari va xatolar

EOQ talab bir tekis, yetkazish muddati barqaror va narx o‘zgarmas deb oladi. Mavsumiy tovarda yil o‘rniga mavsum bo‘yicha hisoblang. Tipik xatolar: oylik talabni yillik saqlash xarajati bilan qo‘shish; S ga tovar narxini kiritish; H ga qotgan pulni qo‘shmaslik; yaroqlilik muddatini unutish; yetkazib beruvchi minimal partiyasini hisobga olmaslik. Natija muddatdan uzoq turadigan tovar bersa, muddatga moslab kamaytiring.

Google Sheets’da: A2 = D, B2 = S, C2 = H bo‘lsa, `=SQRT(2*A2*B2/C2)`. Aylanmani kuzatish uchun [Tovar aylanmasini hisoblash: formula va so‘mda misol](/blog/tovar-aylanmasini-hisoblash/) sahifasini o‘qing.

## S va H ni o‘z biznesingizda qanday topish

Formula oson, qiyini — to‘g‘ri kiritma. S ni topish uchun oxirgi bir nechta buyurtmani oling va har biriga ketgan qat’iy xarajatlarni yig‘ing: menejer sarflagan soat, hujjat va to‘lov xizmati, transportning partiya hajmiga qaramaydigan qismi, qabulda ishlagan xodim vaqti. Tovar narxi va donaga qarab o‘sadigan yetkazish puli S ga kirmaydi.

H uchun bir yillik saqlash xarajatlarini hisoblang: ombor ijarasining shu tovarga to‘g‘ri keladigan ulushi, sug‘urta, shikastlanish va eskirish, tovarga bog‘langan pulning muqobil narxi. So‘ng o‘rtacha zaxira qiymatiga bo‘ling — chiqqan foiz H ning stavkasi. Aniq raqam bo‘lmasa, ikki-uch variant bilan hisoblang: EOQ ildiz ostida bo‘lgani uchun kichik xato natijani kuchli o‘zgartirmaydi.

Misol: S ikki barobar, ya’ni 300 000 so‘m bo‘lib qolsa, EOQ 300 dan taxminan 424 donaga chiqadi, ya’ni ikki barobar emas. H ikki barobar, 16 000 bo‘lsa, partiya taxminan 212 donaga tushadi. Shuning uchun avval yetarlicha yaqin baho bilan boshlash mumkin.

## Bir nechta tovar bo‘lsa

Har tovar uchun alohida EOQ hisoblanadi, lekin bitta yetkazib beruvchidan bir mashinada kelsa, buyurtma xarajati bo‘linadi. Bunda eng ko‘p aylanadigan 10–20 tovarni birinchi hisoblang, qolganini oddiy qoida bilan buyurtma qiling. Natijalarni jadvalga kiriting: tovar, D, S, H, EOQ, qayta buyurtma nuqtasi va oxirgi hisoblangan sana. Sana eskirsa, qayta ko‘rish vaqti kelgan bo‘ladi.

## Savol-javob

### EOQ kichik do‘konga kerakmi?
Bir xil tovarni muntazam buyurtma qilsangiz, ha. Kamdan-kam sotiladigan tovarda oddiy reja yetarli.

### Yetkazib beruvchi minimal partiyasi EOQdan katta bo‘lsa-chi?
Minimal partiyani oling va uning qo‘shimcha saqlash xarajatini hisoblang yoki boshqa yetkazib beruvchi qidiring.

### S ga nimalar kiradi?
Buyurtma rasmiylashtirish vaqti, yetkazishning qat’iy qismi, qabul qilish xarajati.

### Formula necha vaqtda qayta hisoblanadi?
Talab, narx yoki yetkazish xarajati sezilarli o‘zgarganda.

## Xulosa

EOQ buyurtma va saqlash xarajatini muvozanatlaydi. Uni qayta buyurtma nuqtasi va xavfsizlik zaxirasi bilan birga ishlating hamda natijani real qoldiq bilan tekshirib boring.

## Shu mavzuda yana

- [Xavfsizlik zaxirasi nima: formulasi va hisoblash](/blog/xavfsizlik-zaxirasi-nima/)
- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
- [Tovar aylanmasini hisoblash: formula va so‘mda misol](/blog/tovar-aylanmasini-hisoblash/)
