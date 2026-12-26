---
title: AI bilan xodimlarni o‘qitish: reja, test va promptlar
description: AI bilan xodimlarni o‘qitish usuli: ko‘nikmalar ro‘yxati, qisqa darslar, test va rolli mashq promptlari, natijani tekshirish va maxfiylik qoidalari.
date: 2026-12-26
slug: ai-bilan-xodimlarni-oqitish
type: article
tags: AI, xodimlarni o‘qitish, onboarding, promptlar
key: ai-bilan-xodimlarni-oqitish
rubric: biznes
cohort: biz2
---

AI bilan xodimlarni o‘qitish — bu kompaniyaning o‘z qoidalari va ish misollaridan sun’iy intellekt yordamida qisqa darslar, testlar va mashq suhbatlari tayyorlash. Usul besh qadamdan iborat: ko‘nikmani aniqlash, materialni yig‘ish, dars va test tuzish, rolli mashq, ish joyida tekshirish. Baho va yakuniy qarorni rahbar beradi.

## Qaysi o‘qitishni AI bilan qilish mumkin

AI takrorlanadigan va yozma qoidasi bor bilimlarni o‘rgatishda qulay: mahsulot, narx, xizmat tartibi, mijoz bilan suhbat, dasturdan foydalanish. Qo‘l mehnati, xavfsizlik talab qiladigan ishlar va nozik kadrlar masalasi ustoz bilan birga o‘tilishi kerak.

| Ko‘nikma | AI qanday yordam beradi | Kim tekshiradi |
|---|---|---|
| Mahsulot bilimi | konspekt va test | mahsulot bo‘yicha mas’ul |
| Mijoz bilan suhbat | rolli mashq | sotuv rahbari |
| Xizmat tartibi | chek-list va vaziyat | smena boshlig‘i |
| Excel, CRM | qadamli topshiriq | tajribali xodim |
| Xavfsizlik, tibbiyot | faqat eslatma | mutaxassis |

## 5 qadamli o‘qitish rejasi

Reja yozma tartibdan boshlanadi: agar qoida faqat rahbarning boshida bo‘lsa, AI uni o‘ylab topadi.

1. **Vazifani yozing:** xodim ikki haftadan keyin nimani mustaqil qila olishi kerak.
2. **Manbalarni yig‘ing:** prays, qoidalar, ko‘p so‘raladigan savollar, yaxshi va yomon suhbat namunalari (ismlarsiz).
3. **Darslarga bo‘ling:** har biri 10–15 daqiqalik, bitta mavzu.
4. **Test va mashq:** har darsdan keyin 5 savol va bitta vaziyat.
5. **Ish joyida kuzating:** bir hafta davomida haqiqiy vazifada tekshiring.

Shartli misol — kafe ofitsianti uchun birinchi hafta:

| Kun | Mavzu | Tekshiruv |
|---|---|---|
| 1 | menyu va tarkib | 10 savollik test |
| 2 | allergen va almashtirish savollari | 3 vaziyat |
| 3 | buyurtmani qabul qilish | rolli mashq |
| 4 | shikoyat bilan ishlash | rolli mashq |
| 5 | to‘liq smena | rahbar kuzatuvi |

## Tayyor promptlar

Hujjat matnini promptga qo‘shing va model faqat shu matnga tayanishini talab qiling.

```
Quyidagi qoidalar asosida 10 daqiqalik dars tuz: maqsad, 5 ta asosiy band, 2 ta misol. Matnda yo‘q narsani qo‘shma, noaniq joyni savol qilib yoz: [matn].
```

```
Shu dars bo‘yicha 8 ta savolli test tuz: har birida 4 variant, to‘g‘ri javob va qisqa izoh. Savollarni yodlash emas, vaziyat shaklida yoz.
```

```
Sen norozi mijozsan: buyurtma kechikdi. Men ofitsiantman. Bittadan gap yoz va javobimni kut. 6 navbatdan keyin qoidalarimiz bo‘yicha kuchli va zaif joylarimni ayt: [qoidalar].
```

```
Mana xodimning javobi: [javob]. Mezonlar bo‘yicha 1–5 ball qo‘y va har ball uchun bitta dalil keltir: salomlashish, savol berish, yechim, xulosa.
```

Kirish va natija namunasi (shartli): kirishda «buyurtma 25 daqiqada tayyor bo‘lmasa, mijozga sababini aytamiz va ichimlik taklif qilamiz» degan qoida beriladi; AI shu qoida bo‘yicha «40 daqiqa kutgan mijoz» vaziyatini va 3 ta savolli testni tuzadi.

## Level Marketing tajribasi: o‘qitishni ish bilan bog‘lash

Level Marketing — Toshkentdagi marketing agentlik, jamoamizda 25 dan ortiq mutaxassis bor: target, SMM, video va analitika yo‘nalishlarida. Maslahatimiz: o‘qitishni alohida tadbir qilmang, uni mijozga sezilarli me’yorga ulang. Masalan, biz arizaga 30 daqiqada javob berishni me’yor qilganmiz; bunday aniq qoida dars, test va kuzatuvning tayyor mavzusi.

Oylik hisobotni mijoz ofisida yuzma-yuz taqdim etamiz, xodimni bunday suhbatga ham tayyorlash kerak: raqamni sodda tilda tushuntirish alohida ko‘nikma. Sotuv jamoasi uchun mashqni haqiqiy savollardan tuzing. O‘zimizning CRM’da sun’iy intellekt yordamchisi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi — nazorat bo‘lmasa, o‘qitishning ta’siri tez so‘nadi. Bizning lid narxi bo‘yicha o‘rtacha ko‘rsatkichlarimiz (masalan, ta’limda $1,59) har bir arizaning pul turishini ko‘rsatadi: javobi sust xodim byudjetni yo‘qotadi. O‘qitish va reklama voronkasini birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Natijani qanday tekshirish

Test ballining o‘zi yetarli emas: xodim bilgani bilan qo‘llamasligi mumkin. Uch darajani kuzating: bilim (test), ko‘nikma (rolli mashq) va ish natijasi (xatolar, shikoyatlar, javob vaqti). Har birini o‘qitishdan oldin va keyin solishtiring. AI bergan bahoni rahbar namunaviy suhbatlarda tekshirsin, chunki model ohang va mahalliy iboralarni noto‘g‘ri tushunishi mumkin.

Sotuvchilar uchun tayyor ketma-ketlik [sotuvchini o‘qitish rejasi](/blog/sotuvchini-oqitish/)da, menejerlar uchun esa [90 kunlik reja](/blog/sotuv-menejerlarini-oqitish/)da keltirilgan.

## Hisob: ustoz vaqti qancha turadi

AI xarajatni yo‘q qilmaydi, uni material tayyorlashdan nazoratga ko‘chiradi. Quyidagi raqamlar shartli misol: ustozning bir soati 50 000 so‘m deb olindi.

| Ish | AI’siz | AI bilan |
|---|---|---|
| 5 ta darsni tayyorlash | 10 soat | 3 soat |
| Testlar tuzish | 3 soat | 1 soat |
| Rolli mashq va tekshiruv | 4 soat | 4 soat |
| **Jami** | 17 soat = 850 000 so‘m | 8 soat = 400 000 so‘m |

Farq 450 000 so‘m, lekin mashq va ish joyidagi kuzatuv vaqti qisqarmagan — aynan shu qism natija beradi. O‘z hisobingizda soatni jurnalga yozib boring, taxminga emas, o‘lchovga tayaning. Ikkinchi yangi xodim kelganda material tayyor turgani uchun tejash yanada seziladi, faqat narx va qoidalar yangilanganini tekshirib oling. Tejalgan soatlarni yangi xodim bilan birga ishlashga, uning birinchi mijozlar bilan suhbatini tinglashga va savollariga javob berishga sarflang.

Har bir yangi xodim uchun oddiy varaq oching: mavzu, dars sanasi, test balli, mashq bahosi va ustoz izohi. Undan qaysi darsni qayta yozish kerakligi ko‘rinadi: bitta savolda deyarli hamma adashsa, muammo odamlarda emas, materialda.

## Maxfiylik va xatolar

AI’ga xodimning shaxsiy ma’lumotlari, maoshi, tibbiy holati, mijozlar ismi va telefoni, parollar hamda ichki moliya berilmaydi. Suhbat namunalarini yuklashdan oldin ismlarni olib tashlang. Ko‘p uchraydigan xatolar:

- Hujjatsiz «umumiy sotuv darsi» so‘rash.
- Hamma xodimga bir xil uzun kurs berish.
- AI javobini tekshirmay tarqatish: narx va qoida noto‘g‘ri chiqishi mumkin.
- Qoidalar o‘zgarganda materialni yangilamaslik.
- O‘qitishni jazo sifatida ko‘rsatish — xodim xatosini yashiradi.

## Savol-javob

### AI bilan o‘qitish qancha turadi?
Ko‘plab chat vositalarining bepul rejasi kichik boshlanishga yetishi mumkin; cheklov va tariflar o‘zgarib turadi, rasmiy sahifadan tekshiring. Asosiy xarajat — material tayyorlaydigan odamning vaqti.

### O‘zbek tilida ishlaydimi?
Ko‘p modellar o‘zbekcha javob beradi, ammo so‘z va grammatikada xato bo‘ladi. Nashr qilishdan oldin ona tili egasi ko‘rib chiqsin, atamalar ro‘yxatini promptga qo‘shing.

### Yangi xodim AI bilan yolg‘iz o‘qiy oladimi?
Qisman: takrorlash va mashq uchun yaxshi. Savol berish va ish joyidagi amaliyot uchun mas’ul ustoz tayinlang.

### Qanchalik tez-tez takrorlash kerak?
Muhim qoidalarni bir hafta va bir oydan keyin qisqa test bilan takrorlang. Narx yoki tartib o‘zgarsa, darhol yangi dars bering.

## Xulosa

AI o‘qitish materialini tez tayyorlaydi, ammo sifat manba hujjati va rahbar kuzatuviga bog‘liq. Bitta lavozim va bir haftalik rejadan boshlang, natijani o‘lchang, keyin kengaytiring. Agar muammo sotuv va arizalarda bo‘lsa, bepul auditda voronkani ham birga ko‘ramiz.

## Shu mavzuda yana

- [Jamoani AI’ga o‘rgatish: kichik biznes uchun 30 kunlik reja](/blog/jamoani-ai-ga-orgatish/)
- [NotebookLM bilan xodimlarni o‘qitish: reglament, test, audio](/blog/notebooklm-xodimlarni-oqitish/)
- [Trening nima: turlari, formati va narxni hisoblash](/blog/trening-nima/)
