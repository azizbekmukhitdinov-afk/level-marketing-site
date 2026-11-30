---
title: Telegram taklif havolalari: har bir reklama uchun alohida link
description: Telegram taklif havolalari: har bir reklama va hamkor uchun nomli havola, a’zolik so‘rovlari, muddat va limit, obunachi qayerdan kelganini o‘lchash tartibi.
date: 2026-12-01
slug: telegram-taklif-havolalari
type: article
tags: Telegram, taklif havolasi, reklama, analitika, kanal
key: telegram-taklif-havolalari
rubric: target
---

Telegram kanalga uchta joyda reklama berdingiz, obunachilar soni 900 taga oshdi. Qaysi reklama ishladi? Agar hamma joyga bitta @username berilgan bo‘lsa, bunga javob yo‘q. Telegram’ning qo‘shimcha taklif havolalari aynan shu muammoni yechadi: har bir manbaga o‘z havolasi, o‘z nomi va o‘z hisobi. Bu maqolada havolalarni qanday yaratish, a’zolik so‘rovlari, muddat va limitlar hamda reklama samarasini so‘mda qanday hisoblashni ko‘rib chiqamiz.

## Taklif havolasi nima va u nimani beradi

Har bir kanal va guruhning asosiy taklif havolasi bor. 2021-yildan beri egasi va adminlar qo‘shimcha havolalar yaratishi mumkin: muddati cheklangan, foydalanish soni cheklangan yoki ikkalasi bilan. Telegram blogiga ko‘ra, har bir havola orqali kim qo‘shilganini ko‘rish mumkin — aynan shuning uchun bu funksiya qaysi format o‘sishga yaxshiroq ishlaganini aniqlashga yordam beradi ([Telegram blogi](https://telegram.org/blog/autodelete-inv2)). Havolani QR-kodga ham aylantirish mumkin.

Keyinroq ikki muhim imkoniyat qo‘shildi ([Telegram blogi, 2021](https://telegram.org/blog/shared-media-scrolling-calendar-join-requests-and-more)):

- **Havolaga nom berish.** «Kanal A, 3-dekabr» kabi ichki nom faqat adminlarga ko‘rinadi va havolalarni tartibda saqlaydi.
- **Admin tasdig‘i (a’zolik so‘rovi).** Bunday havoladan kirgan odam darhol qo‘shilmaydi, «qo‘shilish so‘rovi»ni yuboradi. Admin uning ochiq profil rasmlari va bio’sini ko‘rib, tasdiqlaydi yoki rad etadi.

Bot API hujjati aniq limitlarni beradi ([core.telegram.org](https://core.telegram.org/bots/api#createchatinvitelink)): havola nomi 0–32 belgi, a’zolar limiti 1 dan 99 999 gacha, muddat aniq sana-vaqt bilan beriladi. A’zolik so‘rovi yoqilgan havolada a’zolar limitini qo‘yib bo‘lmaydi.

## Havola qayerda yaratiladi

Telegram blogida ko‘rsatilgan yo‘l: kanal yoki guruh profili → «Tahrirlash» → «Taklif havolalari». U yerda «Yangi havola yaratish» bosiladi. Menyu nomlari ilova versiyasiga qarab farq qilishi mumkin.

Yaratishda to‘ldiriladigan maydonlar:

| Maydon | Nima yozish kerak | Misol |
|---|---|---|
| Nom | Manba va sana, 32 belgigacha | ch-onalar-0312 |
| Admin tasdig‘i | Yopiq kanal yoki saralash kerak bo‘lsa yoqing | Mijozlar uchun VIP kanal |
| Muddat | Reklama posti tugagandan keyin bir necha kun | 14 kun |
| Foydalanish limiti | Faqat chegaralangan taklif uchun | 50 ta joy |

Nomlash qoidasini butun jamoa uchun bir xil qiling: manba turi, manba nomi, sana. Shunda uch oydan keyin ham havolalar ro‘yxatini tushunasiz.

## Qachon foydali, qachon foydasiz

Taklif havolalari quyidagi holatlarda eng ko‘p foyda beradi:

- **Kanallarda pullik reklama.** Har bir post uchun alohida havola — eng toza hisob. Reklama joyini tanlash va tekshirish haqida [Telegram kanallarda reklama](/blog/telegram-kanallarda-reklama/) maqolasida yozganmiz.
- **Hamkorlik va o‘zaro reklama.** Hamkor kanaldan aynan nechta odam kelganini ko‘rasiz.
- **Oflayn materiallar.** Do‘kon peshtaxtasidagi QR, tarqatma, mahsulot qadog‘i — har biriga o‘z havolasi.
- **Instagram, sayt, e-mail.** Har bir joyga alohida havola, ayniqsa kanal o‘sish manbalari aralash bo‘lsa.

Cheklovlar ham bor:

- **Ochiq kanalda odam @username orqali to‘g‘ridan-to‘g‘ri qo‘shilishi mumkin.** Qidiruvdan yoki ulashilgan postdan kelganlar hech qaysi havolaga yozilmaydi. Shuning uchun reklama matnida @username emas, aynan taklif havolasini bering.
- **Havola faqat qo‘shilishni sanaydi.** U kim keyin xarid qilganini ko‘rsatmaydi. Buning uchun bot yoki CRM kerak.
- **Telegram Ads’da alohida qoidalar bor.** Rasmiy reklama platformasining o‘z o‘lchash vositalari bor, uni [Telegram Ads](/blog/telegram-ads-reklama/) maqolasida ko‘rib chiqing.

## A’zolik so‘rovlari: filtr va sotuv vositasi

A’zolik so‘rovi faqat «kim kiradi» degan nazorat emas. U sotuv uchun ham ishlaydi:

- **Yopiq mijozlar kanali.** Faqat xarid qilganlarni tasdiqlaysiz — taklif qiymati oshadi.
- **B2B guruh.** Diler yoki ulgurji xaridorlar uchun: tasdiqlashdan oldin kompaniya nomini tekshirasiz.
- **Bot orqali avtomatik ishlov.** Bot admin bo‘lsa va kerakli huquqqa ega bo‘lsa, so‘rovlarni qabul qiladi va tasdiqlaydi. Bot API’ga ko‘ra, so‘rov ichida qaysi taklif havolasi ishlatilgani keladi, bot esa so‘rov ko‘rib chiqilguncha 5 daqiqa davomida foydalanuvchiga xabar yuborishi mumkin ([core.telegram.org](https://core.telegram.org/bots/api#chatjoinrequest)). Shu oynada salomlashib, bitta savol berish mumkin.

Ehtiyot bo‘ling: ochiq reklama kanaliga a’zolik so‘rovi qo‘ysangiz, odamlarning bir qismi kutib o‘tirmaydi. Oddiy kanal uchun so‘rovni faqat haqiqiy filtr kerak bo‘lsa yoqing.

## Obunachi qayerdan kelganini so‘mda o‘lchash

Havolalar qo‘shilishlar sonini beradi. Pulni to‘g‘ri sarflash uchun uchta raqam kerak:

| Ko‘rsatkich | Formula | Nima deydi |
|---|---|---|
| Qo‘shilish narxi | Reklama xarajati / havoladan qo‘shilganlar | Eng arzon trafik qayerda |
| Qolgan obunachi narxi | Xarajat / 30 kundan keyin qolganlar | Auditoriya sifati |
| Ariza narxi | Xarajat / shu manbadan kelgan arizalar | Pul qayerda qaytadi |

Ikkinchi va uchinchi raqamni olish uchun bot kerak. Bot kanalda admin bo‘lsa, Telegram unga a’zolik o‘zgarishlari haqida xabar beradi va unda qaysi taklif havolasi ishlatilgani ham bo‘ladi ([Bot API, ChatMemberUpdated](https://core.telegram.org/bots/api#chatmemberupdated)). Bot har bir foydalanuvchini havola nomi bilan yozib qo‘yadi, keyin chiqib ketganlarni belgilaydi. Shu odam keyinroq botda ariza qoldirsa, ariza manbasi avtomatik ma’lum bo‘ladi. Botdagi havolalarga start parametri qo‘shish mumkin — Telegram hujjatiga ko‘ra, u 64 belgigacha bo‘ladi ([core.telegram.org](https://core.telegram.org/bots/features#deep-linking)). Kanal obunachilarini botga olib o‘tish usullari [alohida maqolada](/blog/kanal-obunachilarini-botga-otkazish/).

## Shartli misol: Yunusoboddagi stomatologiya

Quyidagi raqamlar — shartli misol. Klinika kanalida 3 000 obunachi bor. Bir oyda beshta manbadan obunachi jalb qilindi, har biriga alohida nomli havola berildi.

| Manba | Xarajat, so‘m | Qo‘shildi | 30 kundan keyin qoldi | Ariza | Qo‘shilish narxi | Ariza narxi |
|---|---|---|---|---|---|---|
| A kanal (onalar uchun) | 1 200 000 | 260 | 210 | 9 | 4 615 | 133 333 |
| B kanal (shahar yangiliklari) | 2 000 000 | 540 | 300 | 5 | 3 704 | 400 000 |
| C kanal (salomatlik) | 900 000 | 120 | 105 | 6 | 7 500 | 150 000 |
| Instagram bio | 0 | 80 | 74 | 4 | — | — |
| Qabulxonadagi QR | 0 | 150 | 140 | 7 | — | — |

Faqat qo‘shilish narxiga qarasangiz, B kanal eng yaxshisi: 3 704 so‘m. Lekin 30 kundan keyin uning 44 foizi chiqib ketgan, ariza narxi esa 400 000 so‘m — A kanaldan uch baravar qimmat. Keyingi oy byudjetni A va C kanallarga ko‘chirish mantiqan to‘g‘ri. Shuni ham ko‘ring: bepul manbalar — QR va Instagram — eng «sodiq» obunachilarni bergan, chunki ular klinikani allaqachon biladi.

Bitta oy natijasi tasodif bo‘lishi mumkin, shuning uchun qarorni 2–3 ta reklama sikli bo‘yicha qiling. Bir nechta manba ta’sirini qanday baholash haqida [atributsiya modellari](/blog/atributsiya-modellari/) maqolasini o‘qing.

## Qadamma-qadam reja

1. **Manbalar ro‘yxati.** Oy davomida qayerdan obunachi kutasiz: reklama postlari, hamkorlar, Instagram, sayt, oflayn.
2. **Nomlash qoidasi.** Masalan: «ad-kanalnomi-sana», «qr-filial», «ig-bio».
3. **Har bir manbaga havola.** Reklama posti uchun muddatni 2–3 hafta qo‘ying — eski havola boshqa joyda paydo bo‘lsa, hisob buzilmaydi.
4. **Jadval.** Har bir havola uchun xarajat va sana. Saytga olib boradigan havolalarga [UTM-belgilar](/blog/utm-belgilar/) qo‘shing.
5. **Bot ulash.** Qo‘shilish, chiqib ketish va arizalarni havola nomi bilan yozib boradi.
6. **30 kundan keyin hisob.** Uchta raqam: qo‘shilish narxi, qolgan obunachi narxi, ariza narxi.
7. **Qaror.** Eng yaxshi ariza narxiga ega manbaga byudjetni ko‘paytiring, eng yomoniga — to‘xtating.

## Ko‘p uchraydigan xatolar

- **Hamma reklamaga bitta havola.** Natija bor, lekin qaysi pul ishlagani noma’lum.
- **Nomsiz havolalar.** Ro‘yxatda 20 ta bir xil ko‘rinadigan havola — uch oydan keyin hech kim tushunmaydi.
- **Asosiy havolani tarqatish.** Uni bekor qilsangiz, eski postlardagi barcha havolalar ishlamay qoladi. Tarqatish uchun doim qo‘shimcha havola ishlating.
- **Faqat obunachi sonini taqqoslash.** Arzon obunachi qimmat mijozga aylanishi mumkin.
- **Reklama matnida @username.** Bunda reklama orqali kelganlar «qidiruvdan kelganlar» bilan aralashib ketadi.

## Savol-javob

### Taklif havolasi ochiq kanalda ham ishlaydimi?

Ha, qo‘shimcha havolalarni ochiq kanal uchun ham yaratish mumkin. Lekin @username orqali kirganlar havolaga yozilmaydi, shuning uchun reklamada aynan havolani bering.

### Havolani bekor qilsam, obunachilar chiqib ketadimi?

Yo‘q. Bekor qilingan havola orqali yangi odam qo‘shila olmaydi, lekin allaqachon qo‘shilganlar kanalda qoladi.

### Nechta qo‘shimcha havola yaratish mumkin?

Biz Telegram’ning rasmiy sahifalarida aniq limitni topmadik. Amalda har bir reklama posti uchun alohida havola yetarli bo‘ladi; ilova cheklov qo‘ysa, eski va muddati o‘tgan havolalarni o‘chiring.

### Pullik obuna havolasi nima?

Bot API’da kanal uchun Telegram Stars’da oylik to‘lovli havolalar ham tasvirlangan: obuna muddati 30 kun, narxi 1 dan 10 000 Stars’gacha. Bu alohida biznes model, uni tanlashdan oldin ilovadagi joriy shartlarni tekshiring.

## Xulosa

Nomli taklif havolasi — Telegram’dagi eng arzon analitika vositasi: u bepul, bir daqiqada yaratiladi va har bir reklama so‘mini manbaga bog‘laydi. Unga bot va oddiy jadval qo‘shsangiz, «qaysi kanal obunachi beradi» degan savoldan «qaysi kanal mijoz beradi» degan savolga o‘tasiz. Telegram reklamangizni shu tarzda o‘lchashni yo‘lga qo‘ymoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Telegram kanallarda reklama: post sotib olish va o‘lchash](/blog/telegram-kanallarda-reklama/)
- [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)
- [Telegram Ads va kanallarda reklama: qaysi biri sizga mos](/blog/telegram-ads-reklama/)
