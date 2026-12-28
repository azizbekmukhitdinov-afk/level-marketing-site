---
title: O‘zbek tilida ovozli robot sotuvlarga yaraydimi: sinov
description: O‘zbek tilida ovozli robot sotuvlarga yaraydimi: platformalarning til qo‘llovi, aniqlik ko‘rsatkichi, sinov ssenariysi va qaysi vazifaga mos kelishi.
date: 2026-12-27
slug: ozbek-tilida-ovozli-robot-sotuvlarga-yaraydimi
type: article
tags: ovozli robot, o‘zbek tili, sotuv, AI
key: ozbek-tilida-ovozli-robot-sotuvlarga-yaraydimi
rubric: biznes
cohort: biz3
---

O‘zbek tilida ovozli robot sotuvlarga yaraydimi — oddiy va takroriy suhbatlarda sinab ko‘rishga arziydi, murakkab savdoda hali odam nazorati kerak. Yirik xizmatlar uz-UZ tilini qo‘llaydi, ammo sifat shevaga, shovqinga va aralash o‘zbek-rus nutqiga bog‘liq, shuning uchun qarorni o‘z qo‘ng‘iroqlaringizda sinov qiladi.

## Qaysi xizmatlar o‘zbek tilini qo‘llaydi

Rasmiy hujjatlarda quyidagilar ko‘rsatilgan (2026-yil dekabr holatiga):

| Xizmat | Nutqni tanish | Ovoz (matndan nutq) |
|---|---|---|
| Microsoft Azure Speech | uz-UZ bor | Madina va Sardor ovozlari |
| Google Cloud Speech-to-Text | uz-UZ bor | bu yerda tekshirilmagan |
| ElevenLabs | o‘zbek tili bor | o‘zbek tili bor |

Manbalar: [Azure til qo‘llovi](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support), [Google Cloud tillar ro‘yxati](https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages), [ElevenLabs transkripsiya hujjati](https://elevenlabs.io/docs/overview/capabilities/speech-to-text). Til ro‘yxatda borligi suhbat robotida sifatli ishlashini bildirmaydi: platforma sozlamasida aynan o‘zbek tili tanlanishini sinov hisobida tekshiring.

## Aniqlik haqida nimani bilish kerak

ElevenLabs hujjatida o‘zbek tili «Good» guruhiga kiritilgan, ya’ni so‘z xatosi ko‘rsatkichi (WER) 10 % dan yuqori, 20 % gacha. Bu taxminan har 100 so‘zdan 10–20 tasi noto‘g‘ri bo‘lishi mumkin degani va bu ko‘rsatkich transkripsiya modeli (Scribe v2) uchun berilgan, ovozli agent uchun alohida kafolat emas. Telefon tarmog‘i, ko‘cha shovqini va tez gapirish natijani yomonlashtirishi mumkin. Sotuvda eng xavflisi — raqam, manzil va tovar nomidagi xato. Shuning uchun robot muhim ma’lumotni takrorlab tasdiqlashi kerak: «Demak, Chilonzor tumani, ertaga soat o‘n birda, to‘g‘rimi?»

## Qaysi vazifaga mos, qaysi biriga yo‘q

| Vazifa | Robotga berish | Sabab |
|---|---|---|
| Ish vaqti, manzil, narx oralig‘i | ha, sinov bilan | javob qisqa va o‘zgarmas |
| Yozilish, qayta qo‘ng‘iroq so‘rovi | ha, tasdiq bilan | tuzilgan savollar |
| Buyurtma holati | tizimga ulangan bo‘lsa | ma’lumot aniq bo‘lishi kerak |
| Narx bo‘yicha e’tiroz | yo‘q, odamga | ohang va moslashuv kerak |
| Shikoyat | yo‘q, odamga | mijoz eshitilishini istaydi |

Robot doim «operatorga ulang» so‘rovini tushunishi va odamga o‘tkazishi shart.

## Level Marketing tajribasi: avval skript, keyin robot

Level Marketing — Toshkentda 3 yildan beri ishlayotgan marketing agentligi, 200 dan ortiq loyiha yuritganmiz. CRM tizimimizdagi sun’iy intellekt yordamchisi sotuv qo‘ng‘iroqlari sifatini tekshiradi va e’tiborsiz qolgan lidlarni eslatadi. Ta’lim yo‘nalishida reklama kabinetlarimiz bo‘yicha o‘rtacha lid 1,59 dollar, Toshkentda 1,27 dollar, viloyatlarda 2,13 dollar: har bir javobsiz yoki chalkash suhbat shu pulni isrof qiladi. Shuning uchun maslahatimiz — robotdan oldin yaxshi ishlayotgan operator suhbatlarini yozib oling, savol va javoblarni skriptga aylantiring va robotni faqat shu skript doirasida sinang. Reklama va qo‘ng‘iroqni qayta ishlashni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Sinov natijasini sotuvchilar bilan birga tinglang: ular mijozning ohangidagi norozilikni jadvaldan ko‘ra tezroq sezadi.

Muhim joylarni yozib oling va skriptga darhol kiriting, keyin o‘sha qo‘ng‘iroqlarni qayta sinang.

## Sinov ssenariysi

Har bir nomzod platformaga bir xil 30 ta qo‘ng‘iroq bering. Ularni turli odamlar aytsin: tez gapiradigan, sheva bilan, ruscha so‘z aralashtiradigan va shovqinli joydan. Masalan: «Assalomu alaykum, kursingiz qancha turadi, Sergelida filial bormi?» yoki «Zakaz kechikyapti, operator bering». Baholash varaqasi:

- ismi, raqami, manzili to‘g‘ri yozildimi;
- javob faktga mos keldimi;
- bilmaganida o‘ylab topmadimi;
- odamga o‘tkazdimi;
- mijoz gapini bo‘lmadimi, pauza uzaymadimi.

Shartli misol: 30 qo‘ng‘iroqdan 24 tasida barcha ma’lumot to‘g‘ri bo‘lsa, muvaffaqiyat 24 ÷ 30 × 100 = 80 %. Qolgan 6 tasining sababini yozing va chegarani oldindan belgilang.

## Ogohlantirish va ma’lumotlar

Qo‘ng‘iroq boshida mijozga robot bilan gaplashayotganini va suhbat yozilishini ayting. Yozuvlarni saqlash joyi va muddatini yurist bilan tekshiring, keraksiz ma’lumotni yig‘mang. Sotuvdagi qisqa xabarlar uchun [Sotuvda ovozli xabarlar: qachon yordam beradi, qachon xalaqit](/blog/sotuvda-ovozli-xabarlar/) maqolasi, skript tayyorlash uchun [AI bilan sotuv skripti va e’tirozlarga javob](/blog/ai-bilan-sotuv-skripti/) yordam beradi.

## Robot uchun bilim bazasini tayyorlash

Robot faqat siz bergan ma’lumotni to‘g‘ri aytadi. Bazani qisqa, takrorlanmaydigan bandlar bilan tuzing: ish vaqti, filiallar, narx oralig‘i, to‘lov usullari, yetkazib berish, qaytarish. Har bir bandga yangilangan sana va mas’ul shaxsni yozing. O‘zbekcha va ruscha javoblarni alohida tayyorlang: so‘zma-so‘z tarjima qilingan jumla telefonda g‘alati eshitiladi.

| Savol | To‘g‘ri javob namunasi | Robot aytmasligi kerak |
|---|---|---|
| Narxi qancha? | «Kurs oyiga … so‘mdan, aniq summa guruhga bog‘liq» | o‘ylab topilgan chegirma |
| Qachon boshlanadi? | jadvaldagi sana | taxminiy va’da |
| Menejer bilan gaplashsam? | «Hozir ulayman» yoki qayta qo‘ng‘iroq vaqti | suhbatni cho‘zish |

Atoqli nomlar, mahalla va mahsulot nomlarining talaffuzini alohida eshitib chiqing; kerak bo‘lsa platformadagi talaffuz lug‘atiga kiriting.

## Ishga tushirgandan keyingi nazorat

Birinchi oyda har kuni kamida bir necha suhbatni tinglang. Uchta raqamni yuriting: robot o‘zi yakunlagan ulush, odamga o‘tkazish ulushi va mijoz go‘shakni qo‘yganlar ulushi. Uchinchisi oshsa, sabab ko‘pincha uzun salomlashish, noto‘g‘ri tushunish yoki aylanib qolgan savol bo‘ladi. O‘zgarishlarni bittadan kiriting va sanasini yozing, shunda qaysi tuzatish yordam berganini bilasiz.

Agar sotuv hajmi kichik bo‘lsa, robot o‘rniga javobsiz qo‘ng‘iroqlarga avtomatik SMS yoki Telegram xabar yuborishdan boshlash ham arzonroq yechim bo‘lishi mumkin.

## Qaror qabul qilish mezoni

Sinovdan oldin o‘tish chegarasini yozib qo‘ying, masalan «ism va raqam 30 tadan kamida 27 tasida to‘g‘ri». Chegara bajarilmasa, robotni faqat salomlashish va qayta qo‘ng‘iroq so‘rovini qabul qilish bilan cheklang.

Platforma yoki skript yangilanganda sinovni takrorlang: sifat o‘zgarishi mumkin va kechagi natija bugungisini kafolatlamaydi. Sotuvchilardan ham eng ko‘p beriladigan savollarni so‘rab, sinovga qo‘shing.

## Savol-javob

### Ruscha va o‘zbekcha aralash nutqni tushunadimi?
Ba’zan tushunadi, ba’zan yo‘q. Sinov qo‘ng‘iroqlariga aralash gaplarni albatta qo‘shing.

### Robot ovozi tabiiy eshitiladimi?
Ovozlar yaxshilangan, ammo atoqli nom va raqamlar talaffuzini tekshiring.

### Sovuq qo‘ng‘iroq uchun ishlatsa bo‘ladimi?
Avval mijozning roziligi va qonun talablarini yurist bilan aniqlang. Kirayotgan qo‘ng‘iroqlardan boshlash xavfsizroq.

## Xulosa

Robot o‘zbek tilida oddiy vazifalarni olishi mumkin, lekin o‘lchovsiz ishonmang. O‘ttizta sinov qo‘ng‘irog‘i har qanday reklama va’dasidan ko‘proq ma’lumot beradi.

## Shu mavzuda yana

- [AI bilan sotuv skripti va e’tirozlarga javob](/blog/ai-bilan-sotuv-skripti/)
- [Sotuvda ovozli xabarlar: qachon yordam beradi, qachon xalaqit](/blog/sotuvda-ovozli-xabarlar/)
- [Ovozli assistent nima: ishlashi va biznesda foydasi](/blog/ovozli-assistent-nima/)
