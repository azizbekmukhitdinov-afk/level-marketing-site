---
title: Bounce rate nima: ma’nosi, formulasi va yaxshilash
description: Bounce rate nima: GA4’dagi rad etish ko‘rsatkichi qanday hisoblanadi, engagement rate bilan farqi, sabablar, sahifa turi bo‘yicha jadval va tuzatish.
date: 2026-12-25
slug: bounce-rate-nima
type: article
tags: bounce rate, sayt, GA4, analitika
key: bounce-rate-nima
rubric: target
cohort: biz
---

**Bounce rate (rad etish ko‘rsatkichi)** — saytga kirib, deyarli hech qanday faollik ko‘rsatmay chiqib ketgan sessiyalar ulushi. Google Analytics 4 da u «jalb qilinmagan» sessiyalar foizi hisoblanadi. Ko‘rsatkich yuqori bo‘lsa, sahifa tashrifchining kutganiga mos emas, sekin ochilyapti yoki keyingi qadam ko‘rinmayapti, degan ehtimol bor.

## Bounce rate qanday hisoblanadi

[Google Analytics yordam markaziga](https://support.google.com/analytics/answer/12195621) ko‘ra (2026-yil dekabr holatiga), GA4 da jalb qilingan sessiya uchta shartdan birini bajaradi: 10 soniyadan uzoq davom etadi, asosiy hodisa (key event) bor yoki kamida 2 ta sahifa ko‘rilgan. Bounce rate esa jalb qilish ko‘rsatkichining aksi:

**Bounce rate = 100% − Engagement rate**

Shartli misol: 1 000 sessiyadan 620 tasi jalb qilingan bo‘lsa, engagement rate 62%, bounce rate 38%.

Eski Universal Analytics’da boshqacha ta’rif ishlatilgan (bitta sahifali sessiya), shuning uchun eski va yangi raqamlarni solishtirmang.

## Qaysi ko‘rsatkich normal

Yagona me’yor yo‘q: sahifa turi va trafik manbasi hal qiladi.

| Sahifa | Yuqori raqam nimani bildirishi mumkin |
|---|---|
| Blog maqolasi | o‘quvchi javob olib ketgan bo‘lishi ham mumkin |
| Mahsulot sahifasi | narx, rasm yoki yetkazish ma’lumoti yetarli emas |
| Reklama sahifasi | reklama va’dasi sahifaga mos emas |
| Kontakt sahifasi | qo‘ng‘iroq hodisa sifatida yozilmayapti |

Raqamni boshqa saytlar bilan emas, o‘z sahifangizning o‘tgan davri bilan solishtiring.

## Nima uchun tashrifchi chiqib ketadi

- sahifa telefonda sekin yuklanadi;
- birinchi ekranda nima taklif qilinayotgani tushunarsiz;
- reklamada bitta, saytda boshqa narsa;
- narx yoki shart yashirilgan;
- shrift mayda, tugmalar bosilmaydi;
- qalqib chiquvchi oynalar matnni yopadi.

## Telefon tezligi va mahalliy sharoit

O‘zbekistonda ko‘p tashrif telefondan, ko‘pincha mobil internetda bo‘ladi. Sahifa og‘ir rasm va video bilan yuklansa, odam kutmaydi. Rasmlarni siqing, avtomatik ishga tushadigan videoni olib tashlang, matnni rasm ichiga yozmang. Sahifa tilini ham tekshiring: reklama o‘zbekcha, sayt faqat ruscha bo‘lsa, tashrifchining bir qismi darhol chiqib ketishi mumkin. Har ikki tilda sahifa bo‘lsa, reklamadagi tilga mos versiyasiga yo‘naltiring.

## Level Marketing tajribasi: reklama va sahifa mosligi

Toshkentdagi agentligimizda jarayon olti bosqichli: brief va boshlang‘ich nuqta, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Sayt sahifasini «ishga tushirish» bosqichidan oldin telefonda o‘zingiz ochib ko‘rishni maslahat beramiz.

Meta reklama kabinetlarimizdagi lid-formalar tajribasi shuni eslatadi: hamma reklama ham saytga olib borishi shart emas. Kabinetlarimizda lid-forma arizasi klinikalarda o‘rtacha $0,49, B2B va ishlab chiqarishda $1,89 turadi, B2B’da qo‘ng‘iroq tugmasi ko‘pincha formadan yaxshiroq ishlaydi. Sahifadagi chiqib ketish yuqori bo‘lsa, trafikni vaqtincha forma yoki qo‘ng‘iroqqa yo‘naltirib solishtirish mumkin. Sahifangizni reklama nuqtai nazaridan ko‘rib chiqishimizni istasangiz, [bepul auditga yoziling](/ariza/).

Sinov oddiy: bir xil auditoriyaga ikki yo‘lni parallel ko‘rsating — biri saytga, biri lid-formaga — va ariza narxi bilan sotuvga aylanishni birga solishtiring. Faqat arzonlikka qarab xulosa qilmang.

## Bounce rate’ni qanday pasaytirish

1. GA4 da sahifa va manba bo‘yicha eng yomon joylarni toping.
2. Sahifani oddiy telefonda va sekin internetda ochib ko‘ring.
3. Sarlavhani reklama va’dasi bilan bir xil qiling.
4. Birinchi ekranga narx diapazoni, manfaat va bitta tugma qo‘ying.
5. Bir o‘zgarishni kiritib, ikki hafta kuzating.

Tashrifchi qayerda to‘xtayotganini [Microsoft Clarity kabi issiqlik xaritasi vositasi](/blog/microsoft-clarity-biznes-uchun/) ko‘rsatadi. GA4 sozlamasi bo‘lmasa, avval [Google Analytics 4 ni ulang](/blog/google-analytics-4/).

## Jalb qilinganlikni to‘g‘ri o‘lchash

Bounce rate hodisalar sozlanmagan bo‘lsa aldashi mumkin. Telefon raqamini bosish, Telegram’ga o‘tish va forma yuborishni key event qilib belgilang. Shunda qo‘ng‘iroq qilgan odam «rad etgan» bo‘lib qolmaydi. Ichki tashriflar (xodimlar) va botlarni ham filtrlang, aks holda raqam buziladi.

## Misol: bitta sahifani tuzatish rejasi

Shartli misol: kurs sahifasiga oyiga 2 000 sessiya keladi, bounce rate 68%, arizalar 30 ta. Avval qaysi manba yomon ekanini ko‘ring: Instagram reklamasi 75%, qidiruv 45% bo‘lsa, muammo ko‘proq reklama va sahifa mosligida. Keyin birinchi ekranni o‘zgartiring: reklamadagi taklif, narx diapazoni, boshlanish sanasi va «Yozilish» tugmasi.

| Hafta | O‘zgarish | Nimani o‘lchash |
|---|---|---|
| 1 | sarlavha va birinchi ekran | bounce rate, tugma bosilishi |
| 2 | forma 3 maydongacha | yuborilgan arizalar |
| 3 | rasm siqish | yuklanish va chiqib ketish |
| 4 | fikrlar bloki | arizadan sotuvga aylanish |

Bir vaqtda hamma narsani o‘zgartirsangiz, nima yordam berganini bilmaysiz. Natijani ariza va sotuv bilan birga baholang: chiqib ketish kamaysa-yu arizalar ko‘paymasa, maqsadga erishilmagan.

## Ko‘p uchraydigan xatolar

- butun sayt bo‘yicha bitta o‘rtacha raqamga qarab xulosa qilish;
- juda kam tashrifli sahifaning foizini jiddiy qabul qilish;
- ko‘rsatkichni sun’iy pasaytirish uchun keraksiz hodisa qo‘shish;
- reklama kampaniyasi o‘zgargan davrni e’tiborsiz qoldirish.

Har bir xulosadan oldin sessiyalar soni yetarlimi, shuni tekshiring. O‘nlab tashrif bo‘yicha chiqqan foiz tasodifiy bo‘lishi mumkin.

Tuzatishdan oldin hozirgi raqamlarni skrinshot qilib yoki jadvalga yozib qo‘ying: sessiyalar, bounce rate, arizalar va sotuvlar. Boshlang‘ich nuqtasiz yaxshilanishni isbotlab bo‘lmaydi. Ikki haftadan keyin xuddi shu to‘rt raqamni bir xil davr uzunligida taqqoslang va natijani jamoa bilan qisqa muhokama qiling.

## Savol-javob

### 70% bounce rate yomonmi?
Sahifaga bog‘liq. Maqolada bu normal bo‘lishi mumkin, sotuv sahifasida esa tekshirishga sabab.

### Bounce rate Google o‘rnini tushiradimi?
To‘g‘ridan-to‘g‘ri shunday deb hisoblash uchun asos yo‘q. Asosiysi, sahifa savolga to‘liq javob bersin.

### Qayerdan ko‘raman?
GA4 hisobotlarini moslashtirib, bounce rate ko‘rsatkichini qo‘shishingiz mumkin.

## Xulosa

Bounce rate tashxis emas, signal. Avval hodisalarni to‘g‘ri sozlang, keyin eng ko‘p trafikli sahifadan boshlab birma-bir tuzating.

## Shu mavzuda yana

- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [Microsoft Clarity nima: bepul heatmap va sessiya yozuvlari](/blog/microsoft-clarity-biznes-uchun/)
- [Internet-marketing orqali sotuvni qanday oshirish mumkin: O‘zbekistondagi biznes uchun xarita](/blog/internet-marketing-sotuvni-oshirish/)
