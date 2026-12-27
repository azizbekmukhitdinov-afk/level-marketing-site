---
title: Telegram Bot API limitlari: xabar va fayl bo‘yicha (2026)
description: Telegram Bot API limitlari xabar va fayl bo‘yicha: sekundiga nechta xabar, 429 xatosi, fayl hajmi, rassilka vaqtini hisoblash formulasi va jadval.
date: 2026-12-27
slug: telegram-bot-api-limitlari-xabar-va-fayl-boyicha
type: article
tags: Telegram Bot API, limitlar, rassilka, 429
key: telegram-bot-api-limitlari-xabar-va-fayl-boyicha
rubric: smm
cohort: biz3
---

Telegram Bot API limitlari xabar va fayl bo‘yicha: bitta chatga sekundiga 1 tagacha, guruhga daqiqada 20 tagacha, ommaviy tarqatishda sekundiga taxminan 30 ta xabar. Oddiy serverda bot 50 MB gacha fayl yuboradi va 20 MB gacha fayl yuklab oladi. Limitdan oshsangiz, 429 xatosi qaytadi.

## Xabar yuborish limitlari

[Bots FAQ](https://core.telegram.org/bots/faq) va [Bot API](https://core.telegram.org/bots/api) bo‘yicha, 2026-yil dekabr holatiga:

| Holat | Limit |
|---|---|
| Bitta chat | sekundiga 1 ta xabar (qisqa portlash bo‘lishi mumkin) |
| Guruh | daqiqada 20 ta |
| Ommaviy tarqatish (bepul) | sekundiga taxminan 30 ta |
| Pullik tarqatish | sekundiga 1000 gacha |
| Matnli xabar | 4096 belgi |
| Media izohi | 1024 belgi |

Pullik tarqatish @BotFather’da yoqiladi: 30 tadan yuqorisi uchun har xabarga 0.1 Stars olinadi, buning uchun bot balansida kamida 100 000 Stars va 100 000 oylik faol foydalanuvchi bo‘lishi kerak. Ko‘pchilik biznes uchun bu shart emas.

## Fayl limitlari

| Amal | Oddiy server | O‘z (local) Bot API server |
|---|---|---|
| Yuklab yuborish (multipart) | 50 MB, rasm 10 MB | 2000 MB |
| URL orqali yuborish | rasm 5 MB, boshqasi 20 MB | — |
| Faylni yuklab olish | 20 MB | cheklovsiz |

Local server Telegram’ning ochiq kodli dasturi: uni o‘zingiz ishga tushirasiz ([Bot API](https://core.telegram.org/bots/api)). Aksar botlarga standart server yetadi. file_id bilan oldin yuborilgan faylni qayta yuborsangiz, uni qayta yuklash shart emas.

## Rassilka vaqtini hisoblash

Formula: vaqt (sekund) = obunachilar × xabarlar soni ÷ 30.

Shartli misol: 9 000 obunachiga 1 ta xabar: 9 000 ÷ 30 = 300 sekund, ya’ni 5 daqiqa. 45 000 obunachiga 2 ta xabar: 90 000 ÷ 30 = 3 000 sekund, ya’ni 50 daqiqa. 180 000 obunachiga 1 ta xabar: 6 000 sekund, ya’ni 100 daqiqa.

| Obunachi | Xabar | Taxminiy vaqt |
|---|---|---|
| 1 800 | 1 | 1 daqiqa |
| 9 000 | 1 | 5 daqiqa |
| 45 000 | 2 | 50 daqiqa |
| 180 000 | 1 | 100 daqiqa |

FAQ katta tarqatishlarni bir necha soatga (masalan, 8–12) yoyishni tavsiya qiladi.

## 429 xatosi bilan ishlash

429 javobida retry_after maydoni bor: shu sekundni kuting va qayta yuboring. Dasturda navbat (queue) yarating, har chat va guruh uchun alohida hisoblagich yuriting. Muvaffaqiyatsiz xabarni darhol takrorlamang, aks holda cheklov cho‘ziladi.

- Har bir xabar natijasini bazaga yozing.
- Botni bloklagan foydalanuvchiga qayta yubormang.
- Eng muhim xabarlarni (buyurtma holati) reklamadan ajrating.
- Bir sutkada bir odamga ortiqcha xabar bermang: [rassilka qoidalari](/blog/telegram-bot-rassilka-qoidalari/).

## Level Marketing tajribasi: avval kimga yuborishni tanlang

Biz Toshkentdagi marketing agentlikmiz, 30 dan ortiq brend bizga ishonadi. Limit texnik masala, lekin rassilkaning natijasi segmentga bog‘liq: hammaga bir xil xabar o‘rniga qiziqishi bo‘yicha guruhlarga bo‘ling. Segment kichik bo‘lsa, limit ham muammo bo‘lmaydi.

Lid narxi nisbatan arzon bo‘lgan sohalarda oqim katta: tibbiyotda reklama kabinetlarimiz bo‘yicha o‘rtacha $0.49, elektronika do‘konlarida $0.39. Bunday biznesda bot bazasi tez o‘sadi va navbat tizimi oldindan kerak bo‘ladi. Lidga 30 daqiqa ichida javob berish qoidamiz bor: rassilka javob qaytargan mijozni kutishga qoldirmasin.

Texnik limitni bir marta hisoblab qo‘ying, keyin asosiy vaqtni taklif matni va segmentga sarflang: natijani aynan shular o‘zgartiradi.

Har rassilkadan oldin test ro‘yxatda bir marta sinab ko‘ring.

Baza va rassilka rejangizni tekshirishni istasangiz, [bepul auditga yoziling](/ariza/).

## Limitni rejalashtirishda xatolar

Ko‘p bot egasi uchta xatoni qiladi. Birinchisi — hamma xabarni bir paytda yuborish: navbatsiz 429 keladi va xabarning bir qismi yo‘qoladi. Ikkinchisi — katta videoni har safar qayta yuklash: file_id saqlansa, trafik ham, vaqt ham tejaladi. Uchinchisi — foydalanuvchiga kuniga bir necha reklama yuborish: odam botni bloklaydi va baza kichrayadi.

Test uchun tavsiya: tarqatishni avval 100 kishilik guruhga yuboring, xatolarni ko‘rib, keyin butun bazaga o‘ting. Agar mijozlar bazasi botda bo‘lmasa, [kanal obunachilarini botga o‘tkazish](/blog/kanal-obunachilarini-botga-otkazish/) tartibini ko‘ring. Server tomonini sozlash uchun [hosting tanlash](/blog/telegram-botni-serverga-joylash-va-hosting-tanlash/) maqolasi bor.

## Navbat qanday ishlaydi

Navbat — yuboriladigan xabarlar ro‘yxati; dastur ulardan limit doirasida bittalab oladi. Oddiy sxema: buyurtma holati xabarlari yuqori ustuvorlikda, reklama xabarlari past ustuvorlikda turadi. Shunda mijoz buyurtmasi haqidagi xabar rassilka ortida qolib ketmaydi.

Shartli misol: bot 30 000 kishiga aksiya yuborayotgan paytda 200 ta buyurtma keldi. Rassilka 30 000 ÷ 30 = 1 000 sekund, ya’ni taxminan 17 daqiqa oladi. Buyurtma xabarlari alohida ustuvor navbatda bo‘lsa, mijoz tasdiqni kutib qolmaydi; rassilka faqat bir necha soniyaga uzayadi.

## Guruh va kanal uchun eslatma

Guruhda daqiqasiga 20 ta xabar limiti bor: botni yordamchi sifatida ishlatsangiz, har bir savolga uzun javob emas, bitta aniq javob bering. Bir nechta guruhga bir xil e’lonni bir vaqtda yuborishdan ko‘ra, vaqt oralig‘ida yuboring. Katta faylni har guruhga qayta yuklamang, file_id’ni ishlating.

Guruhda bot privacy mode sababli faqat o‘ziga qaratilgan buyruqlarni ko‘radi, bu haqida [sozlash qo‘llanmasi](/blog/telegram-botga-menyu-va-buyruqlar-qoshish-botfather-orqali/)da yozilgan.

## Katta fayl bilan ishlash

50 MB dan katta video yoki katalog bo‘lsa, uch yo‘l bor: faylni kanalga joylab havola berish, local Bot API server ishga tushirish yoki sifatni pasaytirib siqish. Har bir usul uchun mijoz tajribasini o‘zingiz sinab ko‘ring: telefonda ochilishi va yuklanish vaqti muhim.

## Qisqa eslatma

Rassilkani rejalashtirganda vaqtni, ustuvorlikni va mas’ul odamni bitta qatorda yozib qo‘ying.

## Savol-javob

### Bir sekundda 100 ta xabar yuborsam nima bo‘ladi?

429 xatosi keladi. Bot bepul rejimda taxminan 30 tadan oshmasligi kerak.

### 50 MB dan katta videoni bot qanday yuboradi?

Local Bot API serveri bilan 2000 MB gacha, yoki faylni kanalga qo‘yib havola bering.

### Limitlar o‘zgaradimi?

Ha, Telegram ularni o‘zgartirishi mumkin. Rejadan oldin rasmiy sahifani tekshiring.

### Bot foydalanuvchilariga birinchi bo‘lib yoza oladimi?

Bot faqat o‘zi bilan suhbatni boshlagan yoki unga ruxsat bergan foydalanuvchilarga xabar yuboradi. Shuning uchun reklama va postda botni ochishga aniq sabab bering: chegirma, katalog yoki buyurtma holati.

## Xulosa

Limit sekundiga 30 ta, guruhga daqiqada 20 ta va fayl 50 MB atrofida. Navbat, retry_after va segmentatsiya — uchta asosiy yechim. Telegramdagi sotuvni tizimga solish uchun [bepul audit](/ariza/) bor.

## Shu mavzuda yana

- [Telegram botda rassilka: mijoz bloklamasligi uchun 7 qoida](/blog/telegram-bot-rassilka-qoidalari/)
- [Telegram bot analitikasi: voronka, voqealar va kogorta](/blog/telegram-bot-analitikasi/)
- [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/)
