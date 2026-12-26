---
title: Excel da IF funksiyasi: shartli hisoblash va misollar
description: IF funksiyasi sintaksisi, savdo bonusi va chegirma misollari, ichma-ich IF, AND va OR bilan birga ishlatish hamda ko‘p uchraydigan xatolar.
date: 2026-12-27
slug: excel-da-if-funksiyasi-bilan-shartli-hisoblash
type: article
tags: excel, if funksiyasi, formulalar, bonus hisobi
key: excel-da-if-funksiyasi-bilan-shartli-hisoblash
rubric: biznes
cohort: biz3
---

IF — bu shartni tekshirib, shart bajarilsa bir qiymatni, bajarilmasa boshqasini qaytaradigan Excel funksiyasi: `=IF(shart; rost_bo'lsa; yolg'on_bo'lsa)`. Masalan, `=IF(B2>=C2;"Reja bajarildi";"Bajarilmadi")`. Ruscha interfeysda funksiya nomi tarjima qilingan. Bonus, chegirma, to‘lov holati va ombor ogohlantirishi shu funksiya bilan hisoblanadi.

## IF sintaksisi

Funksiyada uch qism bor: tekshiriladigan shart, rost javob va yolg‘on javob.

| Qism | Nima yoziladi | Misol |
|---|---|---|
| logical_test | taqqoslash | `B2>=C2` |
| value_if_true | shart bajarilsa | `B2*3%` |
| value_if_false | bajarilmasa | `0` |

Taqqoslash belgilari: `=`, `>`, `<`, `>=`, `<=` va “teng emas” ma’nosidagi `<>`. Matn qo‘shtirnoq ichida yoziladi, son esa qo‘shtirnoqsiz. Rasmiy ta’rif [Microsoft yordam sahifasida](https://support.microsoft.com/en-us/excel/functions/if-function).

## IF misoli: sotuvchi bonusi

Shartli qoida: menejer rejani bajarsa, savdosidan 3% bonus oladi.

| Menejer (A) | Savdo, so‘m (B) | Reja, so‘m (C) | Bonus (D) |
|---|---|---|---|
| Aziza | 62 000 000 | 50 000 000 | 1 860 000 |
| Bekzod | 41 000 000 | 50 000 000 | 0 |
| Lola | 50 000 000 | 50 000 000 | 1 500 000 |

D2 formulasi: `=IF(B2>=C2;B2*3%;0)`. Pastga tortsangiz, qolgan qatorlar o‘zi hisoblanadi. Lola rejani aynan bajargan, shuning uchun `>` emas, `>=` yozildi. Argument ajratgichi kompyuter sozlamasiga bog‘liq: ruscha formatda `;`, inglizchada `,`.

## Ichma-ich IF va IFS: bir nechta daraja

Uch va undan ortiq daraja bo‘lsa, IF ichiga yana IF qo‘yiladi. Masalan, rejaning 100% idan yuqorisiga 3%, 80% idan yuqorisiga 1%, undan pastiga nol:

`=IF(B2>=C2;B2*3%;IF(B2>=C2*0,8;B2*1%;0))`

Ruscha formatda kasr vergul bilan yoziladi (0,8), inglizcha formatda nuqta bilan (0.8). Yangiroq versiyalarda IFS funksiyasi o‘qishga osonroq: `=IFS(B2>=C2;B2*3%;B2>=C2*0,8;B2*1%;TRUE;0)`. Shartlar qat’iyroqdan yumshoqroqqa qarab yoziladi, aks holda birinchi mos kelgani yuqori darajani “yutib” yuboradi.

## Level Marketing tajribasi: rag‘batni natijaga bog‘lash

Biz Toshkentdagi marketing agentlikmiz, mutaxassislarimiz bonusi mijoz hamkorlikni uzaytirishiga bog‘langan. Shuning uchun bonus shartini bir jumlada aytib bo‘ladigan qilib yozish muhimligini yaxshi tushunamiz: xodim formulani o‘qimasdan ham nima uchun pul olishini bilishi kerak.

Reklama hisobida ham IF foydali. Reklama kabinetlarimiz bo‘yicha ta’lim sohasida lid-forma arizasi o‘rtacha $1.59, Toshkentda $1.27, viloyatlarda $2.13 turadi. Bitta umumiy chegara qo‘yib “qimmat” yorlig‘ini yopishtirsangiz, viloyat kampaniyasi nohaq o‘chiriladi. Maslahatimiz: chegarani alohida katakka yozing va har bir hudud yoki soha uchun o‘zinikini bering, masalan `=IF(B2>C2;"Tekshirish";"Joyida")`.

Reklama ko‘rsatkichlaringizni birga ko‘rish uchun [bepul audit](/ariza/) so‘rang.

Maslahat: har bir shart yoniga katakda oddiy izoh yozing, masalan “rejaning 80% idan boshlab 1%”. Yangi xodim formulani emas, izohni o‘qiydi va savol kamayadi.

Shartni o‘zgartirsangiz, sanasini ham yozib qo‘ying.

Qoidani jamoaga yozma ravishda ham yuboring.

## AND va OR bilan bir nechta shart

Ikki shart birga bajarilishi kerak bo‘lsa AND, bittasi yetarli bo‘lsa OR ishlatiladi.

- `=IF(AND(B2>=C2;E2=0);B2*3%;0)` — reja bajarilgan va qaytarish yo‘q.
- `=IF(OR(B2="VIP";C2>5000000);"10% chegirma";"Chegirmasiz")` — mijoz VIP yoki chek katta.
- `=IF(A2="";"";B2*C2)` — qator bo‘sh bo‘lsa, nol o‘rniga bo‘sh qoladi.

Shart bo‘yicha yig‘indi kerak bo‘lsa, IF emas, [SUMIFS](/blog/excel-sumifs-bilan-shart-boyicha-summa-hisoblash/) ishlating; sanash uchun esa [COUNTIF](/blog/excel-countif-bilan-takrorlanishni-sanash/).

## Ko‘p uchraydigan xatolar

Matnni qo‘shtirnoqsiz yozsangiz, #NAME? chiqadi. Foizni `"3%"` deb qo‘shtirnoqqa olsangiz, u matnga aylanishi mumkin. Ichki IF lar soni ko‘paysa, qavslarni adashtirish osonlashadi: bunday holda darajalarni alohida jadvalga yozib, [VLOOKUP](/blog/excel-vlookup-funksiyasi-qanday-ishlatiladi/) ning taxminiy qidiruvi bilan toping. Stavka o‘zgarganda bitta katakni tahrirlash kifoya qiladi.

## To‘lov holatini aniqlash misoli

Uch xil holat kerak bo‘lsa: to‘langan, muddati o‘tgan va kutilmoqda. B ustunda hisob summasi, C ustunda to‘langan summa, D ustunda muddat tursin:

`=IF(C2>=B2;"To'langan";IF(D2<TODAY();"Muddati o'tgan";"Kutilmoqda"))`

| Hisob, so‘m | To‘langan | Muddat | Holat (27.12.2026) |
|---|---|---|---|
| 2 000 000 | 2 000 000 | 10.12.2026 | To‘langan |
| 3 500 000 | 1 000 000 | 20.12.2026 | Muddati o‘tgan |
| 1 800 000 | 0 | 05.01.2027 | Kutilmoqda |

Shartlar tartibi muhim: avval to‘lov tekshiriladi, aks holda to‘liq to‘langan eski hisob ham “muddati o‘tgan” bo‘lib chiqadi. Qarz miqdorini alohida ustunda `=MAX(B2-C2;0)` bilan chiqaring.

## Ombor ogohlantirishi

Qoldiq D2 da, minimal zaxira E2 da bo‘lsa: `=IF(D2=0;"Tugadi";IF(D2<=E2;"Buyurtma bering";"Yetarli"))`. Minimal zaxirani har mahsulot uchun alohida yozing: tez sotiladigan tovar va oyda bir marta ketadigan tovarning chegarasi bir xil bo‘lmaydi. Keyin “Buyurtma bering” qatorlarini filtrlab, ta’minotchiga ro‘yxat tayyorlash bir necha soniya oladi.

## Formulani sinash jadvali

Ishga tushirishdan oldin to‘rt qiymatni kiriting: chegaradan past, aynan chegarada, yuqori va bo‘sh katak. Kutilgan javoblarni oldindan yozib qo‘ying va natija bilan solishtiring. Bonus hisobida bu besh daqiqa keyingi tortishuvlardan saqlaydi.

## Chegirma shartini jadvalga chiqarish

Stavkalarni formula ichiga yozib qo‘yish eng keng tarqalgan noqulaylik. Chegirma 5% dan 7% ga o‘zgarsa, barcha formulalarni qidirib tahrirlashga to‘g‘ri keladi. Buning o‘rniga shartlarni alohida kataklarga chiqaring: H1 da chegara summa (2 000 000), H2 da chegirma foizi (5%). Formula esa o‘zgarmas qoladi:

`=IF(B2>=$H$1;B2*(1-$H$2);B2)`

Shartli misol: buyurtma 2 500 000 so‘m bo‘lsa, natija 2 375 000; 1 500 000 bo‘lsa, o‘zi qoladi. Endi aksiya tugaganda H2 ga nol yozish kifoya. Xuddi shu usul bonus foizi, yetkazib berish bepul bo‘ladigan summa va minimal qoldiq chegarasiga ham mos keladi. Shartlar turgan kataklarni rang bilan ajrating va ularni himoyalang, toki tasodifan o‘zgarib ketmasin.

## IF qachon kerak emas

Natija faqat “ha” yoki “yo‘q” bo‘lsa, taqqoslashning o‘zi yetadi: `=B2>=C2` TRUE yoki FALSE qaytaradi. Manfiy natijani nolga aylantirish uchun esa `=MAX(B2-C2;0)` qisqaroq va o‘qilishi oson.

## Savol-javob

### IF bo‘sh katakni qanday tekshiradi?

`=IF(A2="";"Kiritilmagan";A2)` ko‘rinishida.

### IF bilan katakni bo‘yash mumkinmi?

IF rang bermaydi. Buning uchun [shartli formatlash](/blog/excel-da-shartli-formatlash-qanday-qilinadi/) kerak.

### Matnning bir qismi bo‘yicha shart qo‘ysa bo‘ladimi?

Ha: `=IF(ISNUMBER(SEARCH("opt";A2));"Ulgurji";"Chakana")`.

### Google Sheets’da IF boshqachami?

Tuzilishi bir xil, ajratgich jadvalning mintaqaviy sozlamasiga qarab tanlanadi.

## Xulosa

Avval qoidani so‘z bilan yozing, keyin formulaga aylantiring va chegaradagi qiymatni sinab ko‘ring. Sotuv va reklama ko‘rsatkichlari uchun aniq chegaralar kerak bo‘lsa, [bepul auditda](/ariza/) birga belgilaymiz.

## Shu mavzuda yana

- [Excel SUMIFS: shart bo‘yicha summa hisoblash](/blog/excel-sumifs-bilan-shart-boyicha-summa-hisoblash/)
- [Excel COUNTIF: takrorlanishni sanash va topish](/blog/excel-countif-bilan-takrorlanishni-sanash/)
- [Xodimlar KPI jadvali namunasi: tayyor shablon](/blog/xodimlar-kpi-jadvali-namunasi/)
