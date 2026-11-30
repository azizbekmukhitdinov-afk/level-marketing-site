---
title: Telegram orqali xodim qidirish: vakansiya, bot va bir xodim narxi
description: Telegram’da xodim topish: vakansiya kanallari, saralash savollari bilan nomzod boti, ish beruvchi brendi postlari va bitta xodimni yollash narxini hisoblash.
date: 2026-12-01
slug: telegram-hr-xodim-qidirish
type: article
tags: Telegram, HR, xodim qidirish, vakansiya, ish beruvchi brendi
key: telegram-hr-xodim-qidirish
rubric: biznes
---

O‘zbekistonda kassir, sotuvchi, kuryer yoki sotuv menejeri qidirayotgan ko‘p biznes birinchi navbatda Telegram’ga vakansiya joylaydi. Muammo shundaki, post 200 ta xabar olib keladi, ulardan yarmi «ish haqi qancha?» degan savol, HR esa kun bo‘yi bir xil javob yozadi. Telegram’da yollash tizimga aylansa — aniq post, saralash boti va o‘lchanadigan voronka — kamroq vaqtga ko‘proq mos nomzod olasiz. Quyida shu tizimni qadamma-qadam quramiz.

## Nomzodlar qayerdan keladi

Telegram’da nomzod oqimining to‘rtta asosiy manbasi bor. Ularning har biri turli lavozimga mos keladi.

| Manba | Narx | Tezlik | Qaysi lavozimga |
|---|---|---|---|
| Vakansiya kanallari (shahar, soha bo‘yicha) | Pullik post | 1–3 kun | Ommaviy: sotuvchi, kassir, kuryer |
| O‘z kanalingiz va mijozlar | Bepul | Sekin | Brendni yaxshi biladigan xodim |
| Xodimlar tavsiyasi (havola orqali) | Bonus | O‘rtacha | Menejer, mutaxassis |
| Soha guruhlari va hamjamiyatlar | Ko‘pincha bepul | O‘rtacha | Dasturchi, dizayner, buxgalter |

Xodimlar tavsiyasi ko‘pincha e’tiborsiz qoladi. Har bir xodimga botga shaxsiy havola bering va aniq bonus e’lon qiling: masalan, yangi xodim sinov muddatidan o‘tgandan keyin to‘lov. Shunda xodim faqat o‘zi javob bera oladigan odamni tavsiya qiladi, siz esa kimning havolasi ishda qoladigan odamlarni olib kelishini ko‘rasiz. Bonus shartini oldindan yozib qo‘ying, keyin bahs bo‘lmasin.

Vakansiya kanalida post sotib olishdan oldin uni oddiy reklama kanali kabi tekshiring: real ko‘rishlar, oldingi vakansiyalar formati, izohlar. Qanday tekshirish va o‘lchash — [Telegram kanallarda reklama](/blog/telegram-kanallarda-reklama/).

## Vakansiya posti: nimani yozish kerak

Telegram’da odam postni 5–10 soniyada ko‘radi. Shu vaqtda u uchta savolga javob olishi kerak: qancha to‘lashadi, qayerda va qaysi jadvalda, keyin nima qilish kerak.

Post tuzilmasi:

- **Lavozim va joy**: «Sotuvchi-konsultant, Chilonzor, mebel do‘koni».
- **Ish haqi oralig‘i**: «4–7 mln so‘m: oklad + savdodan foiz». Oraliq ko‘rsatilmasa, eng ko‘p savol aynan shu bo‘ladi va kuchli nomzodlar o‘tib ketadi.
- **Jadval**: «6/1, 9:00–19:00».
- **3–4 ta vazifa**: konkret, umumiy so‘zlarsiz.
- **Talablar**: faqat haqiqatan majburiylari. 10 ta talab yozilsa, mos odamlar ham o‘zini «yetarli emas» deb hisoblaydi.
- **Bitta harakat**: «Ariza — botda, 3 daqiqa» va bot havolasi.

Izohga «+» yozishni yoki shaxsiy xabarga «ish» deb yozishni so‘ramang: bu nomzodlarni tartibsiz chatlarga tarqatadi va hech narsani o‘lchab bo‘lmaydi.

## Nomzod boti: saralash savollari

Bot — vakansiya va HR o‘rtasidagi filtr. U har bir nomzoddan bir xil ma’lumotni bir xil tartibda oladi va HR faqat saralangan anketalarni ko‘radi. Botni qanday yaratish — [Telegram bot yaratish](/blog/telegram-bot-yaratish/), arizalarni yig‘ish mantiqi — [Telegram bot orqali arizalar](/blog/telegram-bot-orqali-arizalar/).

Savollarni ikki turga bo‘ling: **to‘xtatuvchi** (javob mos kelmasa, nomzod rad etiladi) va **baholovchi** (ball beradi).

| Savol | Turi | Qoida |
|---|---|---|
| Ish jadvali 6/1 sizga mosmi? | To‘xtatuvchi | «Yo‘q» bo‘lsa — muloyim rad javobi |
| Qaysi tumanda yashaysiz? | Baholovchi | Yaqin tuman — +2 ball |
| Sotuvda tajribangiz necha yil? | Baholovchi | 1 yildan ko‘p — +2 ball |
| Kutilayotgan ish haqi? | Baholovchi | Oraliqda bo‘lsa — +1 ball |
| 30 soniyalik ovozli xabar: o‘zingiz haqingizda | Baholovchi | Nutq va muloqot ohangi |
| Rezyume (ixtiyoriy) | Ma’lumot | Fayl yoki havola |

Ovozli xabar sotuvchi va operator uchun eng foydali savol: 30 soniyada nutq, xushmuomalalik va til darajasi eshitiladi. Rezyume faylini bot orqali qabul qilish mumkin, lekin Bot API orqali bot yuklab oladigan fayl hajmi 20 MB bilan cheklangan ([Bot API hujjati](https://core.telegram.org/bots/api#getfile)) — nomzodga PDF yuborishni so‘rang.

Bot oxirida nomzodga keyingi qadamni aniq yozadi: «Anketangiz qabul qilindi. 2 ish kuni ichida javob beramiz». Va bu va’dani bajaring: yollashda ham, sotuvdagi kabi, [javob tezligi](/blog/arizaga-javob-tezligi/) natijani belgilaydi — yaxshi nomzod bir haftada boshqa joyga ishga kiradi.

### Shaxsiy ma’lumotlar

Anketa — shaxsiy ma’lumot. O‘zbekistonda «Shaxsga doir ma’lumotlar to‘g‘risida»gi qonun amal qiladi ([lex.uz](https://lex.uz/docs/4396419)). Botda ma’lumotlarni qayta ishlashga rozilik so‘raydigan bosqich qo‘ying, anketalarga kirishni cheklang va saqlash muddati hamda joriy talablarni yurist bilan tekshiring.

## Ish beruvchi brendi postlari

Nomzod ham mijoz kabi tanlaydi: «U yerda ishlash qanday?» degan savolga javob qidiradi. Kanalingizda oyiga 2–4 ta xodimlar haqidagi post bu savolga javob beradi:

- yangi xodimning birinchi haftasi — kim o‘rgatdi, nima qiyin bo‘ldi;
- lavozimda o‘sish yo‘li: kassirdan smena boshlig‘igacha;
- ish haqi qanday hisoblanadi — umumiy formula, shaxsiy summalarsiz;
- jamoa bilan qisqa video: real odamlar, real ish joyi.

Bunday kontent mijozlar ishonchini ham oshiradi — batafsil [jamoa kontenti](/blog/jamoa-kontenti/) maqolasida. Xodimni postga chiqarishdan oldin uning roziligini oling.

## Misol: bitta xodimni yollash narxi

Shartli misol. Toshkentdagi maishiy texnika do‘koni 3 ta sotuvchi qidiradi. 2 ta vakansiya kanalida post oladi va o‘z kanalida vakansiya joylaydi.

| Voronka bosqichi | Soni | Konversiya |
|---|---|---|
| Botni boshlaganlar | 180 | — |
| Anketani to‘ldirganlar | 110 | 61% |
| To‘xtatuvchi savoldan o‘tganlar | 70 | 64% |
| Suhbatga taklif qilinganlar (yuqori ball) | 25 | 36% |
| Suhbatga kelganlar | 17 | 68% |
| Taklif olganlar | 5 | 29% |
| Ishga chiqqanlar | 4 | 80% |
| Sinov muddatidan o‘tganlar | 3 | 75% |

Xarajatlar: 2 ta post — 1,6 mln so‘m; HR vaqti — 25 soat, soatiga 40 ming so‘m deb olsak, 1 mln so‘m. Jami 2,6 mln so‘m.

- **Ishga chiqqan xodim narxi**: 2,6 mln / 4 = 650 ming so‘m.
- **Sinovdan o‘tgan xodim narxi**: 2,6 mln / 3 ≈ 867 ming so‘m.

Ikkinchi ko‘rsatkich muhimroq: ishga chiqib, 2 haftada ketgan xodim yollash xarajatini va o‘qitish vaqtini yo‘qqa chiqaradi. Har manba bo‘yicha alohida bot havolasi ([start parametri](https://core.telegram.org/bots/features#deep-linking) bilan) bersangiz, qaysi kanal sinovdan o‘tadigan xodim berishini ko‘rasiz. Bu xuddi marketingdagi mijoz jalb qilish narxi kabi hisoblanadi.

## Qadamma-qadam reja

1. Lavozim profilini yozing: vazifalar, ish haqi oralig‘i, 2–3 ta majburiy talab.
2. Botni sozlang: to‘xtatuvchi savollar, ballar, ovozli xabar, rozilik.
3. Har bir manba uchun alohida bot havolasini yarating.
4. Vakansiya kanallarini tekshiring va 1–2 tasida sinov posti oling.
5. Anketalarni har kuni ko‘rib chiqing, 2 ish kuni ichida javob bering.
6. Suhbatlarni bloklab o‘tkazing: masalan, seshanba va payshanba 15:00–18:00.
7. Oy oxirida voronka jadvalini to‘ldiring va eng arzon «sinovdan o‘tgan xodim» manbasiga byudjet qo‘shing.

Nomzodlar ko‘p bo‘lsa, ularni CRM yoki oddiy jadvalda bosqichlar bo‘yicha yuriting — tizim tanlash haqida [CRM tanlash](/blog/crm-tanlash/).

## Keng tarqalgan xatolar

- **Ish haqini yashirish.** Eng ko‘p savol va eng ko‘p vaqt yo‘qotish shu yerda.
- **«Shaxsiyga yozing».** HR telefoni chatlarga to‘ladi, nomzodlar yo‘qoladi, statistika yo‘q.
- **Javobsiz qoldirish.** Rad javobi ham javob. Javob olmagan nomzod do‘stlariga ham shuni aytadi.
- **Faqat arzon postga qarash.** Bir postdan 100 ta anketa, lekin bitta ham sinovdan o‘tmagan xodim — bu qimmat manba.
- **Botda 15 ta savol.** Har ortiqcha savol anketani tashlab ketishni oshiradi. 5–7 ta yetarli, qolganini suhbatda so‘rang.
- **Bir lavozimga hamma kanalda post.** Avval 1–2 kanalda sinab ko‘ring, keyin kengaytiring.

Ko‘p lavozimni doimiy yopish kerak bo‘lsa, ixtisoslashgan tashkilotlar ham bor — ularning marketingi haqida [kadrlar agentligi marketingi](/blog/hr-agentlik-marketing/) maqolasida yozganmiz.

## Savol-javob

### Botsiz, faqat Google Forma bilan bo‘lmaydimi?

Bo‘ladi, lekin Telegram’dan chiqib forma ochish qo‘shimcha qadam, va nomzodga keyinroq yozish qiyinroq. Bot nomzodni Telegram ichida ushlab qoladi va unga keyingi xabarni shu yerda yuborish mumkin.

### Vakansiya kanalidagi postga qancha to‘lash normal?

Bitta to‘g‘ri raqam yo‘q. Postni narxi bo‘yicha emas, «sinovdan o‘tgan xodim narxi» bo‘yicha baholang: arzon post qimmatga tushishi mumkin.

### Ish haqini aniq raqam bilan yozish kerakmi?

Oraliq yetarli: «4–7 mln so‘m». U nomzodlarni o‘zi saralaydi va «qancha?» degan savollarni kamaytiradi.

### Rad javobini qanday yozish kerak?

Qisqa va hurmat bilan: rahmat, qaror, anketani kelajakdagi vakansiyalar uchun saqlash mumkinligi (agar nomzod rozi bo‘lsa). Bot buni avtomatik yuborishi mumkin.

## Xulosa

Telegram’da xodim qidirish post joylash bilan tugamaydi: aniq vakansiya matni, saralash boti, tez javob va «sinovdan o‘tgan xodim narxi» bo‘yicha o‘lchash uni boshqariladigan jarayonga aylantiradi. Ish beruvchi brendi postlari esa keyingi vakansiyalarni arzonlashtiradi. Agar kanalingiz va botingiz nafaqat xodim, balki mijoz ham olib kelishini xohlasangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Sotuv menejerini ishga olish: vakansiya, suhbat va birinchi oy](/blog/sotuv-menejerini-ishga-olish/)
- [Xodimlar kontentda: jamoa ishonch va sotuvni qanday oshiradi](/blog/jamoa-kontenti/)
- [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/)
