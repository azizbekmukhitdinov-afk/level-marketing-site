---
title: Cursor tilini o‘zgartirish: endi Grok Build, ruscha va inglizcha
description: Cursor tilini o‘zgartirish: dastur endi Grok Build. Muharrirda ruschani yoqish, Settings’dagi Language, o‘zbekcha bor-yo‘qligi va AI javob tili qoidasi.
date: 2026-12-24
slug: cursor-tilini-ozgartirish
type: article
tags: Cursor, Grok Build, tilni o‘zgartirish, ruscha interfeys, dasturlash
key: cursor-tilini-ozgartirish
rubric: biznes
cohort: reach
---

Cursor 2026-yil 30-noyabrdan **Grok Build** deb ataladi ([rasmiy e’lon](https://grok.com/news/cursor-is-now-grok-build)). Tilni o‘zgartirish uchun muharrirda `Ctrl+Shift+P` (Mac’da `Cmd+Shift+P`) bosib «Configure Display Language»ni tanlang; yangi ilova oynasida esa **Settings > General > Language** bo‘limiga qarang. O‘zbek tili ro‘yxatlarda ko‘rinmadi.

Bu mustaqil qo‘llanma, dastur egasining sahifasi emas; akkaunt yoki to‘lov ma’lumotini so‘ramaymiz.

## Muharrirda ruscha qilish (menyu va sozlamalar)

Muharrir VS Code asosida qurilgan, shuning uchun til [til paketi](https://code.visualstudio.com/docs/configure/locales) orqali almashadi:

1. `Ctrl+Shift+P` (Mac: `Cmd+Shift+P`) bosing.
2. «Configure Display Language» deb yozing va Enter bosing.
3. **Russian (ru)** ni tanlang; paket o‘rnatilmagan bo‘lsa, dastur uni o‘rnatishni taklif qiladi.
4. Dasturning barcha oynalarini yopib qayta oching.

Inglizchaga qaytish uchun shu buyruqda **English (en)** tanlanadi.

Muhim: jamoa a’zosining [forumdagi javobi](https://forum.cursor.com/t/i-cant-change-the-interface-language/165625) (2026-yil iyul) bo‘yicha til paketi faqat muharrirning VS Code’dan kelgan qismini (menyular, sozlamalar, panellar) tarjima qiladi. Dasturning o‘z ekranlari, akkaunt sozlamalari va agent chati o‘shanda asosan inglizcha qolgan, to‘liq lokalizatsiya rejada ekani, muddati aytilmagani yozilgan.

## Ilova oynasida tilni tanlash

[O‘zgarishlar tarixi](https://grok.com/product/build/changelog)ga ko‘ra, Grok Build Desktop 3.33 (9-dekabr) versiyasida til **Settings > General > Language** orqali tanlanadi va ilova darhol almashadi. E’londa Yevropa portugalchasi va shvedcha misol sifatida keltirilgan; veb versiyada nemis, ispan, fransuz, yapon, koreys, portugal, shved va soddalashtirilgan xitoy tillari sanalgan. Ruschani bu ro‘yxatlarda ko‘rmadik, shuning uchun menyuni o‘zingiz ochib tekshiring.

Telefondagi Android ilova hozircha beta va interfeysi inglizcha.

## AI qaysi tilda javob beradi

Interfeys tili va javob tili boshqa-boshqa narsa. Chatda savolni o‘zbek yoki rus tilida yozsangiz, odatda shu tilda javob keladi. Doimiy qoida uchun [rules qo‘llanmasidagi](https://docs.grok.com/build/agents-window/help/customization/rules) yo‘l bor:

1. Yon paneldan **Customize** ni oching.
2. **Rules** ni bosing.
3. Masalan: «Menga doim o‘zbek lotinida javob ber, kod va buyruqlarni inglizcha qoldir» deb yozing.

Butun jamoa uchun loyiha ildiziga `AGENTS.md` fayl qo‘yib, shu qoidani yozish mumkin. Qoida ta’sir qilsa ham, javobni tekshiring: texnik atamalar aralashib ketishi mumkin.

## Muammo, sabab, yechim

| Muammo | Sabab | Yechim |
|---|---|---|
| Ruscha tanlandi, lekin menyu inglizcha | Dastur to‘liq yopilmagan | Barcha oynalarni yopib qayta oching |
| Chat va Settings inglizcha | Paket faqat muharrirni tarjima qiladi | Bu kutilgan holat, yangilanishlarni kuzating |
| Paket o‘rnatilmayapti | Versiya mos emas | Help > About’dagi versiyani tekshirib, dasturni yangilang |
| Buyruqlar ro‘yxati boshqacha | Ilova oynasida ochilgan | Settings > General > Language’ga qarang |
| AI baribir inglizcha javob beradi | Qoida qo‘shilmagan | Rules’ga til qoidasini yozing |

## Dasturlash tillari bo‘yicha savol ham ko‘p

«Cursor qaysi tillarni qo‘llab-quvvatlaydi» degan qidiruvda ko‘pincha dasturlash tili nazarda tutiladi. Rasmiy hujjatlarda Python, JavaScript va TypeScript, Swift, Java, C# uchun alohida qo‘llanmalar bor. Agent boshqa tillarda ham ishlashi mumkin, lekin kodni ishga tushirib tekshirmasdan ishonmang.

## Level Marketing tajribasi: til qoidasi jamoada bir xil bo‘lsin

Level Marketing — Toshkentdagi marketing agentligi, o‘z CRM’imizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan AI yordamchi bor. Meta reklama kabinetlarimizda 600 000 dollardan oshiq byudjet boshqarilgan.

Tadbirkorlar uchun maslahat: AI’ga berilgan har qanday topshiriqda javob tilini va shaklini yozib qo‘ying — masalan, «mijozga ketadigan matn o‘zbek lotinida, qisqa, narx va sanalar tekshirilsin». Shunda xodim almashganda ham natija bir xil ko‘rinadi. Ilova menyusini tushunmaslik esa xatoga olib kelsa, avval inglizcha nomlar lug‘atini yarim varaqqa yozib oling.

Reklama va arizalar jarayonini birga ko‘rib chiqishni xohlasangiz, [bepul auditga yoziling](/ariza/).

## Klaviatura tili va buyruq yozish

Buyruqlar panelida ruscha klaviatura yoqiq bo‘lsa, «Configure» so‘zi topilmasligi mumkin: qidirishdan oldin inglizcha klaviaturaga o‘ting. Ruschaga o‘tgandan keyin buyruqlar nomi ruscha ko‘rinadi; topilmasa, inglizcha nomining bir qismini yozib ko‘ring. Xavotir bo‘lsa, avval bo‘sh loyihada sinab ko‘ring.

Jamoada bir kishi inglizcha, boshqasi ruscha interfeys bilan ishlasa, yo‘riqnomada menyu nomlarini inglizcha yozing: skrinshotlar va qidiruv osonlashadi.

## Inglizcha menyu uchun qisqa lug‘at

Interfeys inglizcha qolgan joylarda shu so‘zlar yetadi:

| Menyudagi so‘z | Ma’nosi |
|---|---|
| Command Palette | Buyruqlar qatori (Ctrl+Shift+P) |
| Settings | Sozlamalar |
| Customize | Moslashtirish: qoidalar va plaginlar |
| Rules | AI uchun doimiy ko‘rsatmalar |
| Extensions | Kengaytmalar, shu jumladan til paketlari |
| Restart | Qayta ishga tushirish |
| Help > About | Yordam bo‘limi, versiya raqami |

Lug‘atni chop etib stol ustiga qo‘yish yangi xodim uchun yetarli: u har safar tarjima qidirmaydi.

## Savol-javob

### Cursor’da o‘zbek tili bormi?

Biz tekshirgan rasmiy ro‘yxatlarda o‘zbekcha yo‘q. Javob matnini o‘zbekcha so‘rash mumkin, menyu esa boshqa tilda qoladi.

### Cursor’ni ruschaga o‘tkazsam, agent ham ruscha bo‘ladimi?

Yo‘q. Menyu tili javob tilini belgilamaydi: Rules’ga alohida yozing.

### Inglizchaga qanday qaytaraman?

«Configure Display Language» buyrug‘ida English tanlang va qayta ishga tushiring.

### Nega dastur nomi Grok Build?

Cursor shu nomga o‘tgan. Yuklab olish haqida: [Cursor yuklab olish](/blog/cursor-yuklab-olish/).

## Shu mavzuda yana

- [Cursor yuklab olish: endi u Grok Build, rasmiy havola](/blog/cursor-yuklab-olish/)
- [Cursor AI nima: endi Grok Build, narxi va biznes xavflari](/blog/cursor-ai-biznes-uchun/)
- [Cursor ishlamayapti: endi Grok Build, sabab va yechim](/blog/cursor-ishlamayapti/)
