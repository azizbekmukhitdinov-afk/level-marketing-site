---
title: Zero-shot va few-shot nima: farqi, misol va shablon
description: Zero-shot va few-shot nima: AI’ga namunasiz va namuna bilan vazifa berish farqi, tayyor o‘zbekcha shablon, qachon qaysi biri mosligi va tez-tez xatolar.
date: 2026-12-25
slug: zero-shot-va-few-shot-nima
type: article
tags: zero-shot, few-shot, prompt, sun’iy intellekt
key: zero-shot-va-few-shot-nima
rubric: biznes
cohort: biz
---

Zero-shot va few-shot — bu AI modelga vazifa berishning ikki usuli. Zero-shot’da siz faqat ko‘rsatma yozasiz, namuna bermaysiz. Few-shot’da esa ko‘rsatma yoniga 2–5 ta tayyor misol qo‘shasiz va model javobni shu namunaga o‘xshatib yozadi. Nomlar «shot», ya’ni misol, degan so‘zdan olingan.

## Zero-shot va few-shot farqi

Asosiy farq — modelga nima ko‘rsatilishida. [GPT-3 haqidagi ilmiy ishda](https://arxiv.org/abs/2005.14165) model misol soniga qarab zero-shot, one-shot va few-shot rejimlarida sinalgan; modelni qayta o‘qitish talab qilinmaydi.

| Usul | Nima beriladi | Qachon mos | Kamchiligi |
|---|---|---|---|
| Zero-shot | Faqat ko‘rsatma | Oddiy, tushunarli vazifa | Uslub har xil chiqishi mumkin |
| One-shot | Ko‘rsatma va 1 misol | Format muhim | Model misolni ko‘chirib yuborishi mumkin |
| Few-shot | Ko‘rsatma va 2–5 misol | Toifalash, brend uslubi | Prompt uzunlashadi |

## Zero-shot misoli

Zero-shot oddiy topshiriqqa yetarli. Masalan:

«Quyidagi mijoz xabarini bir so‘z bilan toifalang: narx, manzil yoki shikoyat. Xabar: “Kurs qancha turadi?”»

Model katta ehtimol bilan «narx» deb javob beradi. Agar toifalar aniq va bir-biriga o‘xshamasa, namuna shart emas. Tayyor ko‘rsatmalarni [ChatGPT uchun promptlar](/blog/chatgpt-uchun-promptlar/) to‘plamidan olishingiz mumkin.

## Few-shot shabloni va namuna

Few-shot chegara noaniq bo‘lganda foydali. Quyidagi shablonni nusxalab, misollarni o‘zingizniki bilan almashtiring:

| Xabar | Toifa |
|---|---|
| «Kechqurun ham darslar bormi?» | jadval |
| «Bo‘lib to‘lash mumkinmi?» | to‘lov |
| «Kecha hech kim qo‘ng‘iroq qilmadi» | shikoyat |

So‘ng yozasiz: «Endi shu jadval kabi quyidagi xabarni toifalang: …». Misollar turli bo‘lsin: hammasi «narx» haqida bo‘lsa, model boshqa toifani sezmay qoladi.

## Level Marketing tajribasi: reklama matnini namuna bilan so‘rash

Biz Toshkentda ishlaydigan marketing agentligimiz; jamoamizda 25 dan ortiq mutaxassis bor. Reklama videolari bo‘yicha o‘zimizning taxminan 3 000 ta rolikni matnga ko‘chirib, hook rate, hold rate va lid narxini solishtirganmiz. Shundan kelib chiqqan qoidalar matn ishlaganda ham foydali: model yaxshi natija berishi uchun unga «yaxshi» qanday ko‘rinishini ko‘rsatish kerak.

Maslahatimiz: brendingizning eng ma’qul 3 ta post matnini yig‘ing va few-shot namunasi sifatida bering. Namunalarda ism, telefon va boshqa shaxsiy ma’lumot qoldirmang. Mijoz xabarlarini saralash uchun bo‘lsa, har toifadan kamida bitta misol qo‘ying va natijani bir hafta qo‘lda tekshiring. Marketingingizni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Bu yondashuv reklama matnini tasdiqlashda ham foydali: jamoa nimani yaxshi deb hisoblashini yozib qo‘ysa, baholash bahsga aylanmaydi.

## Qaysi usulni tanlash kerak

Avval zero-shot bilan boshlang: u qisqa va tez. Javob formati yoki uslubi buzilsa, few-shot’ga o‘ting.

1. Vazifani aniq fe’l bilan yozing: «toifala», «qisqartir», «tarjima qil».
2. Zero-shot’da 10 ta haqiqiy xabarni sinang.
3. Xato qilgan turlarni yozib oling.
4. Shu turlardan misol qo‘shing.
5. Yana o‘sha 10 ta xabarni solishtiring.

Bu usul taxminga emas, natijaga tayanadi. Promptlarning boshqa shakllari [biznes uchun promptlar](/blog/biznes-uchun-promptlar/) maqolasida.

## Namuna tanlashda uchraydigan xatolar

Few-shot natijasi namunalarga bog‘liq, shuning uchun ularni tanlash promptning o‘zidan ham muhim.

| Xato | Oqibati | Tuzatish |
|---|---|---|
| Barcha misol bir toifadan | Model faqat shuni tanlaydi | Har toifadan bittadan |
| Juda uzun misollar | Javob ham cho‘zilib ketadi | Kerakli uzunlikda yozing |
| Format har xil | Javob tartibsiz | Bir xil shakl ishlating |
| Eski narx yoki aksiya | Noto‘g‘ri ma’lumot takrorlanadi | Namunalarni yangilang |

## Sinov jadvali: o‘zingiz solishtiring

Quyidagi shartli jadvalni to‘ldirsangiz, qaysi usul sizga mos ekani raqamda ko‘rinadi. 20 ta haqiqiy mijoz xabarini oling va har birini ikki usulda tekshiring.

| Ko‘rsatkich | Zero-shot | Few-shot |
|---|---|---|
| To‘g‘ri toifalar (20 tadan) | … | … |
| Qo‘lda tuzatish soni | … | … |
| Prompt uzunligi | qisqa | uzunroq |

Farq kichik bo‘lsa, qisqa variantni tanlang: uni xodimlar osonroq qo‘llaydi.

## Few-shot bilan javob formatini belgilash

Namunalar faqat mazmunni emas, shaklni ham o‘rgatadi. Javob jadvalga yoki CRM maydoniga tushishi kerak bo‘lsa, har bir misolni aynan shu shaklda yozing, masalan: «toifa: to‘lov | shoshilinch: yo‘q | keyingi qadam: menejer qo‘ng‘irog‘i». Model ko‘pincha ajratuvchi belgilarni ham takrorlaydi, shuning uchun natijani filtrlash va jadvalga ko‘chirish osonlashadi.

Amalda quyidagi tartib ishlaydi: avval qisqa ko‘rsatma, keyin namunalar, oxirida yangi xabar. Namunalarni ko‘rsatmadan chiziq yoki sarlavha bilan ajrating, toki model ularni yangi topshiriq deb qabul qilmasin.

## Qisqa amaliy maslahat

Yaxshi ishlagan promptni alohida hujjatda saqlang: sana, maqsad, namunalar va sinov natijasi bilan. Jamoada bir nechta xodim AI bilan ishlasa, bitta umumiy kutubxona takror ishni kamaytiradi va uslubni bir xil tutadi. Har chorakda uni qayta ko‘rib, eskirgan narx va aksiyalarni o‘chiring.

## Savol-javob

### Few-shot modelni o‘rgatadimi?

Yo‘q. Misollar faqat shu suhbat ichida ta’sir qiladi, model og‘irliklari o‘zgarmaydi.

### Nechta misol yetarli?

Aniq raqam yo‘q. 2–5 ta turli misoldan boshlang va natija yaxshilanmay qolguncha qo‘shib sinang.

### Zero-shot o‘zbek tilida ishlaydimi?

Ko‘p zamonaviy modellar o‘zbekcha ko‘rsatmani tushunadi, lekin imlo va uslub xato bo‘lishi mumkin, shuning uchun tekshiring.

### Noto‘g‘ri misol berilsa nima bo‘ladi?

Model xatoni ham takrorlaydi. Misollarni yuborishdan oldin o‘qib chiqing.

### Namunalarni qayerdan olaman?

O‘z arxivingizdan: mijozlarning haqiqiy savollari, yaxshi ishlagan e’lon va javoblar eng foydali manba. Shaxsiy ma’lumotlarni o‘chirib, matnni qisqartirmasdan bering. Internetdan olingan namunalar brendingiz ohangiga mos kelmasligi mumkin.

## Xulosa

Zero-shot — tez boshlash, few-shot — aniq format va uslub. Ikkalasini ham bir xil sinov xabarlarida solishtiring va ishlaganini shablon qilib saqlang.

## Shu mavzuda yana

- [ChatGPT uchun promptlar: formula va 40 ta tayyor prompt](/blog/chatgpt-uchun-promptlar/)
- [Biznes uchun promptlar: 25 ta tayyor prompt va moslash qoidasi](/blog/biznes-uchun-promptlar/)
- [Claude uchun promptlar: rasmiy qo‘llanma va 30 ta prompt](/blog/claude-uchun-promptlar/)
