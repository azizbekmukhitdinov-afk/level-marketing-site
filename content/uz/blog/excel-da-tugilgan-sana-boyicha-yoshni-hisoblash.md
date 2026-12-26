---
title: Excel da tug‘ilgan sana bo‘yicha yoshni hisoblash va staj
description: Excelda DATEDIF va TODAY bilan yoshni va ish stajini hisoblash: yil, oy, kun formulalari, bir nechta davr stajini qo‘shish va xatolarni tuzatish.
date: 2026-12-27
slug: excel-da-tugilgan-sana-boyicha-yoshni-hisoblash
type: article
tags: Excel, DATEDIF, staj, kadrlar
key: excel-da-tugilgan-sana-boyicha-yoshni-hisoblash
rubric: biznes
cohort: biz3
---

Excelda tug‘ilgan sana bo‘yicha yoshni hisoblash uchun =DATEDIF(B2;TODAY();"y") formulasini yozing: B2 — tug‘ilgan sana, natija — to‘liq yoshlar soni. Ish stajini ham xuddi shunday hisoblash mumkin, faqat tug‘ilgan sana o‘rniga ishga kirgan sana olinadi va "ym", "md" birliklari bilan oy va kun qo‘shiladi.

Formulalardagi ajratuvchi kompyuter sozlamasiga bog‘liq: ba’zida nuqta-vergul (;), ba’zida vergul (,). Excel xato ko‘rsatsa, ikkinchisini sinang.

## DATEDIF formulasi qanday ishlaydi

[DATEDIF](https://support.microsoft.com/en-us/office/datedif-function-25dba1a4-2812-480b-84dd-8b32a451b35c) ikki sana orasidagi farqni tanlangan birlikda qaytaradi: DATEDIF(boshlanish; tugash; birlik). Boshlanish sanasi tugashdan katta bo‘lsa, #NUM! xatosi chiqadi.

| Birlik | Nima qaytaradi |
|---|---|
| "y" | to‘liq yillar |
| "m" | to‘liq oylar |
| "d" | kunlar |
| "ym" | yillardan ortgan to‘liq oylar |
| "md" | oylardan ortgan kunlar |
| "yd" | yillardan ortgan kunlar |

Microsoft "md" birligi ayrim hollarda noto‘g‘ri natija berishi mumkinligi haqida ogohlantiradi, shuning uchun muhim hujjatda natijani tekshiring.

## Yoshni yil, oy va kunda chiqarish

Misol: B2 — 15.03.1995, hisob sanasi — 27.12.2026.

| Katak | Formula | Natija |
|---|---|---|
| C2 | =DATEDIF(B2;D1;"y") | 31 |
| D2 | =DATEDIF(B2;D1;"ym") | 9 |
| E2 | =DATEDIF(B2;D1;"md") | 12 |

D1 da hisob sanasi turadi. Bitta matnda chiqarish:

=DATEDIF(B2;D1;"y")&" yil "&DATEDIF(B2;D1;"ym")&" oy "&DATEDIF(B2;D1;"md")&" kun"

TODAY() har kuni o‘zgaradi. Buyruq yoki hisobot sanasiga bog‘lash kerak bo‘lsa, sanani alohida katakka yozing.

## Excel da stajni hisoblash

Ishga kirgan sana 01.09.2019, hisob sanasi 27.12.2026 bo‘lsa, staj 7 yil 3 oy 26 kun. Formula yuqoridagi kabi. Oxirgi ish kuni ham hisobga kirishi kerak bo‘lsa, tugash sanasiga 1 qo‘shing: DATEDIF(A2;B2+1;"m").

## Bir nechta ish davrini qo‘shish

Matnli natijalarni qo‘shib bo‘lmaydi, shuning uchun har davrni oylarda hisoblang.

| Boshlanish | Tugash | Oylar formulasi | Oylar |
|---|---|---|---|
| 10.02.2018 | 09.05.2021 | =DATEDIF(A2;B2+1;"m") | 39 |
| 01.06.2021 | 31.12.2026 | =DATEDIF(A3;B3+1;"m") | 67 |

Jami =C2+C3 = 106 oy. Yil: =INT(106/12) = 8, oy: =MOD(106;12) = 10. Natija 8 yil 10 oy. To‘liq oyga yetmagan qoldiq kunlar bu usulda tushib qoladi. Rasmiy mehnat stajini hisoblash qoidalari alohida; hujjat uchun lex.uz va kadrlar bo‘limi tartibiga tayaning.

## Level Marketing tajribasi: jadval ma’lumoti bilan ishlash

Level Marketing — Toshkentdagi marketing agentligi, jamoada 25 dan ortiq mutaxassis. Kadrlar, lid va reklama jadvallarida xato noto‘g‘ri formatdagi ma’lumotdan chiqishi mumkin, shuning uchun maslahatimiz: sana ustunini matn emas, sana formatida saqlang va kiritishni ma’lumot tekshiruvi (Data Validation) bilan cheklang.

Jadvalga bir kishi mas’ul bo‘lsin va ustun nomlari o‘zgartirilmasin: formulalar aynan shu tuzilmaga bog‘langan, bitta ko‘chirilgan ustun hisobotni buzishi mumkin. Haftada bir marta bo‘sh va takror qatorlarni tekshirib chiqish ham foydali odat.

O‘z mijozlarimizga oylik hisobotni yuzma-yuz topshiramiz; hisobotdagi har raqamning manbasi va sanasi ko‘rinib turishi ma’qul. Lidlar jadvalida ariza kelgan vaqtni yozsangiz, javob 30 daqiqaga sig‘ayotganini formula bilan ko‘rasiz. Sotuv jadvallaringizni tartibga solish bo‘yicha [bepul auditga yoziling](/ariza/).

## Ko‘p uchraydigan xatolar

- **#NUM!** — boshlanish sanasi keyinroq.
- **#VALUE!** — sana matn sifatida yozilgan. =ISNUMBER(B2) bilan tekshiring.
- **Katta son chiqdi** — katak formati «Sana»; «Umumiy» yoki «Son» qiling.
- **#NAME?** — funksiya nomi noto‘g‘ri yozilgan.

Matnli sanani tuzatish uchun Data → Text to Columns yoki DATEVALUE ishlatiladi; natijani bir nechta qatorda ko‘z bilan tekshiring.

## Yubileyni va yosh guruhini topish

Yosh bo‘yicha guruh: =IF(C2<25;"25 gacha";IF(C2<40;"25–39";"40+")). Keyingi tug‘ilgan kun: =EDATE(B2;(DATEDIF(B2;TODAY();"y")+1)*12). Natija katagiga sana formatini bering. Shaxsiy ma’lumot bor faylni faqat vakolatli odamlar ko‘rsin.

## Ro‘yxat bo‘yicha birdaniga hisoblash

Xodimlar jadvalida formulani birinchi qatorga yozib, pastga tortsangiz, har bir odam uchun hisoblanadi. Hisob sanasi bitta katakda bo‘lsa, unga mutlaq havola bering: $D$1, aks holda tortilganda u ham siljiydi.

| A | B | C |
|---|---|---|
| F.I.Sh. | Tug‘ilgan sana | Yosh |
| 1-xodim | 15.03.1995 | =DATEDIF(B2;$D$1;"y") |
| 2-xodim | 02.11.2001 | =DATEDIF(B3;$D$1;"y") |

Bo‘sh qatorda g‘alati son chiqmasligi uchun formulani shartga o‘rang: =IF(B2="";"";DATEDIF(B2;$D$1;"y")). Jadvalni rasmiy Excel jadvaliga (Ctrl+T) aylantirsangiz, yangi qator qo‘shilganda formula o‘zi davom etadi.

## Natijani tekshirish

Uchta chegara holatini qo‘lda sinang: tug‘ilgan kuni bugun bo‘lgan odam, ertaga bo‘lgan odam va 29-fevralda tug‘ilgan odam. Stajda esa oy oxirida ishga kirgan xodimni tekshiring. Muhim qaror — ustama yoki ta’til kuni — shu raqamga bog‘liq bo‘lsa, natijani kadrlar hujjati bilan solishtiring.

## Pensiya yoki yubiley sanasini oldindan ko‘rish

Kadrlar rejasi uchun ma’lum yoshga to‘ladigan sanani chiqarish mumkin: =EDATE(B2;12*N), bu yerda N — kerakli yosh. Masalan, ish stajining 5 yillik sanasi uchun ishga kirgan sanaga 60 oy qo‘shiladi. Yaqin 30 kundagi sanalarni shartli formatlash bilan ajratsangiz, rahbar tabrik yoki hujjat muddatini unutmaydi. Pensiya yoshi kabi huquqiy chegaralarni esa jadvalga xotiradan yozmang: amaldagi normani lex.uz dan tekshiring va manbani yonida qayd eting.

## Boshqa dasturdan kelgan sanalar

Hisob tizimi yoki onlayn formadan eksport qilingan sana ko‘pincha matn bo‘lib tushadi. Asl ustun nusxasini saqlang, nusxani o‘girib, bir necha qiymatni solishtiring. Kun va oy almashib qolmaganini alohida tekshiring: 03.05 bilan 05.03 boshqa sana, Excel esa xato haqida ogohlantirmaydi. Shaxsiy ma’lumotli faylni umumiy chatlarga yubormang.

Formulalar bilan yangi boshlayotgan bo‘lsangiz, avval [Excel qanday ishlatiladi](/blog/excel-qanday-ishlatiladi/) qo‘llanmasini ko‘ring; murakkab holatlar uchun [AI bilan Excel](/blog/ai-bilan-excel-jadvallar/) usuli yordam beradi.

## Savol-javob

### DATEDIF Excel ro‘yxatida nega chiqmaydi?

Bu eski moslik funksiyasi, avtomatik taklifda ko‘rinmasligi mumkin, lekin qo‘lda yozilsa ishlaydi.

### Yoshni YEARFRAC bilan hisoblasa bo‘ladimi?

Mumkin: =INT(YEARFRAC(B2;TODAY();1)). Chegara sanalarda natijani DATEDIF bilan solishtiring.

### Google Sheets’da ham ishlaydimi?

Ha, DATEDIF u yerda ham bor.

## Xulosa

Yosh uchun DATEDIF va "y", staj uchun "y", "ym", "md"; davrlarni esa oylarda qo‘shing. Sana formati to‘g‘riligini birinchi tekshiring.

## Shu mavzuda yana

- [Excel qanday ishlatiladi: formulalar, jadval va namuna](/blog/excel-qanday-ishlatiladi/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/)
