---
title: Gemini yordamida Google Forms so‘rovnoma tuzish
description: Gemini yordamida Google Forms so‘rovnoma tuzish: ichki funksiya, tariflar, bepul yo‘l, tayyor promptlar, savol namunasi va javoblarni tekshirish.
date: 2026-12-27
slug: gemini-yordamida-google-forms-sorovnoma-tuzish
type: article
tags: Gemini, Google Forms, so‘rovnoma, mijoz fikri
key: gemini-yordamida-google-forms-sorovnoma-tuzish
rubric: biznes
cohort: biz3
---

Gemini yordamida Google Forms so‘rovnoma tuzishning ikki yo‘li bor: mos tarifingiz bo‘lsa, Forms ichidagi “Help me create a form” funksiyasiga maqsadni yozasiz; bo‘lmasa, Gemini chatidan savollar ro‘yxatini olib, formaga o‘zingiz kiritasiz. Ikkala holda ham yuborishdan oldin har bir savolni o‘qib chiqing.

## Forms ichidagi funksiya kimga ochiq

[Google yordam sahifasiga](https://support.google.com/docs/answer/16346789?hl=en) ko‘ra (2026-yil dekabr holatiga), Forms da Gemini uchun mos Google Workspace yoki Google AI tarifi kerak; sinov dasturi Workspace Experiments qatnashchilariga ham ochiq. Funksiya asosan kompyuterda ishlaydi. [Tillar ro‘yxatida](https://support.google.com/docs/answer/14925782?hl=en) rus tili bor, o‘zbek tili hozircha yo‘q. Tarif tarkibi o‘zgarib turadi, sotib olishdan oldin rasmiy sahifani tekshiring.

| Yo‘l | Nima kerak | Qulayligi | Kamchiligi |
|---|---|---|---|
| Forms ichida | Mos tarif | Qoralama darhol forma bo‘ladi | Test sozlamalari va bir necha bo‘limni yaratmaydi |
| Gemini chati | Google hisobi | O‘zbekcha ham so‘rash mumkin | Qo‘lda ko‘chiriladi |
| Gemini + Apps Script | Google hisobi | Ko‘p savol bir zumda kiradi | Kodni tekshirish kerak |

## Forms ichida yaratish qadamlari

1. Google Forms da yangi bo‘sh forma oching.
2. Asboblar panelidagi “Help me create a form” tugmasini bosing.
3. Maqsad, auditoriya, savollar soni va javob turlarini yozing.
4. “Create” bosing, qoralamani ko‘rib chiqing, kerak bo‘lsa so‘rovni o‘zgartirib qayta yarating.
5. Ma’qul bo‘lsa, “Create form” ni bosing va qo‘lda tahrirlang.

Mavjud formada bu funksiyani ishlatmang: u formani yangi qoralama bilan almashtiradi.

## Tayyor promptlar

Ruscha interfeys yoki chat uchun ham shu tuzilma mos keladi.

1. `Qandolatchilik do‘koni mijozlari uchun 7 savollik so‘rovnoma tuz: tashrif sababi, mahsulot sifati, xizmat tezligi, narx, taklif. Har savolga javob turini ko‘rsat. Til: o‘zbek, lotin yozuvi.`
2. `Kursimizni tugatgan o‘quvchilar uchun anketa: 1 dan 5 gacha baho, ochiq savol bittadan ko‘p bo‘lmasin.`
3. `Bu savollarda yo‘naltiruvchi yoki ikki ma’noli joylarni top va betaraf shaklga keltir.`
4. `Anketani 2 daqiqada to‘ldiriladigan qilib qisqartir va qaysi savol nima uchun qolganini yoz.`

Gemini bilan ishlashning umumiy usullari [Gemini’dan foydalanish](/blog/gemini-dan-foydalanish/) maqolasida.

## Namuna: kafe mijozi uchun so‘rovnoma (shartli misol)

| № | Savol | Javob turi |
|---|---|---|
| 1 | Bizga necha marta kelgansiz? | Bitta variant: birinchi marta, 2–5, 6 va undan ko‘p |
| 2 | Bugungi taomni qanday baholaysiz? | 1–5 shkala |
| 3 | Buyurtmani qancha kutdingiz? | Bitta variant: 10 daqiqagacha, 10–20, 20 dan ortiq |
| 4 | Xizmatdan qanchalik mamnunsiz? | 1–5 shkala |
| 5 | Do‘stingizga tavsiya qilasizmi? | 0–10 shkala |
| 6 | Nimani o‘zgartirgan bo‘lardingiz? | Qisqa matn, majburiy emas |

Shartli hisob: 40 ta javobdan 22 tasi 9–10, 10 tasi 7–8, 8 tasi 0–6 bersa, tavsiya indeksi 55 % − 20 % = 35 ball bo‘ladi.

## Level Marketing tajribasi: so‘rov javobsiz qolmasin

Level Marketing Toshkentda 3 yildan beri ishlayotgan marketing agentligi: jamoada 25 dan ortiq mutaxassis, bizga 30 dan ortiq brend ishonadi. Mijoz bilan muloqotda amal qiladigan tamoyillarimizdan biri — har oy hisobotni mijoz ofisida shaxsan taqdim etish. So‘rovnomaga ham shu mantiq tegishli: javobni yig‘ishning o‘zi yetmaydi, uni kimdir o‘qib, qaror bilan qaytishi kerak.

Maslahatimiz: formani yuborishdan oldin har savol yoniga “javob yomon chiqsa nima qilamiz” degan qator yozing. Javobi yo‘q savolni o‘chiring — anketa qisqaradi. Lid yig‘ish uchun forma tuzayotgan bo‘lsangiz, telefon qoldirgan odamga 30 daqiqa ichida javob berishni rejalashtiring. Reklamadan kelgan arizalar formalarini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/). Bu qarorlar yozib qo‘yilsa, so‘rovnoma bir martalik tadbir bo‘lib qolmaydi: keyingi oy natijani solishtirish mumkin bo‘ladi. Mas’ul ismini ham yozing.

## Gemini savollarini formaga tez kiritish

Tarifsiz ishlaganda Gemini dan savollarni jadval ko‘rinishida so‘rang: savol, tur, variantlar, majburiyligi. So‘ng ularni qo‘lda kiriting yoki shu jadvaldan forma yaratadigan Apps Script yozdiring. Ikkinchi usul uchun [AI bilan Apps Script yozish](/blog/suniy-intellekt-bilan-google-apps-script-yozish/) maqolasidagi sinov tartibidan foydalaning.

## Yuborishdan oldin tekshiruv

- Bitta savolda bitta narsa so‘ralsin: “narx va sifat” ikkiga bo‘linsin.
- Variantlar bir-birini takrorlamasin va “boshqa” bo‘lsin.
- Majburiy savol kam bo‘lsin.
- Ism va telefon faqat zarur bo‘lsa so‘ralsin, nima uchun ishlatilishi yozilsin. Qarang: [mijozlar bazasi va shaxsiy ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/).
- Formani telefonda o‘zingiz to‘ldirib, vaqtini o‘lchang.

## Yomon va yaxshi savol: Gemini qoralamasini qanday tuzatish

Gemini savollari odatda ravon bo‘ladi, lekin ravon savol har doim ham to‘g‘ri savol emas. Qoralamani o‘qiyotganda quyidagi almashtirishlarni qiling.

| Qoralamadagi shakl | Muammo | Tuzatilgan shakl |
|---|---|---|
| Ajoyib xizmatimiz sizga yoqdimi? | Javobga yo‘naltiradi | Xizmatni qanday baholaysiz? |
| Narx va sifat qoniqtiradimi? | Ikki savol bitta bo‘lib qolgan | Narxni baholang. Sifatni baholang. |
| Bizni tez-tez ziyorat qilasizmi? | “Tez-tez” har kimda har xil | Oxirgi oyda necha marta keldingiz? |
| Nega bizni tanlamadingiz? | Mijoz tanlagan bo‘lishi mumkin | Buyurtma berishga nima xalaqit berdi? |

Tuzatilgan savollarni Gemini ga qaytarib, “yana ikki ma’noli joy qoldimi” deb so‘rash foydali. Keyin formani uchta tanishingizga yuboring va qaysi savolda to‘xtab qolganini so‘rang. Shu kichik sinov yuzlab odamga yuborilgan xato anketadan arzonroq tushadi. Formani Telegram orqali tarqatsangiz, xabarda so‘rov nima uchun kerakligi va necha daqiqa olishini yozing.

## Savol-javob

### Gemini bilan so‘rovnoma tuzish bepulmi?

Chatdan savollar olish Google hisobi bilan limit doirasida mumkin. Forms ichidagi funksiya esa mos pullik tarif yoki sinov dasturini talab qiladi.

### O‘zbek tilida forma yarata olamanmi?

Chatda o‘zbekcha savol so‘rab, formaga o‘zingiz kiritishingiz mumkin. Forms ichidagi Gemini tillari ro‘yxatida o‘zbek tili yo‘q.

### Gemini javoblarni ham tahlil qiladimi?

Javoblarni Google Sheets ga bog‘lab, jadvalni tahlil qilishingiz mumkin. Shaxsiy ma’lumotlarni oldin olib tashlang.

### Savollar nechta bo‘lishi kerak?

Qat’iy son yo‘q. Qaror qabul qilishda ishlatmaydigan savolni qo‘shmang.

## Xulosa

Gemini qoralamani tez beradi, sifat esa sizning tahriringizga bog‘liq. Maqsadni bir gapda yozing, savollarni betaraf qiling va javoblar bilan nima qilishni oldindan belgilang. Formaning o‘z imkoniyatlari [Google Forms qo‘llanmasida](/blog/google-forms-biznes-uchun/).

## Shu mavzuda yana

- [Google Forms nima: so‘rovnoma, test va Telegram’ga uzatish](/blog/google-forms-biznes-uchun/)
- [Google Forms bepulmi: nima tekin va qanday limitlar bor](/blog/google-forms-bepul/)
- [Sun’iy intellekt bilan Google Apps Script yozish usuli](/blog/suniy-intellekt-bilan-google-apps-script-yozish/)
