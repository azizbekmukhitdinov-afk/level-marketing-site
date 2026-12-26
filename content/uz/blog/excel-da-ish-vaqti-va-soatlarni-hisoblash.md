---
title: Excel da ish vaqti va soatlarni hisoblash: formulalar
description: Excel da ish vaqti va soatlarni hisoblash: kelish-ketish, tushlik, tungi smena, 24 soatdan ortiq jami va soatbay ish haqi formulalari, misol.
date: 2026-12-27
slug: excel-da-ish-vaqti-va-soatlarni-hisoblash
type: article
tags: excel, ish vaqti, tabel, soatlar
key: excel-da-ish-vaqti-va-soatlarni-hisoblash
rubric: biznes
cohort: biz3
---

Excel da ish vaqtini hisoblash uchun ketish vaqtidan kelish vaqtini ayiring: =C2-B2. Tushlik bo‘lsa, uni ham ayiring: =C2-B2-D2. Jami soat 24 dan oshsa, katak formatini [h]:mm qiling, ish haqi uchun esa vaqtni 24 ga ko‘paytirib o‘nlik soatga aylantiring.

## Asosiy formulalar

Vaqtni 09:00 ko‘rinishida kiriting. Shartli haftalik jadval (A1:E4):

| Xodim | Keldi | Ketdi | Tushlik | Ishlagan |
|---|---|---|---|---|
| Aziza | 09:00 | 18:00 | 1:00 | =C2-B2-D2 → 8:00 |
| Bekzod | 08:45 | 17:15 | 0:45 | =C3-B3-D3 → 7:45 |
| Sanjar | 22:00 | 06:00 | 0:30 | =MOD(C4-B4;1)-D4 → 7:30 |

Excel vaqtni kunning ulushi sifatida saqlaydi: 12:00 = 0,5. Shuning uchun ayirish to‘g‘ri ishlaydi ([Microsoft: ikki vaqt farqi](https://support.microsoft.com/en-us/excel/calculate-the-difference-between-two-times-in-excel)). Ingliz mintaqa sozlamasida ; o‘rniga vergul.

## Tungi smena va manfiy vaqt

Smena yarim tundan o‘tsa, 06:00 − 22:00 manfiy chiqadi va katak ##### bilan to‘ladi. =MOD(C2-B2;1) bu holatni hal qiladi: natija doim 0 va 24 soat oralig‘ida. Bir sutkadan uzun smena uchun sana va vaqtni birga kiriting: 26.12.2026 22:00.

## 24 soatdan ortiq jami

=SUM(E2:E31) natijasi oddiy h:mm formatida 24 ga bo‘linib «qoladi»: 170 soat 2:00 bo‘lib ko‘rinadi. Format Cells → Custom maydoniga `[h]:mm` yozing. Kvadrat qavs soatlarni cheklamasdan ko‘rsatadi.

## Soatbay ish haqi

O‘nlik soat: =E2*24. 7:45 → 7,75. Stavka F1 da bo‘lsa, kunlik haq =E2*24*$F$1. Shartli misol: soatiga 30 000 so‘m, oyda 168 soat → 5 040 000 so‘m.

Kechikishni hisoblash: =MAX(0;B2-TIME(9;0;0)). Qo‘shimcha ish: =MAX(0;E2-TIME(8;0;0)). Qo‘shimcha va tungi vaqt uchun to‘lov koeffitsiyenti qonun bilan belgilanadi — amaldagi Mehnat kodeksini [lex.uz](https://lex.uz) dan va buxgalterdan tekshiring, formulaga taxminiy koeffitsiyent yozmang.

## Level Marketing tajribasi: vaqt jadvalidan javob tezligiga

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz; jamoamizda 25 dan ortiq mutaxassis bor. Vaqt formulasi faqat tabel uchun emas. Reklama arizasi qachon kelgani va qachon qo‘ng‘iroq qilinganini yozsangiz, =D2-C2 bilan javob vaqtini chiqarasiz. Bizning me’yorimiz — 30 daqiqa ichida javob.

Kechikish pul turadi: reklama kabinetlarimiz bo‘yicha ko‘chmas mulk va qurilishda lid formasidagi bitta lid o‘rtacha 2,02 dollar, butun mamlakat bo‘yicha 1,29. Sovib qolgan ariza shu pulni behuda qiladi. Jadvalda ish vaqtidan tashqari kelgan arizalarni alohida belgilang va ertalab birinchi bo‘lib ularga qaytishni maslahat beramiz.

Arizaga javob tartibingizni ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Buning uchun ikkita qo‘shimcha ustun kifoya.

Natijani haftada bir marta jamoa bilan ko‘rib chiqsangiz, kechikishlar qaysi soatlarda ko‘payishi ma’lum bo‘ladi.

## Smena bo‘yicha jamlama

Har bir xodimning oylik soati uchun: =SUMIFS(E:E;A:A;"Aziza"). Ishlagan kunlar soni: =COUNTIFS(A:A;"Aziza";E:E;">0"). O‘rtacha smena: =AVERAGEIFS(E:E;A:A;"Aziza"). Natijaga [h]:mm formatini bering. Xodimlar bo‘yicha jamlamani alohida varaqda tuzsangiz, ma’lumot varag‘i o‘zgarmaydi.

## Xatolar va tekshiruv

| Belgi | Sabab | Yechim |
|---|---|---|
| ##### | Manfiy vaqt yoki tor ustun | MOD yoki ustunni kengaytirish |
| #VALUE! | Vaqt matn holida (9.00) | 09:00 formatida qayta kiritish |
| Jami juda kichik | h:mm formati | [h]:mm |
| Haq 24 barobar kam | ×24 unutilgan | =E2*24*stavka |

Rasmiy hisobot tartibi uchun [ish vaqti tabeli](/blog/ish-vaqti-tabeli-nima/) maqolasini ham ko‘ring.

## Oylik tabel: tayyor tuzilma

Bitta «Yozuvlar» varag‘i va bitta «Jamlanma» yetadi. Yozuvlar ustunlari: A — xodim, B — sana, C — keldi, D — ketdi, E — tushlik, F — ishlangan (=IF(OR(C2="";D2="");"";MOD(D2-C2;1)-E2)). Shunda ketish yozilmagan qatorlar xato ko‘rsatmaydi.

| Xodim | Kunlar | Soat | Kechikishlar |
|---|---|---|---|
| Aziza | =COUNTIFS(Yozuvlar!A:A;A2;Yozuvlar!F:F;">0") | =SUMIFS(Yozuvlar!F:F;Yozuvlar!A:A;A2)*24 | =COUNTIFS(Yozuvlar!A:A;A2;Yozuvlar!C:C;">"&TIME(9;5;0)) |

Soat ustunida ×24 qilingani uchun natija o‘nlik son, uni oddiy Number formatida ko‘rsating. 5 daqiqalik chegara shartli: korxonangiz qoidasini yozing.

## Tushlik avtomatik ayirilsin

Tushlik har doim bir xil emasligi uchun shart qo‘yish mumkin: =IF(MOD(D2-C2;1)>TIME(6;0;0);TIME(1;0;0);0) — olti soatdan uzun smenada bir soat ayiriladi. Qoidani ichki tartib hujjati bilan moslang.

## Google Sheets va telefon

Xodimlar vaqtni telefondan umumiy jadvalga o‘zlari yozsa, tasdiqlovchi ustun qo‘shing: menejer kun oxirida tekshiradi. Aniq nazorat kerak bo‘lsa, maxsus davomat tizimi yaxshiroq: qo‘lda to‘ldiriladigan jadval xatoga va tuzatishga ochiq.

## Xodim bilan bahsni kamaytirish

Hisoblash qoidalarini oldindan yozib bering: tushlik qancha, kechikish necha daqiqadan boshlanadi, yaxlitlash qanday, qo‘shimcha ish kim ruxsati bilan hisoblanadi. Oy oxirida har bir xodimga o‘z qatorlarini ko‘rsating va e’tirozlarni to‘lovdan oldin qabul qiling. Tuzatish kiritilsa, asl qiymatni o‘chirmang: alohida «Tuzatish» ustuniga sababi bilan yozing. Shunda keyinchalik har bir raqamni tushuntirib bera olasiz.

Jadvalni ishga tushirishdan oldin ikki-uch kunlik sinov ma’lumot bilan tekshiring: tungi smena, ketish yozilmagan qator va 24 soatdan ortiq jami to‘g‘ri chiqishi kerak.

Keyin hisoblash ustunlarini himoyalab qo‘ying, xodim faqat vaqtni kirita olsin.

Qoidalar o‘zgarsa, sanasi bilan yozib qo‘ying.

Soatlar asosida to‘lov hisoblansa, [ish haqini hisoblash](/blog/ish-haqini-hisoblash/) tartibini ham ko‘ring.

## Savol-javob

### Daqiqalarni 15 ga yaxlitlasam bo‘ladimi?

=MROUND(E2;"0:15") eng yaqin chorakka keltiradi. Yaxlitlash qoidasi xodimlarga oldindan ma’lum bo‘lishi kerak.

### Vaqtni qo‘lda tez kiritish yo‘li bormi?

Ctrl+Shift+; hozirgi vaqtni yozadi va u o‘zgarmaydi. =NOW() esa doim yangilanadi, tabel uchun yaramaydi.

### Dam olish kunlarini qanday ajrataman?

Sana ustunida =WEEKDAY(A2;2) 6 yoki 7 bo‘lsa, dam olish kuni.

### Google Sheets’da shu formulalar ishlaydimi?

Ha, ayirish, MOD va [h]:mm u yerda ham ishlaydi.

## Xulosa

Ketish minus kelish minus tushlik; tungi smenaga MOD; jamiga [h]:mm; pulga ×24. Qo‘shimcha haq qoidasini qonundan tekshiring.

## Shu mavzuda yana

- [Ish vaqti tabeli nima: to‘ldirish namunasi va qoidalar](/blog/ish-vaqti-tabeli-nima/)
- [Ish haqini hisoblash: formula, soliq va so‘mda misol](/blog/ish-haqini-hisoblash/)
- [Excel da shaxsiy xarajatlar hisobi: tayyor jadval](/blog/excel-da-shaxsiy-xarajatlar-hisobi/)
