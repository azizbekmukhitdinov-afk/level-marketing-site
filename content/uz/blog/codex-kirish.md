---
title: Codex kirish: ChatGPT akkaunti bilan qanday kiriladi
description: Codex kirish: chatgpt.com/codex, kompyuter ilovasi, terminal va muharrirda qadamlar, telefon raqami tasdig‘i, Plus va Go tariflari, muammolar jadvali.
date: 2026-12-23
slug: codex-kirish
type: article
tags: Codex, ChatGPT, OpenAI, kirish, dasturlash
key: codex-kirish
rubric: biznes
cohort: reach
---

Codex’ga alohida akkaunt kerak emas: [chatgpt.com/codex](https://chatgpt.com/codex) manziliga kiring yoki ChatGPT kompyuter ilovasida Codex’ni tanlab, ChatGPT login-parolingizdan foydalaning. Terminalda `codex login` buyrug‘i ishlaydi. Ba’zi hollarda tizim telefon raqamini tasdiqlashni so‘raydi.

Biz OpenAI emasmiz: bu mustaqil qo‘llanma. Login, SMS kodi yoki to‘lov ma’lumotini so‘ramaymiz.

## Kompyuter ilovasida Codex’ga kirish

1. ChatGPT kompyuter ilovasini rasmiy manbadan o‘rnating (qayerdan olish: [Codex yuklab olish](/blog/codex-yuklab-olish/)).
2. Ilovani oching va **Continue to sign in** tugmasini bosing.
3. Brauzerda ochilgan oynada ChatGPT akkauntingiz bilan kiring.
4. Ilovaga qaytgach, mahsulot tanlagichdan **Codex**’ni tanlang va loyiha papkasini oching.

Codex’ning o‘z oynasi va suhbat tarixi bor. Ilova macOS, Windows va Linux uchun chiqarilgan ([rasmiy boshlash qo‘llanmasi](https://learn.chatgpt.com/docs/quickstart)).

## Brauzer, telefon va terminalda kirish

**Brauzerda:** chatgpt.com/codex sahifasini ochib, ChatGPT akkauntingiz bilan kiring. Bu yerda bulutdagi vazifalar ishlaydi, ular barcha tariflarda ochiq emas.

**Telefonda:** rasmiy ChatGPT ilovasiga kiring va Codex bo‘limini oching. Telefondan asosan bulutdagi topshiriqlarni berish va natijani ko‘rish qulay.

**Terminalda (CLI):**

1. O‘rnating va loyiha papkasida `codex` deb yozing.
2. Birinchi ishga tushirishda **Sign in with ChatGPT**’ni tanlang.
3. Brauzerda kirishni yakunlang. Qayta kirish kerak bo‘lsa, `codex login` buyrug‘i bor.

Brauzer ochilmaydigan serverda `codex login --device-auth` ishlatiladi: havolani boshqa qurilmada ochib, bir martalik kodni kiritasiz. Bu usul beta va avval ChatGPT xavfsizlik sozlamalarida yoqilishi kerak ([Authentication hujjati](https://learn.chatgpt.com/docs/auth)).

**Muharrirda (IDE):** kengaytma oynasida **Sign in with ChatGPT** tugmasini bosing.

## Telefon raqamisiz kirsa bo‘ladimi

Har doim ham so‘ralmaydi. ChatGPT akkauntini ochish va undan foydalanish uchun raqam odatda shart emas, lekin kompyuter ilovasida Codex’ni ochganda yoki CLI’ga ChatGPT bilan kirganda tasdiqlash so‘ralishi mumkin. [OpenAI yordam sahifasi](https://help.openai.com/en/articles/8983040-what-does-phone-verification-look-like) bo‘yicha:

- so‘ralsa, Plus tarifida ham uni bajarish kerak;
- elektron pochta yoki autentifikator ilovasi bu qadam o‘rnini bosmaydi;
- shahar telefoni, internet-raqam (VoIP), Google Voice va premium raqamlar qabul qilinmaydi;
- kod SMS orqali keladi, ayrim davlatlarda WhatsApp orqali ham. O‘zbekiston WhatsApp ro‘yxatida yo‘q, shuning uchun SMS kuting.

Sotib olingan yoki begona raqamdan foydalanmang: keyin akkauntni tiklay olmay qolasiz.

## Codex ChatGPT Plus, Go va bepul tarifga kiradimi

Ha. [Yordam sahifasiga](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) ko‘ra, Codex barcha ChatGPT tariflariga, jumladan Free va Go’ga kiradi, limit tarifga qarab farq qiladi. Bulutda ishlaydigan Codex Cloud esa Free va Go’da yo‘q: u Plus, Pro, Business va undan yuqori akkauntlarga ochiladi. 2026-yil dekabr holatiga narxlar sahifasida Go $8, Plus $20 oyiga ko‘rsatilgan ([Codex narxlari](https://learn.chatgpt.com/docs/pricing)). Limitlar va xavflar haqida alohida yozganmiz: [OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar](/blog/openai-codex-biznes-uchun/).

## Level Marketing tajribasi: kirishdan oldin akkaunt kimniki ekanini yozing

Biz Toshkentdagi marketing agentligimiz: 25 dan ortiq mutaxassis, 50 dan ortiq loyiha. Raqamli vositalarda eng ko‘p vaqt oladigan narsa texnika emas, balki «kim qaysi akkauntdan kirgan» degan savol.

Shu sabab maslahatimiz: Codex’ni biznes uchun ochsangiz, avval bir qatorli yozuv qiling. Akkaunt qaysi pochtaga ochilgan, tasdiqlash raqami kimniki, to‘lov qaysi kartadan, xodim ketsa kim parolni almashtiradi. Raqam xodimning shaxsiy telefoni bo‘lsa, u ishdan ketganda muammo boshlanadi.

Yana bir qoida: agentga mijozlar telefonlari va parollar turgan faylni bermang. Sinov uchun namunaviy ma’lumot yetadi. Reklama va ariza oqimingizni tartibga solmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

## Muammo, sabab va yechim

| Muammo | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| SMS kodi kelmayapti | raqam noto‘g‘ri yoki mos emas | raqam va davlat kodini tekshiring, ekrandagi kutish muddatidan so‘ng qayta urining |
| Boshqa raqam so‘raldi | raqam qabul qilinmadi | o‘zingiz boshqaradigan boshqa mobil raqamni kiriting |
| Brauzerda kirdingiz, ilova ochilmadi | brauzerdan ilovaga qaytish to‘sildi | CLI’da device code usulini sinang, ofisda tarmoq adminiga ayting |
| Codex Cloud ko‘rinmaydi | Free yoki Go tarifi, yoki ish maydoni sozlamasi | tarifni tekshiring, korporativ akkauntda adminga yozing |
| Parol bilan kirasiz, bulut ochilmaydi | ko‘p bosqichli himoya (MFA) yoqilmagan | xavfsizlik sozlamalarida MFA’ni yoqing |
| «not available in your country» xatosi | ruxsat etilmagan hududdan kirilgan | [rasmiy ro‘yxatni](https://help.openai.com/en/articles/7947663-chatgpt-supported-countries) tekshiring; O‘zbekiston unda bor |

## API kalit bilan kirish kimga kerak

Kompyuter ilovasida **Sign in another way**, CLI’da `codex login --with-api-key` orqali API kalit ishlatiladi. Bunda to‘lov obunadan emas, API hisobidan yechiladi va ayrim bulut imkoniyatlari ishlamaydi. Bu yo‘l avtomatlashtirish uchun, oddiy foydalanuvchiga ChatGPT bilan kirish qulayroq. Kalitni hech kimga yubormang.

## Soxta sayt va fayldan saqlaning

- Manzil chatgpt.com, openai.com yoki learn.chatgpt.com bilan tugashini tekshiring.
- «Raqamsiz Codex», «arzon akkaunt» sotadigan bot va kanallardan uzoq turing.
- Kimdir `~/.codex/auth.json` faylini so‘rasa, bermang: unda kirish kalitlari saqlanadi.
- APK yoki noma’lum o‘rnatuvchi yuklamang.

## Savol-javob

### Codex’ga kirish uchun yangi akkaunt ochish kerakmi?

Yo‘q. Mavjud ChatGPT akkaunti yetadi. Hali bo‘lmasa, [ChatGPT ro‘yxatdan o‘tish](/blog/chatgpt-royxatdan-otish/) qadamlarini ko‘ring.

### Codex’ga telefon raqamisiz kirish mumkinmi?

Tasdiqlash so‘ralmasa, ha. So‘ralsa, qonuniy yo‘l bitta: o‘zingizga tegishli mobil raqam.

### Codex Plus obunasiga kiradimi?

Ha, Plus’da veb, CLI, muharrir kengaytmasi va bulut imkoniyatlari bor. Alohida Codex obunasi sotib olish shart emas.

## Xulosa

Kirish yo‘li oddiy: ChatGPT akkaunti, rasmiy ilova yoki chatgpt.com/codex va kerak bo‘lsa SMS tasdig‘i. Akkaunt egasi va raqamni yozib qo‘ying, parol va kodlarni hech kimga bermang.

## Shu mavzuda yana

- [OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar](/blog/openai-codex-biznes-uchun/)
- [ChatGPT kirish: rasmiy sayt va ro‘yxatdan o‘tish qadamlari](/blog/chatgpt-royxatdan-otish/)
- [Cursor kirish: akkauntga kirish va Grok Build o‘zgarishi](/blog/cursor-kirish/)
