---
title: Twilio nima va qanday ishlatiladi: SMS va API
description: Twilio nima va qanday ishlatiladi: SMS, qo‘ng‘iroq va WhatsApp API, sinov akkaunti, O‘zbekistonga SMS narxi va sender ID talabi.
date: 2026-12-26
slug: twilio-nima-va-qanday-ishlatiladi
type: article
tags: Twilio, SMS, API, integratsiya
key: twilio-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Twilio — bu dasturchilar uchun aloqa platformasi: bitta API orqali SMS, ovozli qo‘ng‘iroq, WhatsApp va email xabarlarini sayt, ilova yoki CRM’dan yuborish mumkin. U tayyor marketing kabineti emas, shuning uchun integratsiya qiladigan odam kerak.

## Twilio nima uchun kerak

Buyurtma tasdiqlanishi, tashrif eslatmasi, kirish kodi va mijoz bilan qo‘ng‘iroqni avtomatlashtirish uchun. Xalqaro auditoriyaga xabar yuborishda ko‘p davlat bitta API bilan qamraladi.

## Twilio mahsulot turlari

| Mahsulot | Vazifasi | Misol |
|---|---|---|
| SMS / Messaging | matnli xabar | buyurtma holati |
| Voice | qo‘ng‘iroq | avtomatik eslatma |
| WhatsApp | messenjer orqali xabar | xalqaro mijoz |
| Email | pochta yuborish | chek va xat |

## Sinov akkaunti

[Twilio hujjatiga](https://www.twilio.com/docs/usage/tutorials/how-to-use-your-free-trial-account) ko‘ra, sinov kartasiz ochiladi va 30 kun amal qiladi; mahsulot bo‘yicha bepul birliklar beriladi — jumladan 100 SMS, 100 WhatsApp xabar, 3 000 email va 75 daqiqa ovoz. Sinovdagi cheklovlar va qo‘llanadigan davlatlarni hujjatdan tekshiring.

## Twilio’dan O‘zbekistonga SMS qancha turadi

[Narx sahifasida](https://www.twilio.com/en-us/sms/pricing/uz) 2026-yil noyabr holatiga O‘zbekistonga chiquvchi SMS bir segment uchun 0,4571 dollar ko‘rsatilgan. Narx o‘zgarishi va operator to‘lovlari qo‘shilishi mumkin.

**Segment qoidasi muhim.** Lotin alifbosidagi standart kodlashda bir SMS 160 belgigacha, lekin o‘zbekcha «o‘», «g‘» harflaridagi ‘ belgisi standart jadvalga kirmaydi: bunda butun xabar Unicode bo‘lib, segment 70 belgiga tushadi. Kirill matnda ham shunday.

Misol (shartli): 1 000 mijozga 2 segmentli xabar = 2 000 segment × 0,4571 = taxminan 914 dollar. Matnni qisqartirib yoki oddiy apostrof (') bilan yozib bitta segmentga sig‘dirsangiz, xarajat ikki barobar kamayadi.

## O‘zbekiston uchun talablar

[Twilio O‘zbekiston yo‘riqnomasida](https://www.twilio.com/en-us/guidelines/uz/sms) yozilgan:

- Ucell tarmog‘ida ro‘yxatdan o‘tgan sender ID shart, 2026-yil 3-avgustdan ro‘yxatsiz xabarlar bloklanadi;
- ikki tomonlama SMS qo‘llanmaydi;
- oldindan rozilik olish, kunduzi yuborish va rad etish imkonini berish tavsiya qilinadi.

Mahalliy tartib uchun yurist bilan tekshiring va [SMS marketing rozilik qoidalari](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) bilan tanishing.

## Level Marketing tajribasi: xabar javob o‘rnini bosmaydi

Level Marketing — Toshkentdagi marketing agentligi; jamoamizda 25 dan ortiq mutaxassis bor va lidga 30 daqiqa ichida javob berishni o‘zimizga qoida qilganmiz. Avtomatik SMS arizani qabul qilganingizni bildiradi, ammo sotuv odamning javobida hal bo‘ladi.

Maslahatimiz: reklamadan kelgan lidga bitta qisqa tasdiq yuboring va menejerga vazifa oching. CRM’imizda qo‘ng‘iroqsiz qolgan lidlarni eslatadigan sun’iy intellekt yordamchisi bor — xuddi shu mantiqni har qanday tizimda tashkil etish mumkin. Kabinetlarimiz bo‘yicha klinikalarda o‘rtacha lid 0,49 dollar; arzon lid ham javobsiz qolsa, behuda. Ariza va eslatma yo‘lini tekshirish uchun [bepul auditga yoziling](/ariza/). Bir oydan keyin yuborilgan xabarlar sonini javob bergan mijozlar soni bilan solishtirib, matn va vaqtni tuzating. Natijani oyda bir marta ko‘rib chiqing.

## Qanday ulanadi

1. Akkaunt ochib, telefon va emailni tasdiqlang.
2. Konsolda kalitlarni oling va ularni serverda saqlang.
3. Test raqamiga xabar yuboring.
4. Sender ID ro‘yxatdan o‘tkazing.
5. Rozilik oling va rad etish yo‘lini (havola yoki telefon raqami) qo‘shing: ikki tomonlama SMS qo‘llanmagani uchun STOP javobi kelmaydi.
6. Yetkazilish holatini (delivered/failed) kuzating.

Kodga oid tushuncha uchun [API nima](/blog/api-nima/) maqolasini o‘qing.

## Xarajatni kamaytirish

- Faqat zarur xabarni yuboring.
- Matnni bir segmentga sig‘diring.
- Havolani qisqartiring.
- Takroriy yuborishni bloklang.
- Arzonroq kanal bo‘lsa (Telegram bot) uni taklif qiling.

## Muqobillar

Faqat O‘zbekiston ichida SMS yuborsangiz, mahalliy SMS provayderlari tarifi va sender ID tartibini solishtiring — ko‘pincha qulayroq bo‘ladi. Mijozlar Telegram’da bo‘lsa, bot orqali eslatma bepulroq variant. Xalqaro qamrov kerak bo‘lsa, Twilio kabi platforma o‘rinli.

## Xabar shablonlari

Qisqa va aniq matn xarajat va shikoyatni kamaytiradi:

> **Buyurtma:** [Do‘kon]: №123 buyurtma qabul qilindi. Summa 250 000 so‘m.
> **Eslatma:** [Klinika]: ertaga 10:00 da qabul. Bekor qilish: [raqam].
> **Tasdiq:** Arizangiz qabul qilindi. 30 daqiqada qo‘ng‘iroq qilamiz.

Matnni yuborishdan oldin belgilar sonini sanang: ‘ belgisi, emoji yoki kirill harfi bo‘lsa, segment 70 belgiga tushadi.

## Segment xarajatini hisoblash

| Matn uzunligi | Kodlash | Segmentlar |
|---|---|---|
| 140 belgi | standart lotin | 1 |
| 140 belgi | Unicode (‘ yoki kirill) | 3 |
| 200 belgi | standart lotin | 2 |

Ulangan uzun xabarda har qismning bir qismi xizmat ma’lumotiga ketadi (standartda 153, Unicode’da 67 belgi), shuning uchun chegara atrofida yozmang. 1 000 qabul qiluvchi va 3 segment — taxminan 1 371 dollar, 1 segment — 457 dollar.

## Xatolarni kuzatish

Yuborilmagan xabarlarni konsoldagi statuslardan ko‘ring: noto‘g‘ri raqam, operator filtri yoki sender ID ro‘yxati sababli rad etilishi mumkin. Hech qachon muhim xabarni bitta kanalga bog‘lab qo‘ymang: yetmasa, menejer qo‘ng‘iroq qilishi kerak. Kalitlar kodga tushib qolsa, darhol yangisini yarating.

## Toshkentdagi klinika uchun misol (shartli)

Klinikada kuniga 40 ta yozilish bo‘ladi va bemorlarning bir qismi kelmay qoladi. Tizim qabuldan bir kun oldin eslatma yuboradi: matn 1 segmentga sig‘sa, oyiga 1 000 xabar taxminan 457 dollar turadi. Shu pulni bot orqali eslatma, qo‘ng‘iroq qiluvchi administrator vaqti yoki mahalliy SMS tarifi bilan solishtiring. Kelmay qolishlar soni kamayganini o‘z jurnalingizdan o‘lchang va faqat shunda kanalni kengaytiring.

## Rozilik va ma’lumot bilan ishlash tartibi

Telefon raqamini qanday olganingizni yozib boring: forma belgisi, sana, matn. Reklama xabarlarini xizmat xabarlaridan ajrating va faqat rozilik berganlarga yuboring. Har reklama xabarida to‘xtatish usulini ko‘rsating. «To‘xtatish» deganlarni bazadan darhol belgilang. Xabar tanasiga tibbiy tashxis, karta raqami yoki parol yozmang.

Shablonlarni yilda bir necha marta qayta ko‘rib chiqing.

## Savol-javob

### Twilio bepulmi?

30 kunlik sinovdan keyin foydalanganingizga qarab to‘laysiz.

### Dasturchi kerakmi?

API bilan ishlash uchun ha; oddiy test konsoldan qilinadi.

### O‘zbekistonga SMS boradimi?

Narx va yo‘riqnoma sahifalari bor, ammo Ucell uchun sender ID ro‘yxati shart.

### WhatsApp’ni ham ulasa bo‘ladimi?

Ha, lekin Meta qoidalari va shablon tasdig‘i talab qilinadi.

## Xulosa

Twilio xalqaro xabarlar va moslashuvchan integratsiya uchun kuchli, lekin O‘zbekistonga SMS qimmat tushishi mumkin — avval hisoblang va mahalliy variantni solishtiring. Arizalar javobsiz qolsa, [bepul audit](/ariza/) yordam beradi.

## Shu mavzuda yana

- [API nima: oddiy misollar bilan biznes uchun tushuntirish](/blog/api-nima/)
- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
- [Power Automate nima va qanday ishlatiladi: flow yaratish](/blog/power-automate-nima-va-qanday-ishlatiladi/)
