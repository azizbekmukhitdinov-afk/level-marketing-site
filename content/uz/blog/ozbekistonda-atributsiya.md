---
title: O‘zbekistonda atributsiya: Telegram, qo‘ng‘iroq va naqd to‘lov
description: Mijoz Instagram’da ko‘radi, Telegram’da yozadi, naqd to‘laydi. Bunday sharoitda sotuvni kanalga qanday bog‘lash: signallar, savol, promokod va birlashtirish qoidasi.
date: 2026-12-01
slug: ozbekistonda-atributsiya
type: article
tags: atributsiya, analitika, Telegram, CRM, promokod
key: ozbekistonda-atributsiya
rubric: target
---

Darsliklardagi atributsiya «klik → saytdagi forma → onlayn to‘lov» zanjiriga qurilgan. O‘zbekistonda esa odatiy xaridor reklamani Instagram’da ko‘radi, profilga kiradi, Telegram’da yozadi, keyin qo‘ng‘iroq qiladi va do‘konda naqd to‘laydi. Bu zanjirning yarmi hech qanday reklama kabinetida ko‘rinmaydi. Ushbu maqolada mahalliy sharoitda sotuvni kanalga bog‘lashning amaliy tizimini ko‘rib chiqamiz: qaysi signallarni yig‘ish, ularni qanday birlashtirish va noma’lum qismni nima qilish.

## Nega standart atributsiya bu yerda uziladi

Reklama platformalari faqat o‘zlari ko‘rgan harakatni hisoblaydi: klik, forma, saytdagi hodisa. [Atributsiya modellari](/blog/atributsiya-modellari/) — oxirgi klik, birinchi klik, data-driven — shu ko‘rinadigan qism ichida ishlaydi. Muammo modelda emas, ma’lumot yo‘qligida. Quyidagi jadvalda mahalliy zanjirning odatiy bo‘g‘inlari va har birida nima yo‘qolishi ko‘rsatilgan.

| Bo‘g‘in | Nima bo‘ladi | Kabinetda ko‘rinadimi | Nima yo‘qoladi |
|---|---|---|---|
| Instagram reklama yoki Reels | Odam ko‘radi, profilga kiradi | Qisman (ko‘rish, profilga o‘tish) | Kim keyin yozganini bilmaymiz |
| Telegram’ga yozish | Profildagi havola yoki qidiruv orqali | Yo‘q | Qaysi reklamadan kelgani |
| Telefon qo‘ng‘irog‘i | Raqamni profil yoki 2GIS’dan oladi | Yo‘q | Manba umuman qayd etilmaydi |
| Tanishning tavsiyasi | «Do‘stim aytdi» | Yo‘q | Tavsiya qaysi xariddan boshlangani |
| Naqd yoki terminal orqali to‘lov | Do‘kon yoki ofisda | Yo‘q | Lid bilan sotuv bog‘lanmaydi |

Natijada kabinet bitta raqamni, CRM boshqa raqamni, kassa uchinchi raqamni ko‘rsatadi. Bu farqlarning texnik sabablari alohida [kabinet va CRM taqqoslash](/blog/kabinet-va-crm-lidlar/) maqolasida tahlil qilingan. Bu yerda esa boshqa savol: uzilgan zanjirni qanday qilib yetarlicha aniq tiklash mumkin?

## Oltita signal: nima yig‘iladi va qanchalik ishonchli

Bitta mukammal vosita yo‘q. Shuning uchun bir nechta arzon signal yig‘iladi va ular ma’lum tartibda birlashtiriladi. Signallarni ikki turga ajratamiz: «qattiq» (texnik jihatdan qayd etiladi) va «yumshoq» (mijoz yoki menejer so‘zidan).

| Signal | Turi | Nimani ushlaydi | Zaif tomoni |
|---|---|---|---|
| UTM belgilangan havola + sayt formasi | Qattiq | Saytga kelgan klik manbasi | Telegram va qo‘ng‘iroqqa o‘tganda yo‘qoladi |
| Telegram bot uchun start-parametrli havola | Qattiq | Qaysi post yoki reklamadan botga kirgani | Faqat bot orqali yozganlar uchun |
| Har bir kanal uchun alohida telefon raqami | Qattiq | Qaysi kanaldan qo‘ng‘iroq qilgani | Raqam do‘stga uzatilsa aralashadi |
| Kanalga xos promokod | Qattiq | To‘lov paytida manba | Promokodlar internetda tarqalib ketadi |
| «Biz haqimizda qayerdan eshitdingiz?» savoli | Yumshoq | Mijozning o‘zi eslagan manba | Xotira oxirgi yoki eng yorqin kontaktni aytadi |
| Menejerning CRM’dagi izohi | Yumshoq | Suhbat konteksti | Menejer ko‘pincha standart variantni tanlaydi |

Bir nechta texnik tafsilot. UTM parametrlari (utm_source, utm_medium, utm_campaign va boshqalar) va ularning qiymatlari katta-kichik harfga sezgir: Google Analytics yordamida `google` va `Google` ikki xil manba sifatida ko‘rinishi aytilgan ([Google Analytics yordami](https://support.google.com/analytics/answer/10917952)). Telegram botiga havolada start-parametr uzatish mumkin: unda lotin harflari, raqamlar, pastki chiziq va defis ishlatiladi, uzunligi 64 belgigacha ([Telegram hujjatlari](https://core.telegram.org/bots/features#deep-linking)). Demak, har bir reklama yoki kanal posti uchun `t.me/sizning_bot?start=ig_reels_dekabr` kabi alohida havola qilib, botga kim qayerdan kirganini qayd etish mumkin. Bu usul haqida [Telegram bot orqali arizalar](/blog/telegram-bot-orqali-arizalar/) maqolasida batafsil yozilgan.

Promokodlar esa naqd to‘lov uchun eng kuchli ko‘prik: kassada ham ishlaydi. Ularni kanallar bo‘yicha qanday taqsimlash va tarqalib ketishdan himoyalash [promokod marketingda](/blog/promokod-marketing/) maqolasida ko‘rib chiqilgan.

## «Qayerdan eshitdingiz?» savolini to‘g‘ri berish

Bu eng arzon signal, lekin ko‘pincha eng yomon yig‘iladi. Menejer savolni bermaydi yoki ro‘yxatdan birinchi variantni bosadi. To‘g‘ri yig‘ish uchun to‘rtta qoida bor.

- **Savol vaqti.** Birinchi suhbatning boshida, ism va ehtiyojdan keyin so‘raladi. Sotuvdan keyin so‘rasangiz, mijoz faqat oxirgi kontaktni eslaydi.
- **Ochiq savol, yopiq qayd.** Mijozga variantlar o‘qib berilmaydi, u o‘z so‘zi bilan javob beradi. Menejer esa CRM’da qat’iy ro‘yxatdan tanlaydi: Instagram reklama, Instagram profil, Google qidiruv, Telegram kanal, 2GIS, tavsiya, ko‘chadagi reklama, boshqa.
- **Aniqlashtiruvchi savol.** «Instagram» javobidan keyin: «Reklamani ko‘rdingizmi yoki sahifamizni o‘zingiz topdingizmi?». «Tavsiya» javobidan keyin: «Kim tavsiya qildi?» — bu [sarafan marketing](/blog/sarafan-marketing/) tizimi uchun ham kerak.
- **Bo‘sh qoldirish taqiqlanadi.** Maydon majburiy, «bilmayman» alohida variant sifatida bor. «Bilmayman» ulushi ham nazorat qilinadigan ko‘rsatkich.

## Signallarni birlashtirish: ustuvorlik qoidasi

Bitta lidda bir nechta signal bo‘lishi mumkin va ular bir-biriga zid kelishi mumkin. Masalan, mijoz Telegram botga Google reklamasidagi havola orqali kirgan, lekin savolga «Instagram’da ko‘rdim» deb javob bergan. Qaysi biriga ishonish kerak? Biz quyidagi tartibni tavsiya qilamiz:

1. Qattiq signal bor bo‘lsa — u asosiy manba hisoblanadi (promokod, start-parametr, alohida raqam, UTM).
2. Qattiq signal yo‘q bo‘lsa — mijozning aniqlashtirilgan javobi olinadi.
3. Ikkalasi ham yo‘q bo‘lsa — lid «noma’lum» bo‘lib qoladi, menejerning taxmini yozilmaydi.
4. Yumshoq signal qattiq signalga zid bo‘lsa, ikkalasi ham saqlanadi: asosiysi qattiq, ikkinchisi «yordamchi manba» maydoniga. Bu kanallar bir-biriga qanday yordam berishini ko‘rsatadi.

Noma’lum lidlar oyiga bir marta aniq manbali lidlar ulushiga proporsional taqsimlanadi. Lekin bitta shart bor: agar noma’lum ulushi 25% dan oshsa, avval yig‘ish jarayonini tuzatish kerak. Aks holda siz hisob emas, taxmin taqsimlaysiz.

## Ishlangan misol

Shartli misol. Toshkentdagi mebel saloni bir oyda reklamaga 20 mln so‘m sarfladi: Instagram reklamasi 12 mln, Google qidiruv 5 mln, Telegram kanallaridagi postlar 3 mln. Oy davomida 120 ta sotuv bo‘ldi, ko‘pchiligi salonda naqd yoki karta orqali to‘langan.

CRM’dagi ma’lumotlar: 45 ta sotuvda qattiq signal bor (promokod, botdagi start-parametr yoki alohida raqam), 55 tasida faqat mijoz javobi, 20 tasida hech narsa yo‘q (noma’lum ulushi 17%, ya’ni chegaradan past).

| Kanal | Qattiq signal | Mijoz javobi | Jami aniq | Noma’lumdan ulush | Yakuniy sotuv | Xarajat | Bir sotuv narxi |
|---|---|---|---|---|---|---|---|
| Instagram reklama | 22 | 30 | 52 | 10 | 62 | 12 mln | ~194 ming so‘m |
| Google qidiruv | 10 | 8 | 18 | 4 | 22 | 5 mln | ~227 ming so‘m |
| Telegram kanallar | 13 | 7 | 20 | 4 | 24 | 3 mln | 125 ming so‘m |
| Tavsiya | 0 | 10 | 10 | 2 | 12 | 0 | — |
| **Jami** | **45** | **55** | **100** | **20** | **120** | **20 mln** | **~167 ming so‘m** |

Noma’lum 20 ta sotuv aniq 100 ta sotuvdagi ulushga ko‘ra taqsimlangan: Instagram 52%, ya’ni 10,4 ≈ 10 ta, va hokazo.

Bu jadvaldan nimani ko‘ramiz? Agar faqat mijoz javobiga tayanganda, Google bor-yo‘g‘i 8 ta sotuv olib kelgandek bo‘lardi va bitta sotuv narxi 600 ming so‘mdan oshardi. Qattiq signallar esa Google’dan kelganlarning bir qismi «Instagram’da ko‘rdim» deyishini ko‘rsatdi: ular brendni oldin ko‘rgan, lekin qidiruv orqali kelgan. Telegram kanallari esa eng arzon sotuvni berdi — lekin 3 mln so‘mlik byudjet kichik, uni ikki baravar oshirish ham shuncha natija beradi, deb kafolat yo‘q. Keyingi oy uchun qaror: Telegram’ni 5 mln gacha bosqichma-bosqich oshirib, bir sotuv narxi qanday o‘zgarishini kuzatish.

## Uchta tipik xato

- **Kabinet raqamini haqiqat deb qabul qilish.** Platformalar o‘z atributsiya oynasi bo‘yicha hisoblaydi va bir sotuvni ikki kanal ham «o‘ziniki» deb hisoblashi mumkin. Kabinet ma’lumoti — signallardan biri, xolos.
- **«Instagram» variantini hamma narsaga ishlatish.** Mijozlarning ko‘pchiligi brendni Instagram’da ko‘rgan bo‘ladi, shuning uchun bu javob qidiruv, 2GIS va tavsiya hissasini yashiradi. Aniqlashtiruvchi savolsiz bu kanal har doim oshib ko‘rinadi.
- **Sotuvni lidga bog‘lamaslik.** Naqd to‘lov kassada qayd etiladi, lid esa CRM’da. Ular telefon raqami yoki bitim raqami orqali bog‘lanmasa, siz lid manbasini bilasiz, lekin qaysi manba pul olib kelganini bilmaysiz. CRM sotuvlarini reklama tizimiga qaytarish haqida [Meta oflayn konversiyalar](/blog/meta-oflayn-konversiyalar/) maqolasida yozilgan.

## Savol-javob

### Kichik biznesga bularning hammasi kerakmi?

Oyiga 50 dan kam lid bo‘lsa, ikkita narsa yetarli: majburiy «qayerdan eshitdingiz» maydoni va har bir kanal uchun alohida Telegram havola yoki promokod. Qolgan signallarni lidlar ko‘payganda qo‘shasiz.

### Mijoz javobiga qanchalik ishonish mumkin?

Yo‘nalish uchun — ha, aniq hisob uchun — ehtiyotkorlik bilan. Mijoz odatda eng yorqin yoki oxirgi kontaktni eslaydi. Shuning uchun javob qattiq signal bilan solishtiriladi va ziddiyatlar alohida saqlanadi: ular qaysi kanallar birgalikda ishlashini ko‘rsatadi.

### Tavsiya kanaliga qanday xarajat yozish kerak?

To‘g‘ridan-to‘g‘ri reklama xarajati yo‘q, lekin u tekin ham emas: xizmat sifati va tavsiya dasturi bonuslari xarajat hisoblanadi. Eng muhimi — tavsiya ulushini oyma-oy kuzatish. U pasaysa, bu reklamadan oldin xizmatni tekshirish kerakligini bildiradi.

### Bu usul reklamaning haqiqiy ta’sirini ko‘rsatadimi?

Yo‘q, u kimning qaysi kanaldan kelganini ko‘rsatadi. Reklama bo‘lmaganda ham shu sotuv bo‘larmidi, degan savolga faqat test javob beradi — bu haqida [inkrementallik va lift test](/blog/inkrementallik-lift-test/) maqolasida yozilgan.

## Xulosa

O‘zbekistonda atributsiya — bu bitta vosita emas, bir nechta arzon signalni intizom bilan yig‘ish: UTM, Telegram start-parametr, alohida raqamlar, promokodlar va to‘g‘ri berilgan savol. Ularni aniq ustuvorlik qoidasi bilan birlashtiring, noma’lum ulushini 25% dan past saqlang va har bir sotuvni lidga bog‘lang. Shunda byudjet qarorlari taxminga emas, raqamga tayanadi. Agar sizning sotuvlaringiz qaysi kanaldan kelayotganini bilmasangiz, Level Marketing’ning bepul auditiga yoziling — hozirgi ma’lumotlaringizdan nimani tiklash mumkinligini birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Marketing ma’lumotlari sifati: oylik 20 daqiqalik audit](/blog/marketing-malumotlari-sifati/)
- [Oflayn reklama natijasini o‘lchash: QR, promokod va CRM](/blog/oflayn-reklama-natijasi/)
- [Telegram va CRM integratsiyasi: nimani, qanday va qanchalik tez](/blog/telegram-crm-integratsiya/)
