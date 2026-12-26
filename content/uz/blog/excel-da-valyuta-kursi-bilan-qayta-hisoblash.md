---
title: Excel da valyuta kursi bilan qayta hisoblash: formulalar
description: Excel da valyuta kursi bilan qayta hisoblash: dollar narxini so‘mga o‘tkazish, Markaziy bank kursini avtomatik olish, ustama va yaxlitlash misoli.
date: 2026-12-27
slug: excel-da-valyuta-kursi-bilan-qayta-hisoblash
type: article
tags: excel, valyuta kursi, narx, formulalar
key: excel-da-valyuta-kursi-bilan-qayta-hisoblash
rubric: biznes
cohort: biz3
---

Excel da valyuta kursi bilan qayta hisoblash uchun kursni alohida katakka yozing va narxni shunga ko‘paytiring: =A4*$B$1, bu yerda A4 — dollardagi narx, B1 — bir dollarning so‘mdagi kursi. So‘mdan dollarga o‘tishda bo‘linadi: =A4/$B$1. Kurs o‘zgarsa, faqat B1 yangilanadi va butun prays-list qayta hisoblanadi.

## Kursni qayerdan olish

Rasmiy kursni Markaziy bank e’lon qiladi. Masalan, 2026-yil 26-dekabr sanasi bilan 1 AQSH dollari 12 186,46 so‘m edi ([cbu.uz ma’lumoti](https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/)). Bank kassasidagi sotib olish va sotish kurslari bundan farq qiladi, shuning uchun ichki hisobda qaysi kursni olishni oldindan belgilang va hujjatda sanasini yozing.

## Asosiy formulalar

B1 = 12186,46 (kurs), B2 = sana. Shartli prays-list:

| Tovar | Narx, $ | Narx, so‘m | Ustama bilan |
|---|---|---|---|
| Quloqchin | 12 | =ROUND(B5*$B$1;0) → 146 238 | =CEILING(C5*1,25;1000) → 183 000 |
| Klaviatura | 27,5 | =ROUND(B6*$B$1;0) → 335 128 | =CEILING(C6*1,25;1000) → 419 000 |
| Monitor | 118 | =ROUND(B7*$B$1;0) → 1 438 002 | =CEILING(C7*1,25;1000) → 1 798 000 |

$B$1 mutlaq havola: formulani pastga tortganda kurs katagi o‘zgarmaydi. Ingliz sozlamasida ; o‘rniga vergul yoziladi. Ichki «zaxira» kerak bo‘lsa, uni alohida katakka (masalan, B3 = 2%) qo‘ying: =B5*$B$1*(1+$B$3), shunda nima uchun narx kursdan farq qilayotgani ko‘rinib turadi.

## Markaziy bank kursini avtomatik yuklash

Markaziy bank dasturchilar uchun [ochiq JSON manzil](https://cbu.uz/uz/arkhiv-kursov-valyut/veb-masteram/) beradi. Windows’dagi Microsoft 365 da bitta formula yetadi:

```
=NUMBERVALUE(TEXTBEFORE(TEXTAFTER(WEBSERVICE("https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/");"""Rate"":""");"""");".")
```

WEBSERVICE Mac’da natija qaytarmaydi ([Microsoft qo‘llanmasi](https://support.microsoft.com/en-us/office/webservice-function-0546a35a-ecc6-4739-aed7-c0b7ce1562c4)), TEXTBEFORE va TEXTAFTER esa faqat yangi versiyalarda bor. Boshqa yo‘l — Data → From Web orqali shu manzilni Power Query bilan ulash va Refresh bosish; batafsil [Power Query qo‘llanmasida](/blog/power-query-nima-va-qanday-ishlatiladi/). Muayyan kun kursi uchun manzil oxiriga sana qo‘shiladi: .../json/USD/2026-12-01/.

## Level Marketing tajribasi: dollarda sarf, so‘mda daromad

Level Marketing — Toshkentdagi marketing agentligi; Meta reklama kabinetlarida 600 ming dollardan ortiq byudjetni boshqarganmiz. Meta’da sarf dollarda, mijozning tushumi esa so‘mda bo‘lgani uchun hisobotda ikkalasini bitta kurs bilan keltirmasa, taqqoslash chalkashadi.

Misol: kabinetlarimiz bo‘yicha ko‘chmas mulk va qurilishda lid formasidagi bitta lid o‘rtacha 2,02 dollar. Uni so‘mda ko‘rish uchun =2,02*$B$1 yoziladi, yuqoridagi kurs bilan taxminan 24 600 so‘m chiqadi. Bu reklama lidi narxi, sotuv narxi emas: har bir sotuv qancha turishini bilish uchun so‘mdagi sarfni sotuvlar soniga bo‘lish kerak.

Maslahatimiz: hisobot varag‘ida kurs va sanasini ko‘rinadigan joyga yozing. Reklama xarajatingiz va tushumingiz qanday solishtirilayotganini tekshirish uchun [bepul auditga yoziling](/ariza/).

Aks holda ikki xil kurs bilan hisoblangan raqamlar bahsga sabab bo‘ladi.

## Kurs tarixini saqlash

Bitta B1 katagi prays-list uchun qulay, lekin o‘tgan sotuvlar uchun xavfli: kurs yangilanganda eski hisob ham o‘zgarib ketadi. Sotuvlar jadvalida har bir qatorga o‘sha kungi kursni qiymat sifatida yozing yoki alohida «Kurslar» varag‘idan sana bo‘yicha oling: =XLOOKUP(A2;Kurslar!A:A;Kurslar!B:B). Oylik kurs farqi qancha bo‘lganini ham shu varaqdan hisoblaysiz.

## Xatolar ro‘yxati

- Kursni formulaning ichiga yozib qo‘yish: keyin o‘nlab katakni tuzatishga to‘g‘ri keladi.
- Nuqta bilan kelgan sonni matn holida qoldirish.
- Yaxlitlashni har bosqichda qilish.
- Shartnomadagi to‘lov valyutasi va kurs shartini e’tiborsiz qoldirish.

Ichki narx va shartnoma shartlarini buxgalter yoki yurist bilan tekshiring. Yaxlitlash usullari [alohida maqolada](/blog/excel-da-yaxlitlash-funksiyalari/).

## Kurs o‘zgarganda ustamani tekshirish

Tovarni eski kursda olib, yangi kursda sotsangiz yoki aksincha, haqiqiy ustama kutilganidan farq qiladi. Shuning uchun har bir partiya uchun xarid kursini saqlang:

| Ustun | Mazmun | Formula |
|---|---|---|
| B | Xarid narxi, $ | qo‘lda |
| C | Xarid kursi | qo‘lda, qiymat |
| D | Tannarx, so‘m | =B2*C2 |
| E | Sotuv narxi, so‘m | prays-listdan |
| F | Joriy kurs bo‘yicha tiklash narxi | =B2*$B$1 |
| G | Ustama (tannarxdan) | =E2/D2-1 |
| H | Ustama (tiklashdan) | =E2/F2-1 |

H ustuni eng muhimi: u shu tovarni bugun qayta sotib olish uchun yetarli pul qolayotganini ko‘rsatadi. Kurs ko‘tarilsa va H manfiyga yaqinlashsa, narxni qayta ko‘rish vaqti keldi.

## Sezuvchanlik jadvali

Kurs 1%, 3%, 5% oshsa nima bo‘ladi? Yangi ustunlarga =B2*$B$1*(1+1%), =B2*$B$1*(1+3%) va =B2*$B$1*(1+5%) yozing. 100 dollarlik tovar yuqoridagi kursda 1 218 646 so‘m, 3% oshsa taxminan 1 255 205 so‘m bo‘ladi. Bu prognoz emas, faqat «agar» hisobi.

## Narxni yangilash qoidasi

Prays-listni har kuni o‘zgartirish mijozni chalkashtiradi. Ichki qoida belgilang: masalan, kurs oxirgi yangilanishdan 2% dan ko‘p o‘zgarsagina narx qayta hisoblansin. B3 ga oxirgi qabul qilingan kursni yozib, =ABS(B1/B3-1)>2% formulasi bilan signal oling. Chegara 2% shartli: marjangizga qarab tanlang. Yangilangan prays sanasini fayl nomida ko‘rsating.

Kurs katagini rang bilan ajratib, yoniga «bir dollar, so‘m» deb yozib qo‘ysangiz, hamkasbingiz uni tasodifiy son deb o‘chirib yubormaydi.

Eski praysni o‘chirmang, sanasi bilan saqlang.

## Savol-javob

### Kurs har kuni o‘zi yangilanadimi?

WEBSERVICE yoki Power Query ulanganida fayl ochilganda yoki Refresh bosilganda yangilanadi. Internet bo‘lmasa, oxirgi qiymat yoki xato ko‘rinadi.

### Nega WEBSERVICE #VALUE! beradi?

Mac yoki veb-versiya bo‘lishi mumkin, yoki manzil javobi o‘zgargan. Kursni qo‘lda kiriting va manzilni brauzerda tekshiring.

### Rubl yoki yevro uchun nima qilaman?

Manzildagi USD o‘rniga RUB yoki EUR yozing va Nominal maydonini tekshiring.

### Narxlarni mijozga qaysi valyutada ko‘rsatish kerak?

Bu huquqiy masala: amaldagi qoidalarni yurist bilan aniqlang.

## Xulosa

Kurs — bitta katakda, formula — mutlaq havola bilan, o‘tgan sotuvlar — o‘z kunining kursi bilan. Shunda prays-list bir daqiqada yangilanadi.

## Shu mavzuda yana

- [Excel da yaxlitlash funksiyalari: ROUND va boshqalar](/blog/excel-da-yaxlitlash-funksiyalari/)
- [Excel da QQS ajratish va qo‘shish formulasi](/blog/excel-da-qqs-ajratish-va-qoshish-formulasi/)
- [Power Query nima va qanday ishlatiladi: Excel’da qo‘llanma](/blog/power-query-nima-va-qanday-ishlatiladi/)
