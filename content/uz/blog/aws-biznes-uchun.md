---
title: AWS nima: Free Tier, EC2, S3, Lightsail va hisob nazorati
description: Amazon Web Services kichik biznes uchun: bulut nima, EC2, S3 va Lightsail, joriy Free Tier rejalari, Bedrock AI, byudjet ogohlantirishlari va oddiy hosting qachon yetadi.
date: 2026-12-13
slug: aws-biznes-uchun
type: article
tags: AWS, Amazon Web Services, bulut, Free Tier, hosting
key: aws-biznes-uchun
rubric: biznes
---

AWS (Amazon Web Services) — Amazon’ning bulutli platformasi: server sotib olmasdan hisoblash quvvati, fayl saqlash joyi, ma’lumotlar bazasi va AI modellarni soat yoki gigabayt bo‘yicha ijaraga olasiz. U dasturchilar va texnik ehtiyoji o‘sib borayotgan kompaniyalar uchun mo‘ljallangan. Oddiy sayti bor kichik biznesga u kamdan-kam kerak, yangi boshlovchining asosiy xavfi — kutilmagan hisob.

## Bulut oddiy so‘zlar bilan

«Bulut» — boshqa birovning serverlari, ularni internet orqali ishlatasiz va ishlatganingizga to‘laysiz. Oddiy hostingda tayyor paketni ijaraga olasiz: sayt uchun oyiga bitta narx. Bulut platformasida bo‘laklarni (virtual mashina, saqlash joyi, baza) o‘zingiz yig‘asiz, hisob esa qancha sarflaganingizga bog‘liq.

Afzalligi — moslashuvchanlik: do‘kon chegirma kunida quvvat qo‘shib, bir kundan keyin olib tashlashi mumkin. Kamchiligi — dasturchi test mashinani yoqib qoldirsa, hisoblagichni hech kim to‘xtatmaydi. Hosting o‘zi sizga yangi bo‘lsa, avval [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/) maqolasini o‘qing.

## Egasi eshitadigan asosiy AWS xizmatlari

| Xizmat | Oddiy so‘zlar bilan | Biznesda odatiy qo‘llanilishi |
|---|---|---|
| EC2 | o‘zingiz sozlaydigan virtual server | veb-ilova, bot, backend |
| S3 | hajm bo‘yicha haq olinadigan fayl ombori | rasm, video, sayt zaxirasi |
| Lightsail | oylik narxi qat’iy soddalashtirilgan serverlar | kichik sayt yoki ilova |
| RDS | boshqariladigan baza (masalan, MySQL) | do‘kon yoki CRM bazasi |
| Bedrock | AWS orqali AI modellarga kirish | o‘z mahsulotingizdagi yordamchi |

Lightsail — eng yumshoq kirish. Rasmiy narxlar sahifasida virtual serverlar oyiga $5 dan (0,5 GB xotira, 2 vCPU, 20 GB SSD, 1 TB trafik) ko‘rsatilgan va barcha resurslar bitta narxga jamlangani aytilgan; tarif trafigidan oshgan ma’lumot uzatish — yagona o‘zgaruvchan xarajat ([aws.amazon.com/lightsail/pricing](https://aws.amazon.com/lightsail/pricing/)). 2026-yil dekabr holatiga bular e’lon qilingan boshlang‘ich narxlar; qaror qilishdan oldin sahifani tekshiring.

## AWS Free Tier: hozir qanday ishlaydi

Model o‘zgargan: AWS ro‘yxatdan o‘tishda endi **Free plan** va **Paid plan**ni ajratadi. Rasmiy Free Tier sahifasi va billing hujjatiga ko‘ra:

- Yangi akkaunt $100 kredit oladi, faoliyat bajarib yana $100 gacha ishlab olish mumkin, jami $200 gacha.
- Free plan olti oydan keyin yoki kredit tugaganda (qaysi biri oldin bo‘lsa) tugaydi.
- Free plan tugasa akkaunt yopiladi; AWS kontentni 90 kun saqlaydi va shu muddatda Paid plan’ga o‘tish mumkin.
- Free plan faqat tanlangan xizmatlarni beradi; Paid plan barcha xizmatlarni to‘lov bo‘yicha beradi.
- 30 dan ortiq xizmat oylik limit doirasida «doimo bepul».

Manbalar: [aws.amazon.com/free](https://aws.amazon.com/free/) va [billing qo‘llanmasi «Choosing a plan»](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html). Takliflar o‘zgaradi, shuning uchun ro‘yxatdan o‘tgan kundagi sahifa yagona ishonchli manba.

Muhim nuqta: Free plan o‘rganayotganda to‘lov chiqmasligi uchun yaratilgan, Paid plan esa kreditdan oshganini hisoblaydi. Rejani ongli tanlang va konsol banneri taklif qildi deb «upgrade» bosmang.

## AWS Console, login va «aws.amazon.com login»

AWS Management Console — veb-boshqaruv paneli. Kirishning ikki turi bor, ularni aralashtirish boshlovchilarning keng tarqalgan xatosi:

- **Root user** — ro‘yxatdan o‘tgan email. U hamma narsani, hatto akkauntni yopishni ham qila oladi. Faqat sozlash uchun ishlating, ikki bosqichli autentifikatsiya bilan himoyalang va hech kimga bermang.
- **IAM foydalanuvchi yoki rollar** — huquqi cheklangan nomli akkauntlar. Har bir dasturchi va pudratchi o‘zinikini olishi, ish tugagach uni yo‘qotishi kerak.

Root parolni frilanserga messenjerda yubormang. Pudratchiga kirish kerak bo‘lsa, aynan qaysi huquq kerakligini so‘rang va cheklangan foydalanuvchi yarating.

## O‘zbekistondan ro‘yxatdan o‘tish va to‘lov

Akkaunt ochish va O‘zbekistondan to‘lash mumkinmi — bu AWS’ning mamlakat va to‘lov usuli bo‘yicha joriy qoidalariga bog‘liq, bu yerda keltirilgan rasmiy sahifalar ularni ko‘rsatmaydi. Maqola ro‘yxatdan o‘tish yoki to‘lov ishlashiga hech qanday va’da bermaydi. Ro‘yxatdan o‘tish sahifasi, billing yordami va qo‘llab-quvvatlanadigan to‘lov usullarini aws.amazon.com’da o‘zingiz tekshiring, faqat o‘z haqiqiy ma’lumotlaringizdan foydalaning va tekshiruvlarni aylanib o‘tishga urinmang. Ishlamasa, kichik biznes uchun oddiy mahalliy yoki xalqaro hosting oqilona muqobil.

## AWS’da sun’iy intellekt: Amazon Bedrock

Amazon Bedrock — AI modellardan interfeys va API orqali foydalanish xizmati, o‘z mahsulotiga yordamchi yoki hujjat tahlili vositasini qo‘shayotgan dasturchilarga mo‘ljallangan. Billing hujjatida AWS Budgets Bedrock uchun xarajat limitini qo‘yishi va limitga yetganda yangi Bedrock so‘rovlarini to‘sishi mumkinligi ham aytilgan ([AWS Budgets qo‘llanmasi](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)). Dasturchisiz egasi uchun bu boshlanish nuqtasi emas: mijozlarga javob berish yoki matn yozish uchun tayyor chatbot oddiyroq. Qarang: [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/).

## Kutilmagan hisoblar va byudjet ogohlantirishlari

Kutilmagan hisobning odatiy sabablari: hech kim o‘chirmagan test server, videoga to‘lib ketgan bucket, tarifdan oshgan trafik, «ko‘rish uchun» yoqilib unutilgan xizmat.

AWS Budgets oylik xarajat byudjetini belgilash va haqiqiy yoki prognoz xarajat chegaraga yaqinlashganda emailga yoki Amazon SNS’ga ogohlantirish yuborish imkonini beradi. Hujjat ogohlantiradi: to‘lov va bildirishnoma o‘rtasida kechikish bor, xarajat ogohlantirish kelguncha chegaradan oshib ketishi mumkin. Demak ogohlantirish tormoz emas. Birinchi kun uchun chek-list:

1. Root foydalanuvchi uchun ikki bosqichli autentifikatsiyani yoqing.
2. Kichik summaga byudjet va 50%, 80%, 100% ogohlantirishlarini yarating.
3. Yaratgan har bir resursni va uning egasini yozib boring.
4. Birinchi oyda har hafta billing sahifasini ko‘ring.
5. Test resurslarni o‘sha kuni o‘chiring.

## Shartli misol: kichik do‘konning serveri

Shartli misol: do‘kon ilova serveri xohlaydi. Oyiga $5 lik Lightsail yiliga $60. Dasturchi «o‘sish uchun» boshqariladigan baza va balansirovshchikli EC2 mashinasini taklif qiladi; jami bir necha barobar qimmat va uni kimdir yuritishi kerak. Kuniga 50 buyurtmada do‘konga bu kerak emas. Qaror qoidasi: eng yuklangan kuningizga zaxira bilan chidaydigan eng oddiy paketni tanlang va haqiqiy trafik ko‘rsatgandagina kattasiga o‘ting. Bu yerdagi raqamlar mantiqni ko‘rsatish uchun o‘ylab topilgan; haqiqiy narxni rasmiy kalkulyatordan oling.

## Level Marketing tajribasi: infratuzilma lidlarga ergashishi kerak

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 25+ mutaxassis va 30+ brend bilan. 200 dan ortiq loyihada 700 000 dollardan ko‘p reklama byudjetini boshqarganmiz va ularning har birida pul reklama suhbatga aylanadigan joyda ishlanadi, server turgan joyda emas. Bulut haqida qaror qilganda aynan shu nuqtai nazardan qarang.

- Avval lid hajmini baholang. Kuniga bir necha o‘nlab lid oladigan sayt oddiy hostingda bemalol ishlaydi; bulut trafik keskin o‘zgarganda yoki ilova maxsus bo‘lganda mantiqli.
- Server o‘sishidan oldin lid yo‘lini mustahkamlang: forma, bildirishnoma, CRM. Lidga 30 daqiqa ichida javob berish — biz tutadigan standart, forma buzilgan ishlaydigan server esa hech narsani tejamaydi.
- Serverni ayblashdan oldin sahifa tezligini o‘lchang; og‘ir rasmlar tez-tez sabab bo‘ladi.
- Pudratchidan siz uchun yaratgan har bir bulut akkauntiga xarajat ogohlantirishini qo‘yishni so‘rang, egasi loginini o‘zingizda saqlang.

Oylik hisobotimiz mijoz ofisida shaxsan taqdim etiladi, 6 bosqichli jarayonimiz (brif, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot) esa brifdan, ya’ni biznesga bugun nima kerakligidan boshlanadi. Infratuzilmaga pul sarflashdan oldin saytingiz va reklama voronkasiga tashqaridan qarashni istasangiz, bepul audit so‘rang: [ariza qoldiring](/ariza/). O‘qing: [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/).

## Oddiy hosting qachon yetarli

| Vaziyat | Oqilona tanlov |
|---|---|
| Vizitka sayt yoki blog | umumiy hosting yoki sayt konstruktori |
| Tayyor platformadagi onlayn do‘kon | hosting yoki platformaning o‘z tarifi |
| Yuki o‘sayotgan maxsus ilova | VPS yoki bulut platforma |
| Foto va video arxiv | byudjet ogohlantirishli bulut ombori |
| Ichki AI vositasi uchun ma’lumot | mas’ul dasturchili bulut |

## Birinchi hafta rejasi, agar baribir AWS tanlansa

Agar dasturchi aniq sabab bilan AWS’ni taklif qilsa, birinchi haftani shunday tuzing. 1-kun: root akkaunt, ikki bosqichli himoya, byudjet va ogohlantirishlar. 2-kun: dasturchi uchun alohida cheklangan foydalanuvchi, huquqlar ro‘yxati yoziladi. 3–4-kun: faqat kerakli xizmatlar yoqiladi, har biriga «kim yoqdi va nima uchun» yozuvi qo‘yiladi. 5-kun: zaxira nusxa va uni tiklash sinovi. 7-kun: billing sahifasini birgalikda ko‘rib chiqish va keraksiz resurslarni o‘chirish. Bu intizom bir necha daqiqa oladi, lekin kutilmagan hisob va yo‘qolgan ma’lumotning ko‘p holatini yopadi.

Yana bir foydali qoida: AWS’dagi barcha resurslar uchun bitta umumiy nom prefiksini kelishib oling (masalan, kompaniya nomi va loyiha), shunda billing sahifasida har bir qator qaysi loyihaga tegishli ekani darrov ko‘rinadi. Resurslarni teglash (tag) deb ataladigan bu odat hisobni loyihalar bo‘yicha bo‘lishni ham osonlashtiradi.

## Savol-javob

### AWS bepulmi?

To‘liq emas. Rasmiy sahifaga ko‘ra yangi akkauntlar kredit va olti oy cheklovli Free plan oladi, ayrim xizmatlar oylik limit doirasida doimo bepul; undan oshganiga to‘lanadi. Ro‘yxatdan o‘tishdan oldin joriy shartlarni o‘qing.

### AWS Academy nima?

AWS Academy — AWS’ning maktab va o‘quvchilar uchun alohida ta’lim dasturi. Kirish qoidalari o‘quv muassasasiga bog‘liq, shuning uchun uning rasmiy sahifasini tekshiring; bu biznes akkaunti emas.

### Kichik biznes saytiga AWS kerakmi?

Ko‘pincha yo‘q. Oddiy hosting sodda, narxi oldindan ma’lum va hoster qo‘llab-quvvatlaydi. Bulut dasturchiga maxsus infratuzilma kerak bo‘lganda mantiqli.

### Kutilmagan hisobdan qanday saqlanish kerak?

Birinchi kuni ogohlantirishli byudjet qo‘ying, resurslar ro‘yxatini yuriting, testlarni o‘chiring va ogohlantirish xarajat chegaradan o‘tganidan keyin kelishi mumkinligini unutmang.

## Xulosa

AWS — kuchli asboblar to‘plami, lekin kichik biznes unga dasturchi, byudjet va aniq vazifa bilan kirishi kerak. Serverdan nima kutishingizni yozib chiqing, oddiy hosting bilan solishtiring va egasi huquqini o‘zingizda saqlang. Ikkinchi fikr kerak bo‘lsa, Level Marketing saytingiz va reklama voronkasining bepul auditini taklif qiladi.

## Shu mavzuda yana

- [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/)
- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/)
