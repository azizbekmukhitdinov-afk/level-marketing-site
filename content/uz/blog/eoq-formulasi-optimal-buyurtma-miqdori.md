---
title: EOQ formulasi: optimal buyurtma miqdori va so‘mda misol
description: EOQ formulasi bilan optimal buyurtma miqdorini hisoblash: belgilar, so‘mda misol, Excel formulasi, buyurtma nuqtasi, cheklovlar va ko‘p uchraydigan xato.
date: 2026-12-27
slug: eoq-formulasi-optimal-buyurtma-miqdori
type: article
tags: EOQ, buyurtma miqdori, zaxira, logistika
key: eoq-formulasi-optimal-buyurtma-miqdori
rubric: biznes
cohort: biz3
---

EOQ formulasi (optimal buyurtma miqdori) — buyurtma berish va saqlash xarajatlari yig‘indisi eng kam bo‘ladigan partiya hajmini topadi: EOQ = √(2 × D × S ÷ H). Bu yerda D — yillik talab, S — bitta buyurtmaning doimiy xarajati, H — bir birlik tovarni bir yil saqlash xarajati. Formula Ford Harris (1913) ishiga borib taqaladi va Uilson formulasi nomi bilan ham mashhur.

## Formuladagi belgilar

Har bir belgi bir xil davrga tegishli bo‘lishi shart, aks holda natija buziladi.

| Belgi | Nima | Qayerdan olinadi |
|---|---|---|
| D | yillik talab, dona | sotuv jurnalidan 12 oylik chiqim |
| S | bitta buyurtma xarajati | yetkazib berish, hujjat, qabul qilish ishi |
| H | birlikni yillik saqlash xarajati | ombor ijarasi ulushi, buzilish, sug‘urta, muzlagan pul narxi |

S ga tovarning o‘z narxi kirmaydi. H odatda kirim narxining foizi sifatida baholanadi; foizni o‘z xarajatingizdan chiqaring, begona raqamni ko‘chirmang.

## So‘mda hisoblash misoli

Shartli misol. Do‘kon yiliga 3 600 dona elektr chiroq sotadi. Har buyurtma yetkazish va qabul bilan 200 000 so‘mga tushadi. Bitta chiroqni bir yil saqlash 4 000 so‘m.

1. 2 × 3 600 × 200 000 = 1 440 000 000.
2. 1 440 000 000 ÷ 4 000 = 360 000.
3. √360 000 = 600 dona.

Yiliga 3 600 ÷ 600 = 6 ta buyurtma, taxminan har ikki oyda bir marta. Yillik buyurtma xarajati 6 × 200 000 = 1 200 000 so‘m. O‘rtacha zaxira 600 ÷ 2 = 300 dona, saqlash xarajati 300 × 4 000 = 1 200 000 so‘m. Ikkalasining tengligi hisob to‘g‘riligining belgisi.

## Boshqa partiya hajmi bilan solishtirish

Jadval nega aynan 600 optimal ekanini ko‘rsatadi.

| Partiya | Buyurtmalar soni | Buyurtma xarajati | Saqlash xarajati | Jami |
|---|---|---|---|---|
| 300 | 12 | 2 400 000 | 600 000 | 3 000 000 |
| 600 | 6 | 1 200 000 | 1 200 000 | 2 400 000 |
| 900 | 4 | 800 000 | 1 800 000 | 2 600 000 |
| 1 200 | 3 | 600 000 | 2 400 000 | 3 000 000 |

E’tibor bering: minimum atrofida egri chiziq yassi. 900 dona olish 200 000 so‘mgina qimmat, shuning uchun qadoq yoki konteyner hajmiga yaxlitlash mumkin.

## Excel va Google Sheets da

B1 ga D, B2 ga S, B3 ga H yozing va natija katagiga `=SQRT(2*B1*B2/B3)` kiriting. Buyurtmalar soni uchun `=B1/B4`, umumiy xarajat uchun `=B1/B4*B2+B4/2*B3`.

## Level Marketing tajribasi: talab bashorati reklamadan ta’sirlanadi

Level Marketing Toshkentda 3 yildan beri reklama bilan shug‘ullanadi: 25 dan ortiq mutaxassis, 200 dan ko‘p loyiha, 700 000 dollardan ortiq boshqarilgan byudjet. EOQ barqaror talabni nazarda tutadi, reklama kampaniyasi esa uni bir necha hafta ichida o‘zgartirishi mumkin. Shuning uchun aksiya rejasini xaridchiga oldindan bering va D ni kampaniya oylari uchun alohida hisoblang.

Elektronika va asbob-uskuna do‘konlarida reklama kabinetlarimiz bo‘yicha lid-forma lidi o‘rtacha 0,39 dollar, muddatli to‘lov bilan 0,16–0,47 dollar oralig‘ida. Arzon lidlar oqimi katta bo‘lsa, buyurtma nuqtasini vaqtincha ko‘tarish kerak. Lid soni sotuv emas: qancha qismi xaridga aylanishini o‘z hisobingizdan oling.

Elektronika do‘koni bo‘yicha ommaviy misol — [iComfort keysi](/blog/keys-icomfort/). Reklama va zaxirani moslashtirish uchun [bepul auditga yoziling](/ariza/).

Agar kampaniya tugagach talab pasaysa, D ni yana odatdagi oylar bo‘yicha hisoblang.

## Buyurtma nuqtasi: qachon buyurtma berish

EOQ “qancha” degan savolga javob beradi, “qachon” degan savolga esa buyurtma nuqtasi: kunlik talab × yetkazish kunlari + ehtiyot zaxira. Misolimizda kunlik talab taxminan 10 dona, yetkazish 12 kun, ehtiyot zaxira 50 dona bo‘lsa, qoldiq 170 donaga tushganda 600 dona buyurtma beriladi. Zaxira turlarini [tovar zaxirasini rejalashtirish](/blog/tovar-zaxirasini-rejalashtirish/) maqolasidan o‘qishingiz mumkin.

## Formula qachon ishlamaydi

- Talab keskin mavsumiy bo‘lsa, yillik o‘rtacha chalg‘itadi.
- Yetkazib beruvchi katta partiyaga chegirma bersa, har bir chegirma pog‘onasining umumiy xarajatini alohida solishtiring.
- Tez buziladigan tovarda yaroqlilik muddati partiyani cheklaydi.
- Pul yoki joy yetmasa, optimal son amalda sig‘maydi.
- Import tovarda minimal partiya va bojxona xarajati hisobga olinishi kerak.

Eng ko‘p uchraydigan xato — yillik talabni oylik saqlash xarajati bilan aralashtirish. Ikkinchisi — S ga tovar qiymatini qo‘shib yuborish: unda partiya asossiz kattalashadi.

## Hisobdan oldin ma’lumotni tayyorlash

Formulaning aniqligi kirish ma’lumotiga bog‘liq. D uchun oxirgi 12 oyning chiqimini oling va tovar omborda bo‘lmagan kunlarni belgilang: o‘sha davrda sotuv nol bo‘lgani talab yo‘qligini anglatmaydi. S ni topish uchun bitta buyurtmaga ketadigan hamma ishni yozing: narx so‘rash, to‘lov, yetkazib berish, yuk tushirish, sanash. Xodim vaqti ham pul. H uchun ombor ijarasining shu tovar egallagan qismi, sug‘urta, yaroqsiz bo‘lib qoladigan ulush va zaxiraga bog‘langan pulning narxini qo‘shing.

## Chegirmali narxda qanday tanlanadi

Faraz qilaylik, bitta chiroq 30 000 so‘m, 900 donadan boshlab esa 2 foiz chegirma beriladi (shartli misol).

| Variant | Yillik xarid | Buyurtma + saqlash | Jami |
|---|---|---|---|
| 600 dona, chegirmasiz | 108 000 000 | 2 400 000 | 110 400 000 |
| 900 dona, 2 % chegirma | 105 840 000 | 2 600 000 | 108 440 000 |

Bu misolda katta partiya yiliga 1 960 000 so‘m tejaydi, shuning uchun 900 dona foydaliroq. Lekin buning uchun qo‘shimcha pul va joy kerak, ularni alohida tekshiring. Natija qanchalik tez aylanishini [tovar aylanmasini hisoblash](/blog/tovar-aylanmasini-hisoblash/) orqali nazorat qiling.

## Natijani amalda tekshirish

Birinchi ikki-uch buyurtmadan keyin haqiqiy sarfni reja bilan solishtiring. Tovar muddatidan oldin tugasa, D past olingan yoki yetkazish cho‘zilgan bo‘ladi; omborda ko‘p qolsa, talab oshirib baholangan. Farqni yozib boring va keyingi hisobda tuzating.

EOQ natijasini xarid tartibiga yozib qo‘ying: kim, qaysi qoldiqda va qancha buyurtma qiladi.

## Savol-javob

### EOQ va Uilson formulasi bir narsami?

Ha, amaliyotda ikkala nom ham shu kvadrat ildizli formulani anglatadi.

### Chegirma bo‘lsa nima qilaman?

Har variant uchun yillik xarid summasi, buyurtma va saqlash xarajatini qo‘shib, eng kichik jamini tanlang.

### Kichik do‘kon uchun ham foydalimi?

Eng ko‘p aylanadigan bir necha tovarda foydali. Qolganlariga oddiy minimal qoldiq qoidasi yetadi.

## Xulosa

EOQ xaridni “ko‘z bilan” emas, hisob bilan rejalashtirish vositasi. D, S va H ni o‘z jurnalingizdan oling, natijani qadoq hajmiga yaxlitlang va yiliga kamida bir marta qayta hisoblang.

## Shu mavzuda yana

- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
- [Tovar aylanmasini hisoblash: formula va so‘mda misol](/blog/tovar-aylanmasini-hisoblash/)
- [Ombor hisobi nima: usullari, formula va jadval shabloni](/blog/ombor-hisobi-nima/)
