---
title: Khanmigo nima: AI repetitor, narx va o‘quv markazi uchun 3 prompt
description: Khanmigo — Khan Academy’ning AI repetitori va o‘qituvchi yordamchisi. Narx, O‘zbekistonda mavjudligi va ChatGPT’da o‘quv markazi uchun 3 tayyor prompt.
date: 2026-12-11
slug: khanmigo-biznes-uchun
type: article
tags: Khanmigo, AI repetitor, o‘quv markazi, Khan Academy, dars rejasi
key: khanmigo-biznes-uchun
rubric: biznes
---

Khanmigo — Khan Academy tashkil etgan AI repetitor va o‘qituvchi yordamchisi: o‘quvchiga javobni aytmaydi, savol berib, o‘zi topishga yo‘naltiradi, o‘qituvchiga esa dars rejasi, rubrika va topshiriqlar tayyorlaydi. 2026-yil dekabr holatiga o‘qituvchilar uchun bepul vositalar deyarli barcha mamlakatlarda ochiq, pullik o‘quvchi rejasi esa faqat AQShda sotiladi.

O‘zbekistondagi o‘quv markazi egasi uchun Khanmigo’ning o‘zi emas, uning **yondashuvi** qimmatli: uni ChatGPT yoki Gemini’da bir kunda takrorlash mumkin. Quyida bunga tayyor ko‘rsatmalar bor.

## Khanmigo nima va kim yaratgan

Khanmigo’ni notijorat ta’lim tashkiloti Khan Academy yaratgan. Rasmiy sahifada ([khanmigo.ai](https://www.khanmigo.ai/)) u uch xil auditoriyaga bo‘lingan: o‘qituvchilar, o‘quvchilar va ota-onalar, shuningdek maktab okruglari uchun alohida taklif.

Asosiy g‘oya oddiy: oddiy chatbot «5x = 20 bo‘lsa, x = 4» deb javobni beradi, Khanmigo esa «5 ni qanday amal bilan yo‘q qilsak bo‘ladi?» deb so‘raydi. Sayt matnida ham aynan shu aytilgan: u o‘quvchini javobni to‘g‘ridan-to‘g‘ri bermasdan, mustaqil o‘ylashga undaydi.

O‘qituvchi tomonida esa 20 ga yaqin vosita bor: dars rejasi, rubrika generatori, test savollari, ota-onaga xat va hokazo.

## Khanmigo O‘zbekistonda ishlaydimi

Qisqa javob: o‘qituvchi vositalari — ehtimol ha, o‘quvchi rejasi — yo‘q.

Khan Academy yordam markazi ma’lumotiga ko‘ra ([locales maqolasi](https://support.khanacademy.org/hc/en-us/articles/28467553186317-What-locales-are-Khanmigo-s-Free-Teacher-Tools-available-in)), bepul o‘qituvchi vositalari deyarli barcha mamlakat va hududlarda ochiq. Istisnolar: Kuba, Eron, Shimoliy Koreya, Suriya va Ukrainaning Qrim, Donetsk va Luhansk hududlari. O‘zbekiston bu ro‘yxatda yo‘q. Lekin vositalar faqat qo‘llab-quvvatlanadigan tillarda ishlaydi va o‘zbek tili ular orasida tasdiqlanmagan.

Pullik Khanmigo (o‘quvchi va ota-ona uchun) yordam markazi so‘ziga ko‘ra hozircha faqat AQShda sotiladi. Taqqoslash jadvali:

| Reja | Kimga | Narx (2026-yil dekabr) | O‘zbekistonda |
|---|---|---|---|
| Teacher tools | O‘qituvchi | Bepul | Ehtimol ochiq, tilni tekshiring |
| Learner / parent | O‘quvchi, ota-ona | Sharhlarda oyiga taxminan $4, rasmiy sahifada tekshiring | Hozircha faqat AQSh |
| District | Maktab okrugi | Kelishuv asosida | Amaliy emas |

Narxlar bo‘yicha uchinchi tomon sharhlari bir-biriga mos kelmaydi, shuning uchun hisob-kitobdan oldin rasmiy sahifani oching. Ro‘yxatdan o‘tishdan oldin o‘qituvchi roli va til sozlamasini tekshiring: ba’zi funksiyalar, masalan Writing Coach, faqat AQSh o‘qituvchilari uchun.

## Savol beradigan repetitor nima uchun markazga foydali

Ko‘p o‘quv markazlari ChatGPT’ni «uy vazifasini yechib beradigan» vosita deb biladi va o‘quvchilarga taqiqlaydi. Khanmigo teskarisini ko‘rsatadi: AI javob emas, **savol** beradigan bo‘lsa, u o‘rganishga xalaqit bermaydi, yordam beradi. Batafsil qoidalar uchun [Ta’limda sun’iy intellekt: afzallik, muammo va o‘quvchi qoidalari](/blog/talimda-suniy-intellekt/) maqolasini ko‘ring.

Sokratik repetitorning uch belgisi:

- javobni darrov bermaydi, avval o‘quvchining nima bilishini so‘raydi;
- xatoni to‘g‘rilamaydi, xato qayerda ekanini so‘rab topadi;
- o‘quvchi yechganidan keyin «nega bunday ishladi?» deb so‘raydi.

Buni sozlash uchun maxsus dastur shart emas. ChatGPT’da loyiha yaratib, quyidagi ko‘rsatmani «Instructions» maydoniga qo‘ysangiz bo‘ladi ([ChatGPT Projects va GPT’lar: jamoa uchun yordamchi qurish](/blog/chatgpt-loyihalar-va-gpts/)); Gemini’da esa xuddi shunday «Gem» yaratiladi ([Gemini Gems nima](/blog/gemini-gems-biznes-uchun/)).

## Dars tayyorlash uchun 3 ta tayyor prompt

Quyidagi ko‘rsatmalarni Khanmigo’siz, istalgan chatbot’ga qo‘yish mumkin. Qavs ichidagi joylarni o‘zingiznikiga almashtiring.

### 1. Sokratik repetitor

```
Sen [fan, masalan: ingliz tili] bo‘yicha [daraja, masalan: A2] o‘quvchisi uchun repetitorsan.
Qoida: javobni hech qachon to‘g‘ridan-to‘g‘ri aytma. Avval o‘quvchi nimani bilishini so‘ra.
Har safar bitta savol ber. Xato qilsa, qayerda xato borligini so‘rab toptir.
O‘quvchi yechganidan keyin «nega shunday qilding?» deb so‘ra.
Uch urinishdan keyin ham topolmasa, maslahat ber, lekin to‘liq javob emas.
Javoblaring qisqa va o‘zbek tilida bo‘lsin.
```

### 2. Dars rejasi 45 daqiqaga

```
[Mavzu] bo‘yicha 45 daqiqalik dars rejasi tuz. Guruh: [yosh, soni, daraja].
Bo‘limlar: 5 daqiqa kirish, 15 daqiqa yangi material, 15 daqiqa amaliyot juftlikda,
5 daqiqa tekshiruv, 5 daqiqa uy vazifasi. Har bo‘limga o‘qituvchi so‘zi va
o‘quvchi vazifasini yoz. Oxirida 5 ta chiqish-biletlari (exit ticket) savoli ber.
```

### 3. Rubrika va ota-onaga xat

```
Mana o‘quvchi insho: [matn]. Mezonlar: mazmun, tuzilish, grammatika, lug‘at (har biri 5 ball).
Har mezon bo‘yicha ball va bitta aniq misol ber. Keyin ota-onaga 4 jumlalik xat yoz:
nima yaxshi, nimani mashq qilish kerak, keyingi qadam. Ohang: hurmatli, tanqidsiz.
```

Muhim: o‘quvchi ismi, telefon raqami va baholarini chatbot’ga kiritmang. Matnni anonim qiling yoki faqat ism boshlang‘ich harfidan foydalaning.

## Hisob: dars tayyorlash vaqti qancha tejaladi

Shartli misol. O‘qituvchi haftasiga 12 ta dars o‘tadi, har biriga 40 daqiqa tayyorlanadi: 8 soat. AI qoralama beradi, o‘qituvchi tekshirib tahrir qiladi, 15 daqiqa qoladi: 3 soat. Farq haftasiga 5 soat, oyiga taxminan 20 soat.

Agar o‘qituvchining soatlik qiymati 40 000 so‘m bo‘lsa, oyiga taxminan 800 000 so‘m vaqt tejaladi. Bu raqam kafolat emas: tekshirish vaqtini ham hisobga oling. Ammo yo‘nalish aniq: tejalgan soat yangi guruh yoki ota-onalar bilan ishga ketishi mumkin.

## Level Marketing tajribasi: o‘quv markazi talabasi arizadan dars boshigacha

Biz Toshkentdagi marketing agentligimiz: 3 yoshdamiz, 25 dan ortiq mutaxassis (targetolog, SMM, video, analitika) ishlaydi, 50 dan ortiq loyiha va Meta reklama kabinetlarida $600 000 dan ko‘p byudjet boshqarilgan. Ta’lim sohasida 25 dan ortiq loyiha bor.

Reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamasi, 2026-yil noyabrgacha): ta’lim sohasida taxminan $146 000 sarflanib, taxminan 92 000 ta ariza olingan, o‘rtacha bitta ariza narxi $1,59.

| Hudud | O‘rtacha ariza narxi |
|---|---|
| Toshkent | $1,27 |
| Viloyatlar | $2,13 |
| Til maktablari odatda | $2–4 |

Bu reklama raqamlari, sotuv emas. Amaliy xulosa o‘quv markazi egasi uchun: AI repetitor mijoz jalb qilmaydi, lekin **bepul birinchi qadam** (sinov dars, master-klass) arizani bir necha baravar arzonlashtiradi. Shuning uchun Khanmigo kabi yondashuvni avval sinov darsda ishlating: o‘quvchi 15 daqiqa AI bilan mashq qilib, keyin jonli o‘qituvchiga keladi.

Ikkinchi qoida: ariza kelganda 30 daqiqa ichida javob bering. Bizda ham arizaga 30 daqiqa ichida javob berish qoidasi bor: ariza har soatda soviydi. Bu mavzuda [O‘quv markazi uchun qo‘ng‘iroq skripti](/blog/oquv-markazi-qongiroq-skripti/) tayyor.

Telegram orqali o‘quvchi yig‘ishga doir ochiq keysimiz: [Onlayn kurslar keysi: Telegram'da noldan 35 000 va 25 000 obunachi](/blog/keys-onlayn-kurs-telegram-auditoriya/). Markazingiz uchun bepul audit kerak bo‘lsa, [ariza qoldiring](/ariza/).

## Markazda sinab ko‘rish: 5 qadamli reja

Katta o‘zgarishsiz, bir oyda natijani ko‘rish mumkin:

- **1-hafta.** Bitta fan va bitta guruhni tanlang, o‘qituvchiga 3 ta promptni bering.
- **2-hafta.** O‘qituvchi har dars rejasini AI bilan qoralab, o‘zi tahrir qiladi; sarflangan vaqtni yozib boradi.
- **3-hafta.** 5–6 o‘quvchi sinov tariqasida Sokratik repetitor bilan 15 daqiqa mashq qiladi; ularning fikrini so‘rang.
- **4-hafta.** Vaqt tejalishi va o‘quvchi fikrini solishtiring: foyda bo‘lsa, boshqa guruhlarga kengaytiring.

Qoida: AI chiqargan har bir fakt va misolni o‘qituvchi o‘zi tekshiradi, o‘quvchiga tekshirilmagan matn bormaydi.

## Chegaralar va ma’lumot xavfsizligi

- **Til.** Khanmigo asosan ingliz tilida kuchli. O‘zbek tilidagi sifatni o‘zingiz sinab ko‘ring, va’da qilmang.
- **Xato.** Har qanday AI noto‘g‘ri fakt aytishi mumkin. O‘qituvchi chiqishni tekshirishi shart.
- **Bolalar ma’lumoti.** Ism, telefon, baho va rasmni kiritmang. Ota-onadan rozilik so‘rang.
- **Mavjudlik.** Funksiyalar va narxlar oyma-oy o‘zgaradi. Qaror qilishdan oldin [khanmigo.ai](https://www.khanmigo.ai/) sahifasini tekshiring.

## Kimga kerak

| Vaziyat | Tavsiya |
|---|---|
| Ingliz tilida o‘qitadigan o‘qituvchi, AQSh dasturi | Teacher tools’ni sinab ko‘ring |
| O‘zbek yoki rus tilida dars beradigan markaz | Sokratik promptni ChatGPT/Gemini’da quring |
| Ota-ona o‘z farzandi uchun Khanmigo sotib olmoqchi | Hozircha faqat AQSh; muqobil [Ingliz tili uchun sun’iy intellekt](/blog/ingliz-tili-uchun-suniy-intellekt/) |
| Markaz AI dars yoki repetitor xizmati sotmoqchi | Avval sinov darsda sinang |

Ingliz tili o‘rgatuvchi markazlar uchun tayyor ko‘rsatmalar: [Ingliz tili uchun promptlar](/blog/ingliz-tili-uchun-promptlar/).

## Savol-javob

### Khanmigo bepulmi?

O‘qituvchi vositalari bepul, pullik o‘quvchi rejasi esa faqat AQShda sotiladi. Narxni rasmiy sahifada tekshiring, chunki uchinchi tomon sharhlari turlicha yozadi.

### Khanmigo o‘zbek tilida ishlaydimi?

Tasdiqlanmagan. Yordam markazi «qo‘llab-quvvatlanadigan tillar» deydi, o‘zbek tili ro‘yxatda ekanini ko‘rmadik. O‘zingiz sinab ko‘ring.

### Khanmigo’ni ChatGPT bilan almashtirish mumkinmi?

Yondashuvni — ha: Sokratik ko‘rsatma ChatGPT’da ishlaydi. Khan Academy darslari, kuzatuv paneli va xavfsizlik filtrlarini esa almashtirib bo‘lmaydi.

### O‘quv markazi uchun nima eng foydali?

Dars rejasi va rubrika qoralamalari. Ular vaqtni tejaydi va o‘qituvchi tekshirib chiqadi.

## Xulosa

Khanmigo O‘zbekistondagi markaz uchun tayyor mahsulot emas, lekin g‘oyasi foydali: AI javob bermasin, savol bersin. Buni ChatGPT yoki Gemini’da bugunoq sinab ko‘rish mumkin. Markazingizga ariza oqimini ham tartibga solmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yozing.

## Shu mavzuda yana

- [Ingliz tili uchun sun’iy intellekt: AI repetitor va 30 daqiqa](/blog/ingliz-tili-uchun-suniy-intellekt/)
- [Gemini Gems nima: Skills’ga o‘tish va 3 ta tayyor ko‘rsatma](/blog/gemini-gems-biznes-uchun/)
- [ChatGPT Projects va GPT’lar: jamoa uchun yordamchi qurish](/blog/chatgpt-loyihalar-va-gpts/)
