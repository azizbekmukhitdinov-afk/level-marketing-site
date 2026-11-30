---
title: Atributsiya modellari: oxirgi klikdan data-driven’gacha
description: Atributsiya modellari nima: oxirgi va birinchi klik, chiziqli, vaqt bo‘yicha so‘nish, pozitsion va data-driven model, bitta misolda solishtirish va kichik biznes tanlovi.
date: 2026-11-30
slug: atributsiya-modellari
type: article
tags: atributsiya, analitika, Google Ads, GA4, reklama samaradorligi
key: atributsiya-modellari
rubric: target
---

**Atributsiya modeli** — bu sotuv yoki ariza uchun «xizmat»ni mijoz yo‘lidagi reklama kanallari va bosishlar o‘rtasida taqsimlash qoidasi. Mijoz kamdan-kam hollarda bitta reklamani ko‘rib darhol sotib oladi: avval Instagram’da ko‘radi, keyin Telegram’da o‘qiydi, oxirida Google’da qidiradi. Qaysi kanalga qancha ulush yozilishi tanlangan modelga bog‘liq — va shu ulush asosida byudjet taqsimlanadi.

## Nega bu byudjet masalasi

Har bir reklama kabineti o‘z hisobotida sotuvni o‘ziga yozishga harakat qiladi. Meta Ads Manager, Google Ads va Yandex Metrika bir xil sotuvni uch marta ko‘rsatishi mumkin. Agar shu raqamlarga qarab «qaysi kanal ishlayapti» deb qaror qilsangiz, aslida atributsiya modeli sizning o‘rningizga qaror qilgan bo‘ladi.

Shuning uchun model — texnik sozlama emas. U «qaysi kanalni kuchaytiramiz, qaysini o‘chiramiz» degan savolga javobni bevosita o‘zgartiradi. Kabinetlar va CRM nega mos kelmasligi haqida — [Kabinetdagi lidlar va CRM mos kelmasa: 7 sabab va tekshiruv](/blog/kabinet-va-crm-lidlar/).

## Asosiy modellar

| Model | Qoida | Kimga foydali ko‘rinadi |
|---|---|---|
| Oxirgi klik | 100% — sotuvdan oldingi oxirgi bosishga | Brend qidiruv, retargeting |
| Birinchi klik | 100% — birinchi bosishga | Yangi auditoriyaga reklama, qamrov kanallari |
| Chiziqli (linear) | Hamma bosishga teng ulush | Hammaga o‘rtacha |
| Vaqt bo‘yicha so‘nish (time decay) | Sotuvga yaqin bosish ko‘proq oladi | Yopuvchi kanallar |
| Pozitsion (position-based) | Klassik variant: 40% birinchiga, 40% oxirgiga, 20% o‘rtadagilarga | Boshlovchi va yopuvchi kanallar |
| Data-driven | Algoritm sizning ma’lumotingiz asosida har bir bosish hissasini baholaydi | Ma’lumot ko‘p bo‘lgan akkauntlar |

Birinchi beshtasi — qoidaga asoslangan modellar: qoidani odam oldindan belgilaydi. Data-driven esa konvertatsiya qilgan va qilmagan yo‘llarni solishtirib, ulushni o‘zi hisoblaydi.

## Bitta yo‘l, olti xil javob

Shartli misol: oshxona jihozlari do‘koni, xarid 2 000 000 so‘m. Mijozning yo‘li:

- **1-kun:** Instagram’da Reels reklamasini bosdi, katalogni ko‘rdi.
- **5-kun:** Telegram kanaldagi reklama postidagi havolani bosdi.
- **10-kun:** Google’da «gaz plita narxi Toshkent» qidirib, reklamani bosdi.
- **12-kun:** Google’da do‘kon nomini qidirib, brend reklamasini bosdi va buyurtma berdi.

| Model | Instagram | Telegram | Google umumiy qidiruv | Google brend |
|---|---|---|---|---|
| Oxirgi klik | 0 | 0 | 0 | 2 000 000 |
| Birinchi klik | 2 000 000 | 0 | 0 | 0 |
| Chiziqli | 500 000 | 500 000 | 500 000 | 500 000 |
| Vaqt bo‘yicha so‘nish | 260 000 | 380 000 | 620 000 | 740 000 |
| Pozitsion 40/20/40 | 800 000 | 200 000 | 200 000 | 800 000 |

Vaqt bo‘yicha so‘nish qatorida biz shartli ravishda 7 kunlik «yarim yemirilish»ni oldik: sotuvdan 7 kun oldingi bosish sotuv kunidagidan ikki baravar kam ulush oladi. Haqiqiy tizimlarda parametrlar boshqacha bo‘lishi mumkin.

Endi tasavvur qiling, oyiga shunday 30 ta sotuv bor. Oxirgi klik hisobotida Instagram bitta ham sotuv olib kelmagan — uni o‘chirish xohishi paydo bo‘ladi. Birinchi klik hisobotida esa brend qidiruv foydasiz ko‘rinadi. Ikkalasi ham bir xil haqiqatning qismlari. Bu ikki model farqini batafsil, bitta yo‘l misolida ko‘rib chiqdik: [Oxirgi va birinchi klik: bitta mijoz yo‘lida ikki xil hisob](/blog/oxirgi-va-birinchi-klik/).

## Platformalarda bugun nima mavjud

Modellar ro‘yxati vaqt o‘tishi bilan o‘zgaradi, shuning uchun sozlashdan oldin rasmiy yordam sahifasini tekshiring.

- **Google Ads.** Hozir ikki model qolgan: oxirgi klik va data-driven. Birinchi klik, chiziqli, vaqt bo‘yicha so‘nish va pozitsion modellar 2023-yilda olib tashlangan, ularni ishlatgan konvertatsiyalar data-driven’ga o‘tkazilgan ([Google Ads yordam markazi](https://support.google.com/google-ads/answer/6259715), [e’lon](https://support.google.com/google-ads/answer/13427716)).
- **GA4.** Data-driven, «Paid and organic last click» (to‘g‘ridan-to‘g‘ri kirishlarni hisobga olmaydigan oxirgi klik) va «Google paid channels last click». Qoidaga asoslangan modellar 2023-yil noyabrida olib tashlangan ([GA4 yordam markazi](https://support.google.com/analytics/answer/10596866)).
- **Yandex Metrika.** Oxirgi o‘tish, birinchi o‘tish va oxirgi muhim o‘tish (kross-devays variantlari) hamda avtomatik atributsiya bor; ro‘yxat 2026-yilda o‘zgargan, joriy holatni [Metrika yordamida](https://yandex.ru/support/metrica/reports/attribution-model.html) tekshiring. Sozlash haqida — [Yandex Metrika sozlash: hisoblagich, maqsadlar va Vebvizor](/blog/yandex-metrika-sozlash/).
- **Meta.** Ads Manager’da model emas, atributsiya oynasi tanlanadi: bosish yoki ko‘rishdan keyin necha kun ichidagi konvertatsiya reklamaga yoziladi. Batafsil — [Atributsiya oynasi Meta’da: hisobotdagi natijani qanday o‘qish](/blog/meta-atributsiya-oynasi/).

Muhim xulosa: har bir platforma faqat o‘zi ko‘rgan qadamlarni biladi. Google Ads Telegram postini ko‘rmaydi, Meta Google qidiruvni ko‘rmaydi. Shuning uchun platformalar hisobotlarini qo‘shib chiqsangiz, sotuvlar soni haqiqiydan ko‘p bo‘ladi.

## Kichik biznesga qaysi model mos

Agar oyiga yuzlab onlayn konvertatsiya bo‘lmasa, murakkab modellar ko‘pincha aniqlik emas, aniqlik illyuziyasini beradi. Amaliy yondashuv uch qatlamdan iborat.

**1. CRM’da ikki maydon.** Har bir lid uchun birinchi manba va oxirgi manbani yozing. Birinchisi — mijoz sizni qayerdan bilgani (sotuvchining savoli yoki birinchi tashrifdagi UTM), ikkinchisi — arizani qaysi havola orqali qoldirgani. Havolalarni belgilash: [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/).

**2. Umumiy natija.** Har oy jami marketing xarajati va jami sotuvni solishtiring. Kanallar orasidagi taqsimot qanday bo‘lmasin, jami raqam yolg‘on gapirmaydi. Agar bitta kanalni o‘chirganingizdan keyin jami sotuv tushsa, u kanal hisobotda ko‘ringanidan muhimroq bo‘lgan.

**3. Platforma ichida — standart model.** Google Ads’da konvertatsiyalar yetarli bo‘lsa, data-driven avtomatik strategiyalar uchun yaxshiroq signal beradi; kam bo‘lsa, oxirgi klikda qolish mumkin. Lekin byudjetni kanallar orasida taqsimlashda platforma hisobotiga emas, CRM’ga tayaning.

| Biznes holati | Tavsiya |
|---|---|
| Qisqa yo‘l: 1–2 kunda qaror (yetkazib berish, xizmat chaqiruvi) | Oxirgi klik yetarli, CRM bilan solishtiring |
| Uzun yo‘l: haftalar (mebel, ta’mir, ta’lim) | Birinchi va oxirgi manbani CRM’da yozing, ikkalasini birga o‘qing |
| Brend qidiruv va retargeting katta ulushda | Oxirgi klikka ishonmang, ular boshqa kanal yaratgan talabni «yig‘adi» |
| Oyiga yuzlab onlayn sotuv, GA4 sozlangan | Data-driven’ni sinab ko‘ring, oxirgi klik bilan solishtiring |

Retargeting nega oxirgi klikda ayniqsa yaxshi ko‘rinadi — [Retargeting: sotib olmaganlarni qanday qaytarish mumkin](/blog/retargeting-qanday-ishlaydi/).

## Keng tarqalgan xatolar

- **Kabinetlar yig‘indisini haqiqat deb olish.** Meta 40 ta, Google 35 ta sotuv ko‘rsatadi, CRM’da esa 50 ta. Ikkala platforma bitta mijozni o‘ziga yozgan.
- **Modelni oy o‘rtasida almashtirish.** Model o‘zgarsa, o‘tgan davr bilan solishtirish buziladi. O‘zgartirsangiz, sanani yozib qo‘ying.
- **Oflayn qadamlarni unutish.** Do‘kon oldidagi banner, tavsiya, qo‘ng‘iroq — hech qaysi model ularni ko‘rmaydi. Ularni o‘lchash usullari: [Oflayn reklama natijasini o‘lchash: QR, promokod va CRM](/blog/oflayn-reklama-natijasi/).
- **Model sababni ko‘rsatadi deb o‘ylash.** Atributsiya — taqsimlash qoidasi, eksperiment emas. Kanal haqiqatan sotuv yaratayotganini bilish uchun uni bir muddat to‘xtatib yoki bir hududda o‘chirib, jami natijani solishtirish kerak.
- **ROAS’ni modelga qaramay solishtirish.** Bir kanal ROAS’i oxirgi klikda, boshqasiniki data-driven’da hisoblangan bo‘lsa, ular solishtirib bo‘lmaydi. ROAS haqida — [ROAS nima: reklama qaytimini hisoblash va ROMI’dan farqi](/blog/roas-nima/).

## Savol-javob

### Qaysi model eng to‘g‘ri?

Hammasi uchun to‘g‘ri model yo‘q. Har bir model bitta savolga javob beradi: birinchi klik — «yangi mijozni kim topdi», oxirgi klik — «kim yopdi». Kichik biznes uchun ikkalasini CRM’da yonma-yon ko‘rish bitta «aqlli» modeldan foydaliroq.

### Data-driven atributsiya kichik akkauntda ishlaydimi?

Google eski qoidaviy modellardagi konvertatsiyalarni aynan data-driven’ga o‘tkazgan, lekin konvertatsiyalar kam bo‘lsa, algoritm kam ma’lumotdan xulosa chiqaradi. Raqamlarni oxirgi klik va CRM bilan solishtirib turing.

### Meta va Google sotuvlari CRM’dan ko‘p bo‘lsa, kim yolg‘on gapiryapti?

Hech kim. Har biri o‘z oynasi va modeli bo‘yicha sotuvni o‘ziga yozadi. Haqiqiy sotuv soni — CRM’da, kanallar ulushi — siz tanlagan qoidada.

### Telegram kanallardagi reklamani qanday hisobga olish kerak?

Har bir postga alohida UTM belgili havola yoki promokod bering va CRM’da birinchi manba sifatida yozing. Batafsil — [Telegram kanallarda reklama: post sotib olish va o‘lchash](/blog/telegram-kanallarda-reklama/).

## Xulosa

Atributsiya modeli bir xil sotuvni kanallar o‘rtasida turlicha taqsimlaydi va shu bilan byudjet qarorlarini o‘zgartiradi. Google Ads va GA4’da bugun asosan oxirgi klik va data-driven qolgan, Meta esa o‘z oynasi bo‘yicha hisoblaydi. Kichik biznes uchun eng ishonchli yo‘l — CRM’da birinchi va oxirgi manbani yozish va jami natijani kuzatish. Level Marketing har oy hisobotni ofisingizda taqdim etadi; kanallaringiz qanday hisoblanayotganini bepul auditda birga tekshiramiz.

## Shu mavzuda yana

- [Oxirgi va birinchi klik: bitta mijoz yo‘lida ikki xil hisob](/blog/oxirgi-va-birinchi-klik/)
- [Atributsiya oynasi Meta’da: hisobotdagi natijani qanday o‘qish](/blog/meta-atributsiya-oynasi/)
- [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)
