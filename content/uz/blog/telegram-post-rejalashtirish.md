---
title: Telegram’da post rejalashtirish: kechiktirilgan va ovozsiz post
description: Telegram kanalda postni oldindan rejalashtirish: kechiktirilgan xabar qayerda, ovozsiz post, «onlayn bo‘lganda yuborish», cheklovlar va bir haftalik reja shabloni.
date: 2026-12-01
slug: telegram-post-rejalashtirish
type: article
tags: Telegram, kanal, post rejalashtirish, kontent-reja, SMM
key: telegram-post-rejalashtirish
rubric: smm
---

Telegram kanal yuritadigan ko‘p biznesda post «vaqt topilganda» chiqadi: ertalab tez-tez, tushdan keyin hech narsa, shanba kuni esa unutiladi. Holbuki Telegram’ning o‘zida tashqi servissiz postni oldindan rejalashtirish imkoniyati bor. Bu maqolada kechiktirilgan postlar qayerda joylashganini, ovozsiz post va «onlayn bo‘lganda yuborish» qachon kerakligini, cheklovlarni va bir haftalik reja shablonini ko‘rib chiqamiz.

## Kechiktirilgan post qayerda

Telegram blogida yozilganidek, yuborish tugmasini bosib turganda ochiladigan menyuda «Xabarni rejalashtirish» bandi bor va u xabarni belgilangan vaqtda avtomatik yuboradi ([telegram.org/blog/scheduled-reminders-themes](https://telegram.org/blog/scheduled-reminders-themes)). Kanalda bu shunday ishlaydi:

- **1.** Kanalda postni odatdagidek yozing: matn, rasm, video yoki albom.
- **2.** Telefonda yuborish tugmasini bosib turing; kompyuter ilovasida tugmaga sichqonchaning o‘ng tugmasi bilan bosing.
- **3.** «Xabarni rejalashtirish»ni tanlang, sana va vaqtni belgilang.
- **4.** Post kiritish maydoni yonida kalendar belgisi ostidagi «Rejalashtirilgan xabarlar» ro‘yxatiga tushadi. U yerda postni tahrirlash, vaqtini o‘zgartirish, darhol yuborish yoki o‘chirish mumkin.

Menyu nomlari va joylashuvi ilova versiyasi va qurilmaga qarab farq qiladi, shuning uchun bandlarni ilovangizda tekshiring. Post Telegram serveridan yuboriladi: belgilangan vaqtda telefoningiz o‘chiq bo‘lsa ham chiqadi. Post chiqqanda sizga kalendar belgili bildirishnoma keladi.

Rejalashtirilgan postni faqat kanal adminlari ko‘radi; obunachilar uni belgilangan vaqtgacha ko‘rmaydi. Bir nechta admin ishlasa, kim qaysi postni rejalashtirganini ro‘yxatdan kuzatib boring.

## Ovozsiz post: qachon kerak

Yuborish tugmasini bosib turganda yana bir band bor — ovozsiz yuborish. Telegram tushuntirishicha, qabul qiluvchi bildirishnomani odatdagidek oladi, lekin telefoni ovoz chiqarmaydi ([telegram.org/blog/silent-messages-slow-mode](https://telegram.org/blog/silent-messages-slow-mode)).

Biznes uchun foydali holatlar:

- **Kech yoki erta postlar.** 22:00 dan keyin yoki 08:00 gacha chiqadigan post obunachini bezovta qilmasin.
- **Ikkinchi darajali postlar.** Kun davomida bir nechta post bo‘lsa, asosiysini ovozli, qolganlarini ovozsiz qiling.
- **Tuzatishlar.** Avvalgi postdagi xatoni tuzatuvchi qisqa xabar.

Bildirishnomalar bilan haddan oshirish obunachilarni kanal ovozini butunlay o‘chirishga undaydi. Kanal statistikasida bildirishnomasi yoqilgan obunachilar ulushi ko‘rinadi — bu ulush pasaysa, ovozli postlar sonini qisqartiring. Statistikani o‘qish tartibi — [Telegram kanal statistikasi: o‘qish va oylik hisobot tuzish](/blog/telegram-kanal-statistikasi/).

## «Onlayn bo‘lganda yuborish» — faqat shaxsiy chatda

Bu funksiya kanal uchun emas. Telegram dasturchilar hujjatiga ko‘ra «onlayn bo‘lganda yuborish» faqat foydalanuvchi bilan shaxsiy chatda ishlaydi: suhbatdosh onlayn bo‘lsa, xabar darhol ketadi, aks holda u qaytib kirganda yuboriladi. Suhbatdosh «oxirgi marta ko‘rilgan» vaqtini yashirgan bo‘lsa, bu usul ishlamaydi ([core.telegram.org/api/scheduled-messages](https://core.telegram.org/api/scheduled-messages)).

Biznesda u B2B mijoz yoki hamkor bilan yozishmada qulay: tijorat taklifi yoki eslatma tunda emas, odam telefonini ochgan paytda kelib tushadi va chat tepasida turadi. Shaxsiy chatlarda avtomatik javob va ish vaqtini sozlash haqida — [Telegram Business: ish vaqti, salomlashuv va tezkor javoblar](/blog/telegram-business/).

## Takrorlanuvchi postlar va eslatmalar

Telegram API hujjatida xabarni muntazam qayta yuborish (masalan, har kuni yoki har hafta) imkoniyati tasvirlangan va u faqat Premium foydalanuvchilar uchun ekani aytilgan ([core.telegram.org/api/scheduled-messages](https://core.telegram.org/api/scheduled-messages)). Bu band sizning ilovangizda va kanal uchun mavjudligini o‘zingiz tekshiring.

Yana bir foydali usul — «Saqlangan xabarlar»ga rejalashtirilgan xabar eslatma bo‘lib keladi. SMM menejer «payshanba 10:00 — dam olish kunlari aksiyasi narxini tekshirish» kabi eslatmalarni shu yerga qo‘yib qo‘yishi mumkin.

## Cheklovlar va tuzoqlar

| Cheklov | Nima bilish kerak | Amaliy qoida |
|---|---|---|
| Rejalashtirilgan postlar soni | API’da «juda ko‘p rejalashtirilgan xabar» xatosi bor, aniq son yordam markazida e’lon qilinmagan | 1–2 hafta oldinga rejalashtiring |
| Qancha oldinga | Juda uzoq sana uchun ham xato bor | Bir oydan uzoqni rejalashtirmang |
| Botlar | API’ga ko‘ra botlar xabarni rejalashtira olmaydi | Bot orqali qilinadigan tugmali postlar uchun botning o‘z navbatidan foydalaning |
| Juda yaqin vaqt | 10 soniyadan kam qolgan bo‘lsa, xabar darhol oddiy xabar sifatida ketadi | Kamida bir necha daqiqa oldin rejalashtiring |
| Kontent eskirishi | Narx, aksiya muddati, ish vaqti o‘zgarishi mumkin | Har dushanba navbatni qayta ko‘rib chiqing |

Manbalar: [core.telegram.org/method/messages.sendMessage](https://core.telegram.org/method/messages.sendMessage) va [core.telegram.org/api/scheduled-messages](https://core.telegram.org/api/scheduled-messages). Tugmali postlar bot orqali yaratiladi — tartibi [Kanaldagi tugmali post: bot orqali joylash va bosishni sanash](/blog/kanalda-tugmali-post/) maqolasida.

## Bir haftalik reja shabloni

Vaqtni taxmin bilan emas, statistikadagi «faol soatlar» grafigi bo‘yicha tanlang. Quyidagi jadval — kafe uchun shartli misol:

| Kun | Vaqt | Post turi | Ovoz | Maqsad |
|---|---|---|---|---|
| Dushanba | 11:30 | Haftalik biznes-lanch menyusi | Ovozli | Tushlik buyurtmalari |
| Seshanba | 18:30 | Oshpaz haqida video | Ovozsiz | Ishonch |
| Chorshanba | 11:30 | Kun taomi + narx | Ovozli | Buyurtma |
| Payshanba | 18:30 | Mijoz fikri | Ovozsiz | Ijtimoiy isbot |
| Juma | 12:00 | Dam olish kunlari bron | Ovozli | Stol bron qilish |
| Shanba | 10:00 | Nonushta menyusi | Ovozsiz | Tashrif |
| Yakshanba | 19:00 | So‘rovnoma: keyingi hafta taomi | Ovozsiz | Jalb qilish |

Post g‘oyalarini tez to‘plash uchun [AI bilan bir oylik kontent-reja 1 soatda](/blog/ai-bilan-kontent-reja/) usulidan foydalanish mumkin.

## Shartli misol: kafe kanali

Chilonzordagi kafe kanalida 6 000 obunachi bor. Ilgari menejer har kuni postni «bo‘sh vaqtda» yozardi: kuniga o‘rtacha 25 daqiqa, haftasiga 7 × 25 = 175 daqiqa. Postlar 09:00 dan 23:00 gacha tartibsiz chiqardi, o‘rtacha 24 soatlik ko‘rish — 900.

Yangi tartib: har dushanba 60 daqiqada haftaning 7 posti yoziladi va rejalashtiriladi, keyin har kuni 5 daqiqa izohlarga javob va navbatni tekshirish uchun ketadi: 60 + 7 × 5 = 95 daqiqa. Haftasiga ≈ 80 daqiqa tejaladi. Postlar faol soatlarga (11:30 va 18:30) ko‘chirilgach, o‘rtacha ko‘rish 900 dan 1 100 ga chiqdi deylik — bu shartli raqam; o‘z kanalingizda 3–4 hafta davomida solishtirib ko‘ring.

Qanday o‘lchash: 2 hafta eski tartibda, 2 hafta yangi tartibda ishlang va har bir postning 24 soatlik ko‘rishini jadvalga yozing. Farq 10% dan kam bo‘lsa, vaqtning ta’siri kichik — asosiy foyda tejalgan ish vaqti.

## Bosqichma-bosqich: rejalashtirishni yo‘lga qo‘yish

- **1.** Statistikadan faol soatlarni aniqlang.
- **2.** Haftalik jadval tuzing: kun, vaqt, post turi, ovozli yoki ovozsiz.
- **3.** Bir kunni «yozish kuni» qilib belgilang va haftaning hamma postini shu kuni tayyorlang.
- **4.** Har bir postni rejalashtiring va ro‘yxatda vaqtlarni tekshiring.
- **5.** Har kuni post chiqqandan keyin 30–60 daqiqa ichida izohlarga javob bering.
- **6.** Oy oxirida ko‘rishlar va obunachilar chiqishini oldingi oy bilan solishtiring.

Instagram uchun shunga o‘xshash jarayon — [Instagram’da post rejalashtirish: ilova va Meta Business Suite](/blog/instagram-post-rejalashtirish/).

## Ko‘p uchraydigan xatolar

- **Navbatni unutish.** Narx o‘zgardi, aksiya bekor bo‘ldi, lekin rejalashtirilgan post eski narx bilan chiqdi.
- **Hamma postni ovozli qilish.** Obunachilar kanal ovozini o‘chiradi.
- **Bir vaqtga bir nechta post qo‘yish.** Ketma-ket chiqqan postlar bir-birining ko‘rishini «yeydi»; ular orasida kamida 2–3 soat qoldiring.
- **Rejalashtirib, javob bermaslik.** Post avtomatik chiqadi, lekin izohlar va savollarga odam javob berishi kerak.
- **Muhim kunlarni hisobga olmaslik.** Bayram, motam yoki shahar uchun muhim voqea kuni reklama posti noo‘rin bo‘lishi mumkin — shunday kunlarda navbatni qayta ko‘ring.

## Savol-javob

### Rejalashtirilgan postni boshqa admin ko‘radimi?

Ha, kanal adminlari rejalashtirilgan xabarlar ro‘yxatini ko‘radi va boshqarishi mumkin, obunachilar esa ko‘rmaydi. Admin huquqlarini kimga berishni oldindan o‘ylab chiqing.

### Telefon o‘chiq bo‘lsa, post chiqadimi?

Ha. Rejalashtirilgan xabar Telegram serverida saqlanadi va belgilangan vaqtda yuboriladi.

### Kanalga «onlayn bo‘lganda yuborish» ishlatsa bo‘ladimi?

Yo‘q. Bu funksiya faqat bitta foydalanuvchi bilan shaxsiy chatda ishlaydi.

### Albom yoki video postni rejalashtirsa bo‘ladimi?

Ha, rejalashtirish menyusi oddiy yuborish bilan bir joyda, shuning uchun rasm, video va albomlar uchun ham ochiladi. Katta videoni oldindan yuklab, chiqish vaqtigacha ro‘yxatda tekshirib qo‘ying.

## Xulosa

Telegram’ning ichki rejalashtirish vositasi kanalni tartibli yuritish uchun yetarli: haftalik reja, faol soatlarga mos vaqt, asosiy postlar ovozli, qolganlari ovozsiz, va har dushanba navbatni tekshirish. Kanalingiz qaysi vaqtda va qanday kontent bilan yaxshiroq ishlashini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — statistikangizni birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Telegram kanal statistikasi: o‘qish va oylik hisobot tuzish](/blog/telegram-kanal-statistikasi/)
- [AI bilan bir oylik kontent-reja 1 soatda](/blog/ai-bilan-kontent-reja/)
- [Instagram’da post rejalashtirish: ilova va Meta Business Suite](/blog/instagram-post-rejalashtirish/)
