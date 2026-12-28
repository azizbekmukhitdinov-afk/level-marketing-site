---
title: Sotuvchi bonusini Excel da hisoblash: shkala va formulalar
description: Sotuv shkalasi bo‘yicha sotuvchi bonusini Excelda hisoblash: ikki usul, VLOOKUP va SUMPRODUCT formulalari, so‘mdagi misol va tekshiruv jadvali.
date: 2026-12-27
slug: sotuvchi-bonusini-excel-da-hisoblash
type: article
tags: bonus, Excel, sotuv, motivatsiya
key: sotuvchi-bonusini-excel-da-hisoblash
rubric: biznes
cohort: biz3
---

Sotuvchi bonusini Excelda hisoblash uchun avval shkalani alohida jadvalga yozing, so‘ng qoidani tanlang: foiz butun sotuvga qo‘llanadimi yoki har bosqichning faqat o‘z qismiga. Birinchi holatda VLOOKUP, ikkinchisida SUMPRODUCT formulasi ishlatiladi. Bir xil shkala ikki usulda juda farqli summa beradi.

Qaysi qoida ekanini hisobdan oldin yozma kelishib oling, aks holda oy oxirida bahs chiqadi.

## Sotuv shkalasi: tayyor namuna

Quyidagi shkala shartli misol. Uni E1:G4 kataklarga kiriting.

| Sotuv chegarasi, so‘m (E) | Foiz (F) | Qo‘shimcha foiz (G) |
|---|---|---|
| 0 | 2 % | 2 % |
| 50 000 000 | 3 % | 1 % |
| 100 000 000 | 5 % | 2 % |

E ustuni o‘sish tartibida bo‘lishi shart. G ustuni — har bosqichda foiz avvalgisidan qancha oshgani.

## 1-usul: yetgan foiz butun sotuvga

B2 da sotuv summasi bo‘lsa: =B2*VLOOKUP(B2;$E$2:$F$4;2;TRUE)

TRUE taxminiy qidiruvni bildiradi: B2 dan oshmaydigan eng katta chegara topiladi. 130 000 000 so‘mda foiz 5 %, bonus 6 500 000 so‘m.

Bu usulning kamchiligi — chegarada sakrash: 99 900 000 so‘mda bonus 2 997 000, 100 000 000 so‘mda 5 000 000. Sotuvchi bitimni keyingi oyga surishga yoki chegirma evaziga chegaradan o‘tishga qiziqishi mumkin.

## 2-usul: progressiv shkala

Har bosqich foizi faqat shu oraliqdagi summaga qo‘llanadi:

=SUMPRODUCT((B2>$E$2:$E$4)*(B2-$E$2:$E$4)*$G$2:$G$4)

130 000 000 so‘m uchun: 50 000 000 × 2 % + 50 000 000 × 3 % + 30 000 000 × 5 % = 1 000 000 + 1 500 000 + 1 500 000 = 4 000 000 so‘m.

## Ikki usulni solishtirish

| Sotuv, so‘m | Butun summaga | Progressiv |
|---|---|---|
| 40 000 000 | 800 000 | 800 000 |
| 75 000 000 | 2 250 000 | 1 750 000 |
| 100 000 000 | 5 000 000 | 2 500 000 |
| 130 000 000 | 6 500 000 | 4 000 000 |

Progressiv usulda sakrash yo‘q va xarajatni bashorat qilish osonroq. Butun summaga usuli esa sodda va kuchliroq rag‘bat beradi. Tanlov marjangizga bog‘liq: bonusni yalpi foyda bilan solishtiring.

## Reja bajarilishiga bog‘liq bonus

Reja C2 da, fakt B2 da bo‘lsa, bajarilish: =B2/C2. Masalan, 80 foizdan past — 0, 80–99 foiz — 2 000 000, 100 va undan yuqori — 3 500 000 so‘m:

=IF(B2/C2>=1;3500000;IF(B2/C2>=0,8;2000000;0))

Qaytarilgan tovarni ayirishni unutmang: hisobga B2 o‘rniga «sotuv − qaytarish» katagini bering. To‘lanmagan sotuvlar bo‘yicha qoida ham yozilsin.

## Level Marketing tajribasi: rag‘bat va natija

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 200 dan ortiq loyiha qilganmiz. O‘zimizda ham rag‘bat natijaga bog‘langan: mutaxassislarning bonusi mijoz hamkorlikni davom ettirishiga bog‘liq. CRM’imizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni eslatadigan AI yordamchi bor.

Har oy bir nechta suhbatni tinglab, bonus shartlari mijozga bosim o‘tkazishga undamayaptimi, tekshiring: faqat summaga bog‘langan rag‘bat shoshirishga olib kelishi mumkin.

Shartlarni o‘zgartirsangiz, sababini jamoaga tushuntiring va yangi qoida qaysi sanadan ishlashini yozing.

Eski shartlar bo‘yicha hisobni ham saqlab qo‘ying.

Maslahatimiz: sotuvchi bonusini faqat summaga emas, o‘lchanadigan xulqqa ham bog‘lang — masalan, arizaga 30 daqiqa ichida javob berish. Aks holda reklama keltirgan lid sovib qoladi va bonus shkalasi ham yordam bermaydi. Sotuv bo‘limingiz zanjirini tekshirtirish uchun [bepul auditga yoziling](/ariza/).

## Jadvalni tekshirish

1. Har chegaraning o‘zida va undan 1 so‘m past qiymatda sinang.
2. Sotuv 0 va bo‘sh bo‘lganda natijani ko‘ring.
3. Shkala kataklarida $ belgisi borligini tekshiring.
4. Foizlar matn emas, son formatida bo‘lsin.
5. Bonus jami xarajatini oylik yalpi foyda bilan solishtiring.

Ish haqi tarkibi va ushlab qolishlar mehnat hamda soliq qonunchiligiga muvofiq rasmiylashtiriladi; shartlarni mehnat shartnomasi yoki ichki nizomda yozing.

## Ko‘p sotuvchi uchun jadval tuzilishi

Har sotuvchi bir qator bo‘lsin: ism, oy, jami sotuv, qaytarish, hisobga olinadigan sotuv, reja, bajarilish foizi, bonus. Shkala alohida varaqda turadi va barcha qatorlar unga mutlaq havola bilan murojaat qiladi.

| Sotuvchi | Sotuv | Qaytarish | Hisobga | Progressiv bonus |
|---|---|---|---|---|
| A | 82 000 000 | 2 000 000 | 80 000 000 | 1 900 000 |
| B | 140 000 000 | 10 000 000 | 130 000 000 | 4 000 000 |
| C | 45 000 000 | 0 | 45 000 000 | 900 000 |
| Jami | | | 255 000 000 | 6 800 000 |

Shartli misol. A uchun: 50 000 000 × 2 % + 30 000 000 × 3 % = 1 900 000. Jami bonus hisobga olingan sotuvning qariyb 2,7 foizi.

## Shkalani o‘zgartirishdan oldin

Yangi shartni keyingi oydan joriy qiling va o‘tgan uch oy ma’lumotida sinab ko‘ring: kim ko‘proq, kim kamroq oladi, umumiy xarajat qanchaga o‘zgaradi. Sotuvchilarga formula emas, ikki-uchta misol ko‘rsating. Guruh bonusi qo‘shmoqchi bo‘lsangiz, uni shaxsiy bonusdan alohida ustunda yuriting.

## Qanday tanlash kerak: progressiv yoki butun summaga

Agar har bir qo‘shimcha sotuvdan marja deyarli bir xil bo‘lsa va xarajatni oldindan bilish muhim bo‘lsa, progressiv usul qulay. Agar qisqa aksiya davrida jamoani ma’lum chegaradan o‘tkazish kerak bo‘lsa, butun summaga usuli kuchliroq ishlaydi, lekin chegara oldidagi chegirma va bitim surishni kuzating. Chegirma bilan sotilgan tovarni bonus bazasiga to‘liq qo‘shmaslik yoki bonusni yalpi foydadan hisoblash ham mumkin: unda sotuvchi narxni tushirishdan manfaatdor bo‘lmaydi. Shartli misol: sotuv 10 000 000, tannarx 7 000 000 bo‘lsa, foyda 3 000 000; 10 foizlik chegirma foydani 2 000 000 ga tushiradi, ya’ni uchdan biriga kamaytiradi.

## To‘langandan keyingi qaytarish

Bonus to‘langach tovar qaytarilsa nima bo‘lishini oldindan hal qiling: qonun va shartnoma ruxsat bersa, keyingi oy hisobida inobatga olish yoki bonusni faqat qaytarish muddati o‘tgan savdodan hisoblash. Qoidani yozing va jamoaga boshidan ko‘rsating.

Shkaladan oldin [bonus tizimi](/blog/bonus-tizimi-nima/) turini tanlang, ko‘rsatkichlarni esa [KPI hisoblash](/blog/kpi-hisoblash/) tartibi bilan belgilang.

## Savol-javob

### VLOOKUP o‘rniga XLOOKUP ishlatsa bo‘ladimi?

Ha, qo‘llab-quvvatlaydigan versiyada: =B2*XLOOKUP(B2;E2:E4;F2:F4;;-1).

### Nega formula xato beradi?

Ko‘pincha ajratuvchi (; yoki ,), o‘nlik belgisi yoki shkalaning tartiblanmagani sabab bo‘ladi.

### Qaysi usul sotuvchiga tushunarliroq?

Butun summaga usuli sodda, lekin progressiv usulni bir misol bilan tushuntirsa ham yetarli bo‘ladi.

## Xulosa

Shkalani alohida yozing, qoidani tanlang, chegaralarni sinang va bonusni foyda bilan solishtiring. Sotuvchi o‘z bonusini o‘zi hisoblay olsa, tizimga ishonch ortadi.

## Shu mavzuda yana

- [Bonus tizimi nima: turlari, formulasi va tayyor namuna](/blog/bonus-tizimi-nima/)
- [KPI hisoblash: formula, oylik misoli va tayyor jadval](/blog/kpi-hisoblash/)
- [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/)
