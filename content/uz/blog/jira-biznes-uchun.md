---
title: Jira nima: tadbirkor uchun oddiy tushuntirish va lug‘at
description: Jira nima, kimga kerak va nega do‘kon yoki agentlikka odatda kerak emas. Dasturchi doskasini o‘qish, vazifa qabul qilish, xato haqida yozish shabloni va mini-lug‘at.
date: 2026-12-12
slug: jira-biznes-uchun
type: article
tags: jira, atlassian, sprint, dasturchi, vazifa nazorati
key: jira-biznes-uchun
rubric: biznes
---

Jira — Atlassian kompaniyasining dasturchilar jamoasi uchun vazifa va xatolarni boshqarish tizimi. Unda har bir ish “issue” (vazifa) deb ataladi, vazifalar “sprint” deb nomlangan qisqa davrlarga bo‘linadi va doskada bosqichlar bo‘ylab siljiydi. Dasturchi yollagan tadbirkor uchun Jira — ish qanday borayotganini ko‘rish oynasi.

## Jira nima va u kimga kerak

Jira dastlab dasturiy ta’minot jamoalari uchun yaratilgan. Unda uch narsa markazda turadi: vazifalar ro‘yxati (backlog), qisqa ish davri (sprint) va bosqichlar doskasi (board). Shu sababli Jira IT-jamoa, mahsulot jamoasi va dasturchi bilan ishlaydigan har qanday kompaniya uchun mos.

Do‘kon, salon yoki marketing agentligi uchun Jira odatda ortiqcha. Unda sprint, epik va ish oqimlarini sozlash kerak, bu kunlik vazifalar uchun og‘ir. Oddiy jamoalar uchun [Trello](/blog/trello-biznes-uchun/) yoki [Asana](/blog/asana-biznes-uchun/) yetarli, ularni [vazifa nazorati dasturlari](/blog/vazifa-nazorati-dasturlari/) maqolasida taqqosladik.

Jira Service Management ham bor: bu mijozlardan keladigan so‘rovlarni (texnik yordam, ichki IT-so‘rov) navbat sifatida yuritish uchun Atlassian’ning alohida mahsuloti. Uning imkoniyatlari va narxini rasmiy saytdan tekshiring.

## Jira narxi va tariflari (2026-yil dekabr holatiga)

Atlassian’ning bepul tarifi taxminan 10 tagacha foydalanuvchi uchun mo‘ljallangan, undan keyin Standard, Premium va Enterprise tariflari foydalanuvchi soni bo‘yicha pullik. Atlassian’ning o‘z AI vositasi Rovo deb ataladi va u pullik tariflarda kredit (limit) asosida beriladi. Rasmiy narx sahifasi ([atlassian.com/software/jira/pricing](https://www.atlassian.com/software/jira/pricing)) bizning avtomatik so‘rovimizga ochilmadi, shuning uchun aniq dollar summalarini yozmaymiz. Qaror qilishdan oldin sahifadagi joriy narx, foydalanuvchi limiti va Rovo’ning qaysi tarifga kirishini o‘zingiz tekshiring. O‘zbekistondan to‘lov va interfeys tili haqida ham ro‘yxatdan o‘tishdan oldin aniqlab oling.

Tadbirkor uchun muhim fikr: dasturchi jamoa Jira’ni o‘z hisobidan to‘laydi, ko‘p hollarda siz faqat “ko‘ruvchi” sifatida taklif qilinasiz yoki doskaning skrinshoti/havolasini olasiz. O‘zingiz sotib olishingiz shart emas.

## Jira lug‘ati: 8 ta so‘z, siz ularni eshitasiz

| Atama | Oddiy so‘z bilan | Nimani so‘rash kerak |
|---|---|---|
| Issue | bitta vazifa yoki xato | “Bu issue nima uchun kerak?” |
| Epic | katta maqsad, ichida ko‘p vazifa (“Onlayn buyurtma”) | “Epic’ning tugash sanasi qachon?” |
| Story | foydalanuvchi nuqtai nazaridan vazifa (“Mijoz telefon raqamini qoldira oladi”) | “Qabul qilish sharti nima?” |
| Task | texnik ish, foydalanuvchi ko‘rmaydi | “Bu story’ga bog‘liqmi?” |
| Bug | xato | “Qaysi qurilmada, qanday qadamlarda?” |
| Backlog | bajarilishi kutilayotgan vazifalar ro‘yxati | “Keyingi sprint’ga nimalar kiradi?” |
| Sprint | odatda 1–2 haftalik ish davri | “Sprint oxirida men nimani ko‘raman?” |
| Board | “Qilinishi kerak → Jarayonda → Tekshiruvda → Tayyor” doskasi | “Qaysi ustunda eng ko‘p vazifa turibdi?” |

Atamalarning aniq ma’nosi jamoadan jamoaga biroz farq qiladi, shuning uchun kelishmovchilik bo‘lsa, shartnoma yoki ish boshlanishida lug‘atni yozib qo‘ying.

## 1-holat: pudratchi doskasini qanday o‘qish kerak

Jira doskasini ochganingizda 3 ta narsaga qarang:

1. **Qaysi ustunda vazifalar to‘planib qolgan.** Agar “Tekshiruvda” ustuni to‘lib ketgan bo‘lsa, qiyinchilik dasturchida emas, tekshiruv va tasdiqda, ehtimol sizning javobingizni kutishmoqda.
2. **Vazifalarning yoshi.** 3 haftadan beri “Jarayonda” turgan vazifa — savol uchun sabab.
3. **Sprint maqsadi.** Har sprint boshida bitta jumlada yozilgan maqsad bo‘lishi kerak: “Buyurtma formasi ishlaydi va CRM’ga tushadi”. Maqsad bo‘lmasa, jamoa nima tayyorlayotganini o‘zi ham bilmaydi.

### Shartli misol: sprint hisobi

2 haftalik sprintga 12 ta vazifa kiritilgan, oxirida 8 tasi tayyor, 4 tasi keyingi sprintga surilgan. Bu 67 % bajarish. Agar uchta sprint ketma-ket 60–70 % bo‘lsa, rejalash haddan tashqari optimistik: keyingi sprintga 8–9 ta vazifa kiriting. Raqamlar tasvir uchun, o‘zingizning jamoangizniki boshqacha bo‘ladi.

## 2-holat: vazifani qabul qilish

“Tayyor” ustuniga o‘tgan vazifa avtomatik ravishda qabul qilingan degani emas. Qabul qilish uchun har bir story’ga oldindan 2–4 ta shart yozdiring:

- forma saytda ochiladi, 3 ta maydon bor (ism, telefon, xizmat);
- yuborilgandan keyin “Rahmat” sahifasi chiqadi;
- so‘rov 1 daqiqa ichida CRM’da yoki Telegram’da paydo bo‘ladi;
- telefonda ham ishlaydi (Android va iPhone).

Siz “tayyor” deb faqat shu shartlar o‘zingiz tekshirgandan keyin ayting. Vazifa berish va qabul qilishning umumiy mantig‘i [vazifalarni topshirish](/blog/vazifalarni-topshirish/) maqolasida bor.

## 3-holat: xato haqida to‘g‘ri yozish shabloni

“Sayt ishlamayapti” — dasturchi uchun foydasiz xabar. Quyidagi shablon bilan yozing:

```
Sarlavha: Buyurtma formasi “Yuborish” tugmasi javob bermaydi
Qayerda: https://sayt.uz/buyurtma (telefon, Chrome)
Qadamlar: 1) formani oching 2) 3 ta maydonni to‘ldiring 3) “Yuborish”ni bosing
Natija: hech narsa sodir bo‘lmaydi
Kutilgan natija: “Rahmat” sahifasi va CRM’da yangi so‘rov
Qachon boshlandi: 11.12 dan keyin (oldin ishlagan)
Ilova: skrinshot yoki 20 soniyalik ekran videosi
```

Xato qanchalik aniq tasvirlansa, tuzatish shunchalik tez bo‘ladi. Reklama trafigi tushadigan sahifadagi xato esa eng qimmat: har soat byudjet behuda ketadi.

## Dasturchiga Jira bo‘yicha 6 ta savol

Shartnoma imzolashdan oldin quyidagilarni so‘rang va javoblarni yozib qo‘ying:

1. Doskaga “ko‘ruvchi” sifatida kira olamanmi? Havolani yoki taklifni bering.
2. Har sprint oxirida ishlaydigan natijani ko‘rsatasizmi (demo) yoki faqat “tayyor” ustuniga o‘tkazasizmi?
3. Vazifa “tayyor” hisoblanishi uchun qanday shartlar bajarilishi kerak?
4. Xatolar qayerda yuritiladi va qaysi xato birinchi tuzatiladi (ustuvorlik)?
5. Muddat siljisa, men buni qachon va qanday bilaman: oldindan yoki kechikkandan keyin?
6. Oylik hisobot qanday ko‘rinishda bo‘ladi?

Javoblar mutaxassis tanlashda ham yordam beradi: aniq javob beradigan dasturchi odatda jarayonni biladi. Ko‘p gapirib, doskani ko‘rsatmaydigan pudratchiga ehtiyot bo‘ling.

Agar sizda hali vazifa ta’rifi yo‘q bo‘lsa, ishni boshlashdan oldin “nima, kim uchun, qanday tekshiramiz” uch savoliga bir sahifada javob yozing. Bu texnik topshiriqning eng qisqa ko‘rinishi bo‘lib, dasturchi doskaga vazifalarni shu asosda kiritadi.

## Level Marketing tajribasi: dasturchi doskasi va reklama pulining aloqasi

Biz Toshkentdagi marketing agentligimiz: 3 yil ishlaymiz, 25 dan ortiq mutaxassis (target, SMM, video, analitika), 50 dan ortiq loyiha, Meta reklama kabinetlarida $600 000 dan ortiq byudjet boshqarganmiz.

Dasturchi bilan ishlayotgan tadbirkor uchun marketing nuqtai nazaridan amaliy xulosa shunday. Reklama trafigi tushadigan sahifa (forma, bot, sayt) har kuni pul olib keladi yoki yo‘qotadi, shuning uchun bu sahifaga tegishli xatolarni doskada birinchi o‘ringa qo‘ying. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi nishaga qarab $0,39 dan $4,39 gacha, B2B va ishlab chiqarishda taxminan $1,89. Aytaylik, kuniga 20 ta lid kelsa va forma kun davomida buzuq bo‘lsa, siz o‘sha so‘rovlarning hammasini yo‘qotasiz va reklama narxini ham to‘laysiz.

Ikkinchisi: so‘rov saytga tushgandan keyin ham jarayon tugamaydi. Biz so‘rovga 30 daqiqa ichida javob beramiz o‘z CRM’imizdagi AI yordamchi esa sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi. Siz ham dasturchiga “forma → CRM → mas’ul odamga bildirishnoma” zanjirini vazifa qilib yozdiring va uni qabul qilish shartiga qo‘shing.

Uchinchisi: hisobot. Biz natijani oyiga bir marta mijozning ofisida yuzma-yuz ko‘rsatamiz. Dasturchidan ham oylik qisqa hisobot so‘rang: nima tayyor, nima kechikdi, sababi nima. Doskadagi holat bilan hisobot mos kelishi kerak.

Reklama va sayt, forma va CRM zanjirida qayerda so‘rov yo‘qolishini bilmoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Jira kerakmi: tez qaror jadvali

| Vaziyat | Tavsiya |
|---|---|
| Sizda do‘kon/salon/xizmat, dasturchi yo‘q | Jira kerak emas: Trello, Asana yoki jadval |
| Siz tashqi dasturchiga sayt/bot buyurtma berdingiz | Jira’ni ko‘rish huquqi so‘rang, o‘zingiz sotib olmang |
| Ichki IT-jamoa 5+ kishi, sprintlar | Jira mantiqli |
| Mijozlardan texnik so‘rovlar oqimi | Jira Service Management yoki oddiy CRM |

Dasturchi bilan ishlaganda vazifani kim tayinlashi va qabul qilishi ham muhim; bu rol [loyiha menejeri kim](/blog/loyiha-menejeri-kim/) maqolasida tushuntirilgan. KPI’lar haqida [KPI nima](/blog/kpi-nima/) maqolasiga qarang.

## Savol-javob

### Jira nima?

Atlassian’ning dasturchi jamoalari uchun vazifa va xatolarni boshqarish tizimi: vazifalar (issue), sprintlar va doskalar. Tadbirkor uchun u pudratchining ish holatini ko‘rish vositasi.

### Jira bepulmi?

Atlassian kichik jamoalar uchun bepul tarif taklif qiladi (taxminan 10 foydalanuvchigacha), qolgan tariflar pullik. Joriy shartlarni [atlassian.com/software/jira/pricing](https://www.atlassian.com/software/jira/pricing) sahifasida tekshiring.

### Jira’da AI bormi?

Atlassian’ning AI vositasi Rovo deb ataladi, uning mavjudligi tarifga bog‘liq. Qaysi funksiya sizning hisobingizda yoqilganini sozlamalardan ko‘ring.

### Jira kichik biznes uchun kerakmi?

Ko‘pincha yo‘q. Dasturchisiz biznesga Trello yoki Asana oddiyroq. Jira’ni dasturchilar ishlatadi, sizga esa uning doskasiga ko‘rish huquqi yetarli.

## Xulosa

Jira dasturchilar uchun mo‘ljallangan, tadbirkorga esa uni o‘qish va undan to‘g‘ri talab qilish ko‘nikmasi kerak: lug‘at, qabul qilish shartlari va aniq xato shabloni. Forma va reklama sahifasidagi xato eng qimmat xato. Reklama va sotuv zanjirini tekshirtirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Vazifa nazorati dasturlari: kichik biznes uchun tanlov](/blog/vazifa-nazorati-dasturlari/)
- [Loyiha menejeri kim: vazifalari va loyiha pasporti namunasi](/blog/loyiha-menejeri-kim/)
- [Vazifalarni topshirish: tadbirkor nimadan boshlashi kerak](/blog/vazifalarni-topshirish/)
