---
title: O‘zbekcha matnni ovozga aylantirish: xizmatlar va test
description: O‘zbek tilida matndan ovoz: Narakeet, ElevenLabs, Muxlisa, Azure va TTSMaker 2026-yil dekabr holatida, matn tayyorlash qoidasi va 60 so‘zli test matni.
date: 2026-12-12
slug: ozbekcha-matnni-ovozga-aylantirish
type: article
tags: o‘zbekcha ovoz, matndan ovoz, uzbek tts, narakeet, elevenlabs
key: ozbekcha-matnni-ovozga-aylantirish
rubric: video
---

O‘zbekcha matnni ovozga aylantirish — yozilgan matnni sintez qilingan ovoz bilan o‘qitish: bu «text to speech» (TTS) deyiladi. 2026-yil dekabr holatida o‘zbekcha o‘qiydigan xizmatlar bor: Narakeet (lotin yozuvi uchun beshta o‘zbek ovozi), ElevenLabs (Eleven v4, beshta o‘zbek ovozi), mahalliy Muxlisa AI va Microsoft Azure. Sifat matnga qarab farq qiladi, shuning uchun pastdagi 60 so‘zli test matnini o‘zingiz ishga tushiring.

## Qaysi xizmatlar o‘zbekcha o‘qiydi

Biz har bir xizmatning rasmiy sahifasini ko‘rdik va faqat tasdiqlangan narsani yozamiz. Ovoz sifatini (tabiiylik, urg‘u) sahifadan emas, quloq bilan baholash kerak, shuning uchun uni sizning testingiz hal qiladi.

| Xizmat | O‘zbekcha ovoz | Yozuv | Bepul qismi |
|---|---|---|---|
| Narakeet | 5 ta lotin ovozi: Shavkat, Zulfiya, Dilnoza, Odina, Gulnora; yana ko‘p tilli ovozlar | faqat lotin | 20 ta konvertatsiya, 1 KB audio matn; tijorat uchun mumkin emas |
| ElevenLabs | 5 ta ovoz: Davronbek, Mirzaev, Asilbek, Sarhad Siz, Mirjalol (Eleven v4) | lotin | oyiga 10 000 kredit, taxminan 10 daqiqa |
| Muxlisa AI (UZINFOCOM) | o‘zbekcha nutq sintezi va tanish platformasi | sahifada tekshiring | sahifada tekshiring |
| Microsoft Azure Speech | til ro‘yxatida «Uzbek (Latin, Uzbekistan)», kod uz-UZ | lotin | ovoz ro‘yxatini rasmiy sahifada tekshiring |
| TTSMaker | o‘zbekcha ovoz borligini rasmiy sahifadan tasdiqlay olmadik | — | sinab ko‘ring |

Manbalar: [Narakeet](https://narakeet.com/languages/uzbek-text-to-speech), [ElevenLabs](https://elevenlabs.io/text-to-speech/uzbek), [Narakeet bepul tarif cheklovi](https://www.narakeet.com/docs/pricing/), [Microsoft til ro‘yxati](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts), [UZINFOCOM: Muxlisa AI](https://uzinfocom.uz/news/481). Google Cloud va Yandex SpeechKit’ni biz bu maqola uchun tekshirmadik, shuning uchun ular haqida hech narsa va’da qilmaymiz.

## TTSMaker o‘zbekcha: nima deya olamiz

«TTSMaker uzbek» va «TTSMaker ozvuchka» ko‘p qidiriladi. Biz ttsmaker.com’ning rasmiy sahifasini avtomatik so‘rov bilan ocha olmadik, shuning uchun o‘zbek ovozi bor-yo‘qligini tasdiqlay olmaymiz. Uchinchi tomon sharhlari uni bepul va tijoriy foydalanishga yaroqli deydi, lekin bu ikkinchi darajali manba. Qoida: saytdagi ovoz ro‘yxatida «Uzbek» ni qidiring, tijoriy foydalanish shartini (terms) o‘zingiz o‘qing va hech narsa to‘lamasdan avval 60 so‘zli matnni sinang.

## Narakeet o‘zbekcha: narx va tijorat huquqi

Narakeet obuna emas, daqiqalar paketini sotadi: 30, 300, 1 000, 2 500 va 10 000 daqiqalik paketlar. Rasmiy savol-javobda 6 $ lik paket 30 daqiqa, ya’ni daqiqasiga 0,20 $ deb ko‘rsatilgan (2026-yil dekabr holatiga). Bepul akkauntdan tayyorlangan audio tijoriy maqsadda ishlatilmaydi, hech bo‘lmaganda bitta pullik paket olingach, akkaunt tijoriy bo‘ladi ([Narakeet huquqlar sahifasi](https://www.narakeet.com/docs/usage-rights-copyright/)). Eng muhimi: Narakeet o‘zbek ovozlari faqat lotin yozuvini o‘qiydi, kirill matnni avval lotinga o‘giring.

### Hisob-kitob: 12 ta Reels ovozi

Shartli misol (illustrative example): oyiga 12 ta Reels, har birining ovozi 40 soniya. 12 × 40 = 480 soniya = 8 daqiqa. Narakeet’da 0,20 $/daqiqa bo‘yicha 8 × 0,20 = **1,60 $**, ya’ni taxminan 20 000 so‘m (kurs shartli 12 500). Har rolikni 2 marta qayta yasasangiz, 3,20 $. Diktor ovozi bilan solishtirganda bu juda arzon, lekin sifat va tabiiylik farq qiladi: pastdagi bo‘limga qarang.

## Matnni ovozga tayyorlash qoidasi

Sintez raqam, qisqartma va rus so‘zlarida eng ko‘p xato qiladi. Shuning uchun matnni «o‘qiladigan» ko‘rinishga keltiring.

| Matnda | Ovoz uchun yozing |
|---|---|
| 6 000 so‘m | olti ming so‘m |
| 25% | yigirma besh foiz |
| 14:30 | o‘n to‘rt o‘ttiz |
| 2026-yil | ikki ming yigirma oltinchi yil |
| +998 90 123 45 67 | to‘qqiz yuz to‘qson sakkiz, to‘qson, bir yuz yigirma uch, qirq besh, oltmish yetti |
| CRM, SMM | si-ar-em, es-em-em (aytilishicha yozing) |

Pauza uchun vergul va nuqta ishlating, uzun gapni 12–15 so‘zdan oshirmang. O‘ va g‘ harflaridagi belgini bir xil yozing (o‘, g‘). Ba’zi xizmatlar boshqa apostrofni o‘qiy olmaydi: bitta ko‘rinishni tanlab, hammasini shunga keltiring. Ruscha va inglizcha nomlarni (brend, ism) alohida tekshiring: modellar ularni ko‘pincha o‘zbekcha qoida bilan o‘qiydi.

## Sinash uchun 60 so‘zli matn

Quyidagi matn bir xil sinov uchun mo‘ljallangan: unda raqam, vaqt, narx, telefon va uzun gap bor. Uni 2–3 xizmatga bering va natijani quloq bilan baholang.

`Assalomu alaykum! Bizning o‘quv markazimizda yangi guruh yigirma beshinchi dekabrda ochiladi. Dars har kuni o‘n to‘rt o‘ttizda boshlanadi. Bir oylik to‘lov olti yuz ming so‘m, birinchi dars esa bepul. Joylar cheklangan, shuning uchun hoziroq ariza qoldiring. Savollar bo‘lsa, to‘qqiz yuz to‘qson sakkiz, to‘qson, bir yuz yigirma uch, qirq besh, oltmish yetti raqamiga qo‘ng‘iroq qiling. Sizni kutamiz!`

Baholash jadvali (1 dan 5 gacha):

| Mezon | Narakeet | ElevenLabs | Boshqasi |
|---|---|---|---|
| Raqamlar to‘g‘ri o‘qildimi | | | |
| «o‘n to‘rt o‘ttiz» tabiiymi | | | |
| Pauzalar | | | |
| Urg‘u va ohang | | | |
| Reklama uchun yaroqlimi | | | |

Jadvalni o‘zingiz to‘ldiring: biz «eng yaxshi»ni hukm qilmaymiz, chunki ovoz sifati eshitish bilan baholanadi.

## Level Marketing tajribasi: o‘zbekcha ovozni reklamaga qo‘yishdan oldin

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25 dan ortiq mutaxassis (target, SMM, video, analitika), 200 dan ortiq loyiha, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet.

Biz o‘z reklama videolarimizdan taxminan 3 000 tasini matnga o‘girib, ularni hook rate, hold rate va lid narxi bo‘yicha solishtirganmiz. Ovoz bo‘yicha maslahatimiz: reklamada eng qimmat narsa birinchi soniyalardagi gap, shuning uchun hook’ni tabiiy, jonli ovoz bilan ham yozib ko‘ring, sintez qilingan ovozni esa dalil va tushuntirish qismlaridan boshlash xavfsizroq. Hook’ni odam (diktor yoki mutaxassisning o‘zi) aytganda, sintez ovoz bilan solishtirib sinab ko‘ring.

Ikkinchi qoida: matnni ovozga bergan odam o‘zbek tilini yaxshi bilgan kishiga eshittirsin. Raqamlarni va narxni xato o‘qigan ovoz reklamaning ishonchini tushiradi. Yana bir narsa: reklamadagi harakatga chaqiriq lid-forma yoki havola bo‘lsin, «izohga kod so‘z yozing» emas. Reels’ni biz 48 soat ichida chiqaramiz, shuning uchun bu tekshiruv ishchi grafikka kiritilgan bo‘lishi kerak.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lid-formalari): ta’limda 1,59 $, tibbiyotda 0,49 $. Ovozni yaxshilash alohida natija bermaydi: lid narxini taklif, hook va aniq hisobot belgilaydi. Reklamangiz ovozi va matnini bepul tekshirtirmoqchi bo‘lsangiz, [bepul auditga ariza qoldiring](/ariza/). O‘zbek yoki rus tili tanlovi haqida: [Reklama tili: o‘zbekcha, ruscha yoki ikkalasi](/blog/reklama-tili-ozbek-yoki-rus/).

## 1-ish: Reels uchun ovoz

Qadamlar: (1) ssenariyni 40 soniyalik qilib yozing (taxminan 90–100 so‘z); (2) raqamlarni so‘z bilan yozing; (3) ovozni 2 ta xizmatda yasang; (4) tabiiyroq chiqqanini oling va CapCut’da videoga qo‘ying. Subtitr qo‘shing, chunki ko‘pchilik ovozsiz ko‘radi. Boshqa tillardagi ovozlar bilan reklama haqida: [AI ovoz va dublyaj reklamada: o‘zbek tilida nima ishlaydi](/blog/ai-ovoz-reklamada/).

## 2-ish: avtoinformator va kutish ovozi (IVR)

Telefon salomi uchun matn qisqa va doimiy: «Assalomu alaykum, siz Level markaziga qo‘ng‘iroq qildingiz. Savdo bo‘limi uchun bir ni bosing, o‘qituvchi bilan bog‘lanish uchun ikki ni bosing». Bu yerda ovoz o‘zgarmaydi, shuning uchun bir marta yaxshi yasash yetadi. Muxlisa AI bulutda ham, mijoz infratuzilmasida ham ishlashi mumkinligi haqida UZINFOCOM yozadi; bank va davlat kabi qat’iy ma’lumot talablari uchun bu muhim. Telefon stantsiyangizga mos fayl formati (odatda WAV) va tijoriy foydalanish shartini oldindan so‘rang. Qo‘ng‘iroqlar sifatini tekshirish haqida: [AI bilan qo‘ng‘iroq tahlili](/blog/ai-qongiroq-tahlili/).

## 3-ish: maqola yoki o‘quv materialining audio versiyasi

Uzun matnni 2–3 daqiqalik qismlarga bo‘ling, har biriga bitta sarlavha qo‘ying. Sintez uzun matnda charchatadi: bitta ovoz bilan 10 daqiqadan oshiq tinglash qiyin, shuning uchun audio versiyani qisqartirib, asosiy fikrlarni qoldiring. Xodimlarni o‘qitish uchun matnni ovozga aylantirib, har dars oxiriga 3 ta savol qo‘shing.

## Qachon diktor yollash kerak

| Holat | Qaror |
|---|---|
| Reklamaning asosiy ovozi (hook), televideniye yoki katta kampaniya | diktor yoki mutaxassisning o‘zi |
| Ichki o‘quv, IVR, qisqa Reels | sintez ovoz yetadi |
| Hissiy va hazil matni | diktor |
| Ko‘p tezkor variantlar sinovi | sintez ovoz |

Qoida: sintez ovoz bilan sinov o‘tkazing, g‘olib ssenariy chiqqach, uni diktor bilan qayta yozdirish mumkin. Bu pulni tejaydi.

## Ovozni klonlash va rozilik

Boshqa odamning ovozini uning yozma roziligisiz klonlamang: ovoz shaxsiy ma’lumotga yaqin va aldov (deepfake) xavfi bor. O‘z ovozingizni klonlash — o‘z qaroringiz, lekin xizmat shartlarini va ma’lumotni qayerda saqlashini o‘qing. Klonlash xizmatlari haqida: [Fish Audio nima: matndan ovoz, klonlash, narx va rozilik](/blog/fish-audio-biznes-uchun/) va [ElevenLabs biznes uchun: ovoz, dublyaj va klonlash qoidalari](/blog/elevenlabs-biznes-uchun/). Maxfiy matnni (shartnoma, mijoz ma’lumoti) bulutli xizmatga bermang.

## Savol-javob

### Narakeet o‘zbekcha o‘qiydimi?

Ha: rasmiy sahifada 5 ta lotin ovozi (Shavkat, Zulfiya, Dilnoza, Odina, Gulnora) ko‘rsatilgan va faqat lotin yozuvi o‘qiladi. Bepul akkaunt tijorat uchun yaramaydi.

### TTSMaker o‘zbekcha bormi?

Rasmiy sahifadan tasdiqlay olmadik. Saytdagi ovoz ro‘yxatini va tijoriy foydalanish shartlarini o‘zingiz tekshiring.

### Muxlisa AI nima?

O‘zbekcha nutqni tanish va ovozlash platformasi; uni UZINFOCOM ishlab chiqqan. 2026-yil yanvarda 27 409 foydalanuvchi va 1 000 000 dan ortiq so‘rov haqida yozilgan. Ovoz va narxni muxlisa.uz’da ko‘ring.

### Raqamlar noto‘g‘ri o‘qilsa nima qilish kerak?

Raqamni so‘z bilan yozing: «6 000» o‘rniga «olti ming».

## Xulosa

O‘zbekcha matndan ovoz endi mavjud, lekin «bir tugma bilan mukammal» emas. Matnni so‘z bilan yozing, 60 so‘zli testni 2–3 xizmatda o‘tkazing, tijoriy shartni o‘qing va hook’ni odam ovozi bilan solishtiring. Reklama roligingizdagi ovoz va matnni kuchaytirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [AI ovoz va dublyaj reklamada: o‘zbek tilida nima ishlaydi](/blog/ai-ovoz-reklamada/)
- [ElevenLabs biznes uchun: ovoz, dublyaj va klonlash qoidalari](/blog/elevenlabs-biznes-uchun/)
- [O‘zbek tilidagi AI xizmatlar: nima ishlaydi, qanday sinash](/blog/ozbek-tilidagi-ai-xizmatlar/)
