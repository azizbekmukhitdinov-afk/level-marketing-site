---
title: BPMN nima: belgilar, misol va sxema chizish qadamlari
description: BPMN nima, asosiy belgilari nimani anglatadi va sxema qanday chiziladi: onlayn buyurtma misoli, belgilar jadvali va tekshirish ro‘yxati bitta sahifada.
date: 2026-12-25
slug: bpmn-nima
type: article
tags: BPMN, biznes jarayon, sxema, avtomatlashtirish, tahlil
key: bpmn-nima
rubric: biznes
cohort: biz
---

BPMN — bu Business Process Model and Notation, ya’ni biznes jarayonlarni sxema ko‘rinishida chizishning xalqaro standart tili. Unda doiralar hodisani, to‘rtburchaklar vazifani, romblar tarmoqlanishni bildiradi. Bunday sxemani tadbirkor ham, menejer ham, dasturchi ham bir xil o‘qiydi.

## BPMN standartini kim yuritadi

Standartni OMG (Object Management Group) konsorsiumi yuritadi. 2026-yil dekabr holatiga OMGning amaldagi versiyasi 2.0.2 bo‘lib, hujjati [BPMN rasmiy sahifasida](https://www.omg.org/spec/BPMN/) turadi. Xalqaro [ISO/IEC 19510:2013](https://www.iso.org/standard/62652.html) standarti esa 2.0.1 versiyaga mos keladi. Kichik biznes uchun bu farq deyarli sezilmaydi: asosiy belgilar bir xil.

## BPMN belgilari

Boshlash uchun sakkizta belgi yetadi. Qolganlarini kerak bo‘lganda o‘rganasiz.

| Belgi | Ko‘rinishi | Ma’nosi |
|---|---|---|
| Boshlanish hodisasi | Ingichka doira | Jarayonni nima boshlaydi |
| Oraliq hodisa | Qo‘sh chiziqli doira | Kutish, xabar, taymer |
| Tugash hodisasi | Qalin doira | Natija |
| Vazifa | Burchagi yumaloq to‘rtburchak | Bitta ish |
| Eksklyuziv shlyuz | Romb (X) | Yo‘llardan faqat bittasi |
| Parallel shlyuz | Romb (+) | Yo‘llar bir vaqtda |
| Ketma-ketlik oqimi | Uzluksiz strelka | Qadamlar tartibi |
| Pul va yo‘lak | Katta ramka va qatorlar | Ishtirokchi va rol |

Muhim qoida: ketma-ketlik strelkasi bitta pul ichida yuradi. Mijoz bilan do‘kon o‘rtasidagi aloqa uzuq chiziqli xabar oqimi bilan ko‘rsatiladi.

## BPMN misoli: onlayn buyurtma

Quyida kiyim do‘koni uchun shartli sxema matn shaklida berilgan. Yo‘laklar: menejer, omborchi, kuryer.

1. Boshlanish: Telegram orqali buyurtma keldi (xabar hodisasi).
2. Menejer: o‘lcham va manzilni tasdiqlaydi.
3. Shlyuz (X): tovar bormi? Yo‘q bo‘lsa, o‘xshashini taklif qiladi; mijoz rad etsa, jarayon tugaydi.
4. Shlyuz (+): omborchi qadoqlaydi, ayni paytda menejer to‘lov havolasini yuboradi.
5. Birlashtiruvchi shlyuz (+): ikkalasi tugashi kutiladi.
6. Kuryer: yetkazadi.
7. Tugash: buyurtma topshirildi.

Shu yozuvni yo‘laklarga joylasangiz, tayyor BPMN sxema chiqadi. Kim kimni kutayotgani darhol ko‘rinadi.

## BPMN sxema nima uchun kerak

Sxema uzun matndagi bo‘shliqlarni ko‘rsatadi: javobsiz qolgan holat, egasi yo‘q qadam, ikki marta kiritiladigan ma’lumot. Matnli reglamentda bular sezilmay ketadi, rasmda esa strelka hech qayerga olib bormasligi darhol ko‘rinadi.

Amaliy foydasi uch joyda bilinadi. Yangi xodim ishni tezroq tushunadi. Dasturchiga CRM yoki bot bo‘yicha topshiriq berishda «aytgandim-aytmagandim» tortishuvi kamayadi. Rahbar esa o‘zgartirish kiritishdan oldin uning qaysi qadamlarga ta’sir qilishini ko‘radi.

Har qanday ishni chizish shart emas. Haftada ko‘p takrorlanadigan, ikki va undan ortiq odam qatnashadigan va xatosi qimmatga tushadigan jarayondan boshlang.

## Level Marketing tajribasi: sxema qaysi joyda pul tejaydi

Biz Level Marketing — 3 yillik Toshkent agentligimiz, 50 dan ortiq loyihada ishlaganmiz. Marketingda eng ko‘p chizishga arziydigan jarayon — reklamadan kelgan arizaning yo‘li. Unda odatda ikki tomon bor: reklamani yurituvchi jamoa va arizani qabul qiluvchi sotuv bo‘limi. BPMN tilida bu ikki yo‘lak, orasidagi topshirish esa eng nozik nuqta.

Ariza narxi soha bo‘yicha keskin farq qiladi. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid-forma arizasi ta’limda $1,59, mebel va interyerda $4,39, B2B va ishlab chiqarishda $1,89. Bu reklama ko‘rsatkichlari, sotuv emas. Har bir javobsiz ariza — shu pulning bekorga ketishi, shuning uchun sxemaga «30 daqiqada javob bo‘lmasa» degan taymer hodisasini qo‘yishni maslahat beramiz.

B2B’da forma o‘rniga qo‘ng‘iroq tugmasi ko‘pincha yaxshiroq ishlaydi, demak sxemaning boshlanish hodisasi ham boshqacha bo‘ladi. Arizalaringiz yo‘lini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

## BPMN sxemani qanday chizish kerak

Sxema bitta jarayonning boshi va oxirini belgilashdan boshlanadi.

1. Boshlanish va tugash hodisasini yozing.
2. Ishtirokchilarni yo‘laklarga ajrating.
3. Asosiy «omadli» yo‘lni chizing.
4. Keyin rad etish va kechikish holatlarini qo‘shing.
5. Vazifalarni «fe’l + obyekt» shaklida nomlang: «hisob yuborish».
6. Ishni bajaradigan xodimga o‘qitib tekshiring.

Sxema bir ekranga sig‘masa, uni ichki jarayonlarga (sub-process) bo‘ling. Chizish uchun bpmn.io, Lucidchart yoki shunga o‘xshash muharrir ishlatiladi; [Lucidchart haqida](/blog/lucidchart-biznes-uchun/) alohida yozganmiz.

## BPMN va oddiy blok-sxema farqi

Blok-sxema erkin chiziladi, BPMN esa qat’iy qoidalarga ega. BPMNda hodisalar, rollar va xabar almashinuvi alohida belgilanadi, ba’zi tizimlar sxemani bevosita ijro ham qiladi. Bir-ikki kishilik ish uchun [oddiy jarayon tavsifi](/blog/biznes-jarayon-nima/) yetarli; bo‘limlar o‘rtasida topshirish ko‘paysa, BPMN o‘zini oqlaydi.

## BPMN sxemani tekshirish ro‘yxati

Tayyor sxemani jamoaga berishdan oldin quyidagi savollardan o‘tkazing.

| Tekshiruv | Ha bo‘lishi kerak |
|---|---|
| Boshlanish hodisasi bormi? | Jarayonni nima boshlashi aniq |
| Har yo‘l tugash hodisasiga boradimi? | Osilib qolgan strelka yo‘q |
| Shlyuzdan chiqqan yo‘llar imzolanganmi? | «Ha», «Yo‘q» yozilgan |
| Vazifalar fe’l bilan nomlanganmi? | «Tasdiqlaydi», «yuboradi» |
| Har yo‘lakning egasi bormi? | Lavozim ko‘rsatilgan |

Keyin bitta real buyurtmani olib, barmoq bilan sxema bo‘ylab yuring. Qayerda «bu yerda aslida boshqacha qilamiz» degan gap chiqsa, o‘sha joyni tuzating. Sxemaga sana va muallifni yozing, aks holda eski nusxa bo‘yicha ishlash boshlanadi.

## Qaysi ishlardan boshlash kerak

Birinchi sxema uchun kichik va tanish jarayonni tanlang: tovarni qaytarish, yangi xodimni ishga kiritish yoki to‘lovni tasdiqlash. Bunday ishda qadamlar 10 tadan oshmaydi, bir soatlik suhbatda chiziladi va xato darhol ko‘rinadi. Butun kompaniyani bitta katta sxemada tasvirlashga urinmang: uni hech kim o‘qimaydi.

Bir nechta qisqa sxemani tushunarli nomlar bilan umumiy papkada saqlash qulayroq. Tartib o‘zgarganda faylni yangilaydigan bitta odamni belgilang, eski nusxalarni arxivga o‘tkazing. Chizishda xodimlarni ham chaqiring: rahbar tasavvuridagi yo‘l bilan amaldagi yo‘l ko‘pincha farq qiladi, masalan menejer chegirmani og‘zaki kelishadi, sxemada esa bunday qadam umuman yo‘q.

## Savol-javob

### BPMN o‘rganish uchun dasturlash kerakmi?

Yo‘q. Asosiy belgilarni o‘qish va chizish uchun texnik bilim talab qilinmaydi.

### BPMN’ni kim ishlatadi?

Biznes tahlilchilar, loyiha menejerlari, avtomatlashtirish mutaxassislari va jarayonini tartibga solmoqchi bo‘lgan rahbarlar.

### Eng ko‘p uchraydigan xato nima?

Bitta sxemaga hamma istisnoni tiqish, tugash hodisasini unutish va ketma-ketlik strelkasini ikki pul orasidan o‘tkazish.

### Qog‘ozda chizsa bo‘ladimi?

Ha. Birinchi qoralama uchun doska yoki varaq qulay: jamoa bilan tez muhokama qilasiz, keyin muharrirga ko‘chirasiz.

## Xulosa

BPMN — jarayonni hamma bir xil tushunadigan shaklda ko‘rsatish usuli. Sakkizta belgi bilan boshlang va bitta real jarayonni chizing. Arizadan sotuvgacha bo‘lgan yo‘lda yo‘qotish bor deb o‘ylasangiz, bepul audit foydali bo‘ladi.

## Shu mavzuda yana

- [Biznes jarayon nima: turlari, misol va tayyor tavsif shabloni](/blog/biznes-jarayon-nima/)
- [Biznes jarayonlar uchun sun’iy intellekt: tavsifdan sxemagacha](/blog/biznes-jarayonlar-uchun-suniy-intellekt/)
- [Lucidchart nima: biznes jarayon sxemasi, narx va Lucid AI](/blog/lucidchart-biznes-uchun/)
