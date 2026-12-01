---
title: Lokal AI modellar: biznesga qachon kerak va qancha turadi
description: Lokal (o‘z serveringizdagi) AI modellar: ochiq vaznli modellar nima, biznesga qachon kerak, qanday kompyuter talab qiladi, xarajat va sifat farqi.
date: 2026-12-01
slug: lokal-ai-modellar
type: article
tags: AI, lokal modellar, maxfiylik, server, xarajatlar
key: lokal-ai-modellar
rubric: biznes
---

Ko‘pchilik AI’dan bulut xizmati orqali foydalanadi: matn internet orqali provayder serveriga ketadi, javob qaytadi. Lekin ba’zi bizneslar uchun bu savol tug‘diradi: mijozlar ma’lumoti, shartnomalar yoki tibbiy yozuvlar kompaniyadan tashqariga chiqmasligi kerak. Shunda lokal model — o‘z kompyuteringiz yoki serveringizda ishlaydigan AI haqida o‘ylashadi. Bu maqolada lokal model qachon o‘zini oqlashi, qanday «temir» kerakligi va sifatda nimani yo‘qotishingizni ko‘rib chiqamiz.

## Lokal model nima va «ochiq vaznli» degani nima

AI modeli — bu katta fayl: milliardlab sonlar (vaznlar) to‘plami. Ba’zi ishlab chiquvchilar bu faylni yuklab olishga ruxsat beradi — bunday modellar «ochiq vaznli» (open-weight) deyiladi. Faylni yuklab, o‘z kompyuteringizda ishga tushirsangiz, so‘rovlar tashqariga chiqmaydi.

Ikki muhim aniqlik:

- **Ochiq vaznli — har doim ham «ochiq kodli» emas.** Har bir modelning o‘z litsenziyasi bor: ba’zilari tijoriy foydalanishga to‘liq ruxsat beradi, ba’zilari foydalanuvchilar soni yoki maqsad bo‘yicha cheklov qo‘yadi. Model sahifasidagi litsenziyani o‘qimasdan biznesda ishlatmang.
- **Eng kuchli tijoriy modellar odatda yuklab olinmaydi.** Ular faqat bulut yoki API orqali ishlaydi. Lokal variantda siz boshqa, ko‘pincha kichikroq modellar bilan ishlaysiz.

Modelni ishga tushirish uchun maxsus dasturlar bor. Masalan, [Ollama](https://github.com/ollama/ollama) — MIT litsenziyali bepul dastur, macOS, Windows va Linux’da ishlaydi va boshqa tizimlar ulanishi uchun o‘z API’sini beradi. Shunga o‘xshash boshqa vositalar ham bor; tanlovda asosiy mezon — jamoangiz uni qo‘llab-quvvatlay olishi.

## Biznesga lokal model qachon kerak

Lokal model — maqsad emas, vosita. Uni tanlashdan oldin quyidagi jadvalni to‘ldiring.

| Vaziyat | Lokal model | Bulut / API |
|---|---|---|
| Ma’lumot kompaniyadan chiqmasligi shart (tibbiyot, yuridik, moliya) | Kuchli nomzod | Faqat shartnoma va sozlamalarni tekshirgandan keyin |
| Internet beqaror yoki yopiq tarmoq | Kuchli nomzod | Mos emas |
| Juda ko‘p bir xil, oddiy so‘rov (tasniflash, ajratib olish) | Arzonroq bo‘lishi mumkin | Kichik hajmda arzon |
| Murakkab tahlil, uzun hujjatlar, yuqori sifatli matn | Odatda kuchsizroq | Kuchli nomzod |
| O‘zbek tilida chiroyli matn | Ko‘p modellar zaif | Odatda yaxshiroq |
| IT mutaxassisi yo‘q | Xavfli | Oson |

Qaror qoidasi: agar asosiy sabab — maxfiylik, va vazifa oddiy (qidirish, tasniflash, qisqa xulosa), lokal model mantiqiy. Agar vazifa murakkab va sifat birinchi o‘rinda bo‘lsa, bulutli modelning biznes tarifi yoki API ko‘pincha yaxshiroq tanlov. API qanday ishlashi — [AI’dan API orqali foydalanish](/blog/ai-api-biznes-uchun/).

Maxfiylik masalasida qonunni ham unutmang: shaxsga doir ma’lumotlarni qayta ishlash [«Shaxsga doir ma’lumotlar to‘g‘risida»gi qonun](https://lex.uz/docs/4396419) bilan tartibga solinadi. Lokal model ma’lumotni tashqariga chiqarmaydi, lekin rozilik, kirish huquqi va saqlash qoidalari baribir amal qiladi. Batafsil — [AI va qonun](/blog/ai-va-qonun/).

## Qanday kompyuter kerak: xotira qoidasi

Lokal modelning asosiy talabi — xotira (videokarta xotirasi yoki Apple kompyuterlaridagi umumiy xotira). Taxminiy qoida: model qancha parametrli bo‘lsa, shuncha vaznni xotiraga sig‘dirish kerak.

- 16 bitli formatda bitta parametr taxminan 2 bayt oladi.
- Siqilgan (kvantlangan) 4 bitli formatda — taxminan 0,5 bayt.
- Ustiga ish uchun yana 10–30% zaxira kerak.

| Model hajmi | 4 bit, taxminan | 16 bit, taxminan | Qanday kompyuter |
|---|---|---|---|
| 3–4 mlrd parametr | 2–3 GB | 6–8 GB | Oddiy noutbuk |
| 7–8 mlrd | 5–6 GB | 15–18 GB | 16 GB xotirali kompyuter |
| 13–14 mlrd | 8–10 GB | 28–32 GB | 32 GB xotira yoki o‘rta videokarta |
| 30–32 mlrd | 18–22 GB | 60–70 GB | 64 GB xotira yoki kuchli videokarta |
| 70 mlrd | 40–45 GB | 140–150 GB | Server darajasi |

Bu hisob taxminiy: aniq raqam formatga, kontekst uzunligiga va dasturga bog‘liq. Bundan tashqari tezlik ham muhim: model xotiraga sig‘sa ham, sekin javob bersa, xodimlar undan foydalanmaydi. Sotib olishdan oldin mavjud kompyuterda kichik modelni sinab ko‘ring.

## Sifatda nimani yo‘qotasiz

Lokal model bilan ishlaganda kutishlarni to‘g‘ri qo‘ying:

- **Til.** Kichik modellar o‘zbek tilida grammatik xato qiladi, rus tilida yaxshiroq, ingliz tilida eng yaxshi. Mijozga ketadigan matn uchun buni alohida sinang.
- **Murakkab mantiq.** Ko‘p bosqichli tahlil, uzun shartnomani to‘liq tushunish — katta bulutli modellar odatda kuchliroq.
- **Faktlar.** Har qanday model fakt «to‘qib» chiqarishi mumkin; kichik modellarda bu ko‘proq uchraydi. Javobni o‘z hujjatlaringizga tayantiring.
- **Yangilanish.** Bulut xizmati o‘z-o‘zidan yangilanadi; lokal modelni yangilash — sizning ishingiz.

Amaliy yo‘l: o‘z vazifalaringizdan 20–30 ta haqiqiy misol yig‘ing (anonim) va lokal hamda bulutli modelga bir xil berib solishtiring. Bu «umumiy reytinglar»dan ko‘ra ancha foydali. Bulutli modellarni solishtirish — [ChatGPT yoki Gemini](/blog/chatgpt-yoki-gemini/).

## Xarajatlar: hisob-kitob misoli

Shartli misol: 40 xodimli kompaniya. Vazifa — ichki hujjatlar bo‘yicha savol-javob va mijoz murojaatlarini tasniflash. Ma’lumot maxfiy.

| Variant | Boshlang‘ich xarajat | Oylik xarajat | Izoh |
|---|---|---|---|
| Bulut biznes tarifi, 40 o‘rin × $25 | 0 | $1 000 | Kuchli sifat, ma’lumot provayderga ketadi |
| Lokal server, o‘rta model | $5 000 | $150 (elektr, xizmat) + IT vaqti | Ma’lumot ichkarida, sifat pastroq |
| Gibrid: lokal + kerakli joyda API | $5 000 | $150 + $200 API | Maxfiy — lokal, murakkab — bulut |

Shartli misol bo‘yicha lokal server taxminan 6 oyda bulut obunasi narxiga tenglashadi. Lekin hisobga kirmagan xarajat bor: IT mutaxassisining vaqti. Agar unga oyiga 20 soat ketsa va soati $15 bo‘lsa, yana $300. Shunda qoplanish muddati 8–9 oyga cho‘ziladi. Xulosa: lokal model 1–2 oyda arzon bo‘lmaydi — u maxfiylik talabi qat’iy va hajm katta bo‘lganda o‘zini oqlaydi.

## Xavfsizlik: lokal — avtomatik xavfsiz degani emas

- **Kirish huquqi.** Serverga kim ulanadi, kim qaysi hujjatlarni ko‘radi — rollar bilan cheklang.
- **Jurnal.** Kim nima so‘raganini yozib boring, lekin jurnalning o‘zi ham maxfiy ma’lumot.
- **Manba.** Modellarni faqat ishlab chiquvchining rasmiy sahifasi yoki ishonchli katalogdan yuklang.
- **Yangilanishlar.** Dastur va operatsion tizimni yangilab turing.
- **Zaxira.** Sozlamalar va ichki bilimlar bazasining nusxasi bo‘lsin.

## Joriy etish tartibi

- **1-qadam.** Bitta vazifa va o‘lchov tanlang: masalan, «murojaatlarni 5 toifaga ajratish, aniqlik 90% dan yuqori».
- **2-qadam.** Mavjud kompyuterda 7–8 mlrd parametrli modelni sinang.
- **3-qadam.** 30 ta haqiqiy misolda bulutli model bilan solishtiring.
- **4-qadam.** Natija yetarli bo‘lsa, server sotib olish va xavfsizlik qoidalarini rejalashtiring.
- **5-qadam.** Bir oy ishlating, aniqlik va xodimlar foydalanishini o‘lchang.

Model faqat javob bermasdan, o‘zi harakat qilishi kerak bo‘lsa (CRM’ga yozish, xabar yuborish), bu allaqachon agent — [AI-agent nima](/blog/ai-agent-nima/). Google modellari bilan tajriba uchun — [Google AI Studio](/blog/google-ai-studio/).

## Model o‘z hujjatlaringizni qanday «biladi»

Lokal model sizning narxlaringiz, reglamentlaringiz va shartnomalaringizni o‘z-o‘zidan bilmaydi. Uni qayta o‘qitish qimmat va murakkab, shuning uchun biznesda odatda boshqa usul qo‘llanadi: hujjatlar bo‘laklarga bo‘linadi, savol kelganda tizim eng mos 3–5 bo‘lakni topadi va ularni savol bilan birga modelga beradi. Model javobni shu matnlarga tayanib yozadi.

Bu usulning uchta afzalligi bor. Birinchidan, hujjat yangilansa, modelni emas, faqat bazani yangilaysiz. Ikkinchidan, javob ostida manba ko‘rsatiladi va xodim uni tekshira oladi. Uchinchidan, kichik model ham o‘z hujjatlaringiz bo‘yicha ancha aniq javob beradi.

Sifat esa hujjatlarning tartibiga bog‘liq. Bir mavzuda ikki xil eskirgan reglament bo‘lsa, model ikkalasidan ham iqtibos keltiradi. Ishga tushirishdan oldin bazani tozalang: eskirgan fayllarni olib tashlang, har bir hujjatga sana va mas’ul shaxsni yozing.

## Savol-javob

### Lokal model bepulmi?

Model fayli ko‘pincha bepul yuklanadi, lekin kompyuter, elektr va IT mutaxassisi vaqti pullik. Bundan tashqari, litsenziya tijoriy foydalanishga ruxsat berishini tekshiring.

### Oddiy ofis kompyuterida ishlaydimi?

Kichik model (3–8 mlrd parametr, 4 bit) 16 GB xotirali kompyuterda ishlaydi, lekin sekinroq. Bitta xodimning shaxsiy tajribasi uchun yetadi, butun jamoa uchun alohida server kerak.

### Lokal model o‘zbek tilini biladimi?

Ko‘p ochiq modellar o‘zbek tilida tushunadi, lekin yozishda xato qiladi. Mijozga ketadigan matnni har doim inson tekshirsin yoki bunday vazifa uchun kuchliroq modeldan foydalaning.

### Qaysi biri xavfsizroq: lokal yoki bulut biznes tarifi?

Lokal modelda ma’lumot tashqariga chiqmaydi, lekin himoyani o‘zingiz tashkil qilasiz. Bulut biznes tarifida provayder himoya qiladi, lekin ma’lumot unga uzatiladi. Tanlov — ma’lumot turi va jamoangiz imkoniyatiga bog‘liq.

## Xulosa

Lokal AI modeli maxfiy ma’lumot, yopiq tarmoq va ko‘p oddiy so‘rovlar bo‘lganda foydali. Murakkab vazifalar va sifatli matn uchun bulutli modellar odatda kuchliroq, shuning uchun ko‘p bizneslarga gibrid yo‘l to‘g‘ri keladi. AI va reklamani birga qanday ishlatish mumkinligini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [AI va qonun: tadbirkor bilishi kerak bo‘lgan qoidalar](/blog/ai-va-qonun/)
- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
