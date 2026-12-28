---
title: Reklama byudjeti jadvali namunasi: ustun va formulalar
description: Reklama byudjeti jadvali namunasi: ko‘chirib olinadigan ustunlar, Google Sheets formulalari, so‘mdagi to‘ldirilgan misol va reja–fakt nazorati.
date: 2026-12-26
slug: reklama-byudjeti-jadvali-namunasi
type: article
tags: reklama byudjeti, jadval, Google Sheets, reja-fakt
key: reklama-byudjeti-jadvali-namunasi
rubric: target
cohort: biz2
---

Reklama byudjeti jadvali — bu har bir kanal va kampaniya bo‘yicha rejadagi sarf, fakt sarf, arizalar va sotuvlar bir joyda yoziladigan fayl. Quyida ko‘chirib olinadigan ustunlar, formulalar va to‘ldirilgan shartli namuna bor. Uni Google Sheets yoki Excel’da o‘n daqiqada tuzish mumkin.

## Jadvalda qaysi ustunlar bo‘ladi

Har bir qator — bir kampaniyaning bir haftasi. Shunda oylik va kanal bo‘yicha jamlash oson bo‘ladi.

| Ustun | Sarlavha | Kim to‘ldiradi |
|---|---|---|
| A | Hafta boshi (sana) | Targetolog |
| B | Kanal | Targetolog |
| C | Kampaniya | Targetolog |
| D | Reja sarf, so‘m | Rahbar |
| E | Fakt sarf, so‘m | Targetolog |
| F | Arizalar | Targetolog |
| G | Sifatli arizalar | Sotuv menejeri |
| H | Sotuvlar | Sotuv menejeri |
| I | Tushum, so‘m | Hisobchi yoki menejer |
| J | Izoh | Hammasi |

Valyutada to‘lanadigan reklama uchun alohida «to‘lov summasi» va «kurs» ustunini qo‘shing: kursni to‘lov kunidagi bank ma’lumotidan oling.

## Formulalar

Hisoblanadigan ustunlarni qo‘lda yozmang. Ikkinchi qator uchun:

- K (bajarilish): `=IFERROR(E2/D2; 0)` — foiz formatida.
- L (ariza narxi): `=IFERROR(E2/F2; "")`
- M (sifatli ariza narxi): `=IFERROR(E2/G2; "")`
- N (bitta sotuv narxi): `=IFERROR(E2/H2; "")`
- O (sarf ulushi): `=IFERROR(E2/I2; "")`

Jamlash uchun: `=SUMIF(B:B; "Instagram"; E:E)`. Jadval tili sozlamasiga qarab ajratuvchi nuqtali vergul yoki vergul bo‘ladi. Jami qatorda o‘rtacha narxlarni ustundagi qiymatlar o‘rtachasi bilan emas, umumiy sarfni umumiy ariza soniga bo‘lib hisoblang.

## To‘ldirilgan namuna

**Shartli misol**, mebel do‘koni, bir oy:

| Kanal | Reja sarf | Fakt sarf | Ariza | Sifatli | Sotuv |
|---|---|---|---|---|---|
| Instagram / Facebook target | 8 000 000 | 7 600 000 | 190 | 95 | 14 |
| Qidiruv reklamasi | 3 000 000 | 3 300 000 | 55 | 40 | 9 |
| Telegram kanallar | 2 000 000 | 2 000 000 | 25 | 10 | 2 |
| Video ishlab chiqarish | 3 000 000 | 3 000 000 | — | — | — |
| Jami | 16 000 000 | 15 900 000 | 270 | 145 | 25 |

Hisob: ariza narxi reklama sarfi bo‘yicha 12 900 000 ÷ 270 ≈ 47 800 so‘m. Video bilan birga bitta sotuv 15 900 000 ÷ 25 = 636 000 so‘mga tushadi. Ikkala raqamni yozing: biri kampaniya sozlamalarini, ikkinchisi biznes xarajatini ko‘rsatadi.

## Level Marketing tajribasi: boshlang‘ich raqamni sohadan oling

Level Marketing — Toshkentdagi marketing agentligi, 200 dan ortiq loyihada ishlaganmiz va Meta kabinetlarida 700 000 dollardan ortiq byudjet boshqarganmiz. Kabinetlarimiz bo‘yicha lid formasi arizasining o‘rtacha narxi sohaga qarab farq qiladi: elektronika do‘konlarida taxminan 0,39 dollar, B2B va ishlab chiqarishda 1,89, mebel va interyerda 4,39.

Jadval to‘ldirayotganda shu farqni yodda tuting: bir sohaning rejasini boshqasiga ko‘chirmang. Ko‘p sohalarda faqat Toshkent auditoriyasi butun mamlakatga qaraganda qimmatroq, shuning uchun hudud ustunini alohida qo‘shishni maslahat beramiz. Raqamlar reklama ko‘rsatkichi, sotuv emas.

Yana bir amaliy taklif: jadvalda «arizaga javob vaqti» ustunini ham oching. Bizning tartibda arizaga 30 daqiqa ichida javob beriladi, chunki kech qo‘ng‘iroq sarflangan reklama pulini yo‘qotadi. Shu ustun byudjet muammosi ko‘rinib turgan joyda aslida aloqa muammosi borligini ko‘rsatishi mumkin.

Sarf rejangizni tekshirib olish uchun [bepul auditga ariza qoldiring](/ariza/).

## Reja–fakt nazorati

Jadvalni haftada bir marta, belgilangan kunda yopish kerak. Tekshiriladigan savollar:

1. Fakt sarf rejadan 10% dan ko‘p og‘dimi va nega?
2. Qaysi kampaniyada sifatli ariza eng arzon?
3. Qaysi qatorda ariza bor, ammo sotuv yo‘q — muammo arizada yoki qo‘ng‘iroqdami?
4. Keyingi haftada pul qayerdan qayerga ko‘chadi?

Qarorni izoh ustuniga yozing: oy oxirida nima uchun o‘zgartirilgani esdan chiqadi. Shartli rang belgisi qulay: bajarilish 110% dan oshsa sariq, 90% dan past bo‘lsa kulrang.

## Byudjetni jadvalga qanday kiritish

Rejadagi summa havodan olinmaydi: sotuv maqsadidan orqaga hisoblanadi. Tartibi [reklama byudjetini hisoblash](/blog/reklama-byudjetini-hisoblash/) maqolasida. Kanallar orasida ulushlarni belgilash uchun [byudjetni kanallarga taqsimlash](/blog/byudjetni-kanallarga-taqsimlash/) qoidasidan foydalaning. Zaxira sifatida umumiy summaning bir qismini sinovlarga ajratib, alohida qator qiling.

Bayram va aksiyalar oldidan alohida «mavsum» qatori qo‘shing, shunda odatiy haftalar o‘rtachasi buzilmaydi.

## Ko‘p uchraydigan xatolar

- Faqat sarf va ariza yozish, sotuvni qo‘shmaslik.
- Turli valyutadagi summalarni bir ustunda aralashtirish.
- Video, dizayn va mutaxassis haqini unutish.
- Formulali katakni qo‘lda o‘zgartirish: bu ustunlarni himoyalab qo‘ying.
- Har oy yangi fayl ochib, taqqoslashni imkonsiz qilish.

## Jadvalni o‘qishga misol

Namunadagi raqamlardan uch xil xulosa chiqadi. **Shartli misol** bo‘yicha qidiruv reklamasida sotuv narxi 3 300 000 ÷ 9 ≈ 367 000 so‘m, ijtimoiy tarmoq targetida 7 600 000 ÷ 14 ≈ 543 000 so‘m, Telegram kanallarida esa 2 000 000 ÷ 2 = 1 000 000 so‘m.

Birinchi qarashda Telegramni to‘xtatish kerakdek. Ammo ikkita sotuv juda kichik tanlanma: bir-ikkita qo‘shimcha xarid natijani keskin o‘zgartiradi. Shu sababli qarorni kamida bir-ikki oylik yig‘indi asosida qabul qiling. Qidiruv kanalida esa talab cheklangan bo‘lishi mumkin: byudjetni ikki barobar oshirish arizani ikki barobar ko‘paytirishi shart emas. O‘zgarishni bosqichma-bosqich qiling va har bosqichdan keyin yangi narxni jadvalda tekshiring.

## Oylik yakun varag‘i

Alohida varaqda har oy uchun bitta qator saqlang: jami reja, jami fakt, arizalar, sifatli arizalar, sotuvlar va tushum. Shunda olti oydan keyin mavsumiylik va kanallarning o‘zgarishi ko‘rinadi. Qiymatlarni asosiy varaqdan formulalar bilan oling, qo‘lda ko‘chirmang. Fayl egasi oy yopilgach, o‘tgan davrni tahrirlashdan himoyalab qo‘ysin, aks holda eski raqamlar bilinmay o‘zgarib ketadi.

Fayl havolasini faqat kerakli odamlarga oching: unda tushum va sotuv ma’lumotlari bor.

## Savol-javob

### Excel yoki Google Sheets — qaysi biri qulay?

Bir necha kishi bir vaqtda to‘ldirsa, Google Sheets qulayroq. Bir kishi ishlasa, Excel ham yetadi. Formulalar o‘xshash.

### Kichik biznesga shunday katta jadval kerakmi?

Boshlanishiga sana, kanal, sarf, ariza va sotuv ustunlari yetarli. Qolganini keyin qo‘shasiz.

### Jadvalni kim yuritishi kerak?

Bitta egasi bo‘lsin, qolganlar faqat o‘z ustunlarini to‘ldirsin. Egasi haftalik yopilishni nazorat qiladi.

## Xulosa

Yaxshi byudjet jadvali sarfni sotuv bilan bitta qatorda ko‘rsatadi. Ustunlarni ko‘chiring, birinchi oyda soddaroq to‘ldiring va har hafta bitta qaror yozing. Lidlar ro‘yxati bilan ishlash [Google Sheets marketolog uchun](/blog/google-sheets-marketolog-uchun/) maqolasida.

## Shu mavzuda yana

- [Reklama byudjetini hisoblash: formula va so‘mda misol](/blog/reklama-byudjetini-hisoblash/)
- [Marketing byudjetini qanday rejalash: daromaddan foiz va maqsaddan hisob](/blog/marketing-byudjeti-rejasi/)
- [Xarajatlar jadvali namuna: ustunlar va formulalar](/blog/xarajatlar-jadvali-namuna/)
