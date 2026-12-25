---
title: Make yoki n8n farqi: avtomatlashtirish uchun tanlov
description: Make va n8n farqi: narx modeli, server, texnik talab va lid → CRM ssenariysi. 2026-yil dekabr tariflari, tanlov jadvali va sinov rejasi.
date: 2026-12-25
slug: make-yoki-n8n-farqi
type: article
tags: Make, n8n, avtomatlashtirish, CRM
key: make-yoki-n8n-farqi
rubric: biznes
cohort: biz
---

Make — bulutda ishlaydigan vizual avtomatlashtirish xizmati, n8n esa o‘z serveringizga o‘rnatsa ham bo‘ladigan ssenariy platformasi. Dasturchisiz tez boshlash uchun Make, ma’lumotni o‘zingizda saqlash va hajm katta bo‘lsa xarajatni nazorat qilish uchun n8n qulay. Ikkalasi ham “ariza kelsa — CRM’ga yoz va xabar yubor” kabi ishlarni bajaradi.

## Make va n8n farqi nimada

Farq narx birligi va joylashtirishda. Make har bir modul amali uchun kredit sarflaydi. n8n’ni bulut tarifida yoki o‘z serveringizda (community versiya) ishlatish mumkin.

| Mezon | Make | n8n |
|---|---|---|
| Joylashtirish | faqat bulut | bulut yoki o‘z serveri |
| Boshlash | oson | texnik ko‘nikma kerak bo‘lishi mumkin |
| Narx birligi | kredit (amal) | bulutda ssenariy ishga tushirishlari |
| Kod qo‘shish | cheklangan | kengroq |
| Xizmat ko‘rsatish | Make zimmasida | self-hosted’da sizda |

## Narxi qancha

Make’ning bepul tarifida oyiga 1 000 kredit va 2 ta faol ssenariy, eng qisqa oraliq 15 daqiqa; Core oyiga 9 dollardan boshlanadi ([make.com](https://www.make.com/en/pricing), 2026-yil dekabr holatiga). n8n bulut tariflari [n8n.io/pricing](https://n8n.io/pricing/) sahifasida, o‘z serveringizga o‘rnatish bo‘yicha [hujjatlar](https://docs.n8n.io/hosting/) bor. Self-hosted bepul bo‘lsa ham, server va sozlash pulga tushadi.

Shartli hisob: oyiga 500 ariza, har biriga 4 modul amali — jami 2 000 kredit. Bepul 1 000 yetmaydi, pullik tarif kerak. Server 10 dollar va sozlashga oyiga 2 soat (soati 150 000 so‘m) bo‘lsa, n8n’ni o‘zingizda yuritish taxminan 420 000 so‘mga tushadi (12 058 kurs, [cbu.uz](https://cbu.uz/), 23.12.2026).

## Misol: lid → CRM ssenariysi

Ikkalasida ham shu ketma-ketlik quriladi:

1. Forma yoki reklama lidi keladi.
2. Telefon raqami tekshiriladi.
3. CRM’da mijoz ochiladi.
4. Menejerga Telegram xabari boradi.
5. 15 daqiqada “qo‘ng‘iroq qilindi” belgisi bo‘lmasa, rahbarga eslatma.

## Avtomatlashtirishdan oldin jarayonni yozing

Qo‘lda ishlamaydigan jarayonni avtomatlashtirsangiz, xato tezroq takrorlanadi. Avval bir hafta davomida arizalarni qo‘lda yuritib, qayerda kechikish borligini aniqlang. Keyin har qadam uchun uch savolga javob yozing: nima ishga tushiradi, qanday ma’lumot kerak, natija qayerga boradi. Shu jadval bo‘lsa, ssenariy bir kunda quriladi, bo‘lmasa haftalar ketadi.

Shartli misol: telefon raqami “+998” siz kelsa, ssenariy uni to‘g‘rilashi yoki menejerga belgilab yuborishi kerak. Bunday holatlarni oldindan yozib chiqing.

## Level Marketing tajribasi: avtomatika javobni almashtirmaydi

Biz Toshkentdagi 3 yoshli marketing agentligimiz, 25 dan ortiq mutaxassis va 50 dan ortiq loyiha. O‘z CRM’imizdagi sun’iy intellekt yordamchisi qo‘ng‘iroqsiz qolgan lidlarni eslatadi va qo‘ng‘iroqlar sifatini tekshiradi.

Tajribamizdan qoida: ariza jadvalga tushib qolmasin, darhol odamga yetsin. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid ta’limda $1,59, klinikalarda $0,49, mebel va interyerda $4,39. Lid qimmat bo‘lgan sari yo‘qotish ham qimmat. Avtomatlashtirish kechikishni ko‘rsatadi, javob berish esa menejer ishi — biz 30 daqiqalik me’yorni ushlaymiz. Lidlar yo‘lini tekshirtirish uchun [bepul audit arizasi](/ariza/) yuboring.

Har bir ssenariyning egasi bo‘lsin: xato haqida xabarni aynan u oladi.

Shu sababli har bir ssenariyda xato bo‘lsa odamga xabar beradigan yo‘l qo‘ying: jim to‘xtagan avtomatika eng qimmati.

## Qaysi birini tanlash: qaror jadvali

| Holat | Tanlov |
|---|---|
| Dasturchi yo‘q, hajm kichik | Make |
| Ma’lumot o‘z serverda qolishi kerak | n8n |
| Katta hajm va texnik xodim bor | n8n self-hosted |
| Bir-ikki oddiy ssenariy | Make bepul tarifi |
| Server yangilashni xohlamaysiz | Make yoki n8n bulut |

Batafsil: [n8n biznes uchun](/blog/n8n-biznes-uchun/), [Make AI agentlari](/blog/make-ai-agents-biznes-uchun/) va [sotuv bo‘limi instrumentlari](/blog/sotuv-bolimi-instrumentlari/).

## Ishga tushirishdan oldin tekshiruv

- Xato bo‘lsa kim xabar oladi?
- Ikki marta kelgan ariza takrorlanmaydimi?
- Parol va kalitlar kimda?
- Ssenariy to‘xtasa, qo‘lda ishlash tartibi bormi?
- Haftada bir marta jurnalni kim ko‘radi?

## Keng tarqalgan xatolar

Birdaniga 20 ta ssenariy qurish, test qilmaslik va bitta xodimning shaxsiy akkauntida ishlash. Ssenariy hujjatini yozing: nima ishga tushiradi, qayerga yozadi, kimga xabar beradi. Akkaunt kompaniya nomida bo‘lsin. Mijoz ma’lumotlari qaysi xizmatlardan o‘tishini bilib qo‘ying.

## Kredit va ishga tushirishni hisoblash

Narxni solishtirish uchun o‘z ssenariyingizdagi amallarni sanang. Lid kelganda CRM’da yozuv, Telegram xabari, jadvalga qator va tekshiruv — 4 amal. Kuniga 30 lid bo‘lsa, oyiga 900 lid va 3 600 amal. Make’da bu kredit hisobiga, n8n bulut tarifida esa ko‘pincha ssenariy ishga tushirishiga to‘g‘ri keladi, shuning uchun hisob modeli turlicha. Ikkala rasmiy sahifadan joriy tarifni ko‘rib, o‘z raqamlaringizni qo‘ying. Zaxira uchun 20–30 foiz qo‘shing.

## Kim qo‘llab-quvvatlaydi

n8n’ni o‘z serveringizda yuritsangiz, yangilash, zaxira nusxa va xavfsizlik uchun aniq odam bo‘lsin. U ta’tilda bo‘lganda kim o‘rnini bosadi? Bunday odam yo‘q bo‘lsa, bulut varianti tanlang. Make’da infratuzilma xizmat zimmasida, lekin ssenariy mantig‘i baribir sizning mas’uliyatingiz.

## Kichikdan boshlash

Birinchi oyda faqat bitta eng ko‘p vaqt olayotgan ishni avtomatlashtiring. Natijani o‘lchang: necha daqiqa tejaldi, nechta lid o‘tkazib yuborilmadi. Raqam bo‘lsa, keyingi ssenariyga o‘tish oson asoslanadi.

## Savol-javob

### n8n bepulmi?

O‘z serveringizdagi community versiya uchun litsenziya to‘lovi yo‘q, lekin server va xizmat ko‘rsatish xarajati bor; shartlarini rasmiy hujjatdan o‘qing.

### Make’ni dasturchi bo‘lmasdan o‘rgansa bo‘ladimi?

Ha, oddiy ssenariylarni ko‘rsatma bilan qursa bo‘ladi.

### Qaysi biri ishonchliroq?

Bulutda Make qulay; o‘z serveringizda ishonchlilik kim qarayotganiga bog‘liq.

## Xulosa

Tez boshlash uchun Make, nazorat va moslashuv uchun n8n. Avval bitta lid ssenariysini qurib sinang, keyin kengaytiring.

## Shu mavzuda yana

- [Make AI agents nima: kredit narxi va lid yo‘naltirish](/blog/make-ai-agents-biznes-uchun/)
- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [Sotuv bo‘limi instrumentlari: jamoa hajmiga qarab to‘plam](/blog/sotuv-bolimi-instrumentlari/)
