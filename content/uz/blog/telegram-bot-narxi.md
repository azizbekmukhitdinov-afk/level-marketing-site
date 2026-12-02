---
title: Telegram bot narxi: konstruktor yoki buyurtma, narx omillari
description: Telegram bot qancha turadi: konstruktor va individual bot farqi, funksiyalar bo‘yicha narx omillari, server va qo‘llab-quvvatlash, buyurtmadan oldin texnik topshiriq shabloni.
date: 2026-12-02
slug: telegram-bot-narxi
type: article
tags: Telegram bot, bot narxi, Telegram, avtomatlashtirish, texnik topshiriq
key: telegram-bot-narxi
rubric: smm
---

Telegram bot yaratishning o‘zi bepul: botni BotFather orqali bir necha daqiqada ro‘yxatdan o‘tkazasiz ([Telegram hujjatlari](https://core.telegram.org/bots/features#botfather)). Pul bot «miyasiga» ketadi: menyu, savat, to‘lov, CRM bilan bog‘lanish, admin panel va keyingi qo‘llab-quvvatlash. Shuning uchun bir xil «bot» uchun 50 dollar ham, 5 000 dollar ham so‘rashadi. Quyida narxni nima belgilashini, funksiyalar bo‘yicha jadvalni va buyurtmadan oldin to‘ldiriladigan texnik topshiriq shablonini ko‘rib chiqamiz. Barcha raqamlar — shartli misol, amaldagi narxni bajaruvchilardan so‘rang.

## Uch yo‘l: konstruktor, frilanser, jamoa

| Yo‘l | Qanday | Shartli misol: narx | Qachon mos | Xavf |
|---|---|---|---|---|
| Konstruktor (no-code) | Tayyor bloklardan o‘zingiz yig‘asiz | Oyiga 0–50 $ obuna | Ariza yig‘ish, FAQ, oddiy katalog, test | Platforma cheklovlari, obuna to‘xtasa bot ham to‘xtaydi |
| Frilanser dasturchi | Sizning topshirig‘ingiz bo‘yicha kod | 200–2 000 $ bir martalik | O‘rtacha murakkablik, aniq topshiriq | Bitta odamga bog‘liqlik, hujjatsiz kod |
| Studiya yoki jamoa | Tahlil, dizayn, kod, test, qo‘llab-quvvatlash | 1 500–10 000 $ va undan yuqori | To‘lov, integratsiyalar, Mini App, yuqori yuklama | Yuqori narx, uzoqroq muddat |

Konstruktor va individual bot o‘rtasidagi tanlov mezonlari [Telegram bot konstruktorlari yoki o‘z botingiz](/blog/telegram-bot-konstruktorlari/) maqolasida batafsil. Bu yerda asosiy e’tibor — narx.

## Funksiyalar narxni qanday belgilaydi

Bot narxi ham sayt kabi soatlarda o‘lchanadi. Har bir funksiya alohida soat qo‘shadi, ayniqsa tashqi tizimlar bilan bog‘lanish.

| Funksiya | Murakkablik | Shartli misol: qo‘shimcha narx | Izoh |
|---|---|---|---|
| Menyu, FAQ, kontaktlar | Past | 50–150 $ | Konstruktorda bepul ham bo‘lishi mumkin |
| Ariza formasi → guruh yoki jadval | Past | 50–200 $ | Ism, telefon, xizmat |
| Ko‘p tillilik (o‘zbek/rus) | Past–o‘rta | Matnlar soniga qarab +20–40% | Har bir xabar ikki marta |
| Katalog va savat | O‘rta | 300–1 000 $ | Mahsulotlar soni va filtrlar |
| Onlayn to‘lov (Click, Payme va boshqalar) | O‘rta | 200–600 $ | Provayder bilan shartnoma alohida |
| Bron qilish, kalendar | O‘rta–yuqori | 300–1 200 $ | Bo‘sh vaqtlarni hisoblash |
| Admin panel (narx, mahsulot, rassilka) | O‘rta–yuqori | 300–1 500 $ | Dasturchisiz boshqarish uchun |
| CRM integratsiyasi | O‘rta | 150–600 $ | CRM API’siga bog‘liq |
| Rassilka va segmentlar | O‘rta | 150–500 $ | Limitlar va bloklanish |
| AI javoblar | O‘rta–yuqori | 300–1 500 $ + model uchun oylik | Javoblar sifati va nazorat |
| Mini App (bot ichidagi ilova) | Yuqori | 1 500 $ dan | Alohida veb-ilova |

Funksiyalar haqida batafsil: buyurtma uchun — [Telegram buyurtma boti](/blog/telegram-buyurtma-boti/), to‘lov uchun — [Telegram botda to‘lov](/blog/telegram-botda-tolov/), ilova formatida — [Telegram Mini App biznes uchun](/blog/telegram-mini-app/).

Qoida: birinchi versiyaga faqat pul olib keladigan funksiyalarni qo‘ying. Qolganini bot ishlay boshlagach, statistika asosida qo‘shing.

## Oylik xarajatlar: server, qo‘llab-quvvatlash, rassilka

Individual bot qayerdadir ishlashi kerak. Konstruktorda bu obuna ichida, o‘z botingizda esa alohida.

| Xarajat | Shartli misol | Izoh |
|---|---|---|
| Server (VPS yoki bulut) | 5–30 $/oy | Yuklama va ma’lumotlar bazasiga qarab |
| Domen va SSL (webhook, Mini App uchun) | 10–40 $/yil | Har doim ham shart emas |
| Qo‘llab-quvvatlash | 30–200 $/oy | Xatolarni tuzatish, kichik o‘zgarishlar, monitoring |
| AI model API | Foydalanishga qarab | Har bir javob uchun to‘lov |
| To‘lov provayderi komissiyasi | Har bir to‘lovdan foiz | Provayder shartlari bo‘yicha |

Rassilka uchun Telegram cheklovlarini hisobga oling: hujjatlarga ko‘ra, bot bepul rejimda soniyasiga taxminan 30 tadan ko‘p ommaviy xabar yubora olmaydi, undan tezroq yuborish pullik rassilka orqali bo‘ladi ([Bots FAQ](https://core.telegram.org/bots/faq)). Kichik biznes uchun bu odatda muammo emas, lekin bot bazasi o‘sib borganda rassilka vaqtini rejalashtirish kerak. Mijozlar botni bloklamasligi uchun — [Telegram botda rassilka: 7 qoida](/blog/telegram-bot-rassilka-qoidalari/).

## Shartli misol: kafe uchun buyurtma boti

Faraz qilaylik, ikki filialli kafe yetkazib berish uchun bot buyurtma qilmoqda (shartli misol, raqamlar o‘ylab topilgan).

| Qator | Hisob | Narx |
|---|---|---|
| Menyu, kontaktlar, ish vaqti | Asos | 100 $ |
| Katalog va savat (60 ta taom) | O‘rta | 600 $ |
| Click/Payme orqali to‘lov | O‘rta | 400 $ |
| Operatorlar guruhiga buyurtma kartochkasi | Past | 150 $ |
| Admin panel: narx va «tugadi» belgisi | O‘rta | 500 $ |
| Ikki til | +25% matnlar | 150 $ |
| **Bir martalik jami** | | **1 900 $** |
| Server + qo‘llab-quvvatlash | 15 $ + 60 $ oyiga | 900 $/yil |
| **Birinchi yil jami** | | **2 800 $** |

O‘zini oqlash hisobi: agar bot oyiga 300 ta buyurtma qabul qilsa va har bir buyurtmada operatorning 4 daqiqasi tejalsa, bu oyiga 20 soat. Bundan tashqari, kechasi va operator band bo‘lganda yo‘qolgan buyurtmalar kamayadi. Agar o‘rtacha chekdan sof foyda 3 dollar bo‘lsa, birinchi yil xarajatini qoplash uchun yiliga taxminan 930 ta qo‘shimcha buyurtma — oyiga 78 ta kerak. Shu raqamni haqiqiy kutilmangiz bilan solishtiring.

## Buyurtmadan oldin texnik topshiriq shabloni

Topshiriqsiz har bir bajaruvchi o‘z tushunchasiga baho beradi va takliflarni solishtirib bo‘lmaydi. Quyidagi jadvalni to‘ldirib, uchta bajaruvchiga bir xil yuboring.

| № | Maydon | Sizning javobingiz (misol) |
|---|---|---|
| 1 | Bot maqsadi (bitta jumla) | Yetkazib berish buyurtmalarini operatorsiz qabul qilish |
| 2 | Asosiy foydalanuvchi va u nima qiladi | Mijoz: menyu → savat → manzil → to‘lov |
| 3 | Ikkinchi foydalanuvchi (xodim, admin) | Operator buyurtmani tasdiqlaydi, admin narxni o‘zgartiradi |
| 4 | Asosiy ssenariy qadam-baqadam | 1) /start 2) til 3) menyu ... |
| 5 | Tillar | O‘zbek, rus |
| 6 | Funksiyalar ro‘yxati: majburiy | Katalog, savat, to‘lov, operator kartochkasi |
| 7 | Funksiyalar ro‘yxati: keyinroq | Bonus tizimi, rassilka segmentlari |
| 8 | Integratsiyalar | To‘lov provayderi, CRM, Google Sheets |
| 9 | Ma’lumotlar: nimani saqlaymiz | Ism, telefon, manzil, buyurtmalar tarixi |
| 10 | Admin panel: nimani o‘zimiz o‘zgartiramiz | Narx, mavjudlik, ish vaqti |
| 11 | Analitika: qaysi hodisalarni sanaymiz | Start, savatga qo‘shish, to‘lov |
| 12 | Kutilgan yuklama | Kuniga 50–100 buyurtma |
| 13 | Muddat va bosqichlar | MVP 4 hafta, keyin admin panel |
| 14 | Egalik | Bot tokeni, kod va server kompaniya nomida |
| 15 | Qabul mezonlari | Test buyurtmasi to‘lov bilan 2 daqiqada o‘tadi |
| 16 | Qo‘llab-quvvatlash | Ishga tushgandan keyin 30 kun bepul tuzatish, keyin oylik |

Botni kompaniyaning o‘z Telegram akkauntidan BotFather orqali yarating va tokenni bajaruvchiga bering — shunda bot egasi siz bo‘lasiz. Qadamlar: [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/). Bot telefon raqami va manzil yig‘sa, maxfiylik siyosati kerak — [Sayt va bot uchun maxfiylik siyosati](/blog/maxfiylik-siyosati-sayt/).

## Botda qanday tejash mumkin

- **Konstruktorda prototip qiling.** Asosiy ssenariyni konstruktorda 1–2 haftada yig‘ib, haqiqiy mijozlarda sinab ko‘ring. Keyin dasturchiga ishlaydigan namuna bilan borasiz va topshiriq aniqroq bo‘ladi.
- **Tayyor xizmatlardan foydalaning.** Jadval, CRM yoki to‘lov sahifasi tayyor bo‘lsa, ularni qaytadan yozish shart emas — bot faqat ularga ulanadi.
- **Matnlarni o‘zingiz tayyorlang.** Barcha xabarlar, tugmalar va xato matnlari ikki tilda oldindan yozilgan bo‘lsa, bajaruvchi soatlari kamayadi.
- **Bosqichlarga bo‘ling va har bosqichni qabul qiling.** Avval MVP, keyin admin panel, keyin rassilka. Har bosqich to‘lovi faqat qabul mezonlari bajarilgandan keyin.

## Ko‘p uchraydigan xatolar

- **Hamma narsani birinchi versiyaga qo‘yish.** Bot uch oy ishlab chiqiladi, bu orada biznes jarayoni o‘zgaradi.
- **Admin panelsiz bot.** Har bir narx o‘zgarishi uchun dasturchiga yozasiz va pul to‘laysiz.
- **Analitikasiz ishga tushirish.** Odamlar qaysi qadamda chiqib ketayotganini bilmaysiz. Nimani o‘lchash kerakligi — [Telegram bot analitikasi](/blog/telegram-bot-analitikasi/).
- **Botni dasturchi akkauntida ro‘yxatdan o‘tkazish.** Hamkorlik tugasa, bot va obunachilar bazasi siz bilan qolmaydi.
- **Bot ichida javob bermaydigan operator.** Bot buyurtmani oladi, lekin hech kim tasdiqlamaydi — mijoz ikkinchi marta qaytmaydi.

## Savol-javob

### Arizalar yig‘ish uchun individual bot kerakmi?

Ko‘pincha yo‘q. Ism, telefon va xizmatni so‘raydigan bot konstruktorda tez yig‘iladi va arizani guruhga yoki CRM’ga yuboradi. Qanday sozlash — [Telegram bot orqali arizalarni yig‘ish](/blog/telegram-bot-orqali-arizalar/).

### Bot narxiga to‘lov tizimi kiradimi?

Odatda faqat texnik ulash kiradi. To‘lov provayderi bilan shartnoma, komissiya va hujjatlar — sizning tomoningizda. Buni taklifda alohida aniqlang.

### Qo‘llab-quvvatlashsiz bot ishlaydimi?

Ishlaydi, lekin xavfli. Server to‘xtashi, provayder yoki Telegram tomonidagi o‘zgarishlar, ma’lumotlar bazasi to‘lib qolishi — har biri botni to‘xtatishi mumkin. Kamida monitoring va zaxira nusxani kelishib oling.

### AI javobchi qo‘shish qimmatmi?

Ulashning o‘zi o‘rtacha ish, lekin oylik xarajat javoblar soniga bog‘liq va eng muhimi — nazorat: bot noto‘g‘ri narx yoki va’da aytmasligi kerak. Batafsil — [Telegram’da AI-javobchi](/blog/telegram-ai-javobchi/).

## Xulosa

Telegram bot narxini bot emas, funksiyalar va integratsiyalar belgilaydi. Birinchi versiyani kichik qiling, texnik topshiriqni to‘ldiring, egalikni o‘zingizda saqlang va oylik xarajatlarni oldindan hisoblang. Bot reklamadan kelgan arizalarni yo‘qotmayotganini tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Telegram bot konstruktorlari yoki o‘z botingiz: tanlov mezonlari](/blog/telegram-bot-konstruktorlari/)
- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Telegram buyurtma boti: menyu, savat va operator kartochkasi](/blog/telegram-buyurtma-boti/)
