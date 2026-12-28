---
title: Livegram nima: Telegram’da mijoz xabarlari uchun bot va sozlash
description: Livegram bot nima, mijoz yozganda admin akkaunti ko‘rinmasligi, menejerlar guruhi, maxfiylik va 10 daqiqada sozlash tartibi hamda javob shablonlari.
date: 2026-12-13
slug: livegram-biznes-uchun
type: article
tags: livegram, telegram bot, mijoz xabarlari, aloqa boti, sotuv
key: livegram-biznes-uchun
rubric: sotuv
---

Livegram — Telegram’da mijozlarning kanal yoki biznesga yozgan xabarlarini sizning shaxsiy akkauntingizsiz qabul qilishga yordam beradigan teskari aloqa botlari konstruktori. Siz BotFather’da o‘z botingizni yaratasiz, uni Livegram’ga ulaysiz, mijoz xabarlari esa bitta chatga (masalan, menejerlar guruhiga) tushadi. Quyida nima ishlashi, qayerda xavf borligi va qanday sozlash kerakligi yozilgan.

## Livegram nima va kim chiqargan

Livegram Bot (@livegrambot) Telegram’dagi uchinchi tomon xizmati: Telegram’ning rasmiy sahifasida u «teskari aloqa botlari konstruktori» deb ta’riflangan. Ya’ni bu Telegram’ning o‘z funksiyasi emas, alohida dasturchilar yaratgan bot. Shuning uchun uning shartlari, bepul va pullik imkoniyatlari o‘zgarishi mumkin — joriy ro‘yxatni botning o‘zida ko‘ring, bu maqolada narx keltirilmaydi.

Nega bunday bot kerak? Kanal egasi shaxsiy akkaunti ostida yozishmasa, mijozga «kanal nomidan» javob berish qiyin. Bot bu muammoni hal qiladi: mijoz botga yozadi, xabar sizga yoki jamoaga yetib boradi, javob esa bot nomidan qaytadi.

Qidiruvda odamlar ko‘pincha «livegram bot telegram», «livegram download», «livegram app» deb yozadi. Aniqlik: Livegram alohida dastur emas va kompyuterga yuklab olinmaydi. U Telegram ichida ishlaydigan bot, yuklab olish talab etilmaydi — Telegram o‘zi yetarli.

## Livegram qanday ishlaydi: «livegram kya hai» savoliga oddiy javob

Mexanika uchta bo‘lakdan iborat:

1. **Sizning botingiz.** BotFather’da yaratiladi, nomi va rasmini siz tanlaysiz (tafsilot: [Telegram bot yaratish](/blog/telegram-bot-yaratish/)).
2. **Livegram.** Botingizning tokenini qabul qilib, uni teskari aloqa rejimiga o‘tkazadi.
3. **Qabul qiluvchi.** Siz yoki xodimlar guruhi; mijozning har bir yozuvi shu yerga keladi, javob esa bot nomidan ketadi.

Mijoz ko‘radigan narsa: oddiy bot chati. U sizning shaxsiy telefon raqamingizni yoki akkauntingizni ko‘rmaydi. Bu ayniqsa kanal admini uchun foydali: reklama ostidagi «Admin bilan bog‘lanish» tugmasi shaxsiy akkauntga emas, botga olib boradi.

Uchinchi tomon teskari aloqa konstruktorlarida odatda quyidagilar uchraydi: matn, rasm, ovoz va stiker qabul qilish, jamoa guruhidan javob berish, obunachilarga umumiy xabar yuborish, spam yozuvchilarni bloklash. Aynan Livegram’da qaysilari bepul, qaysilari pullik ekanini botning o‘zidan tekshiring: rasmiy sahifada bu haqda aniq ma’lumot yo‘q.

## Livegram’ni 10 daqiqada sozlash: qadamlar

Quyidagi tartib umumiy mantiqni ko‘rsatadi; tugmalar nomi o‘zgarishi mumkin.

1. BotFather’da yangi bot yarating, nomini mijoz tushunadigan qiling: «Level Support», «Kurs savollari», «Do‘kon buyurtma».
2. @livegrambot’ni ishga tushirib, tilni tanlang va botni qo‘shish buyrug‘ini bering (odatda `/addbot`). Pastdagi tokenni **faqat** shu botga yuboring.
3. Qabul qiluvchini tanlang: faqat o‘zingiz yoki xodimlar guruhi. Guruh bo‘lsa, botni guruhga qo‘shing va kerakli huquqlarni bering (huquqlar: [Telegram admin huquqlari](/blog/telegram-admin-huquqlari/)).
4. Salomlashuv matnini yozing: bu mijoz birinchi yozganda ko‘radigan javob. 2–3 jumla yetarli.
5. O‘zingiz boshqa telefondan botga yozib sinab ko‘ring: xabar guruhga tushyaptimi, javob qaytyaptimi.
6. Botning havolasini kanal tavsifiga, Instagram profilga va reklama tugmasiga qo‘ying.

Token — botning «kaliti». Uni ommaviy chatda, Google hujjatda yoki skrinshotda qoldirmang. Agar tasodifan ko‘rsatib qo‘ysangiz, BotFather orqali tokenni almashtiring.

## Livegram yoki Telegram Business: nima farqi

Telegram’ning o‘zida ham mijoz bilan ishlash uchun vositalar bor. Rasmiy e’londa Telegram Business’ning tez javoblar, salomlashuv, tanaffus xabari, ish vaqti va chatbot ulash funksiyalari yozilgan; ular hozircha Premium obunachilarga bepul berilishi ko‘rsatilgan (manba: [telegram.org/blog/telegram-business](https://telegram.org/blog/telegram-business)). Batafsil: [Telegram Business](/blog/telegram-business/).

| Mezon | Livegram turidagi bot | Telegram Business |
|---|---|---|
| Mijoz kimga yozadi | Botga | Sizning akkauntingizga |
| Akkaunt ko‘rinadimi | Yo‘q | Ha, profil ochiq |
| Bir nechta menejer | Guruh orqali | Bitta akkaunt (bir kishi) |
| Salomlashuv, ish vaqti | Bot sozlamasida | O‘rnatilgan |
| Maxfiylik | Xabar uchinchi tomon boti orqali o‘tadi | Faqat Telegram |
| Narx | Botning shartlariga qarang | Premium obuna |

Qoida: akkaunt egasi bitta bo‘lsa va suhbat «shaxsiy» bo‘lsa — Telegram Business. Bir necha menejer javob bersa yoki admin shaxsiy akkaunti yashirin qolishi kerak bo‘lsa — bot. Bot ham, Business ham Telegram Desktop’da qulay ishlaydi: [Telegram Desktop nima](/blog/telegram-desktop-biznes-uchun/).

## Level Marketing tajribasi: javob tezligi bot tanlashdan muhimroq

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi, 200 dan ortiq loyiha va 700 000 dollardan ortiq reklama byudjeti bilan. Telegram’dagi har bir kirish nuqtasi (bot, havola, tugma) bizning kuzatuvimizda bitta savolga keladi: lid qancha vaqtda javob oladi?

Biz mijozlarimiz bilan lidga 30 daqiqa ichida javob berish qoidasi bo‘yicha ishlaymiz. Bot buni avtomatik qilmaydi — u faqat xabarni to‘g‘ri joyga yetkazadi. Shuning uchun amaliy maslahat: guruhda javob beruvchi navbatchi tayinlang, aks holda 5 menejer bor guruhda «meni ishim emas» effekti paydo bo‘ladi.

Raqamlar reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamalari, 2026-yil noyabrgacha):

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim markazlari va kurslar | $1,59 |
| Klinikalar | $0,49 |
| B2B va ishlab chiqarish | $1,89 |

Bu — reklama raqamlari, sotuv emas. Lekin xulosa aniq: arzon lid 6 soat javobsiz qolsa, qimmat lidga aylanadi, chunki pul allaqachon sarflangan. Ta’lim sohasida bepul birinchi qadam (sinov darsi, master-klass) lidni bir necha barobar arzonlashtiradi. Teskari aloqa boti shu bepul qadamga yozish uchun qulay joy. Telegram auditoriyasi bilan ishlagan amaliyotimiz: [Onlayn kurslar keysi: Telegram'da noldan 35 000 va 25 000 obunachi](/blog/keys-onlayn-kurs-telegram-auditoriya/).

Bundan tashqari, bizning CRM’imizdagi AI yordamchi qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi. Xuddi shu mantiqni botda ham qo‘llang: guruhdagi javobsiz xabarlarni kuniga ikki marta qo‘lda tekshiring. Sizning savdo jarayoningizni bepul auditdan o‘tkazishni xohlasangiz, [ariza qoldiring](/ariza/).

## Javob tezligi qoidasi va tayyor shablonlar

Botda javob tezligi uchta darajaga bo‘linadi. Shartli misol bo‘yicha (o‘zingizning sohangizga moslang):

| Daraja | Vaqt | Kim javob beradi |
|---|---|---|
| Avtosalom | darhol | Bot sozlamasi |
| Birinchi odam javobi | ish vaqtida 15 daqiqagacha | Navbatchi menejer |
| To‘liq javob va narx | 30–60 daqiqa | Mas’ul menejer |

Shablonlar (nusxa oling, qavsni to‘ldiring):

**Avtosalom:** «Assalomu alaykum! Siz [Brend nomi] botiga yozdingiz. Menejerimiz [ish vaqti] ichida javob beradi. Savolingizni bir xabarda yozib qoldiring: nima kerak, qaysi shahar, qulay vaqt.»

**Ish vaqtidan tashqari:** «Hozir dam olamiz. Ertaga soat 09:00 dan javob beramiz. Shoshilinch bo‘lsa, [telefon] ga qo‘ng‘iroq qiling.»

**Birinchi javob:** «[Ism], savolingiz uchun rahmat. [Xizmat] bo‘yicha aniqlashtiraman: [savol]? Shundan keyin narx va muddatni yuboraman.»

Mijozni bot ichida «ushlab turmang»: ikkinchi-uchinchi xabardan keyin telefon raqam yoki qo‘ng‘iroq vaqtini so‘rang va suhbatni CRM’ga o‘tkazing (nimani va qanchalik tez uzatish: [Telegram va CRM integratsiyasi](/blog/telegram-crm-integratsiya/)).

## Biznesda 3 ta amaliy qo‘llanish

**1. Reklama ostidagi «Savol berish» tugmasi.** Kanal reklamasida tugma botga olib boradi. Har bir reklama uchun alohida bot yarating yoki salomlashuvda «qaysi reklamadan keldingiz?» deb so‘rang: shunda qaysi kanal murojaat keltirganini bilasiz. Reklama havolalarini alohida kuzatish usuli: [Telegram taklif havolalari](/blog/telegram-taklif-havolalari/).

**2. Kanal admini uchun yagona kirish.** Kanalda «Reklama bo‘yicha — admin» deb yozilgan akkaunt ko‘pincha spam bilan to‘lib ketadi. Bot orqali kelgan xabarlar guruhda tartibli ko‘rinadi, siz hamkorlik takliflarini mijoz savollaridan ajratib olasiz.

**3. Sotuv bo‘limi uchun navbat.** Menejerlar guruhida bitta xabarga bitta odam javob beradi: javob bergan odam xabarga «✅ Men» deb belgi qo‘yadi. Bu oddiy qoida ikki kishi bir mijozga bir xil narsani yozib yuborishining oldini oladi.

Bu uch holatning umumiy sharti: mijoz botga yozgan zahoti nima kutishini bilishi kerak. Avtosalomda ish vaqtini va taxminiy javob muddatini yozing, va’dani buzmang.

## Xavfsizlik va maxfiylik: nimaga ehtiyot bo‘lish kerak

Mijoz xabari sizga yetguncha uchinchi tomon boti orqali o‘tadi. Bu quyidagilarni anglatadi:

- Parol, karta raqami, pasport ma’lumotini botda so‘ramang.
- Mijozlarning shaxsiy ma’lumotlarini kimga ko‘rsatish mumkinligini xodimlar bilan kelishing: guruhdan ketgan xodim yozishmani ko‘rishda davom etmasligi kerak.
- Token va botni boshqarish huquqini faqat ishonchli odamga bering.
- Spam kelsa, bloklash imkoniyatidan foydalaning; guruh uchun yana [spamdan himoya](/blog/telegram-spamdan-himoya/) qoidalari bor.
- Mijozlarga tarqatma xabar yuborishda ularning roziligini hisobga oling; ko‘p xabar botni bloklashga olib keladi.

Maxfiylik talabi qat’iy bo‘lsa (tibbiyot, huquq, moliya), uchinchi tomon botidan voz kechib, telefon yoki o‘z serveringizdagi yechimni tanlang.

## Misol: o‘quv markazi uchun hisob

Shartli misol. O‘quv markazi kuniga reklamadan 20 ta murojaat oladi. Eski tartibda murojaatlar 3 menejerning shaxsiy akkauntiga bo‘lingan, o‘rtacha javob vaqti 2 soat. Bot va guruh navbatchisi kiritilgach, birinchi javob 20 daqiqaga tushdi deylik. Agar 20 murojaatdan 4 tasi sinov darsiga yozilsa va javob tezlashgach bu 5 taga chiqsa, oyda (26 ish kuni) qo‘shimcha 26 ta sinov darsi bo‘ladi. Bu faqat hisob namunasi: haqiqiy raqamlarni o‘z CRM’ingizdan oling. Formula: lidlar × javob berilganlar ulushi × sinovga yozilish ulushi. Lid tushunchasi haqida: [Lid nima](/blog/lid-nima/).

## Savol-javob

### Livegram bepulmi?

Botning o‘zida bepul va pullik imkoniyatlar ro‘yxati ko‘rsatiladi; shartlar o‘zgaradi, shuning uchun narxni sotib olishdan oldin botning o‘zida tekshiring.

### Livegram bot telegram’da qanday topiladi?

Telegram qidiruvida @livegrambot ni yozing yoki rasmiy t.me/livegrambot havolasini oching. Soxta botlarga ehtiyot bo‘ling: tokenni faqat shu nomdagi botga yuboring.

### Livegram o‘rniga o‘z botimni yozsam bo‘ladimi?

Ha, agar maxfiylik yoki maxsus mantiq kerak bo‘lsa. Xarajat va variantlar: [Telegram bot konstruktorlari](/blog/telegram-bot-konstruktorlari/).

### Livegram ilova (app) bormi?

Yo‘q, bu bot, alohida ilova emas. Telegram’ning o‘zi yetarli.

## Xulosa

Livegram turidagi bot shaxsiy akkauntni yashirish va bir necha menejer bilan ishlash uchun qulay, lekin maxfiylik xavfi bor va javob tezligini o‘zi hal qilmaydi. Avval navbatchi va 30 daqiqalik qoidani kiriting, keyin botni sozlang. Telegram’dagi so‘rovlar oqimi qanday ishlayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/)
- [Telegram bot narxi: konstruktor yoki buyurtma, narx omillari](/blog/telegram-bot-narxi/)
- [Telegram botda rassilka: mijoz bloklamasligi uchun 7 qoida](/blog/telegram-bot-rassilka-qoidalari/)
