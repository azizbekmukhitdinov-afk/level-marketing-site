---
title: Excel jadvalni bir sahifaga sig‘dirib chop etish: 5 usul
description: Excel jadvalni bir sahifaga sig‘dirib chop etish: Scale to Fit, albom yo‘nalishi, chop etish sohasi, sarlavha takrori va prays-list misoli.
date: 2026-12-27
slug: excel-jadvalni-bir-sahifaga-sigdirib-chop-etish
type: article
tags: excel, chop etish, sahifa, prays-list
key: excel-jadvalni-bir-sahifaga-sigdirib-chop-etish
rubric: biznes
cohort: biz3
---

Excel jadvalni bir sahifaga sig‘dirib chop etish uchun Page Layout → Scale to Fit guruhida Width va Height qiymatlarini 1 page qiling, keyin Ctrl+P bilan ko‘rib chiqing. Ustunlar ko‘p bo‘lsa, yo‘nalishni albom (Landscape) qiling, qatorlar ko‘p bo‘lsa, faqat kenglikni bitta sahifaga moslang.

## Scale to Fit: eng tez usul

Page Layout yorlig‘idagi Scale to Fit guruhida ikki ro‘yxat bor. Microsoftning [masshtablash qo‘llanmasiga](https://support.microsoft.com/en-us/excel/scale-a-worksheet) ko‘ra, Width = 1 page va Height = Automatic qilinsa, barcha ustunlar bitta sahifa eniga tushadi, qatorlar esa keyingi sahifalarga o‘tishi mumkin. Height ham 1 page bo‘lsa, butun jadval bitta varaqqa siqiladi.

Siqish darajasi Scale katagida ko‘rinadi. Raqam juda kichik bo‘lsa, qog‘ozdagi matnni o‘qib bo‘lmaydi — u holda ikki sahifa afzal.

## Page Setup oynasi: aniq sahifa soni

Scale to Fit guruhining burchagidagi kichik strelkani bosing, Page yorlig‘ida Fit to ni tanlab, 1 page wide by 1 tall deb yozing. Uzun hisobot uchun 1 wide by 3 tall kabi qiymat ham berish mumkin. Ikki jihatni yodda tuting: Fit to ishlatilganda qo‘lda qo‘yilgan sahifa uzilishlari hisobga olinmaydi, kichik jadval esa sahifani to‘ldirish uchun kattalashtirilmaydi. Kattalashtirish kerak bo‘lsa, Adjust to maydoniga 100 dan katta foiz yozing.

Excel’ning veb-versiyasida Fit to yo‘q ([Microsoft: Fit to one page](https://support.microsoft.com/en-us/excel/fit-to-one-page-in-excel)), faylni kompyuterdagi Excel’da oching.

## Sig‘dirishdan oldin jadvalni ixchamlashtirish

Masshtabni kamaytirishdan oldin joyni tejang, shunda shrift katta qoladi.

| Muammo | Amal | Natija |
|---|---|---|
| Ustunlar keng | Home → Wrap Text, ustunni toraytirish | Eni qisqaradi |
| Keraksiz ustunlar | O‘ng tugma → Hide | Chop etilmaydi |
| Portret varaq tor | Page Layout → Orientation → Landscape | Ko‘proq ustun sig‘adi |
| Chetlar katta | Page Layout → Margins → Narrow | Ish maydoni kengayadi |
| Bo‘sh sahifalar chiqadi | Page Layout → Print Area → Set Print Area | Faqat kerakli diapazon |

## Sarlavhani har sahifada takrorlash

Jadval ikki va undan ko‘p sahifaga bo‘linsa, ikkinchi varaqda ustun nomlari yo‘qoladi. Page Layout → Print Titles oynasida «Rows to repeat at top» maydoniga $1:$1 yozing. Sahifa raqami uchun Page Setup → Header/Footer bandida «Page 1 of ?» variantini tanlang. Uzilishlar qayerda ekanini View → Page Break Preview ko‘rsatadi, ko‘k chiziqlarni sichqoncha bilan surish mumkin.

## Level Marketing tajribasi: qog‘ozdagi hisobot nimani ko‘rsatishi kerak

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 200 dan ortiq loyihada ishlaganmiz. Oylik hisobotni mijozning ofisida o‘zimiz taqdim etamiz, shu sababli bir varaqqa sig‘adigan qisqa jadvalning qadrini bilamiz: rahbar uni varaqlamaydi, bir qarashda o‘qiydi.

Hisobot varag‘iga nimani qoldirish kerak? Sarf, ariza soni, bitta ariza narxi va o‘tgan oy bilan farq. Taqqoslash uchun nishaning o‘rtacha raqami ham foydali: reklama kabinetlarimiz bo‘yicha tibbiyotda lid formasi orqali bitta lid o‘rtacha 0,49 dollar, ta’limda 1,59 dollar. Qolgan batafsil ustunlarni ilova varag‘ida qoldiring.

Amaliy maslahat: varaqning pastiga bitta xulosa qatori va keyingi oy uchun bitta qaror yozing. Hisobotingizdagi raqamlarni birga tahlil qilishni istasangiz, [bepul auditga yoziling](/ariza/).

Prays-listda ham shu mantiq: bitta tushunarli varaq mijozga tezroq savol berib, buyurtma qilishga yordam beradi.

## Misol: 7 ustunli prays-list

Shartli misol: A1:G120 diapazonida kod, nom, o‘lcham, rang, ulgurji narx, chakana narx va qoldiq bor. Portret varaqda oxirgi ikki ustun ikkinchi sahifaga chiqib ketadi. Tartib shunday:

1. Orientation → Landscape.
2. Margins → Narrow.
3. Width = 1 page, Height = Automatic.
4. Print Titles → $1:$1.
5. Ctrl+P bilan ko‘rib, Print Active Sheets ni tasdiqlang.

Natijada ustunlar bir sahifa eniga tushadi, 119 ta tovar qatori esa bir necha varaqqa sarlavhasi bilan bo‘linadi. Mijozga yuborish uchun qog‘oz o‘rniga File → Save As orqali PDF saqlang: joylashuv boshqa kompyuterda buzilmaydi. Praysdan faqat bir guruhni chiqarish kerak bo‘lsa, avval [filtr qo‘ying](/blog/excel-da-filtr-va-saralash/): yashirilgan qatorlar chop etilmaydi.

## Chop etishdan oldin tekshiruv

Ctrl+P oynasidagi ko‘rinish qog‘ozga nima tushishini ko‘rsatadi. Sahifalar soni, chetda kesilgan ustun yo‘qligi, sana va jami qatori joyida ekanini tekshiring. Oq-qora printerda rangli belgilar farqlanmasligi mumkin, shuning uchun muhim holatlarni matn bilan ham yozing. Sozlama fayl bilan saqlanadi: keyingi safar faqat ma’lumotni yangilaysiz.

## Qaysi holatda qaysi sozlama

| Jadval turi | Yo‘nalish | Width | Height |
|---|---|---|---|
| Kichik hisobvaraq | Portret | 1 page | 1 page |
| Keng hisobot (10+ ustun) | Albom | 1 page | Automatic |
| Uzun ro‘yxat (500 qator) | Portret | 1 page | Automatic |
| Ish grafigi, oy bo‘yicha | Albom | 1 page | 1 page |

Ish grafigi va devorga osiladigan jadvallar uchun A3 formatini ham tanlash mumkin: Page Layout → Size. Printer A3 ni qo‘llamasa, faylni PDF qilib, bosmaxonada chiqarish oson. Har safar sozlamani qaytadan qilmaslik uchun tayyor faylni shablon sifatida saqlang. Varaqni nusxalasangiz (o‘ng tugma → Move or Copy → Create a copy), chop etish sozlamalari ham nusxa bilan birga ko‘chadi, shuning uchun yangi oy uchun yangi varaq ochmasdan eskisidan nusxa oling.

## Sana va fayl nomini qo‘shish

Chop etilgan varaqlar aralashib ketmasligi uchun Page Setup → Header/Footer bo‘limida pastki qismga sana va fayl nomini qo‘ying. Mijoz eski prays bilan kelsa, qaysi kungi versiya ekani darrov ko‘rinadi.

Grafikli hisobotni chiqarishdan oldin [diagramma turini to‘g‘ri tanlang](/blog/excel-da-diagramma-va-grafik-yasash/).

## Savol-javob

### Nega Excel bo‘sh sahifa chiqaradi?

Jadvaldan uzoqdagi katakda probel yoki format qolgan bo‘ladi. Chop etish sohasini belgilang yoki ortiqcha qator va ustunlarni o‘chiring.

### Faqat belgilangan qismni chiqarsam bo‘ladimi?

Ha. Diapazonni belgilang, Ctrl+P bosib, Settings ro‘yxatida Print Selection ni tanlang.

### Ikki varaqni bitta sahifaga sig‘dirish mumkinmi?

Fit to sozlamasi har bir varaqqa alohida ishlaydi. Ikki jadvalni bir varaqqa ko‘chiring yoki printer oynasida bir qog‘ozga ikki sahifa rejimini tanlang.

### Jadval qog‘oz o‘rtasida tursin desam?

Page Setup → Margins yorlig‘ida Center on page: Horizontally belgisini qo‘ying.

## Xulosa

Avval ortiqcha ustunlarni yashirib, yo‘nalish va chetlarni sozlang, keyin Scale to Fit ni yoqing. Uzun jadvalni majburan bir varaqqa siqmang: enini moslab, sarlavhani takrorlash o‘qishga qulayroq.

## Shu mavzuda yana

- [Excel da filtr va saralash: qadamlar va tayyor misol](/blog/excel-da-filtr-va-saralash/)
- [Excel da diagramma va grafik yasash: tur tanlash va misol](/blog/excel-da-diagramma-va-grafik-yasash/)
- [Excel qanday ishlatiladi: formulalar, jadval va namuna](/blog/excel-qanday-ishlatiladi/)
