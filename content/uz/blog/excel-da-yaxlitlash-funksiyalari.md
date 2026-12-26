---
title: Excel da yaxlitlash funksiyalari: ROUND va boshqalar
description: Excel da yaxlitlash funksiyalari: ROUND, ROUNDUP, ROUNDDOWN, MROUND va CEILING sintaksisi, so‘mdagi narx misoli va tez-tez uchraydigan xatolar.
date: 2026-12-27
slug: excel-da-yaxlitlash-funksiyalari
type: article
tags: excel, yaxlitlash, round, narx
key: excel-da-yaxlitlash-funksiyalari
rubric: biznes
cohort: biz3
---

Excel da yaxlitlashning asosiy funksiyasi — ROUND(son; xona): u sonni tanlangan xonagacha oddiy qoida bo‘yicha yaxlitlaydi. Faqat yuqoriga ROUNDUP, faqat pastga ROUNDDOWN, berilgan karralikka esa MROUND, CEILING va FLOOR ishlatiladi. So‘mda minglikkacha yaxlitlash: =ROUND(A2;-3).

## Qaysi funksiya nima qiladi

Barchasini bitta son — A2 = 1 247 600 so‘m — misolida solishtiring (inglizcha mintaqa sozlamasida ; o‘rniga vergul yoziladi).

| Formula | Natija | Qoida |
|---|---|---|
| =ROUND(A2;-3) | 1 248 000 | Oddiy yaxlitlash |
| =ROUNDUP(A2;-3) | 1 248 000 | Noldan uzoqqa |
| =ROUNDDOWN(A2;-3) | 1 247 000 | Nol tomonga |
| =MROUND(A2;5000) | 1 250 000 | Eng yaqin karrali |
| =CEILING(A2;10000) | 1 250 000 | Yuqori karrali |
| =FLOOR(A2;10000) | 1 240 000 | Quyi karrali |

## ROUND: xona soni qanday o‘qiladi

Ikkinchi argument musbat bo‘lsa, kasr xonalari qoldiriladi; nol — butun son; manfiy bo‘lsa, butun qism yaxlitlanadi ([Microsoft: ROUND](https://support.microsoft.com/en-us/excel/functions/round-function)).

- `=ROUND(2,7182;2)` → 2,72
- `=ROUND(A2;0)` → butun so‘m
- `=ROUND(A2;-2)` → yuzlikkacha: 1 247 600
- `=ROUND(A2;-6)` → millionlikkacha: 1 000 000

[ROUNDUP](https://support.microsoft.com/en-us/excel/functions/roundup-function) va [ROUNDDOWN](https://support.microsoft.com/en-us/excel/functions/rounddown-function) sintaksisi bir xil, faqat yo‘nalishi qat’iy.

## Butun qism: INT va TRUNC farqi

Musbat sonlarda ikkalasi bir xil natija beradi. Manfiyda farq chiqadi: =INT(-2,5) → -3 (kichik butun son tomonga), =TRUNC(-2,5) → -2 (kasr shunchaki kesiladi). Qaytarish yoki qarz hisobida shuni unutmang.

## Ko‘rinishni yaxlitlash bilan qiymatni yaxlitlash farqi

Format Cells orqali kasr xonalarini yashirsangiz, katakda qiymat o‘zgarmaydi. Uchta 0,4 «0» bo‘lib ko‘rinadi, jami esa 1,2 — «1» chiqadi, va jadval «noto‘g‘ri qo‘shayotgandek» tuyuladi. Hisob-kitobda yaxlitlangan qiymat kerak bo‘lsa, formulaning o‘zida ROUND qiling. Qaysi bosqichda yaxlitlashni (har qatordami yoki faqat jamidami) buxgalter bilan oldindan kelishing va barcha hujjatda bir xil qo‘llang.

## Level Marketing tajribasi: hisobotdagi raqam qanchalik aniq bo‘lishi kerak

Level Marketing — Toshkentdagi marketing agentligi; Meta reklama kabinetlarida 600 ming dollardan ortiq byudjet boshqarganmiz. Reklama hisobotida yaxlitlash kichik narsa emas: bitta ariza narxi ko‘pincha bir dollardan past, va noto‘g‘ri yaxlitlash taqqoslashni buzadi.

Misol: kabinetlarimiz bo‘yicha elektronika va asbob do‘konlarida lid formasidagi lid o‘rtacha 0,39 dollar, tibbiyotda 0,49 dollar. Butun dollarga yaxlitlansa, ikkalasi ham «0» bo‘lib qoladi. Shuning uchun lid narxini ikki kasr xonada, umumiy sarfni esa butun dollar yoki minglik so‘mda ko‘rsatishni maslahat beramiz.

Yana bir qoida: lid narxini yaxlitlangan sarfdan emas, asl sarf va arizalar sonidan hisoblang, eng oxirida yaxlitlang. Hisobotingizdagi ko‘rsatkichlar qanday hisoblanayotganini tekshirish uchun [bepul auditga yoziling](/ariza/).

Shunda egasi nishalar va davrlarni buzilishsiz solishtiradi, qarorni esa aniq raqamga tayanib qabul qiladi.

## Amaliy vazifa: chakana narx belgilash

Shartli misol: B2 — tannarx, ustama 35%. Narx 500 so‘mga karrali va har doim yuqoriga bo‘lsin:

| Tannarx | Formula | Natija |
|---|---|---|
| 18 700 | =CEILING(B2*1,35;500) | 25 500 |
| 42 000 | =CEILING(B3*1,35;500) | 57 000 |
| 9 300 | =CEILING(B4*1,35;500) | 13 000 |

Tekshiruv: 18 700 × 1,35 = 25 245, keyingi 500 lik karrali — 25 500. «…900» bilan tugaydigan narx kerak bo‘lsa: =CEILING(B2*1,35;1000)-100. Ustama va marja farqini [marja va ustama](/blog/marja-va-ustama/) maqolasida ko‘ring.

Qadoqlab sotishda ham shu mantiq: 100 dona kerak, qutida 24 dona — =ROUNDUP(100/24;0) → 5 quti.

## Ko‘p uchraydigan xatolar

- Ustunni faqat formatlab, yaxlitladim deb o‘ylash.
- MROUND’ga son va karralikni turli ishorada berish — #NUM! chiqadi.
- Jamini yaxlitlangan qatorlardan emas, asl qiymatlardan qo‘shib, hujjatda tiyin farqi olish.
- Foizni 35 deb yozib, 35% (0,35) o‘rniga ishlatish.
- Sonni TEXT bilan formatlab, keyin u bilan hisoblashga urinish: bu endi matn.

Valyutadan so‘mga o‘tkazishda ham yaxlitlash kerak bo‘ladi: [kurs bo‘yicha qayta hisoblash](/blog/excel-da-valyuta-kursi-bilan-qayta-hisoblash/) maqolasida misol bor.

## Narx ko‘rsatish uchun chegirma misoli

Chegirmadan keyin «yumaloq» narx chiqarish kerak bo‘lsa, avval chegirmani hisoblab, so‘ng yaxlitlang. B2 = 189 000, chegirma 15%:

| Qadam | Formula | Natija |
|---|---|---|
| Chegirmali narx | =B2*(1-15%) | 160 650 |
| Minglikka pastga | =FLOOR(C2;1000) | 160 000 |
| Eng yaqin 500 ga | =MROUND(C2;500) | 160 500 |
| Haqiqiy chegirma | =1-D2/B2 | ≈15,3% |

Pastga yaxlitlasangiz, mijoz uchun foyda, sizning marjangiz esa biroz kamayadi. Shuning uchun haqiqiy chegirma ustunini qo‘shib, e’londa yozilgan foiz bilan solishtiring.

## Bo‘lib to‘lashda qoldiqni yo‘qotmaslik

1 000 000 so‘mni uchga bo‘lsangiz, 333 333,33 chiqadi va uchta yaxlitlangan to‘lov jami 999 999 bo‘ladi. To‘g‘ri usul: birinchi ikki to‘lovni =ROUND($A$1/3;0) bilan, oxirgisini esa =$A$1-SUM(B1:B2) bilan hisoblang. Shunda oxirgi to‘lov farqni o‘zi yopadi va jadval shartnomadagi summaga aniq teng chiqadi.

## Katta sonlarni qisqa ko‘rsatish

Hisobotda «143 402 817» o‘qishga og‘ir. Qiymatni o‘zgartirmasdan millionlarda ko‘rsatish uchun Format Cells → Custom ga format yozing: ingliz sozlamasida `#,##0.0,," mln"`. Oxiridagi ikki vergul — mingliklar ajratgichi; mingliklar probel bilan ajratiladigan sozlamada ular o‘rniga ikkita probel qo‘yiladi: `# ##0,0  " mln"`. Katakda 143,4 mln ko‘rinadi, hisob esa to‘liq son bilan ketadi. Diagramma o‘qlarida ham shu format qulay.

Valyutadagi summalarni yaxlitlashda ham avval ko‘paytirib, keyin bir marta ROUND qo‘llang: ikki marta yaxlitlash farqni kattalashtiradi.

## Savol-javob

### ROUND qanday «0,5» ni yaxlitlaydi?

Noldan uzoqqa: 2,5 → 3, -2,5 → -3.

### Butun ustunni bir yo‘la yaxlitlash mumkinmi?

Yonidagi ustunga formulani yozib, pastga torting. Keyin Paste Special → Values bilan natijani qiymatga aylantirishingiz mumkin.

### Vaqtni 15 daqiqaga qanday yaxlitlayman?

=MROUND(A2;"0:15") eng yaqin chorak soatni beradi.

### Qaysi biri yaxshi: MROUND yoki CEILING?

MROUND eng yaqiniga, CEILING faqat yuqoriga. Narx tannarxdan pastga tushmasligi kerak bo‘lsa, CEILING xavfsizroq.

## Xulosa

Oddiy hisobda ROUND, kafolatli yo‘nalish uchun ROUNDUP va ROUNDDOWN, narx qadami uchun MROUND, CEILING, FLOOR. Yaxlitlashni eng oxirgi bosqichda qiling.

## Shu mavzuda yana

- [Excel da QQS ajratish va qo‘shish formulasi](/blog/excel-da-qqs-ajratish-va-qoshish-formulasi/)
- [Excel da valyuta kursi bilan qayta hisoblash: formulalar](/blog/excel-da-valyuta-kursi-bilan-qayta-hisoblash/)
- [Excel da raqamni so‘z bilan yozish: tayyor VBA funksiya](/blog/excel-da-raqamni-soz-bilan-yozish/)
