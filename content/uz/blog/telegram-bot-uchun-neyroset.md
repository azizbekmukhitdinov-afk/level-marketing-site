---
title: Telegram bot uchun neyroset: kod, konstruktor va AI-javobchi
description: Telegram bot uchun neyroset nima qiladi: bot kodini yozish va AI bilan javob berish farqi, 3 yo‘l jadvali, token xavfsizligi, bir suhbat narxi va namunaviy prompt.
date: 2026-12-12
slug: telegram-bot-uchun-neyroset
type: article
tags: telegram bot, neyroset, sun’iy intellekt, avtomatlashtirish, BotFather
key: telegram-bot-uchun-neyroset
rubric: biznes
---

Telegram bot uchun neyroset ikki xil vazifani bajaradi: (a) bot kodi yoki stsenariysini siz uchun yozadi, (b) tayyor botning ichida mijozga o‘zi javob beradi. Birinchisi uchun chat-yordamchi yetadi, ikkinchisi uchun bilimlar bazasi, odamga uzatish qoidasi va token xavfsizligi kerak. Quyida ikkala yo‘l va ularning narxi.

## Telegram bot uchun neyroset: ikki xil ma’no

Qidiruvda «sun’iy intellekt telegram bot» yozgan odamlar ko‘pincha ikki xil narsani nazarda tutadi, va ular butunlay boshqacha ishlaydi.

**(a) AI botni yaratishda yordam beradi.** Siz chat-yordamchiga «menyu, narxlar va ariza qoldirish tugmasi bor bot kerak» deb yozasiz, u kod yoki konstruktor uchun stsenariy beradi. Bot o‘zi oddiy: tugmalar, tayyor matnlar, ariza formasi. Natija bashorat qilinadi, xato kam.

**(b) Bot AI modeli bilan javob beradi.** Mijoz erkin savol yozadi («qancha turadi?», «ertaga bo‘sh joy bormi?»), bot esa kompaniya ma’lumotlari asosida javob tuzadi. Bu qulay, lekin xavfliroq: model noto‘g‘ri narx to‘qib qo‘yishi mumkin. Batafsil sababi uchun [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/) maqolasini ko‘ring.

Ko‘p biznes uchun to‘g‘ri yo‘l aralash: tugmali oddiy bot (a) va faqat murakkab savollarda AI javobchi (b), uni ham odamga uzatish bilan.

## Sun’iy intellekt Telegram bot yaratish: 3 yo‘l

| Yo‘l | Kimga mos | Vaqt | Nazorat | Asosiy xavf |
|---|---|---|---|---|
| Bot konstruktori (kod yo‘q) | Tugmalar, ariza, oddiy menyu | 1–2 kun | O‘rtacha | Platforma tarifi va cheklovlari |
| No-code avtomatlashtirish + AI qadami | Ariza → CRM → AI javob | 2–5 kun | Yaxshi | Ulanishlar uzilishi, narx har qadamga |
| Kod (chat-yordamchi yozadi) | Maxsus mantiq, o‘z bazangiz | 3–10 kun | To‘liq | Tokenni oshkor qilish, serverga qarash |

Tanlash qoidasi: agar botning ishi «tugmani bos → matn ol → ariza qoldir» bo‘lsa, konstruktor yetadi. Ichki tizim bilan ulash kerak bo‘lsa, avtomatlashtirish qadamlari yoki kod. Konstruktor mezonlari uchun [Telegram bot konstruktorlari yoki o‘z botingiz: tanlov mezonlari](/blog/telegram-bot-konstruktorlari/) maqolasi bor, avtomatlashtirish haqida esa [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/).

## Telegram bot yaratish: BotFather va token

Har qanday yo‘lda birinchi qadam bir xil. Telegram’ning rasmiy qo‘llanmasiga ko‘ra, token — botingizni Bot API’da tanitadigan qator; uni olish uchun @BotFather bilan suhbatda `/newbot` buyrug‘ini yuborasiz va savollarga javob berasiz. Token istalgan payt BotFather orqali bekor qilinishi (revoke) mumkin, uni parol kabi saqlash va hech kimga bermaslik kerak ([core.telegram.org/bots/tutorial](https://core.telegram.org/bots/tutorial)).

Bundan uch amaliy qoida kelib chiqadi:

- tokenni chatga, Google Docs’ga yoki mijozlar guruhiga tashlamang;
- chat-yordamchiga kod yozdirganda tokenni promptga qo‘ymang, kodda `BOT_TOKEN` o‘zgaruvchisi qoldirib, qiymatni serverda muhit o‘zgaruvchisiga yozing;
- token oshkor bo‘lsa, BotFather’da darhol yangisini oling: eskisi ishlamay qoladi.

Bot ishlashini sinash uchun alohida test-bot oching: Telegram hujjatlari ham asosiy botga tegmasdan sinash uchun boshqa bot akkaunti yaratishni tavsiya qiladi ([core.telegram.org/bots/features](https://core.telegram.org/bots/features)).

## Neyroset bilan bot kodini yozish: 7 ta prompt

Prompt tuzilishi uchun [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/) maqolasiga tayaning. Telegram bot uchun ishlaydigan ketma-ketlik:

1. «Sen Telegram bot dasturchisan. Til: Python, kutubxona: aiogram yoki python-telegram-bot. Menga `/start` buyrug‘i, 4 tugmali menyu va ariza formasi (ism, telefon) kerak. Avval fayl tuzilmasini yoz.»
2. «Endi faqat `main.py` ni yoz. Token `BOT_TOKEN` muhit o‘zgaruvchisidan olinsin.»
3. «Ariza kelganda mening shaxsiy chatimga (ID muhit o‘zgaruvchisida) xabar yuborsin.»
4. «Har bir funksiyaga qisqa izoh yoz, men dasturchi emasman.»
5. «Bot ishga tushmayapti. Mana xato matni: … Sababini oddiy tilda tushuntir va tuzatilgan qismni ber.»
6. «Foydalanuvchi telefon o‘rniga matn yozsa nima bo‘ladi? Xatolarni qayta ishlashni qo‘sh.»
7. «Serverga qo‘yish uchun qadamlar ro‘yxatini ber: virtual server, doimiy ishlash, jurnal.»

Nima tekshiriladi: har bir kutubxona funksiyasi hozirgi versiyada bor-yo‘qligi (model eskirgan nomlar yozishi mumkin), ariza haqiqatan sizga yetib kelishi, bot to‘xtasa kim sezishi.

## Level Marketing tajribasi: botdan ariza oqimigacha

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha va Meta reklama kabinetlarida $700 000 dan ko‘p byudjet boshqarilgan. Bot ariza yo‘lining bir bo‘lagi, shuning uchun bu yerda reklama raqamlariga tayangan amaliy qoidalarni beramiz.

Birinchi qoida: bot lidni yo‘qotmasligi kerak. Bizda lidga 30 daqiqa ichida javob berish qoidasi bor, chunki sovigan ariza qimmatga tushadi: reklama kabinetlarimiz bo‘yicha o‘rtacha bitta lid ta’lim sohasida $1,59, tibbiyotda $0,49, mebel va interyerda $4,39 turadi (bular reklama raqamlari, sotuv emas). Agar bitta lid $1,59 bo‘lsa va botingiz yarim kechadagi 10 ta arizadan 3 tasini javobsiz qoldirsa, siz ko‘rinmas zarar ko‘rasiz. Shuning uchun botning birinchi vazifasi: tez tasdiq va savollarga javob, ikkinchisi: arizani sotuvchiga uzatish.

Ikkinchi: AI javobchini sotuvchi o‘rniga emas, uning oldiga qo‘ying. O‘z CRM’imizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi. Bundan chiqadigan qoida: bot arizani yig‘sin, odam qo‘ng‘iroq qilsin, tizim qo‘ng‘iroq bo‘lmaganini eslatsin. Uchala bo‘g‘in bo‘lmasa, bot chiroyli, lekin sotuv bermaydi.

Uchinchi: kanal obunachilarini botga olib o‘tish ishlaydigan taktika, buning havola va birinchi xabar tuzilishi [Kanal obunachilarini botga o‘tkazish: havola va birinchi xabar](/blog/kanal-obunachilarini-botga-otkazish/) maqolasida.

| Bot vazifasi | Kim javobgar | Tekshiruv |
|---|---|---|
| Birinchi javob | Bot | Javob vaqti, matn |
| Narx va shartlar | Bot faqat tasdiqlangan matndan | Haftalik tekshiruv |
| Qo‘ng‘iroq | Sotuvchi | CRM’da belgi |

Botingiz ariza oqimiga mos kelishini bepul auditda ko‘rib chiqamiz: [ariza qoldiring](/ariza/).

## AI javobchi: bilimlar bazasi va odamga uzatish

(b) yo‘li uchun bot nimaga tayanishini aniq belgilang. Eng ishonchli sxema: siz 20–40 ta savol-javob va narxlar jadvalini beradi, model faqat shu matndan javob beradi, javob topilmasa «menejerga uzataman» deydi.

Tizim ko‘rsatmasi (system prompt) namunasi:

```
Sen [kompaniya] mijozlar yordamchisisan. Faqat quyidagi bilimlar bazasiga tayanib javob ber.
Bazada javob bo‘lmasa yoki mijoz shikoyat qilsa, yoz: «Menejerimiz sizga 30 daqiqa ichida yozadi» va savolni menejerga uzat.
Narx, muddat va chegirmani hech qachon o‘zing o‘ylab topma.
Javob 3 gapdan oshmasin. Mijoz qaysi tilda yozsa, shu tilda javob ber (o‘zbek yoki rus).
```

Odamga uzatish uchun triggerlar: «shikoyat», «qaytarish», «to‘lov», telefon raqami berilishi, ikki marta «tushunmadim». Ma’lumot maxfiyligi: mijoz telefon raqami va shartnomalarini modelga yuborishdan oldin [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/) maqolasini o‘qing. Tayyor keng sxema: [Telegram’da AI-javobchi: arizalarga 24/7 javob](/blog/telegram-ai-javobchi/).

## Bitta suhbat narxi: shartli misol

Narx modeldagi token soniga bog‘liq, shuning uchun tarifni provayderning o‘z sahifasidan oling va hisobni o‘z raqamlaringiz bilan qayta qiling. Shartli misol (haqiqiy narx emas):

- oyiga 600 ta suhbat, har birida o‘rtacha 8 ta xabar;
- bitta suhbatga AI xarajati 150 so‘m deb olaylik: 600 × 150 = 90 000 so‘m;
- server yoki platforma: 100 000 so‘m;
- jami: 190 000 so‘m, ya’ni suhbatga ≈ 317 so‘m.

Taqqoslash uchun: agar bot oyiga 600 suhbatdan 40 tasini ariza qilsa va ularning bittasi sotuv bersa, narx sotuv foydasi bilan solishtiriladi, token narxi bilan emas. Asosiy xarajat odatda bot emas, kimdir javobsiz qoldirgan lid.

Telegram cheklovi ham hisobga olinadi: rasmiy savol-javobga ko‘ra, bot odatda soniyasiga taxminan 30 ta xabar yubora oladi, ko‘proq uchun pullik rejim bor ([core.telegram.org/bots/faq](https://core.telegram.org/bots/faq)). Mijozlarga ommaviy xabar yuborsangiz, buni yodda tuting.

## Telegram bot uchun neyroset: qadam, vosita turi, odam nimani tekshiradi

| Qadam | Vosita turi | Odam nimani tekshiradi |
|---|---|---|
| Stsenariy | Chat-yordamchi | Menyu mijoz yo‘liga mosligi |
| Kod | Chat-yordamchi yoki konstruktor | Token, ariza yetib borishi |
| Bilimlar bazasi | Jadval + AI | Narx va shartlarning to‘g‘riligi |
| Javoblar | AI model | Haftada 20 ta suhbatni o‘qish |
| Ishga tushirish | Server/platforma | To‘xtab qolish signali |

## Neyroset nimani xato qiladi

- Eskirgan yoki mavjud bo‘lmagan kutubxona funksiyalarini yozadi: kodni ishga tushirib sinang.
- O‘zbek tilida norasmiy yoki aralash javob beradi: 10 ta real savol bilan tekshiring.
- «Bilmayman» deyish o‘rniga javob o‘ylab topadi: bazadan tashqari javob taqiqlansin.
- Maxfiy ma’lumotni qayta ishlashni «unutadi»: telefon va to‘lov ma’lumotini modelga bermang.

Mutaxassis qachon kerak: bot CRM, to‘lov yoki 1C bilan ulansa, kuniga yuzlab suhbat bo‘lsa yoki mijoz ma’lumotlari qonuniy saqlanishi kerak bo‘lsa.

## Savol-javob

### Sun’iy intellekt bot nima?

Bu mijoz yozgan savolga tayyor tugma o‘rniga model orqali javob tuzadigan Telegram boti. Eng yaxshi natija bilimlar bazasi va odamga uzatish bilan beradi.

### Telegram bot yaratishga neyroset kifoya qiladimi?

Oddiy tugmali bot uchun kifoya: kod yozdirasiz va sinaysiz. Serverga qo‘yish, token xavfsizligi va CRM bilan ulanish bo‘lsa, kamida bir marta mutaxassisga ko‘rsating.

### Telegram bot uchun neyroset bepulmi?

Ko‘p vositalarda bepul daraja bor, lekin chegaralari va shartlari o‘zgaradi, shuning uchun mahsulotning o‘z sahifasida joriy tarifni tekshiring. Biznes botda asosiy narx odatda server va AI so‘rovlari.

### Bot ariza yig‘sa, shaxsiy ma’lumotlar nima bo‘ladi?

Telefon va ismni faqat zarur joyda saqlang, kimga ruxsat borligini belgilang va O‘zbekiston qonunchiligini [AI va qonun: tadbirkor bilishi kerak bo‘lgan qoidalar](/blog/ai-va-qonun/) orqali ko‘rib chiqing.

## Xulosa

Telegram bot uchun neyroset ikkita ish qiladi: kodni tezlashtiradi va javobni avtomatlashtiradi. Birinchisida token xavfsizligi va sinov, ikkinchisida bilimlar bazasi va odamga uzatish hal qiladi. Botni shunga qarab quring: avval oddiy, keyin AI.

Botingiz arizalarni yo‘qotmayotganini tekshirmoqchimisiz? Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Telegram bot konstruktorlari yoki o‘z botingiz: tanlov mezonlari](/blog/telegram-bot-konstruktorlari/)
- [Telegram’da AI-javobchi: arizalarga 24/7 javob](/blog/telegram-ai-javobchi/)
