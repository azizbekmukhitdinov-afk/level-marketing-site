---
title: SPSS nima va qanday ishlatiladi: statistik tahlil dasturi
description: IBM SPSS Statistics — so‘rovnoma va statistik tahlil dasturi. Asosiy oynalar, tahlil qadamlari, so‘rov misoli, narx va muqobil vositalar.
date: 2026-12-26
slug: spss-nima-va-qanday-ishlatiladi
type: article
tags: SPSS, statistik tahlil, so‘rovnoma, tadqiqot
key: spss-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

SPSS — bu IBM’ning statistik tahlil dasturi (IBM SPSS Statistics): so‘rovnoma va boshqa jadval ma’lumotlarini kiritib, tozalab, o‘rtacha, ulush, bog‘liqlik va regressiya kabi tahlillarni tugmalar orqali bajarish mumkin. U talabalar, tadqiqotchilar, marketologlar va sotsiologlar ishlatadigan vositadir.

## SPSS nima uchun kerak

Excel oddiy jadval va diagramma uchun yetadi, ammo yuzlab respondent, ko‘p savol va statistik testlar kerak bo‘lsa, SPSS qulayroq: o‘zgaruvchilarga nom va qiymat yorlig‘i beriladi, tahlil natijasi alohida oynada chiqadi. Marketingda u mijoz so‘rovnomasi, narxni sezish, segmentlar farqi va sodiqlik o‘lchovida ishlatiladi. Tadqiqot tuzilishi haqida: [Marketing tadqiqoti: kichik biznes uchun arzon usullar](/blog/marketing-tadqiqoti/).

## Asosiy tushunchalar

| Tushuncha | Ma’nosi | Misol |
|---|---|---|
| Data View | har qator bitta javob beruvchi | 1-respondent |
| Variable View | o‘zgaruvchi ta’riflari | yosh, jins, baho |
| Value labels | kodning ma’nosi | 1 = erkak, 2 = ayol |
| Output | natija va jadvallar | chastota jadvali |

## SPSS’da tahlil qadamlari

1. Savolni aniq qo‘ying: nimani bilmoqchisiz?
2. Ma’lumotni kiriting yoki Excel/CSV faylidan import qiling.
3. O‘zgaruvchi turi, yorlig‘i va o‘lchov darajasini belgilang.
4. Bo‘sh va noto‘g‘ri qiymatlarni tekshiring.
5. Chastota va o‘rtacha kabi tavsifiy statistikani ko‘ring.
6. Faqat keyin farq yoki bog‘liqlikni test qiling.
7. Natijani oddiy tilda yozing.

## Misol: kafe so‘rovnomasi

Shartli misol: 200 mijozga «1 dan 5 gacha xizmatni baholang» savoli berildi. 40 kishi 3, 80 kishi 4, 60 kishi 5, qolgan 20 kishi 1–2 baho qo‘ydi (ulardan 10 ta 1, 10 ta 2). O‘rtacha: (10×1 + 10×2 + 40×3 + 80×4 + 60×5) ÷ 200 = 770 ÷ 200 = 3,85. Toifalar bo‘yicha: yoshlar o‘rtachasi 3,6, kattalarniki 4,1. Farq tasodifiy bo‘lishi mumkinligini test bilan tekshirasiz, lekin farqning amaliy ahamiyatini siz baholaysiz. [Statistik ahamiyatlilik: p-value oddiy tilda va soxta g‘oliblar](/blog/statistik-ahamiyatlilik/) va [O‘rtacha va mediana: marketing raqamlari nega aldaydi](/blog/ortacha-va-mediana/) maqolalari foydali.

## Qaysi tahlilni qachon tanlash kerak

| Savol | Tahlil |
|---|---|
| Nechta mijoz qaysi javobni tanladi? | chastota jadvali |
| Ikki guruh o‘rtachasi farq qiladimi? | t-test |
| Uch va undan ko‘p guruhni solishtirish | dispersion tahlil (ANOVA) |
| Ikki toifa bog‘liqmi? | chi-kvadrat |
| Bir ko‘rsatkich boshqasi bilan birga o‘zgaradimi? | korrelyatsiya |
| Ko‘rsatkichni bir necha omil bilan tushuntirish | regressiya |

Testni tanlashda ma’lumot turi muhim: baho raqammi yoki toifami, guruhlar mustaqilmi. Ishonchingiz komil bo‘lmasa, statistika biladigan odamga ko‘rsating.

## Anketani SPSS’ga tayyorlash

So‘rovni tuzayotganda har javobni bitta ustunga mo‘ljallang va kodni oldindan belgilang: masalan, «ha» = 1, «yo‘q» = 0. Bir nechta javobli savolda har variant alohida ustun bo‘lsin. Ochiq savol matnini alohida saqlang. Yig‘ishdan oldin 10 kishida sinab ko‘ring: tushunarsiz savol shu yerda ma’lum bo‘ladi. Tayyor namunalar [Anketa namuna: ishga kiruvchi uchun tayyor savollar](/blog/anketa-namuna/) maqolasida.

## Narxi va sinov

[IBM SPSS Statistics sahifasida](https://www.ibm.com/products/spss-statistics) 2026-yil dekabr holatiga bazaviy obuna har bir foydalanuvchi uchun 99 dollardan boshlanadi (oylik, choraklik yoki yillik reja tanlanadi), qo‘shimcha modullar alohida. Narx taxminiy va mamlakatga qarab farq qilishi mumkin. Sahifada bepul sinov, talaba va o‘qituvchi litsenziyalari haqida ham aytilgan. O‘zbekistondan to‘lov va hisob-faktura uchun IBM yoki vakolatli hamkorga murojaat qiling. Buzilgan yoki noma’lum nusxalarni ishlatmang.

## Muqobillar

Excel va Google Sheets oddiy tahlil uchun yetadi; bepul ochiq dasturlar (masalan, Jamovi yoki R) ham mavjud; ilmiy ish uchun [Stata nima va qanday ishlatiladi: tahlil dasturi qo‘llanmasi](/blog/stata-nima-va-qanday-ishlatiladi/) ham ko‘riladi. Tanlovda o‘qituvchi yoki jamoa nimani ishlatishi muhim: fayl va yordam umumiy bo‘lsa, o‘rganish oson.

## O‘rganishni nimadan boshlash kerak

Dasturning o‘z yordam bo‘limi va universitet qo‘llanmalaridan boshlang. Mashq uchun 20–30 qatorlik kichik faylni o‘zingiz tuzing: yosh, jins, baho. Unda chastota, o‘rtacha va ikki guruh taqqoslashini qo‘lda ham hisoblab, natija mosligini tekshiring. Keyin haqiqiy so‘rovnomaga o‘ting.

## SPSS qachon kerak emas

O‘nta javob va bitta savol bo‘lsa, oddiy jadval yetadi. So‘rovlar takrorlanib, savol ko‘p bo‘lsa va statistik tekshiruv kerak bo‘lsa, SPSS o‘zini oqlaydi.

## Ko‘p uchraydigan xatolar

Kodlarni yorliqsiz qoldirish, bo‘sh javobni nol deb sanash, kichik tanlanmada katta xulosa chiqarish va «bog‘liqlik»ni «sabab» deb o‘qish. Bog‘liqlik haqida [Korrelyatsiya va sababiyat: marketing qarorlarida 5 tuzoq](/blog/korrelyatsiya-va-sababiyat/) ni o‘qing. Ma’lumotni tozalashdan oldin asl faylning nusxasini saqlang.

## Level Marketing tajribasi: so‘rovnoma va reklama raqami

Level Marketing — Toshkentdagi marketing agentlik, 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishonadi. O‘z reklama videolarimizning 3 000 ga yaqinini o‘rganib, hook rate, hold rate va lid narxini solishtirganmiz — reklama bo‘yicha qoidalarimiz shunday kuzatuvdan kelib chiqqan. Ta’lim yo‘nalishida kabinetlarimizda lid-forma so‘rovining o‘rtacha narxi taxminan 1,59 dollar: Toshkentda 1,27, viloyatlarda 2,13. Bu reklama raqami, sotuv emas.

So‘rovnoma tuzishda savolni reklama qarori bilan bog‘lang: javob qanday bo‘lsa, taklif yoki matnni o‘zgartirasizmi? Aks holda savol kerak emas.

Maslahat: so‘rovnoma natijasini reklama raqamlari bilan yonma-yon qarang, lekin bittasidan sabab chiqarmang. Kichik o‘quv markazi 30 ta javob bilan katta qaror qabul qilmasin; savollarni sodda va qisqa qiling. Tadqiqot va reklama rejasini birga ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

## Hisobotni qanday yozish kerak

Rahbarga dastur oynasini emas, javobni bering: savol, namuna hajmi, asosiy raqam, cheklov va taklif. Masalan: «200 javobdan xizmat bahosi 3,85; yoshlar pastroq baholadi; navbat vaqtini qisqartirishni sinab ko‘ramiz». Ma’lumotlarni anonimlashtiring: ism va telefonni tahlil faylidan olib tashlang.

## Savol-javob

### SPSS bepulmi?
Yo‘q, tijoriy dastur. Sinov va talaba litsenziyasi haqida IBM sahifasida yozilgan.

### Excel faylini ochsa bo‘ladimi?
Ha, Excel va CSV fayllarini import qilish mumkin.

### Dasturlashni bilish kerakmi?
Ko‘p tahlil menyu orqali; syntax yozish esa takrorlash uchun foydali.

### Nechta javob kerak?
Maqsadga bog‘liq; kichik tanlanmada natijani ehtiyotkorlik bilan o‘qing.

## Xulosa

SPSS so‘rovnoma va statistik tahlilni menyu orqali bajarish imkonini beradi. Muhimi dastur emas, to‘g‘ri savol, toza ma’lumot va ehtiyotkor xulosa.

## Shu mavzuda yana

- [Marketing tadqiqoti: kichik biznes uchun arzon usullar](/blog/marketing-tadqiqoti/)
- [Statistik ahamiyatlilik: p-value oddiy tilda va soxta g‘oliblar](/blog/statistik-ahamiyatlilik/)
- [Korrelyatsiya va sababiyat: marketing qarorlarida 5 tuzoq](/blog/korrelyatsiya-va-sababiyat/)
