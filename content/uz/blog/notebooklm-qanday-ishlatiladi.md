---
title: NotebookLM qanday ishlatiladi: 6 qadam va tayyor promptlar
description: NotebookLM qanday ishlatiladi: manba yuklash, savol berish, taqdimot yaratish va PDF yuklab olish. 7 ta tayyor prompt, to‘liq misol va tekshiruv jadvali.
date: 2026-12-24
slug: notebooklm-qanday-ishlatiladi
type: article
tags: NotebookLM, Gemini Notebook, promptlar, taqdimot, AI
key: notebooklm-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

NotebookLM shunday ishlatiladi: [notebook.google.com](https://notebook.google.com) saytida Google hisobi bilan kiring, yangi daftar oching, o‘z hujjatlaringizni manba qilib yuklang, chatda savol bering va javobdagi iqtiboslarni tekshiring. Keyin Studio panelida hisobot, taqdimot yoki audio sharh yarating. Xizmat 2026-yil 16-iyuldan [Gemini Notebook deb ataladi](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/).

Bu maqolada ishning o‘zi: nima yuklash, qanday so‘rash, natijani qanday tekshirish. Bu mustaqil qo‘llanma, Google sahifasi emas. Ma’lumotlar 2026-yil dekabr holatiga.

## NotebookLM qanday ishlaydi

Oddiy chat-bot umumiy bilimidan javob beradi. Gemini Notebook esa [chatda faqat siz qo‘shgan manbalardagi ma’lumotdan](https://support.google.com/gemininotebook/answer/16179559) foydalanadi va har javobga iqtibos belgisini qo‘yadi: bossangiz, asl matndagi o‘sha joy ochiladi. Manbada javob bo‘lmasa, u javob bermaydi. Shu yordam sahifasida chatning veb-qidiruv kabi sinovdagi imkoniyatlari ham tilga olinadi, shuning uchun iqtibos belgisi yo‘q gapni alohida tekshiring.

Ekran uch qismdan iborat:

- **Sources** — siz yuklagan fayl va havolalar;
- **Chat** — savol va ko‘rsatmalar;
- **Studio** — tayyor materiallar: audio va video sharh, hisobot, slaydlar, testlar, jadval, aqliy xarita.

Bir daftar boshqa daftardagi ma’lumotni ko‘rmaydi. Shuning uchun bitta daftar — bitta ish: «Kuzgi aksiya», «Ulgurji mijozlar», «Qabul 2027».

Kirishda muammo bo‘lsa, [NotebookLM kirish](/blog/notebooklm-kirish/) maqolasiga, telefon ilovasi kerak bo‘lsa [NotebookLM yuklab olish](/blog/notebooklm-yuklab-olish/) sahifasiga qarang.

## NotebookLM qanday ishlatiladi: 6 qadam

1. **Daftar oching.** Kompyuterda «Create new notebook» tugmasini bosing.
2. **Manba qo‘shing.** «Upload a source» oynasida fayl, havola yoki matnni tanlang.
3. **Manbalarni nomlang va saralang.** Eskirgan narxlar ro‘yxatini o‘chiring. Javob qaysi hujjatdan olinishini belgilash katakchalari boshqaradi.
4. **Savol bering.** Avval qisqa tekshiruv savoli: javobini o‘zingiz bilasiz.
5. **Iqtibosni oching.** Raqam, sana va shartlarni asl matn bilan solishtiring.
6. **Studio’da material yarating** va kerak bo‘lsa yuklab oling yoki ulashing.

Interfeys tilingizga qarab tugma nomlari tarjima qilingan bo‘lishi mumkin.

## Qaysi fayllarni yuklash mumkin

[Google yordam sahifasi](https://support.google.com/gemininotebook/answer/16215270) bo‘yicha manba turlari:

| Manba | Biznesda nima bo‘ladi | Eslatma |
|---|---|---|
| PDF, Word, txt, Markdown | shartnoma namunasi, reglament, katalog | har biri 200 MB yoki 500 000 so‘zgacha |
| Google Docs, Slides, Sheets | narx jadvali, eski taqdimot | Slides 100 slaydgacha; Drive’dan kelgan manba yangilanib turadi |
| CSV, pptx | savdo hisoboti, taklifnoma | jadvalni toza ustunlar bilan bering |
| Veb-havola | o‘z saytingiz sahifasi | sahifa matni nusxa sifatida olinadi |
| YouTube havolasi | vebinar, mahsulot sharhi | faqat ochiq videolar |
| Audio (MP3, WAV) | yig‘ilish yozuvi | suhbatdoshlar roziligi bilan |
| Rasm | skanerlangan narxnoma | ayrim rasmlar yomon o‘qiladi |

Bepul foydalanuvchiga bir daftarda 50 tagacha manba beriladi. Tariflar va limitlarni [NotebookLM bepul](/blog/notebooklm-bepul/) maqolasida yoritganmiz.

## Savolni qanday berish: 7 ta tayyor prompt

Yaxshi so‘rovda to‘rt narsa bor: kim o‘qiydi, qaysi manbadan, qanday shaklda va ma’lumot bo‘lmasa nima qilish kerak. Quyidagilarni nusxa olib, qavs ichini almashtiring.

1. «Manbalardagi barcha narx, muddat va shartlarni jadval qilib ber. Ikki manbada farq bo‘lsa, alohida belgila.»
2. «[mijoz turi] eng ko‘p beradigan 10 ta savolni va manbalardagi javobini yoz. Javob yo‘q bo‘lsa, “hujjatda yo‘q” deb yoz.»
3. «Shu hujjatlardan yangi sotuvchi uchun bir betlik eslatma tuz: mahsulot, narx, kafolat, nimani va’da qilmaslik kerak.»
4. «Mijoz “qimmat” desa, manbalardagi qaysi faktlar bilan javob berish mumkin? Faqat tasdiqlanadiganlarini yoz.»
5. «Ikki taklifni solishtir: narx, muddat, to‘lov tartibi, yashirin shartlar.»
6. «Matnda eskirgan yoki bir-biriga zid joylarni top va sahifasini ko‘rsat.»
7. «Rahbar uchun 8 slaydlik reja tuz: muammo, faktlar, taklif, xarajat, keyingi qadam.»

Chatda **Configure Chat** orqali uslubni (Default, Learning Guide yoki Custom) va javob uzunligini tanlash mumkin. Foydali javobni **Save to note** bilan saqlang: jadval va iqtiboslar joyida qoladi. Eslatma manba sifatida ham ishlatiladi, shuning uchun xato javobni saqlamang.

## NotebookLM’da taqdimot qanday yaratiladi

Google’ning [slaydlar bo‘yicha yo‘riqnomasi](https://support.google.com/gemininotebook/answer/16757456) tartibi:

1. Daftarda tahrirlash huquqi borligiga ishonch hosil qiling.
2. Studio panelida **Slide Deck**’ni tanlang.
3. Format, chiqish tili, uzunlik va manbalarni belgilang.
4. Qanday taqdimot kerakligini yozing, masalan: «Ota-onalar uchun, sodda, 8 slayd, narxlar jadvali bilan».
5. **Review outline notes**’ni yoqing. Avval reja chiqadi, unga barcha izohlarni bir yo‘la yozib, **Proceed** bosing.
6. **Generate now** yoki **Generate later**’ni tanlang. Yaratish bir necha daqiqa oladi.

Slaydlar funksiyasi 18 yoshdan katta foydalanuvchilar uchun. Reja bosqichini o‘tkazib yubormang: **Proceed** bosilgandan keyin rejani o‘zgartirib bo‘lmaydi.

### Tayyor taqdimotni tuzatish va yuklab olish

Slaydni o‘zgartirish uchun taqdimotni ochib **Revise**’ni bosing va har slaydga ko‘rsatma yozing. Tuzatish paytida manbalar qayta o‘qilmaydi, shuning uchun yangi raqamni o‘zingiz aniq yozib bering. Yuklab olish: taqdimot yonidagi uch nuqta menyusida **PDF** shaklida yuklash bor. Ekranda ko‘rsatish uchun **Start slideshow**. Tahrirlanadigan taqdimot kerak bo‘lsa, [AI bilan taqdimot](/blog/ai-bilan-taqdimot/) maqolasidagi boshqa usullarni ham ko‘ring.

## Studio’dagi boshqa materiallar: qaysi biri qachon

| Vazifa | Studio’da tanlang | Nimani tekshirish kerak |
|---|---|---|
| Rahbarga qisqa xulosa | Reports → Document (briefing) | raqam va xulosalar |
| Mijozlar savol-javobi | Reports → Document (FAQ) | javobda ortiqcha va’da yo‘qmi |
| Uchrashuvga tayyorgarlik | Slide Deck | har slayddagi fakt |
| Yo‘lda tinglash | Audio Overview | ism va narx talaffuzi |
| Narxlarni solishtirish | Data Tables, keyin Sheets’ga eksport | ustunlar to‘g‘riligi |
| Mavzuni bir qarashda ko‘rish | Mind Map (telefon ilovasida yo‘q) | tushib qolgan bo‘limlar |

Hisobotni Google Docs’ga, jadvalni Sheets’ga eksport qilish mumkin. Eksport qilingan faylga daftarning ulashish ruxsatlari o‘tmaydi va undagi tuzatish daftarga qaytmaydi.

## Level Marketing tajribasi: hujjatdan reklamagacha bitta zanjir

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha va Meta reklama kabinetlarida boshqarilgan 700 000 dollardan ortiq byudjet. Reklama matni ko‘pincha mijoz bergan tarqoq fayllardan boshlanadi: narx, shart, savollar. Shuning uchun amaliy maslahatimiz: AI’dan avval matn emas, faktlar jadvalini so‘rang.

Masalan, ta’lim markazi uchun. Reklama kabinetlarimiz bo‘yicha ta’lim yo‘nalishida lead-formadagi o‘rtacha ariza narxi $1,59, Toshkentda $1,27, viloyatlarda $2,13. Bu reklama raqami, sotuv emas. Ammo bitta xulosa beradi: ariza arzon kelganda ham, unga eskirgan narx bilan javob berilsa, pul behuda ketadi.

| Manba | Daftardan so‘raladigan narsa | Kim tekshiradi |
|---|---|---|
| Narx va jadval fayli | arizaga javob uchun qisqa jadval | administrator |
| Ota-onalar savollari ro‘yxati | 10 ta savol-javob | o‘quv bo‘limi |
| Bepul sinov darsi sharti | reklama taklifining aniq matni | rahbar |

Uchinchi qator bejiz emas: bizning ma’lumotlarda bepul birinchi qadam (sinov darsi, master-klass) arizani bir necha barobar arzonlashtiradi. Taklif shartini manbaga aniq yozing, AI uni o‘zidan to‘qimasin.

Daftar yordamida tayyorlangan javoblarni lidlarga tez yuboring: bizda lidga 30 daqiqa ichida javob beriladi. Reklamadan sotuvgacha yo‘lingizda qayerda uzilish borligini birga ko‘rish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## To‘liq misol: o‘quv markazi qabuli

Quyidagi raqam va vaziyat shartli misol.

**Vazifa.** Markaz yanvar qabuli oldidan ota-onalar savollariga bir xil javob va uchrashuv uchun taqdimot tayyorlamoqchi.

**Manbalar:** narxlar va jadval (PDF), o‘qituvchilar haqida sahifa (havola), yozishmalardan yig‘ilgan 30 ta savol (matn, ism va telefonlarsiz), o‘tgan yilgi qabul qoidasi.

**Ish tartibi:**

1. Ziddiyatlarni toping (6-prompt). Aytaylik, PDF’da kurs 600 000 so‘m, saytda 550 000 so‘m chiqdi. Noto‘g‘risini o‘chiring.
2. 2-prompt bilan 10 savol-javob oling, «hujjatda yo‘q» degan savollarga javobni rahbar yozsin va manbaga qo‘shsin.
3. Slide Deck’da reja oching: dastur, jadval, narx, sinov darsi, ro‘yxatdan o‘tish.
4. PDF yuklab, administrator har raqamni tekshirsin.

**Vaqt hisobi (shartli).** Qo‘lda bu ish 6 soat, daftar bilan tekshiruvni qo‘shib 2 soat deb olaylik. Xodim oyiga 5 000 000 so‘m olsa va 176 soat ishlasa, bir soati taxminan 28 400 so‘m. Tejalgan 4 soat — taxminan 113 600 so‘m. Katta raqam emas; asosiy foyda bitta savolga uch xil javob berilmasligida. O‘z raqamlaringizni qo‘yib hisoblang.

## Ko‘p uchraydigan xatolar

| Xato | Natija | To‘g‘ri yo‘l |
|---|---|---|
| Barcha fayllarni bitta daftarga tashlash | eski va yangi shart aralashadi | mavzuga bitta daftar |
| «Hammasini aytib ber» deyish | uzun, foydasiz javob | shakl va o‘quvchini yozing |
| Iqtibosni ochmaslik | noto‘g‘ri raqam mijozga ketadi | narx va sanani solishtiring |
| Taqdimotni rejasiz yaratish | qayta-qayta generatsiya, limit ketadi | avval rejani tasdiqlang |
| Mijozlar bazasini yuklash | shaxsiy ma’lumot xavfi | ism va telefonni olib tashlang |

## Cheklovlar

- **Til.** [Chiqish tillari ro‘yxatida](https://support.google.com/gemininotebook/answer/16261963) 2026-yil dekabr holatiga rus va ingliz tili bor, o‘zbek tili ko‘rsatilmagan. O‘zbekcha manba bilan sinab, matnni albatta tahrirlang.
- **Davlat.** O‘zbekiston brauzer versiyasi uchun [rasmiy ro‘yxatda](https://support.google.com/gemininotebook/answer/16164461) bor.
- **Aniqlik.** Google o‘zi ogohlantiradi: slayd va hisobotlarda xato bo‘lishi mumkin.
- **Limit.** Foydalanish 5 soatda tiklanadigan va haftalik chegarali tizimda. Ochilmasa yoki «limit» chiqsa, [NotebookLM ishlamayapti](/blog/notebooklm-ishlamayapti/).
- **Maxfiylik.** Baho (👍/👎) yuborsangiz, o‘sha suhbat va yuklangan material [mutaxassislar tomonidan ko‘rib chiqilishi mumkin](https://support.google.com/gemininotebook/answer/17004255). Workspace hisoblarida bu qoida boshqacha. Tafsilot: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

Jamoani o‘qitish uchun alohida tartib kerak bo‘lsa, [xodimlarni o‘qitish maqolasini](/blog/notebooklm-xodimlarni-oqitish/) o‘qing. Javoblar ortidagi mijozlarni tushunish uchun [mijoz turlari](/blog/mijoz-turlari/) ham foydali.

## Savol-javob

### NotebookLM bepulmi?

Asosiy imkoniyatlar Google hisobi bilan bepul. Pullik Google AI tariflari daftar, manba va foydalanish limitini oshiradi.

### NotebookLM’ga qanday kirish kerak?

Brauzerda notebook.google.com manzilini ochib, Google hisobingizni tanlang. Alohida parol yo‘q.

### Taqdimotni PowerPoint qilib yuklab bo‘ladimi?

Slaydlar yo‘riqnomasida PDF yuklash ko‘rsatilgan. Chat orqali fayl (jumladan pptx) yaratish imkoniyati sinov bosqichida, natijasini tekshiring.

### Telefonda ishlatsa bo‘ladimi?

Ha, «Gemini Notebook» ilovasi bor, lekin brauzerdagi ayrim imkoniyatlar unda cheklangan.

## Xulosa

Bitta vazifa, toza manbalar, aniq savol va iqtibos tekshiruvi — tartib shu. Birinchi daftarni o‘zingiz yaxshi biladigan hujjatdan boshlang. Reklama va sotuvingizni birga tahlil qilmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [NotebookLM bilan xodimlarni o‘qitish: reglament, test, audio](/blog/notebooklm-xodimlarni-oqitish/)
- [NotebookLM bepul: nima beriladi va limit qayerda tugaydi](/blog/notebooklm-bepul/)
- [AI bilan taqdimot: mijoz va investor uchun tez va tushunarli](/blog/ai-bilan-taqdimot/)
