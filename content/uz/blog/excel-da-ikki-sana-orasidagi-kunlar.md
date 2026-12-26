---
title: Excel da ikki sana orasidagi kunlarni hisoblash
description: Ikki sana orasidagi kunlar, ish kunlari, oy va yillarni Excel va Google Sheets’da hisoblash: formulalar, misol jadvali va xatolar.
date: 2026-12-27
slug: excel-da-ikki-sana-orasidagi-kunlar
type: article
tags: excel, sana, ish kunlari, formulalar
key: excel-da-ikki-sana-orasidagi-kunlar
rubric: biznes
cohort: biz3
---

Ikki sana orasidagi kunlarni hisoblash uchun kechki sanadan oldingisini ayiring: `=B2-A2`. Excel sanalarni son sifatida saqlagani uchun natija kunlar soni bo‘ladi. Ish kunlari kerak bo‘lsa NETWORKDAYS.INTL, to‘liq oy yoki yil kerak bo‘lsa DATEDIF ishlatiladi. Natija sana bo‘lib ko‘rinsa, katak formatini “Umumiy”ga o‘zgartiring.

## Oddiy ayirish va bugungi kungacha hisob

| Savol | Formula | Misol natijasi |
|---|---|---|
| Ikki sana orasida necha kun | `=B2-A2` | 26 |
| Boshi va oxiri bilan birga | `=B2-A2+1` | 27 |
| Muddatga necha kun qoldi | `=B2-TODAY()` | har kuni o‘zgaradi |
| Necha kun o‘tdi | `=TODAY()-A2` | har kuni o‘zgaradi |

Misolda A2 = 01.12.2026, B2 = 27.12.2026. Ijara yoki xizmat kunlarini sanaganda birinchi kun ham hisobga kirsa, +1 qo‘shiladi — buni shartnomadan aniqlang.

## Ish kunlarini hisoblash

O‘zbekistonda ko‘p savdo jamoalari olti kun ishlaydi, shuning uchun faqat yakshanba dam olish kuni bo‘lgan hisob kerak:

`=NETWORKDAYS.INTL(A2;B2;11)`

11 — faqat yakshanba dam olish, 1 (yoki bo‘sh) — shanba va yakshanba. Bayramlarni alohida ro‘yxatga yozib, to‘rtinchi argumentga bering: `=NETWORKDAYS.INTL(A2;B2;11;$H$2:$H$10)`. Funksiya boshlanish va tugash kunlarini ham sanaydi. 01.12.2026–27.12.2026 oralig‘ida (bayramsiz) 23 ta ish kuni chiqadi. Argumentlar tavsifi [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/functions/networkdays-intl-function). Ajratgich ruscha sozlamada `;`, inglizchada `,`.

## Oy va yil bilan hisoblash: DATEDIF

`=DATEDIF(A2;B2;"m")` to‘liq oylar, `"y"` to‘liq yillar, `"d"` kunlar sonini beradi. Xodim stajini chiqarish: `=DATEDIF(A2;TODAY();"y")&" yil "&DATEDIF(A2;TODAY();"ym")&" oy"`. Microsoft bu funksiya eski fayllar uchun saqlanganini va ayrim holatlarda noto‘g‘ri hisoblashini ogohlantiradi, ayniqsa `"md"` birligi tavsiya etilmaydi ([DATEDIF sahifasi](https://support.microsoft.com/en-us/excel/functions/datedif-function)).

## Level Marketing tajribasi: kunlarni sanash rejaning bir qismi

Biz Toshkentdagi marketing agentlikmiz, Reels roliklarini 48 soatda tayyorlaymiz va ariza tushgach 30 daqiqa ichida javob berishni qoida qilganmiz. Bunday muddatlar jadvalda ko‘rinmasa, “tez” degan so‘z har kimda har xil tushuniladi.

Maslahatimiz: mijoz buyurtmasi uchun uchta sana ustuni oching — ariza, to‘lov, topshirish — va orasidagi ish kunlarini formula bilan chiqaring. Mijoz uzoq o‘ylaydigan sohalarda bu ayniqsa foydali: masalan, ko‘chmas mulk va qurilishda kabinetlarimiz bo‘yicha lid-forma arizasi o‘rtacha $2.02, lekin ariza bilan sotuv orasida ancha vaqt o‘tishi mumkin. Shuning uchun reklama xarajatini shu oyning savdosi bilan emas, o‘sha arizalardan kelgan savdo bilan solishtiring.

Jarayoningizni [bepul auditda](/ariza/) birga ko‘rib chiqamiz.

Yana bir odat: sanani har doim bitta ustunda, bitta ko‘rinishda saqlang va “ertaga”, “hafta oxiri” kabi so‘zlarni izoh ustuniga yozing. Shunda formulalar ishlayveradi.

Muddatlarni haftada bir marta jamoa bilan ko‘rib chiqing.

Sanalarni kim kiritishini aniq belgilang.

Hisobot sanasini doim yozing.

## Sanaga kun qo‘shish

Teskari vazifa ham ko‘p uchraydi: `=A2+14` ikki haftadan keyingi sanani, `=WORKDAY.INTL(A2;10;11)` esa yakshanbasiz o‘ninchi ish kunini beradi. Shartnoma to‘lovi grafigini shunday tuzish mumkin, keyin [shartli formatlash](/blog/excel-da-shartli-formatlash-qanday-qilinadi/) bilan muddati kelgan qatorlarni bo‘yang.

## Ko‘p uchraydigan xatolar

#VALUE! — sanalardan biri matn. `27/12/26` kabi yozuvni tizim tushunmasligi mumkin: sanani kompyuter formatida kiriting va chapga emas, o‘ngga yopishganini tekshiring. DATEDIF da boshlanish sanasi katta bo‘lsa #NUM! chiqadi. `########` ko‘rinishi manfiy sana yoki tor ustun belgisi.

## Arizadan sotuvgacha o‘rtacha muddat

Har bir qatorda ariza sanasi A da, to‘lov sanasi B da bo‘lsin. C2 ga `=IF(B2="";"";B2-A2)` yozib pastga torting, keyin o‘rtachani oling: `=AVERAGE(C2:C500)`.

| Mijoz | Ariza | To‘lov | Kun |
|---|---|---|---|
| A | 01.12.2026 | 04.12.2026 | 3 |
| B | 03.12.2026 | 17.12.2026 | 14 |
| C | 05.12.2026 | — | — |

Bu shartli misolda o‘rtacha 8,5 kun. Sotib olmaganlar o‘rtachaga kirmaydi, shuning uchun ularning sonini alohida kuzating. O‘rtachani bitta juda uzun kelishuv buzishi mumkin — `=MEDIAN(C2:C500)` ham qo‘shing.

## Muddatli to‘lov jadvali

Shartnoma 05.01.2027 dan boshlanib, to‘lov har oy bo‘lsa, birinchi sana A2 da, keyingilari `=EDATE(A2;1)`. EDATE oy uzunligi har xilligini o‘zi hisobga oladi, `=A2+30` esa sana asta-sekin siljib ketishiga olib keladi. Qolgan kunlarni yonidagi ustunda `=A2-TODAY()` bilan ko‘rsating.

## Sana matn bo‘lib kelsa

Boshqa tizimdan ko‘chirilgan sanalar ko‘pincha matn bo‘ladi. `=ISNUMBER(A2)` FALSE bersa, ustunni belgilab, Data → Text to Columns sehrgarida oxirgi qadamda “Date” formatini va kun-oy-yil tartibini tanlang. Shundan keyin formulalar hisoblay boshlaydi.

## Oyning oxirigacha qolgan kunlar va reja sur’ati

Savdo rejasini kuzatishda ikki raqam kerak: oyda nechta ish kuni bor va nechtasi qoldi. A1 da hisobot sanasi tursa:

- Oy oxiri: `=EOMONTH(A1;0)`
- Qolgan ish kunlari (yakshanbasiz): `=NETWORKDAYS.INTL(A1+1;EOMONTH(A1;0);11)`
- Oyning jami ish kunlari: `=NETWORKDAYS.INTL(EOMONTH(A1;-1)+1;EOMONTH(A1;0);11)`

Shartli misol: oylik reja 100 000 000 so‘m, hozirgacha 70 000 000 sotildi va 6 ish kuni qoldi. Kuniga kerak bo‘ladigan summa 30 000 000 / 6 = 5 000 000 so‘m. Shu raqamni jadval boshiga qo‘ysangiz, jamoa “oy oxirida ko‘ramiz” demaydi, bugungi vazifani biladi. Bayram kunlari bo‘lsa, ularni to‘rtinchi argumentdagi ro‘yxatga qo‘shing, aks holda sur’at past ko‘rsatiladi.

## Manfiy natijani to‘g‘ri ko‘rsatish

Muddat o‘tib ketganda `=B2-TODAY()` manfiy son beradi. Uni tushunarli qilish uchun `=IF(B2<TODAY();"Kechikdi: "&(TODAY()-B2)&" kun";B2-TODAY())` yozing. Jamoa minus belgisini emas, aniq so‘zni ko‘radi.

## Hisobot sanasi

TODAY o‘rniga alohida katakdagi hisobot sanasidan foydalansangiz, o‘tgan oy hisobotini keyin ochganda raqamlar o‘zgarib ketmaydi.

## Savol-javob

### Kunlarni haftaga qanday aylantiraman?

`=(B2-A2)/7`, to‘liq haftalar uchun `=INT((B2-A2)/7)`.

### Vaqt ham hisobga olinsa-chi?

Ayirma kasr son beradi; soatga aylantirish uchun 24 ga ko‘paytiring.

### Google Sheets’da ishlaydimi?

Ha, ayirish, DATEDIF va NETWORKDAYS.INTL mavjud.

### Yoshni qanday hisoblayman?

`=DATEDIF(tugilgan_sana;TODAY();"y")`.

## Xulosa

Kalendar kuni uchun ayirish, ish kuni uchun NETWORKDAYS.INTL — asosiy tanlov shu. Muddat va sotuv nazoratini tizimlashtirmoqchi bo‘lsangiz, [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [Excel da shartli formatlash: muddatlarni rang bilan](/blog/excel-da-shartli-formatlash-qanday-qilinadi/)
- [Excel da IF funksiyasi: shartli hisoblash va misollar](/blog/excel-da-if-funksiyasi-bilan-shartli-hisoblash/)
- [Xarajatlar jadvali namuna: ustunlar va formulalar](/blog/xarajatlar-jadvali-namuna/)
