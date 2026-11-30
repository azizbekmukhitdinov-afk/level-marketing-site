---
title: Reklama oldidan Telegram kanalni tekshirish: ERR, botlar, narx
description: Telegram kanalda reklama sotib olishdan oldin tekshiruv: ko‘rishlar egri chizig‘i, ERR, bot ko‘rishlar, obunachi sakrashlari, 1000 real ko‘rish narxi va test post.
date: 2026-12-01
slug: reklama-oldidan-kanalni-tekshirish
type: article
tags: Telegram, reklama, kanal tekshiruvi, ERR, posev
key: reklama-oldidan-kanalni-tekshirish
rubric: target
---

Telegram kanalda reklama posti sotib olayotganda siz obunachilar sonini emas, postni ko‘radigan tirik odamlarni sotib olasiz. Kanal 100 ming obunachi bilan maqtansa ham, ularning yarmi bot yoki uxlab yotgan akkaunt bo‘lishi mumkin. Bu maqolada reklama uchun pul to‘lashdan oldin 20–30 daqiqada qilinadigan tekshiruvni ko‘rib chiqamiz: ko‘rishlar egri chizig‘i, ERR, obunachi sakrashlari, 1000 real ko‘rish narxi va birinchi test post.

## Admindan nimalarni so‘rash kerak

Kanal statistikasini faqat adminlar ko‘radi va Telegram uni ma’lum hajmdan katta kanallarga ochadi ([core.telegram.org/api/stats](https://core.telegram.org/api/stats)). Demak, siz ma’lumotni admindan olasiz. Skrinshot tahrirlanishi oson, shuning uchun quyidagilarni ekran yozuvi (video) shaklida so‘rang:

- **Umumiy statistika** oxirgi 30 kun uchun: obunachilar, o‘rtacha ko‘rish, ulashish, bildirishnomasi yoqilganlar ulushi.
- **Obunachilar o‘sishi** va **yangi obunachilar manbalari** grafigi.
- **Tillar** grafigi — auditoriyangiz o‘zbekcha yoki ruscha o‘qishini bilish uchun.
- **Bitta oxirgi postning** ko‘rishlar grafigi (har bir post uchun alohida statistika bor).
- **Avvalgi reklama postlari** havolasi va, iloji bo‘lsa, reklama beruvchilarning kontakti.

Admin bularni ko‘rsatishdan bosh tortsa, bu allaqachon javob. Kanal tanlash va post tayyorlash bo‘yicha asosiy qadamlar [Telegram kanallarda reklama: post sotib olish va o‘lchash](/blog/telegram-kanallarda-reklama/) maqolasida; bu yerda esa chuqurroq tekshiruvga to‘xtalamiz.

## Ko‘rishlar egri chizig‘i: tirik va sun’iy farqi

Har bir post ostidagi ko‘zcha belgisi hammaga ko‘rinadi. Agar 2–3 kunlik postlarning ko‘rishlarini bir necha soat oralig‘ida yozib borsangiz, egri chiziqning shakli ko‘p narsani aytadi.

| Belgi | Tirik kanalda odatda | Sun’iy ko‘rishda ko‘p uchraydi |
|---|---|---|
| Birinchi soatlar | Tez o‘sish, keyin sekinlashish | Bir daqiqada katta bo‘lak yoki zinapoya |
| Keyingi kunlar | Sekin, lekin o‘sishda davom etadi | To‘xtab qoladi, raqam «qotadi» |
| Postlar orasidagi farq | Qiziq post ko‘proq, zerikarlisi kamroq | Hamma postda deyarli bir xil raqam |
| Reaksiya va ulashish | Ko‘rishga mutanosib | Ko‘rish ko‘p, reaksiya deyarli yo‘q |
| Eski postlar | Haftalab sekin qo‘shiladi | Umuman o‘zgarmaydi |

Muhim: bu shakllar umumiy belgilar, aniq me’yor emas. Bitta belgi yetarli emas, kamida ikki-uchtasi bir vaqtda ko‘rinsa, shubha kuchayadi. Masalan, yangiliklar kanalida birinchi soatdagi tez o‘sish normal, sekin o‘qiladigan ekspert kanalida esa egri chiziq tekisroq bo‘ladi.

## ERR va jalb qilish ko‘rsatkichlari

Ikki formula yetarli:

| Ko‘rsatkich | Formula | Nimani ko‘rsatadi |
|---|---|---|
| ERR | 24 soatlik o‘rtacha ko‘rish ÷ obunachilar × 100% | Obunachilarning qancha qismi postni ko‘radi |
| Jalb qilish | (reaksiya + ulashish + izoh) ÷ ko‘rish × 100% | Ko‘rganlarning qanchasi harakat qiladi |

ERR ni oxirgi 20–30 post bo‘yicha hisoblang, reklama postlarini alohida qarang. Universal «yaxshi ERR» raqamini qidirmang: u mavzu, kanal yoshi va hajmiga bog‘liq. Bir xil mavzudagi 4–5 kanalni solishtiring — biri ERR bo‘yicha boshqalardan 2–3 barobar baland yoki past bo‘lsa, sababini so‘rang. ERR juda baland, lekin reaksiyalar kam bo‘lsa, bu ko‘rishlar sotib olinganiga ishora bo‘lishi mumkin. Ko‘rsatkichlarning to‘liq tavsifi — [Telegram kanal statistikasi: o‘qish va oylik hisobot tuzish](/blog/telegram-kanal-statistikasi/).

Statistikadagi yana bir foydali raqam — bildirishnomasi yoqilgan obunachilar ulushi. U kanalni haqiqatan kutib o‘qiydiganlarni ko‘rsatadi va uni sun’iy oshirish qiyinroq.

## Obunachilar sakrashi va manbalar

O‘sish grafigida bir kunda bir necha ming obunachi qo‘shilishi o‘z-o‘zidan yomon emas: kanal boshqa joyda reklama qilingan bo‘lishi mumkin. Savol — manba qayerda?

- **Manba grafigida sakrash ko‘rinadi** (taklif havolasi, boshqa kanal, qidiruv) — normal, ayniqsa o‘sha kunlarda ERR ham ko‘tarilgan bo‘lsa.
- **Sakrash bor, manba tushunarsiz, ERR esa tushib ketgan** — kanalga sifatsiz yoki bot obunachilar qo‘shilgan.
- **Sakrashdan keyin bir necha kun ichida katta chiqish** — obunachilar sun’iy yoki aldamchi giveaway orqali yig‘ilgan.

O‘sish suratini qanday hisoblash va bot belgilari haqida — [Obunachilar o‘sish surati: formula, sof o‘sish va bot belgilari](/blog/obunachilar-osish-surati/).

## Reklama yuklamasi va joylash shartlari

Kanal toza bo‘lsa ham, reklama juda ko‘p bo‘lsa, sizning postingiz boshqalar orasida yo‘qolib ketadi. Oxirgi 7 kunni ko‘rib chiqing va quyidagilarni yozib oling:

- **Kunlik reklama postlari soni.** Kuniga 1–2 ta reklama bilan 5–6 ta reklama o‘rtasida farq katta: ikkinchi holatda obunachilar reklamani varaqlab o‘tishga o‘rganib qolgan.
- **Reklama postlari ERR i.** Reklama postlari oddiy postlardan qanchalik kam ko‘rilishini solishtiring. Farq 2 barobardan katta bo‘lsa, auditoriya reklamaga charchagan.
- **Joylash formati.** Post lentada qancha vaqt birinchi turadi va qancha vaqtdan keyin o‘chiriladi — buni oldindan yozma kelishing. 24 soatdan keyin o‘chiriladigan post uchun kutilayotgan ko‘rishni ham 24 soat bo‘yicha hisoblang.
- **Chiqish vaqti.** Statistikadagi faol soatlar grafigiga qarab, postni auditoriya eng faol bo‘lgan vaqtga qo‘yishni so‘rang.

Bu shartlarni yozishmada qayd etib qo‘ying: keyin natija va’da qilinganidan past chiqsa, chegirma yoki qayta joylash so‘rashga asos bo‘ladi.

## 1000 real ko‘rish narxi

Kanallar narxini obunachilar soni bilan solishtirish xato. To‘g‘ri o‘lchov — 1000 ta real va mos ko‘rish narxi. Bu Telegram uchun moslangan [CPM](/blog/cpm-nima/).

Formula: **post narxi ÷ (kutilayotgan real ko‘rish × mos auditoriya ulushi) × 1000**.

**Shartli misol.** Toshkentdagi IELTS o‘quv markazi uchta kanalni ko‘rib chiqmoqda:

| Kanal | Obunachi | Post narxi | 24 soatlik ko‘rish | Shubhali ulush | Mos auditoriya | 1000 mos ko‘rish narxi |
|---|---|---|---|---|---|---|
| A — umumiy shahar kanali | 120 000 | 1 800 000 so‘m | 9 600 | 30% | 60% | ≈ 446 000 so‘m |
| B — talabalar kanali | 45 000 | 900 000 so‘m | 8 100 | 5% | 80% | ≈ 146 000 so‘m |
| C — ingliz tili maslahatlari | 20 000 | 500 000 so‘m | 5 000 | 0% | 50% | ≈ 200 000 so‘m |

Hisob B kanal uchun: 8 100 × 0,95 ≈ 7 700 real ko‘rish, shundan 80% mos — ≈ 6 160. 900 000 ÷ 6 160 × 1000 ≈ 146 000 so‘m. Eng katta kanal A eng qimmat bo‘lib chiqdi, garchi bir obunachi narxi bo‘yicha u eng arzon ko‘rinsa ham.

## Test post: kichikdan boshlang

Bitta kanalga katta paket olishdan oldin bitta test post sotib oling va uni o‘lchang:

- **1.** Har bir kanal uchun alohida kuzatuv: taklif havolasi, [UTM-belgilar](/blog/utm-belgilar/) yoki alohida promokod.
- **2.** Harakat chaqiruvi — ariza formasi yoki bot havolasi; izohga kod so‘z yozdirish emas.
- **3.** 48 soat davomida ko‘rishlarni, bosishlarni va arizalarni yozib boring.
- **4.** Natijani oldindan belgilangan chegara bilan solishtiring.

**Shartli misol davomi.** O‘quv markazi B kanalda test post chiqardi: 48 soatda 7 900 ko‘rish, botga 96 bosish, 23 ariza, 5 ta o‘quvchi kursga yozildi. Bir ariza narxi 900 000 ÷ 23 ≈ 39 000 so‘m, bir o‘quvchi — 180 000 so‘m. Markaz uchun chegara bir ariza 60 000 so‘m edi, shuning uchun B kanal bilan yangi kreativ bilan yana 2 ta post kelishildi.

Qaror qoidalari:

| Natija | Qaror |
|---|---|
| Ariza narxi chegaradan past | Yana 2–3 post, har safar yangi kreativ |
| Ariza narxi chegaradan 1–1,5 barobar yuqori | Matn va taklifni o‘zgartirib, yana bitta test |
| Real ko‘rish va’da qilinganning 70% idan kam | Chegirma yoki qayta joylash so‘rang |
| 2 ta testda ham ariza yo‘q | Kanalni ro‘yxatdan chiqaring |

## Ko‘p uchraydigan xatolar

- **Statistikani skrinshotda qabul qilish.** Video yoki jonli namoyish so‘rang.
- **Faqat ERR ga qarash.** Ko‘rishlar sotib olingan bo‘lsa, ERR ham chiroyli chiqadi; reaksiya, ulashish va egri chiziq bilan birga qarang.
- **Bir kanalga butun byudjetni berish.** Kamida 3 kanalda test qiling.
- **Postni kanal uslubiga moslashtirmaslik.** Kanalning odatiy ohangidan keskin farq qiladigan reklama yomon o‘qiladi.
- **O‘lchovsiz joylash.** Kuzatuv havolasisiz qaysi kanal ishlaganini bilib bo‘lmaydi.

## Savol-javob

### Admin statistikani ko‘rsatmasa, nima qilish kerak?

Ochiq ma’lumotlardan foydalaning: postlar ostidagi ko‘rishlar, ularning bir necha kunlik o‘zgarishi, reaksiyalar. Lekin kattaroq summa uchun statistikasiz kanalga pul to‘lamang.

### Tashqi analitika servislari ishonchlimi?

Ular ochiq ma’lumotlarni yig‘adi va trendni ko‘rish uchun qulay, lekin admin statistikasi o‘rnini bosmaydi. Ularning hisoblash usuli har xil, shuning uchun bitta servisni tanlab, hamma kanalni shu bilan solishtiring.

### Telegram Ads bilan solishtirsa-chi?

Telegram Ads rasmiy platforma va o‘z qoidalari bor. Qaysi biri mos kelishini [Telegram Ads va kanallarda reklama: qaysi biri sizga mos](/blog/telegram-ads-reklama/) maqolasida taqqoslaganmiz.

### Qancha kanalni tekshirish kerak?

10–15 ta nomzoddan boshlang. Tekshiruvdan keyin odatda 3–5 tasi qoladi, ulardan testda 1–2 tasi ishlaydi.

## Xulosa

Reklama oldidan tekshiruv — atigi yarim soat vaqt oladi, lekin keraksiz xarajatlardan saqlaydi. Statistikani video shaklida so‘rang, ko‘rishlar egri chizig‘i va ERR ni birga o‘qing, narxni 1000 real va mos ko‘rish bo‘yicha solishtiring va har doim kichik test post bilan boshlang. Telegram reklamangizni tartibga solmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — kanallar ro‘yxati va natijalaringizni birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Telegram kanallarda reklama: post sotib olish va o‘lchash](/blog/telegram-kanallarda-reklama/)
- [CPM nima: 1000 ta ko‘rsatish narxi va unga nima ta’sir qiladi](/blog/cpm-nima/)
- [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)
