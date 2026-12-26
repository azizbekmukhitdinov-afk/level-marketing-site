---
title: Excel da INDEX MATCH formulasi: misol va tushuntirish
description: INDEX va MATCH formulasi qanday ishlaydi: bosqichli misol, chapga qidirish, qator va ustun kesishmasi, VLOOKUP dan ustunligi va xatolar.
date: 2026-12-27
slug: excel-da-index-match-formulasi
type: article
tags: excel, index match, formulalar, qidiruv
key: excel-da-index-match-formulasi
rubric: biznes
cohort: biz3
---

INDEX MATCH — bu ikki funksiyaning birikmasi: MATCH qidirilgan qiymat nechanchi o‘rinda turganini topadi, INDEX esa shu o‘rindagi ma’lumotni qaytaradi. Formula: `=INDEX(javob_ustuni; MATCH(qiymat; kalit_ustuni; 0))`. U chapga ham, o‘ngga ham qidiradi va eski Excel versiyalarida ham ishlaydi.

## MATCH va INDEX alohida nima qiladi

MATCH manzil emas, tartib raqamini beradi. `=MATCH("Yunusobod";A2:A5;0)` ro‘yxatda “Yunusobod” ikkinchi bo‘lsa, 2 qaytaradi. Uchinchi argument 0 aniq moslikni bildiradi; uni yozmasangiz, funksiya 1 deb oladi va saralangan ro‘yxat talab qiladi.

INDEX esa diapazondan berilgan raqamdagi elementni oladi: `=INDEX(C2:C5;2)` ikkinchi katak qiymatini qaytaradi. Ikkalasini birlashtirsak, qidiruv formulasi hosil bo‘ladi. MATCH tavsifi [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/functions/match-function).

## INDEX MATCH misoli

Shartli jadval: kalit (mahsulot nomi) o‘rtada, kod chapda.

| Kod (A) | Mahsulot (B) | Narx, so‘m (C) | Qoldiq (D) |
|---|---|---|---|
| M-01 | Divan | 4 800 000 | 6 |
| M-02 | Shkaf | 3 100 000 | 0 |
| M-03 | Kravat | 3 900 000 | 4 |
| M-04 | Matras | 1 700 000 | 15 |

F2 ga “Kravat” yozing. Kodni topish uchun:

`=INDEX(A2:A5;MATCH(F2;B2:B5;0))`

Natija: M-03. Narx uchun faqat birinchi diapazonni almashtiring: `=INDEX(C2:C5;MATCH(F2;B2:B5;0))` — 3 900 000. Ajratgich ruscha sozlamada `;`, inglizchada `,`; ruscha interfeysda nomlar tarjima qilingan.

## Ikki yo‘nalishli qidiruv: qator va ustun

INDEX butun jadvaldan qator va ustun raqami bo‘yicha katak ola oladi. Mahsulot F2 da, kerakli ko‘rsatkich nomi G2 da (“Narx” yoki “Qoldiq”) bo‘lsa:

`=INDEX(A2:D5;MATCH(F2;B2:B5;0);MATCH(G2;A1:D1;0))`

Sarlavha sifatida katakda qisqa “Narx” va “Qoldiq” yozilgan deb olamiz. Bitta formula hisobotdagi istalgan ko‘rsatkichni chiqaradi.

## INDEX MATCH va VLOOKUP farqi

| Belgi | VLOOKUP | INDEX MATCH |
|---|---|---|
| Chapdagi ustunni qaytarish | yo‘q | ha |
| Ustun qo‘shilsa | raqam buziladi | formula saqlanadi |
| Yozish qulayligi | osonroq | uzunroq |
| Ikki yo‘nalishli qidiruv | qiyin | oson |

Yangi versiyalarda [XLOOKUP](/blog/excel-xlookup-funksiyasi-vlookup-dan-farqi/) ham shu vazifalarni bitta funksiyada bajaradi, oddiy holatda esa [VLOOKUP](/blog/excel-vlookup-funksiyasi-qanday-ishlatiladi/) yetarli.

## Level Marketing tajribasi: ko‘rsatkichni kesimdan tez topish

Biz Toshkentdagi marketing agentlikmiz va portfelimizda mebel hamda uy buyumlari yo‘nalishida 20 dan ortiq loyiha bor. Bunday biznesda bitta narx jadvali o‘nlab modeldan iborat, reklama hisobida esa har biriga alohida qarash kerak.

Reklama kabinetlarimiz bo‘yicha mebel va interyerda lid-forma arizasi o‘rtacha $4.39, xabar (DM) ko‘rinishidagi murojaat esa taxminan $1.2 turadi. Qaysi mahsulot qaysi formatda arzonroq kelayotganini ko‘rish uchun qator — mahsulot, ustun — format bo‘lgan jadval va ikki yo‘nalishli INDEX MATCH qulay. Maslahatimiz: hisobot varag‘ida raqamni qo‘lda yozmang, hammasi manba varaqdan formula bilan kelsin.

Jadval va reklama hisobingizni birga ko‘rib chiqishga [bepul audit](/ariza/) so‘rang.

Yana bir maslahat: hisobot varag‘ida kalitni bitta katakdan oling. Mahsulotni almashtirsangiz, barcha ko‘rsatkichlar birga yangilanadi va eski raqam qolib ketmaydi.

Formula yozilgan varaqni kim ishlatishini ham o‘ylang va sarlavhalarni tushunarli qiling.

Formulani o‘zgartirgan sanani izohda qoldiring.

## Ko‘p uchraydigan xatolar

#N/A — MATCH qiymatni topmadi: bo‘sh joy, boshqa yozilish yoki matn-son farqi. INDEX va MATCH diapazonlari bir xil qatorlardan boshlanishi shart: `A2:A5` va `B1:B5` birga berilsa, natija bir qatorga siljiydi va buni sezish qiyin. Formulani tortishdan oldin diapazonlarni `$` bilan mahkamlang. Tushunarli yozuv uchun `=IFERROR(...;"Topilmadi")` ishlating, lekin sinov paytida xatoni yashirmang. Batafsil: [xatolarni tuzatish](/blog/excel-da-formulalar-xatolarini-tuzatish/).

## Eng katta qiymat egasini topish

INDEX MATCH faqat nom bo‘yicha qidirmaydi. Qaysi mahsulot qoldig‘i eng ko‘p ekanini bilish uchun:

`=INDEX(B2:B5;MATCH(MAX(D2:D5);D2:D5;0))`

Jadvalda eng katta qoldiq 15, demak natija “Matras”. MAX o‘rniga MIN qo‘ysangiz, tugagan yoki eng kam qolgan mahsulot chiqadi: misolda “Shkaf”. Shu usul bilan eng ko‘p sotgan menejer yoki eng arzon ariza bergan kampaniya ham topiladi. Ikki yozuv bir xil eng katta qiymatga ega bo‘lsa, faqat birinchisi ko‘rinadi.

## Formulani xatosiz yozish tartibi

Uzun formulani birdan yozmang:

1. Alohida katakda `=MATCH(F2;B2:B5;0)` yozing va 3 chiqishini tekshiring.
2. Boshqa katakda `=INDEX(A2:A5;3)` sinang.
3. Ikkinchi formuladagi 3 o‘rniga birinchisini qo‘ying.
4. Diapazonlarni F4 bilan mahkamlang.
5. Mavjud bo‘lmagan nom bilan sinab ko‘ring.

Nimadir noto‘g‘ri bo‘lsa, formula satrida MATCH qismini belgilab F9 bossangiz, uning qiymatini ko‘rasiz; keyin Esc bosing, aks holda qism raqamga aylanib qoladi.

## Boshqa varaqdan qidirish

Manba “Ombor” varag‘ida bo‘lsa, diapazon oldiga varaq nomi yoziladi: `=INDEX(Ombor!C2:C500;MATCH(B2;Ombor!B2:B500;0))`. Varaq nomida bo‘sh joy bo‘lsa, u bittalik qo‘shtirnoqqa olinadi. Formula yozayotganda diapazonni sichqoncha bilan belgilash imlo xatosidan saqlaydi.

## XMATCH va yangi muqobillar

Microsoft MATCH sahifasida yangiroq XMATCH funksiyasini taklif qiladi: u istalgan yo‘nalishda ishlaydi va standart holatda aniq moslikni qaytaradi. Yozilishi `=INDEX(C2:C5;XMATCH(F2;B2:B5))` ko‘rinishida bo‘lib, oxiridagi 0 ni yozish shart emas.

Ammo u ham eski versiyalarda yo‘q. Shuning uchun tanlov qoidasi shunday: fayl faqat o‘z jamoangizda yangi dasturda ochilsa, XLOOKUP yoki XMATCH qulay. Tashqariga ketsa yoki kimdadir eski Excel tursa, klassik INDEX va MATCH eng ishonchli variant.

## Qachon yordamchi ustun yaxshiroq

Ikki shartli massiv formulasi murakkab ko‘rinsa, manba varag‘iga yordamchi ustun qo‘shib, ikki qiymatni birlashtiring. Keyin oddiy MATCH yetadi va jamoadagi boshqa odam ham formulani tushunadi.

## Savol-javob

### Ikki shart bo‘yicha qidirsa bo‘ladimi?

Ha: `=INDEX(C2:C5;MATCH(1;(B2:B5=F2)*(D2:D5>0);0))`. Eski versiyalarda Ctrl+Shift+Enter bilan kiritiladi.

### Google Sheets’da ishlaydimi?

Ha, INDEX va MATCH u yerda ham bor.

### Qaysi biri tezroq o‘rganiladi?

Avval MATCH ni alohida katakda sinab, keyin INDEX ichiga qo‘ying.

### Bir nechta mos qiymat bo‘lsa-chi?

Birinchisi qaytadi. Hammasi kerak bo‘lsa, filtr yoki yangi versiyadagi FILTER funksiyasi mos.

## Xulosa

Formulani ikki bosqichda o‘qing: “nechanchi?” va “shu o‘rinda nima?”. Hisobotlaringizni avtomatlashtirish yo‘lini topmoqchi bo‘lsangiz, [bepul auditda](/ariza/) muhokama qilamiz.

## Shu mavzuda yana

- [Excel VLOOKUP funksiyasi qanday ishlatiladi: misol](/blog/excel-vlookup-funksiyasi-qanday-ishlatiladi/)
- [Excel XLOOKUP funksiyasi: VLOOKUP dan farqi va tanlash](/blog/excel-xlookup-funksiyasi-vlookup-dan-farqi/)
- [Power Query nima va qanday ishlatiladi: Excel’da qo‘llanma](/blog/power-query-nima-va-qanday-ishlatiladi/)
