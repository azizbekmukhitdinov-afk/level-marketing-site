---
title: Stata nima va qanday ishlatiladi: tahlil dasturi qo‘llanmasi
description: Stata — iqtisodiy va statistik tahlil dasturi. Versiyalari, do-fayl, birinchi buyruqlar, savdo ma’lumotida misol, narxni tekshirish va muqobillar.
date: 2026-12-26
slug: stata-nima-va-qanday-ishlatiladi
type: article
tags: Stata, ekonometrika, statistik tahlil, do-fayl
key: stata-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Stata — bu StataCorp’ning ma’lumotlarni boshqarish, statistik tahlil, grafik va ekonometrika uchun dasturi. Buyruqlar va menyu orqali ishlanadi, tahlil «do-fayl»da saqlanadi va qayta ishga tushiriladi. Ko‘proq iqtisodchilar, tadqiqotchilar, magistrant va sotsiologlar ishlatadi.

## Stata nima uchun kerak

Bir necha yillik savdo, so‘rovnoma yoki panel ma’lumotini tahlil qilishda ish takrorlanadi: tozalash, yangi ustun, model, jadval. Stata’da buyruqlar yozib qo‘yilsa, natijani istalgan paytda qayta hisoblaysiz va boshqalar tekshira oladi. Korxonada u narx o‘zgarishi ta’siri, talab prognozi yoki aksiya natijasini o‘rganishga yordam beradi. Tadqiqot dizayni haqida [Marketing tadqiqoti: kichik biznes uchun arzon usullar](/blog/marketing-tadqiqoti/).

## Stata versiyalari

[Stata’ning qaysi nashr mos kelishi sahifasida](https://www.stata.com/products/which-stata-is-right-for-me/) uch nashr ko‘rsatilgan:

| Nashr | O‘zgaruvchilar (maks.) | Kimga |
|---|---|---|
| Stata/BE | 2 048 | o‘rta hajm, o‘qish |
| Stata/SE | 32 767 | kattaroq ma’lumot |
| Stata/MP | 120 000 | juda katta ma’lumot, ko‘p yadrolar |

Modeldagi mustaqil o‘zgaruvchilar chegarasi ham farq qiladi: BE’da 798, SE’da 10 998. Ko‘pchilik talaba va kichik loyiha uchun BE yetadi.

## Birinchi qadamlar

1. Litsenziyani rasmiy buyurtma sahifasidan yoki muassasangiz orqali oling.
2. Ma’lumotni import qiling (Excel yoki CSV).
3. `describe` bilan o‘zgaruvchilarni, `summarize` bilan asosiy ko‘rsatkichlarni ko‘ring.
4. `tabulate` bilan toifalarni sanang.
5. Yangi o‘zgaruvchi yarating va buyruqlarni do-faylga yozing.
6. Grafik chizing, so‘ng model quring.

Misol buyruqlar:

| Buyruq | Vazifasi |
|---|---|
| `summarize sales` | o‘rtacha, minimum, maksimum |
| `tabulate region` | hududlar bo‘yicha sanoq |
| `regress sales price` | chiziqli regressiya |
| `scatter sales price` | nuqtali grafik |

## Misol: narx va sotuv

Shartli misol: do‘kon 10 haftalik narx va sotuvni yozdi. Narx 100 000 so‘mdan 120 000 so‘mga ko‘tarilganda sotuv 50 donadan 40 donaga tushdi. Tushum 5 000 000 so‘mdan 4 800 000 so‘mga o‘zgardi, ya’ni 4 % kamaydi. `regress` bog‘liqlikni ko‘rsatadi, lekin bayram, reklama yoki zaxira kabi boshqa sabablarni hisobga olmasangiz, xulosa noto‘g‘ri bo‘ladi. [Korrelyatsiya va sababiyat: marketing qarorlarida 5 tuzoq](/blog/korrelyatsiya-va-sababiyat/) va [Statistik ahamiyatlilik: p-value oddiy tilda va soxta g‘oliblar](/blog/statistik-ahamiyatlilik/) maqolalarini o‘qing.

## Ma’lumotni tahlilga tayyorlash

Har qator bitta kuzatuv, har ustun bitta ko‘rsatkich bo‘lsin. Sana bitta formatda, pul bir valyutada yozilsin. Birlashtirilgan katak va jami qatorlarni olib tashlang. Toifalarni bir xil yozing: «Toshkent» va «toshkent sh.» Stata uchun ikki xil qiymat. Import qilgach `describe` bilan turlarni tekshiring: son matn bo‘lib kelgan bo‘lsa, hisoblash ishlamaydi.

## Natijani tekshirish tartibi

Model qurishdan oldin grafikni chizing: bitta g‘ayrioddiy kuzatuv chiziqni butunlay o‘zgartirishi mumkin. So‘ng modelni oddiydan boshlab, omil qo‘shganda koeffitsiyent qanday o‘zgarishini kuzating. Natija bir-ikki kuzatuvga juda sezgir bo‘lsa, xulosani ehtiyot bilan bering.

## Narx va sotib olish

Narx mamlakat, nashr va litsenziya turiga qarab farq qiladi: [Stata buyurtma sahifasida](https://www.stata.com/order/) mamlakatingizni tanlab joriy narxni ko‘ring yoki universitetingizdan so‘rang. Uydirma yoki buzilgan nusxalarni ishlatmang: natijaning ishonchliligi va xavfsizlik zarar ko‘radi.

## Muqobillar

[SPSS nima va qanday ishlatiladi: statistik tahlil dasturi](/blog/spss-nima-va-qanday-ishlatiladi/) menyuga tayangan ishda qulay, R va Python bepul va moslashuvchan, Excel kichik hisob uchun yetadi. Tanlovni ilmiy rahbaringiz yoki jamoa standartiga qarab qiling.

## Ko‘p uchraydigan xatolar

Do-fayl yozmasdan qo‘lda tahrirlash, asl ma’lumot ustidan saqlash, bo‘sh qiymatlarni tekshirmaslik, modelni faqat p-qiymatga qarab baholash. Asl faylni alohida saqlang va har o‘zgartirishni buyruq bilan bajaring.

## O‘rganishni nimadan boshlash kerak

Stata’ning `help` buyrug‘i har bir buyruqni tushuntiradi: masalan, `help summarize`. Avval kichik faylda `describe`, `summarize`, `tabulate` va oddiy grafikni mashq qiling. Keyin bitta aniq savol tanlang va uni boshidan oxirigacha do-faylda yeching. Bitta to‘liq loyiha o‘nlab alohida buyruqni yodlashdan foydaliroq.

## Stata qachon kerak emas

Oylik savdoni jamlash yoki oddiy diagramma uchun Excel yetadi. Stata takrorlanadigan model va tekshiriladigan hisob kerak bo‘lganda o‘zini oqlaydi.

## Do-fayl qanday tartiblanadi

Do-faylni bo‘limlarga ajrating: ma’lumotni yuklash, tozalash, tahlil, jadval va grafik. Har bo‘limga qisqa izoh yozing, fayl yo‘llarini bir joyda ko‘rsating va dastur versiyasini qayd eting. Shunda bir oydan keyin ham, boshqa odam ham natijani qaytara oladi. Tasodifiy sonlardan foydalansangiz, boshlang‘ich qiymatni (seed) belgilang.

## Level Marketing tajribasi: ma’lumot va qaror

Level Marketing — Toshkentdagi marketing agentlik, jamoada 25 dan ortiq mutaxassis bor va Meta kabinetlarimizda 600 000 dollardan ortiq reklama byudjeti boshqarilgan. Mebel va interyer yo‘nalishida kabinetlarimizda lid-forma so‘rovining o‘rtacha narxi taxminan 4,39 dollar, DM xabari esa taxminan 1,2 dollar turadi; interyer dizayni eng qimmati. Bu reklama ko‘rsatkichi, sotuv emas.

Telegram, Instagram va sayt so‘rovlari narxi bir-biridan farq qilishi mumkin, shuning uchun manbani alohida ustunda yozing va har biri bo‘yicha alohida hisoblang.

Maslahat: bitta o‘rtacha raqam bilan qaror qilmang. Kanal, hudud va taklif bo‘yicha kesib ko‘ring, sotuv ma’lumotini reklama xarajatiga bog‘lang va sotilmagan lidni ham yozib qoldiring. Agar ma’lumot kam bo‘lsa, buni hisobotda ochiq ayting. O‘z raqamlaringizni birga ko‘rish uchun [bepul audit](/ariza/) so‘rang.

## Natijani tushuntirish

Koeffitsiyentni oddiy gapga aylantiring: «narx 10 000 so‘m oshsa, boshqa sharoitlar o‘zgarmaganda haftalik sotuv taxminan N donaga o‘zgaradi». Ishonch oralig‘i, tanlanma hajmi va cheklovlarni ham yozing. Model sabab-oqibatni isbotlaydi deb da’vo qilmang.

## Savol-javob

### Stata bepulmi?
Yo‘q, pullik. Universitetda litsenziya bo‘lishi mumkin.

### Qaysi nashr kerak?
Ko‘pchilik o‘quv ishlari uchun BE yetadi; katta ma’lumot uchun SE yoki MP.

### Kod bilish shartmi?
Menyu bor, ammo do-fayl yozish ishni takrorlanuvchi qiladi.

### Excel’dan ko‘chirsa bo‘ladimi?
Ha, import qilish mumkin, ustun nomlarini oldindan tartibga soling.

## Xulosa

Stata takrorlanadigan va tekshiriladigan statistik tahlil uchun kuchli vosita. Toza ma’lumot, do-fayl va ehtiyotkor xulosa bilan ishlang.

## Shu mavzuda yana

- [SPSS nima va qanday ishlatiladi: statistik tahlil dasturi](/blog/spss-nima-va-qanday-ishlatiladi/)
- [Marketing tadqiqoti: kichik biznes uchun arzon usullar](/blog/marketing-tadqiqoti/)
- [Korrelyatsiya va sababiyat: marketing qarorlarida 5 tuzoq](/blog/korrelyatsiya-va-sababiyat/)
