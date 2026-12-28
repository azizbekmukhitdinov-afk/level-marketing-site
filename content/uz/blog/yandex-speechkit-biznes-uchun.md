---
title: Yandex SpeechKit nima: o‘zbekcha nutq, narx va 3 ta vazifa
description: Yandex SpeechKit nima, o‘zbek tilini tanib oladimi va ovozlaydimi, narx birliklari, 500 ta qo‘ng‘iroq hisobi va qo‘ng‘iroq yozuviga rozilik qoidalari.
date: 2026-12-12
slug: yandex-speechkit-biznes-uchun
type: article
tags: yandex speechkit, nutqni matnga, matnni ovozga, qo‘ng‘iroqlar tahlili, o‘zbek tili
key: yandex-speechkit-biznes-uchun
rubric: video
---

Yandex SpeechKit — Yandex’ning nutqni matnga aylantirish (tanib olish) va matnni ovozga aylantirish (sintez) xizmati, dasturchilar uchun API ko‘rinishida beriladi. Rasmiy hujjatlarga ko‘ra, tanib olishda ham, ovozlashda ham o‘zbek tili (uz-UZ) qo‘llab-quvvatlanadi. Narx sekund va belgi birligida hisoblanadi.

Quyida: SpeechKit nimani tasdiqlangan holda qila olishi, narx birliklari, qo‘ng‘iroq yozuvlarini tahlil qilish uchun 500 ta suhbat hisobi va qo‘ng‘iroqni yozishdagi ruxsat masalasi.

## Yandex SpeechKit nima

SpeechKit — API orqali ulanadigan ikki xizmat. Birinchisi nutqni matnga o‘giradi (STT): suhbat yozuvi kiradi, matn chiqadi. Ikkinchisi matnni ovozga aylantiradi (TTS): matn kiradi, audio chiqadi. Tayyor ilova emas: odatda dasturchi yoki integrator uni CRM, IVR yoki bot bilan bog‘laydi.

Hujjatlar hozir Yandex AI Studio sahifasida joylashgan (aistudio.yandex.ru/docs). Eski yandex.cloud hujjat manzillari shu yerga yo‘naltiriladi.

Qanday bog‘lanishi mumkin: sinxron (qisqa audio), oqimli (jonli suhbat) va asinxron (uzun yozuvlar). Asinxron rejimda fayl Yandex Object Storage’da turishi kerak, natija 3 kun saqlanadi: hujjatda shunday yozilgan.

## Yandex SpeechKit o‘zbek tilini tushunadimi

Ha, rasmiy hujjatga ko‘ra tanib olish tillari ro‘yxatida «Uzbek (Latin script)», kodi uz-UZ bor. Hujjatda til jadvali qaysi model yoki rejim o‘zbek tilini qo‘llashini alohida ko‘rsatmaydi. Shuning uchun o‘z yozuvingizda sinash shart.

Ovozlash (TTS) uchun general modelda 6 til sanalgan: nemis, ingliz (AQSH), ivrit, qozoq, rus va o‘zbek. O‘zbek ovozlari: nigora (API v1, v3 va Realtime), zamira va yulduz (API v3 va Realtime). Jonli ovozlar (LiveTTS) hozircha faqat ruscha.

Muhim cheklov: hujjat «lahja, rus-o‘zbek aralash nutq, shovqin»dagi sifat haqida ma’lumot bermaydi. Ularni faqat o‘zingiz sinab ko‘rasiz. Test usulini [o‘zbek tilidagi AI xizmatlar](/blog/ozbek-tilidagi-ai-xizmatlar/) maqolasidan oling.

## Yandex SpeechKit narxi: birliklar va bepul variant

Narx rasmiy sahifada 2026-yil dekabr holatiga quyidagicha (QQS’siz, AQSH dollarida ko‘rsatilgan variant):

| Xizmat | Hisob birligi | Narx |
|---|---|---|
| Tanib olish: sinxron va oqimli | 15 soniyalik birlik | $0,00133 |
| Tanib olish: asinxron | 15 soniya | $0,00124 |
| Tanib olish: asinxron, kechiktirilgan (deferred) | 15 soniya | $0,00031 |
| Ovozlash API v3 | 250 belgi | $0,00133 |
| Ovozlash API v1 | 1 mln belgi | $11 atrofida |

Muhim tafsilotlar sahifaning o‘zida: narx shartnoma tuzadigan yuridik shaxsga bog‘liq. Dollardagi narx Iron Hive doo Beograd yoki Direct Cursus Technology L.L.C. mijozlari uchun, rubldagi narx Yandex.Cloud LLC mijozlari uchun. Ko‘p kanalli audioda kanallar soni juft songa yaxlitlanadi. Bepul limit haqida narx sahifasida yozuv topmadik: kalkulyatorni tekshiring.

Sizning kompaniyangiz O‘zbekistondan ro‘yxatdan o‘tib, qaysi shartnoma bilan va qanday to‘lov usuli bilan ulana olishini rasmiy manbada tasdiqlay olmadik: sotib olishdan oldin Yandex yoki hamkorlaridan so‘rang. Biz bunga kafolat bermaymiz.

## Hisob-kitob: 500 ta qo‘ng‘iroq qancha turadi

Shartli misol: oyiga 500 ta qo‘ng‘iroq, o‘rtacha 4 daqiqadan, bir kanalli yozuv. Jami 2 000 daqiqa = 8 000 ta 15 soniyalik birlik.

- Kechiktirilgan asinxron: 8 000 × $0,000312 ≈ $2,5.
- Oddiy asinxron: 8 000 × $0,00124 ≈ $9,9.
- Sinxron: 8 000 × $0,00133 ≈ $10,7.

Ikki kanalli (mijoz va operator alohida) yozuv bo‘lsa, taxminan ikki baravar hisoblang. Ovozlash: 1 500 belgili reklama matni API v3 bo‘yicha 6 ta birlik, ya’ni taxminan $0,008. Aniq summa uchun rasmiy kalkulyatorni ishlating: narx va shartlar o‘zgarishi mumkin.

## 3 ta vazifa

### 1. Qo‘ng‘iroq yozuvlarini tahlil qilish

Maqsad: menejerlar mijozga nima deyayotganini matn sifatida ko‘rish. Qadamlar:

1. Qo‘ng‘iroqlarni yozing (suhbatdoshlar xabardor bo‘lsin).
2. SpeechKit orqali matnga aylantiring.
3. Matnni AI yoki qo‘lda tekshiring: salomlashish, ehtiyojni aniqlash, e’tirozga javob, keyingi qadam.

Prompt namunasi tayyor matn uchun:

> Quyida sotuv suhbati matni. Ro‘yxat bo‘yicha baholang: salomlashdimi, mijoz ehtiyojini so‘radimi, narxni ayttimi, e’tirozga javob berdimi, keyingi qadam kelishildimi. Har bir band uchun «ha/yo‘q» va bitta dalil iborasini keltiring. Matnda bo‘lmagan narsani o‘ylab topmang.

Qaysi reklama qo‘ng‘iroq keltirganini aniqlash alohida vazifa: bu uchun [qo‘ng‘iroqlar trekingi](/blog/qongiroqlar-trekingi/) kerak.

### 2. IVR yoki avtojavob uchun ovoz

Qisqa matnlar («Kutib turing, operator javob beradi») o‘zbek ovozlarida tayyorlanadi. Ishga tushirishdan oldin o‘zbek ovozida ismlar, raqamlar va manzillar talaffuzini tinglab ko‘ring. Boshqa variantlar uchun [o‘zbekcha matnni ovozga aylantirish](/blog/ozbekcha-matnni-ovozga-aylantirish/) maqolasiga qarang.

### 3. Video uchun ovoz yozish

Reels yoki obzor video uchun diktor ovozi. Tekshirish: 20 soniyalik bitta matnni nigora, zamira va yulduz bilan eshitib, brend ohangiga mosini tanlang. Klonlash va dublyaj masalasida [ElevenLabs](/blog/elevenlabs-biznes-uchun/) maqolasidagi qoidalarga qarang.

## Level Marketing tajribasi: nutqni matnga aylantirish nimaga yaraydi

Biz — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 30 dan ortiq brend va 200 dan ortiq loyiha bilan. Shu davrda o‘zimizning taxminan 3 000 ta reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxi bilan solishtirdik. Xulosa: nutq matnga aylanganda uni sanash, solishtirish va qoida chiqarish mumkin bo‘ladi. Sotuv qo‘ng‘iroqlari uchun ham shu mantiq to‘g‘ri.

Bizning qoidamiz: lidga 30 daqiqa ichida javob beramiz. Qo‘ng‘iroq yozuvini matnga aylantirishning birinchi foydasi ham shu: «qaysi lidga qancha vaqtda javob berildi» va «suhbatda nima deyildi» ko‘rinadi.

Egasi uchun amaliy maslahat:

- avval 20 ta qo‘ng‘iroqni qo‘lda tinglab, 5–6 ta tekshiruv bandini yozing; faqat shundan keyin matnga aylantirishni qo‘shing;
- har bir bandni «ha/yo‘q» ga keltiring, «yaxshi suhbat» kabi baho bermang;
- eng ko‘p yo‘qotilgan lidlar avtomatik tahlilda emas, javobsiz qolgan qo‘ng‘iroqlarda: avval shuni yoping.

Yana bir amaliy kuzatuv: matnga aylantirilgan suhbatni o‘qish tinglashdan taxminan bir necha baravar tez, shuning uchun rahbar bir kunda ko‘proq suhbatni ko‘ra oladi. Biroq matn tayyor bo‘lgani bilan xulosa tayyor emas: tekshiruv bandlari oldindan yozilmasa, 500 ta matn faqat yangi arxivga aylanadi. Bizning CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlar haqida jamoaga eslatadi. Siz uchun qo‘ng‘iroqlar va reklamani birga ko‘rib chiqishni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Sinov rejasi: 10 ta yozuv bilan 1 soatlik test

SpeechKit’ni ulashdan oldin shu rejani bajaring, dasturchi kerak bo‘lmaydi:

1. 10 ta haqiqiy qo‘ng‘iroq yozuvini tanlang: 3 ta tinch, 3 ta shovqinli, 2 ta rus-o‘zbek aralash, 2 ta lahjali.
2. Har birining 1 daqiqasini qo‘lda matnga yozib oling (etalon).
3. Xizmat bergan matn bilan solishtiring va xatolarni ikki guruhga ajrating: ahamiyatsiz (yuklama, tinish belgisi) va jiddiy (narx, raqam, ism, manzil).
4. Jiddiy xatolar 10 tadan 2 tadan ko‘p yozuvda chiqsa, matnni qo‘lda tekshirmasdan ishlatib bo‘lmaydi.
5. Raqamlar va narxlar alohida tekshiriladi: «ikki yuz ellik ming» «250 000» bo‘lib chiqdimi.

Natijani jadvalga yozing: yozuv, shovqin darajasi, jiddiy xatolar soni. Qaror shu jadvalga qarab qabul qilinadi, reklama va’dasiga qarab emas.

## Qo‘ng‘iroq yozuvi va rozilik

Ovoz shaxsga bog‘liq ma’lumot bo‘lishi mumkin. Amaliy qoidalar:

- suhbat boshida «sifat uchun qo‘ng‘iroq yozib olinadi» degan ogohlantirish bering;
- yozuvlarni kimlar eshita olishini cheklang;
- yozuvni chet el serveriga yuborishdan oldin shaxsiy ma’lumot va ma’lumotlarni saqlash joyiga oid joriy qonunchilikni lex.uz’dan tekshiring: biz huquqiy maslahat bermaymiz;
- kartalar, parollar og‘zaki aytilsa, bunday qismlarni tahlilga yubormang.

## SpeechKit va boshqa variantlar: mezonlar jadvali

Boshqa xizmatlar narxini bu yerda taxmin qilmaymiz. Variantlarni shu mezonlar bo‘yicha o‘zingiz solishtiring:

| Mezon | SpeechKit (hujjatdan) | Whisper, ElevenLabs va mahalliy xizmatlar |
|---|---|---|
| O‘zbek tilini tanib olish | uz-UZ bor | rasmiy hujjatda tekshiring |
| O‘zbekcha ovoz | nigora, zamira, yulduz | rasmiy hujjatda tekshiring |
| Narx birligi | 15 soniya / 250 belgi | tarif sahifasida tekshiring |
| Shartnoma va to‘lov | yuridik shaxsga bog‘liq | o‘zingiz aniqlang |
| Lahja va aralash nutq | hujjatda yo‘q, sinash kerak | o‘z yozuvingizda sinang |

Batafsil: [Whisper AI](/blog/whisper-ai-biznes-uchun/) maqolasi.

## Savol-javob

### Yandex SpeechKit bepulmi?

Narx sahifasida bepul limit haqida ma’lumot topmadik. Narx uchun rasmiy kalkulyatorni va shartnoma tomonini tekshiring.

### SpeechKit o‘zbek tilida ovozlaydimi?

Ha, hujjatga ko‘ra uz-UZ ovozlari bor: nigora, zamira va yulduz. Talaffuzni o‘z matningizda eshitib ko‘ring.

### SpeechKit onlayn demo yoki playground bormi?

Boshqaruv panelida sinash imkoniyati borligini hujjatdan tasdiqlay olmadik. Yandex AI Studio hisobingizda tekshiring.

### Qo‘ng‘iroqni yozib olish uchun ruxsat kerakmi?

Suhbatdoshni ogohlantirish — to‘g‘ri amaliyot. Aniq talablar uchun joriy qonunni lex.uz’dan o‘qing yoki yurist bilan maslahatlashing.

## Xulosa

SpeechKit — dasturchi uchun mo‘ljallangan nutq xizmati: o‘zbek tilini qo‘llaydi, narxi arzon ko‘rinadi, ammo shartnoma va to‘lov tomonini oldindan aniqlash kerak. Avval 10 ta o‘z yozuvingizda sinang. Qo‘ng‘iroqlar va reklamangizdagi yo‘qotishni birga ko‘rishni xohlasangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Whisper AI nima: nutqni matnga o‘girish, narx va o‘zbek tili](/blog/whisper-ai-biznes-uchun/)
- [O‘zbekcha matnni ovozga aylantirish: xizmatlar va test](/blog/ozbekcha-matnni-ovozga-aylantirish/)
- [ElevenLabs biznes uchun: ovoz, dublyaj va klonlash qoidalari](/blog/elevenlabs-biznes-uchun/)
