---
title: Virusli koeffitsient (K-faktor): formula va hisoblash
description: Virusli koeffitsient (K-faktor) nima: taklif × konversiya formulasi, K 1 dan kichik bo‘lganda ham foyda, yetkazib berish xizmati misoli va tavsiya dasturini o‘lchash.
date: 2026-11-30
slug: virusli-koeffitsient
type: article
tags: virusli koeffitsient, K-faktor, tavsiya dasturi, CAC, o‘sish
key: virusli-koeffitsient
rubric: biznes
---

**Virusli koeffitsient (K-faktor)** — bu bitta mavjud mijoz o‘rtacha nechta yangi mijoz olib kelishini ko‘rsatuvchi son. U ikki qismdan iborat: mijoz nechta odamga taklif yuboradi va shu takliflarning qanchasi xaridga aylanadi. K = 0,2 bo‘lsa, har 10 ta mijoz reklamasiz yana 2 ta mijoz keltiradi. Quyida formulani, oddiy biznes uchun real qiymatlarni va hisobni Google Sheets’da qanday yuritishni ko‘rib chiqamiz.

## Formula: taklif × konversiya

Asosiy formula ikki ko‘paytuvchidan tuziladi:

**K = i × c**

- **i** — bitta mijoz yuborgan takliflar soni o‘rtacha (promokod, havola, «do‘stingga ber» kuponi);
- **c** — taklif olgan odamlardan nechta foizi birinchi xaridni qilgani.

Muhim nozik joy: i barcha mijozlarga nisbatan hisoblanadi, faqat ulashganlarga emas. Agar 1 000 mijozdan 300 tasi ulashgan va har biri 4 ta do‘stiga yuborgan bo‘lsa, i = 300 × 4 ÷ 1 000 = 1,2. Ko‘pchilik bu yerda adashadi: «ulashganlar 4 tadan yubordi» deb i = 4 ni oladi va K’ni uch barobar oshirib yuboradi.

Ikkinchi parametr — **sikl vaqti**: mijoz xariddan keyin taklifni yuborguncha va do‘st xarid qilguncha o‘tadigan kunlar. Bir xil K’da sikli 7 kun bo‘lgan biznes 30 kunlik biznesdan ancha tez o‘sadi.

## K 1 dan kichik bo‘lsa — bu normal

«Virusli» so‘zi K ≥ 1 ni nazarda tutadi: har bir mijoz kamida bitta yangisini olib keladi va baza o‘z-o‘zidan o‘sadi. Amalda oddiy biznesda (yetkazib berish, klinika, o‘quv markazi, do‘kon) K deyarli doim 1 dan kichik. Bu muvaffaqiyatsizlik emas: K < 1 ham reklamadan kelgan har bir mijozni «ko‘paytiradi».

Ko‘paytiruvchi formulasi: **1 ÷ (1 − K)**. Sababi oddiy — reklamadan 100 mijoz keldi, ular 100 × K ni olib keladi, ular yana K barobarini va hokazo; bu kamayuvchi geometrik qator.

| K | Ko‘paytiruvchi 1 ÷ (1 − K) | 1 000 reklama mijoziga qo‘shimcha | Ma’nosi (shartli mo‘ljal) |
|---|---|---|---|
| 0,05 | 1,05 | +53 | tavsiya deyarli yo‘q |
| 0,1 | 1,11 | +111 | sezilarli, lekin kichik |
| 0,2 | 1,25 | +250 | CAC’ni sezilarli pasaytiradi |
| 0,3 | 1,43 | +429 | kuchli sarafan |
| 0,5 | 2,00 | +1 000 | har reklama mijozi ikkiga aylanadi |
| 1,0 va undan yuqori | cheksiz (nazariy) | baza o‘zi o‘sadi | odatda vaqtincha |

Jadvaldagi chegaralar soha normasi emas, qaror uchun shartli mo‘ljal. Ularni o‘z kogortalaringiz bilan solishtiring.

## Qo‘shni tushunchalardan farqi

| Tushuncha | Nimani o‘lchaydi | Qachon ishlatiladi |
|---|---|---|
| Virusli koeffitsient (K) | bitta mijozdan nechta yangi mijoz | tavsiya dasturi iqtisodini baholash |
| Tavsiya ulushi (referral rate) | mijozlarning necha foizi kimnidir taklif qildi | dastur qanchalik ko‘rinishini tekshirish |
| NPS | tavsiya qilishga tayyorlik (so‘rovnoma) | xizmat sifatini kuzatish |
| [Virusli marketing](/blog/virusli-marketing/) | kontentning tarqalishi | qamrov va brend xabardorligi |
| [Sarafan marketing](/blog/sarafan-marketing/) | tavsiyalarni tizimga aylantirish | doimiy jarayon sifatida |

NPS yuqori, lekin K past bo‘lishi mumkin: odamlar sizni yaxshi ko‘radi, ammo taklif qilish uchun qulay vosita (kod, havola, bonus) yo‘q. Teskari holat ham bor: katta bonus K’ni ko‘taradi, lekin kelganlar keyin qaytmaydi.

## Ishlangan misol: ovqat yetkazib berish xizmati

**Shartli misol.** Toshkentdagi ovqat yetkazib berish xizmati oyiga reklamaga 30 mln so‘m sarflaydi va 1 000 ta yangi mijoz oladi. Reklama orqali CAC = 30 000 so‘m — [mijoz jalb qilish narxi (CAC)](/blog/mijoz-jalb-qilish-narxi-cac/).

Xizmat tavsiya dasturini ishga tushiradi: har bir mijoz botdan shaxsiy promokod oladi, do‘sti birinchi buyurtmada chegirma, taklif qilgan esa bonus oladi. Ikkalasiga jami 25 000 so‘m (faqat do‘st buyurtma qilgandan keyin).

Bir oydan keyin hisob:

- promokodni ulashgan mijozlar: 30% (300 kishi);
- har biri o‘rtacha 4 ta do‘stiga yuborgan: i = 300 × 4 ÷ 1 000 = 1,2;
- kodni olganlarning 12% buyurtma bergan: c = 0,12;
- **K = 1,2 × 0,12 = 0,144**.

Ko‘paytiruvchi 1 ÷ (1 − 0,144) ≈ 1,17. Demak, 1 000 reklama mijozidan zanjir bo‘ylab yana ≈ 168 ta mijoz keladi. Umumiy xarajat: 30 000 000 + 168 × 25 000 = 34 200 000 so‘m. O‘rtacha CAC = 34 200 000 ÷ 1 168 ≈ **29 300 so‘m** — reklamadagidan biroz arzon.

Endi xizmat konversiyani oshiradi: chegirma birinchi buyurtma sahifasida darhol ko‘rinadi, kodni kiritish shart emas — havola o‘zi qo‘llaydi. c 12% dan 20% ga chiqadi: K = 1,2 × 0,2 = 0,24, ko‘paytiruvchi 1,32, qo‘shimcha ≈ 316 mijoz. Xarajat 30 000 000 + 316 × 25 000 = 37 900 000 so‘m, CAC ≈ **28 800 so‘m**, mijozlar soni esa 1 000 o‘rniga 1 316.

Xulosa misoldan: K’ni oshirishning eng arzon yo‘li ko‘pincha bonusni ko‘paytirish emas, taklifni qabul qilishdagi to‘siqlarni olib tashlash (c’ni oshirish).

## Bonus chegarasi: qachon dastur zarar qiladi

Tavsiya dasturi bitta qoidaga bo‘ysunadi: **bitta jalb qilingan mijozga beriladigan jami bonus reklama CAC’idan va mijozning marjali LTV’sidan past bo‘lishi kerak**. Misolda 25 000 so‘m < 30 000 so‘m — dastur o‘rtacha CAC’ni tushiradi. Agar bonus 40 000 so‘m bo‘lsa, mijozlar ko‘payadi, lekin har biri qimmatroq tushadi.

Ikkinchi tekshiruv — tavsiya orqali kelganlar sifati. Ular takroriy buyurtma bermasa, arzon CAC aldaydi. Shuning uchun ularni alohida kogorta qilib kuzating — [kogorta tahlili](/blog/kogorta-tahlili/) va [LTV:CAC nisbati](/blog/ltv-cac-nisbati/).

## Amalda qanday o‘lchash

K’ni hisoblash uchun har bir taklif va har bir yangi mijoz manbasi yozib borilishi kerak. Oddiy biznes uchun uchta yo‘l:

- **Shaxsiy promokodlar.** Har bir mijozga alohida kod; CRM yoki kassada kod kiritilganda kim taklif qilgani ko‘rinadi — [promokod marketingda](/blog/promokod-marketing/).
- **Telegram bot havolasi.** Bot har bir foydalanuvchiga `start` parametrli shaxsiy havola beradi; do‘st shu havola orqali kirganda bot taklif qilgan odamni yozib qo‘yadi. Bu imkoniyat Telegram’ning rasmiy [deep linking](https://core.telegram.org/bots/features#deep-linking) mexanizmiga asoslanadi.
- **Ariza formasidagi savol.** «Biz haqimizda kimdan eshitdingiz?» — eng zaif usul, lekin hech narsadan yaxshi.

Google Sheets’da oylik jadval yetarli:

| Ustun | Misol qiymati |
|---|---|
| Oy kogortasi (yangi mijozlar) | 1 000 |
| Ulashganlar | 300 |
| Yuborilgan takliflar | 1 200 |
| Taklifdan kelgan yangi mijozlar | 144 |
| i = takliflar ÷ kogorta | 1,2 |
| c = yangi mijozlar ÷ takliflar | 0,12 |
| K = i × c | 0,144 |
| O‘rtacha sikl, kun | 9 |

Takliflar sonini o‘lchab bo‘lmasa, qisqartirilgan formuladan foydalaning: K ≈ taklifdan kelgan yangi mijozlar ÷ kogorta. Bu i va c’ni ajratmaydi, lekin trendni ko‘rsatadi.

## Qaror qoidalari

- **K 0,05 dan past** — avval xizmat va taklifni tuzating: mijoz tavsiya qilmayotgan bo‘lsa, bonus muammoni yashiradi, xolos.
- **i past, c yuqori** — odamlar ulashmayapti. Taklif vaqtini o‘zgartiring: eng yaxshi payt — mijoz natijadan xursand bo‘lgan zahoti (buyurtma yetkazilganda, birinchi darsdan keyin).
- **i yuqori, c past** — ulashishyapti, lekin do‘stlar kelmayapti. Taklifni soddalashtiring: bitta bosish, aniq foyda, kod kiritmaslik.
- **K yuqori, lekin takroriy xarid past** — bonus «ovchilarni» jalb qilyapti. Bonusni ikkinchi buyurtmaga bog‘lang.
- **Sikl uzun** — eslatma qo‘shing: buyurtmadan 3–5 kun keyin botdan «kodingizni do‘stingizga yuboring» xabari.

## Keng tarqalgan xatolar va afsonalar

- **«K 1 dan kichik bo‘lsa, dastur kerak emas.»** Yo‘q: K = 0,2 ham har 1 000 reklama mijoziga 250 ta qo‘shimcha beradi.
- **i’ni faqat ulashganlar bo‘yicha hisoblash.** Natija bir necha barobar oshib ketadi.
- **Bonusni CAC bilan solishtirmaslik.** Dastur «ishlaydi», lekin har bir mijoz reklamadagidan qimmat.
- **Hamma kanallarni aralashtirish.** Tavsiya kodi ko‘pincha reklamadan kelgan mijozga ham ishlatiladi. Kod faqat birinchi xaridda va faqat yangi telefon raqamiga amal qilsin.
- **Hamkorlik va tavsiyani adashtirish.** Bloger yoki hamkor orqali sotuv — boshqa model, u uchun [hamkorlik (affiliate) dasturi](/blog/hamkorlik-dasturi/) bor.

## Savol-javob

### Virusli koeffitsient va sarafan bir narsami?

Sarafan — jarayon, K esa uning o‘lchovi. Sarafan ishlayotganini his qilish mumkin, lekin K’ni hisoblamasangiz, unga qancha to‘lash mumkinligini bilmaysiz.

### Qanday K yaxshi hisoblanadi?

Universal norma yo‘q. Amaliy savol boshqacha: tavsiya orqali kelgan mijozning narxi reklama CAC’idan pastmi va bu mijozlar qaytadimi? Ha bo‘lsa, K’ni oshirishga sarmoya qilish mantiqli.

### K’ni reklama bilan qanday bog‘lash mumkin?

Unit-ekonomikada o‘rtacha CAC = (reklama + bonuslar) ÷ (reklama mijozlari + tavsiya mijozlari). K oshsa, reklamaga ko‘proq to‘lash mumkin bo‘ladi — [unit-ekonomika](/blog/unit-ekonomika/).

### Kichik biznes uchun murakkab tizim kerakmi?

Yo‘q. Boshlash uchun shaxsiy promokod va bitta Sheets jadvali yetadi. Bot va avtomatik hisob mijozlar oyiga yuzlab bo‘lganda kerak bo‘ladi.

## Xulosa

Virusli koeffitsient tavsiyalarni his-tuyg‘udan raqamga aylantiradi: i ulashish odatini, c taklif sifatini, sikl esa tezlikni ko‘rsatadi. Oddiy biznesda K 1 dan kichik bo‘ladi, ammo to‘g‘ri bonus chegarasi bilan u reklama CAC’ini pasaytiradigan eng arzon kanallardan biriga aylanadi. Tavsiya dasturingiz va reklama iqtisodingizni birga ko‘rib chiqmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Sarafan marketing: mijozlar sizni tizimli tavsiya qilishi uchun](/blog/sarafan-marketing/)
- [Mijoz jalb qilish narxi (CAC): qanday hisoblash va qanday kamaytirish](/blog/mijoz-jalb-qilish-narxi-cac/)
- [Suv yetkazib berish marketingi: obuna, bot va takroriy buyurtma](/blog/suv-yetkazib-berish-marketing/)
