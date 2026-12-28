---
title: Telegram botga menyu va buyruqlar qo‘shish: BotFather yo‘li
description: Telegram botga menyu va buyruqlar qo‘shish: BotFather’da /setcommands, menyu tugmasi, til va guruh bo‘yicha sozlash, tayyor buyruqlar ro‘yxati namunasi.
date: 2026-12-27
slug: telegram-botga-menyu-va-buyruqlar-qoshish-botfather-orqali
type: article
tags: Telegram bot, BotFather, buyruqlar, menyu
key: telegram-botga-menyu-va-buyruqlar-qoshish-botfather-orqali
rubric: smm
cohort: biz3
---

Telegram botga menyu va buyruqlar qo‘shish uchun @BotFather’da /setcommands buyrug‘ini tanlab, botingizni ko‘rsating va har qatorga «buyruq - tavsif» yozib yuboring. Bot menyu tugmasi shu buyruqlarni ko‘rsatadi. Dasturchi buni Bot API’dagi setMyCommands usuli bilan ham qila oladi.

## Buyruq va menyu tugmasi nima

Buyruq — «/» bilan boshlanadigan qisqa so‘z: /start, /narx, /aloqa. Foydalanuvchi «/» yozganda ro‘yxat chiqadi, tanlansa darhol yuboriladi. Menyu tugmasi esa xabar yozish maydoni yonida turadi va odatda buyruqlar ro‘yxatini ochadi; u mini ilovani ishga tushirish uchun ham sozlanadi ([Bot Features](https://core.telegram.org/bots/features)).

## BotFather orqali qadam-baqadam

1. @BotFather’ni oching.
2. /setcommands yuboring va botni tanlang.
3. Ro‘yxatni bitta xabarda yuboring, har qatorda bitta buyruq.
4. O‘z botingizni ochib «/» yozib tekshiring.
5. Kerak bo‘lsa, BotFather mini ilovasidan ham o‘zgartiring — u xuddi shu sozlamalarni zamonaviy ko‘rinishda beradi.

Botingiz hali bo‘lmasa, avval [bot yaratish](/blog/telegram-bot-yaratish/) bo‘yicha qo‘llanmani o‘qing.

## Buyruq yozish qoidalari

| Maydon | Qoida |
|---|---|
| Buyruq nomi | 1–32 belgi, faqat kichik lotin harflari, raqam va pastki chiziq |
| Tavsif | 1–256 belgi |
| Buyruqlar soni | ko‘pi bilan 100 |

Cheklovlar [Bot API](https://core.telegram.org/bots/api) hujjatidan, 2026-yil dekabr holatiga. Amalda 5–7 ta buyruq yetadi: ko‘p ro‘yxatni hech kim o‘qimaydi. O‘zbekcha buyruq nomida apostrof ishlatib bo‘lmaydi: «/buyurtma» yoki «/yetkazish» kabi lotin yozuvi qoldiring.

## Tayyor namuna: do‘kon boti uchun

Nusxalab, BotFather’ga yuboring va moslang:

```
start - Botni ishga tushirish
katalog - Mahsulotlar ro‘yxati
narx - Narxlar va chegirmalar
buyurtma - Buyurtma berish
yetkazish - Yetkazib berish shartlari
aloqa - Operator bilan bog‘lanish
yordam - Savol-javob
```

O‘quv markazi uchun esa /kurslar, /jadval, /sinov, /tolov, /aloqa mos keladi. Buyruq nomi qisqa, tavsifi aniq bo‘lsin.

## Til va foydalanuvchi bo‘yicha menyu

Bot API turli til va foydalanuvchi guruhlari uchun har xil buyruqlar ro‘yxatini qo‘llaydi. Doira turlari: hamma, shaxsiy chatlar, guruh chatlari, guruh administratorlari, bitta chat. Masalan, operator uchun /statistika ko‘rinsin, mijozga ko‘rinmasin. Tavsiflarni uz va ru tillarida alohida berish Toshkent mijozlari uchun qulay. Menyu tugmasini setChatMenuButton usuli bilan ham o‘zgartirish mumkin. Bu ishlar kod talab qiladi: [bot konstruktorlari](/blog/telegram-bot-konstruktorlari/) buning bir qismini tugmalar bilan beradi.

## Level Marketing tajribasi: menyu mijoz yo‘lini qisqartirsin

Biz Toshkentdagi marketing agentlikmiz, 25 dan ortiq mutaxassis bilan 200 dan ortiq loyihada ishlaganmiz. Botda reklamadan kelgan odam birinchi bosishda kerakli narsani topishi kerak, shuning uchun maslahatimiz: menyuda «narx», «buyurtma» va «operator» birinchi uchlikda bo‘lsin.

Ta’lim yo‘nalishida (o‘rtacha lid $1.59, reklama kabinetlarimiz bo‘yicha) bepul birinchi qadam lidni bir necha baravar arzonlashtiradi. Botda ham /sinov kabi bepul dars tugmasi yaxshi ishlaydigan ochiq taklif. Operatorga yuborilgan so‘rovni tez qabul qiling: bizda lidga 30 daqiqa ichida javob berish qoidasi bor.

Menyuni bir marta tuzib tashlab qo‘ymang: mijoz savollari mavsumga qarab o‘zgaradi, shuning uchun har oy eng ko‘p so‘ralgan uchtasini tekshiring.

Menyu yozib bo‘lgach, uni yangi odam ko‘zi bilan sinang: do‘stingizga telefon bering va narxni topishini so‘rang.

Botingizdagi yo‘lni tekshirib berishimizni istasangiz, [bepul auditga yoziling](/ariza/).

## Menyu ko‘rinmasa

- Telegramni yoping va qayta oching: ro‘yxat keshda qolishi mumkin.
- Buyruq nomida katta harf yoki bo‘shliq yo‘qligini tekshiring.
- To‘g‘ri botni tanlaganingizni ko‘ring.
- Kod orqali o‘rnatilgan ro‘yxat BotFather ro‘yxatini almashtirishi mumkin: doira va tilni tekshiring.
- Bot javob bermayotgan bo‘lsa, [sabablari va yechimi](/blog/telegram-bot-javob-bermay-qolsa-sabablari-va-yechim/)ni ko‘ring.

Buyruq ro‘yxatda ko‘rinishi uning ishlashini anglatmaydi: kodda /narx uchun javob yozilgan bo‘lishi kerak. Har buyruqni o‘zingiz bosib ko‘ring.

## Bot profilini to‘ldirish

Menyudan tashqari bot sahifasi ham muhim. BotFather’da tavsif, rasm va qisqa «bio» (/setabouttext) sozlanadi. Tavsifda botda nima qilish mumkinligini bir-ikki jumlada yozing: narx, buyurtma, ish vaqti. Foydalanuvchi birinchi ochganda «Start» tugmasini ko‘radi, shu joyda qaror qabul qilinadi.

Buyurtma oqimi kerak bo‘lsa, [buyurtma boti](/blog/telegram-buyurtma-boti/) tuzilmasiga qarang.

## Menyuni loyihalash: avval mijoz savoli

Buyruqlarni o‘ylab topishdan oldin mijozlar eng ko‘p nima so‘rashini yozib oling: oxirgi haftaning yozishmalarini ko‘rib chiqing va savollarni guruhlang. Har guruhga bitta buyruq to‘g‘ri keladi.

| Mijoz savoli | Buyruq | Javobda nima bo‘lsin |
|---|---|---|
| «Qancha turadi?» | /narx | Narx jadvali, chegirma shartlari |
| «Qachon yetkazasiz?» | /yetkazish | Muddat, hudud, to‘lov usuli |
| «Qayerdasiz?» | /aloqa | Manzil, ish vaqti, telefon |
| «Sinab ko‘rsam bo‘ladimi?» | /sinov | Sinov sharti va yozilish tugmasi |

Shartli misol: Toshkentdagi mebel do‘konining haftalik 100 ta murojaatidan 45 tasi narx, 30 tasi yetkazish, 15 tasi manzil haqida bo‘lsa, shu uchlik menyuda birinchi turadi. Qolgan 10 tasi operatorga ketadi. Bir oydan keyin ro‘yxatni qayta ko‘rib chiqing.

## Buyruqdan keyingi javob qanday bo‘lsin

Har javob uch qismdan iborat: aniq ma’lumot, keyingi qadam va operatorga chiqish yo‘li. Masalan, /narx javobida narx, «buyurtma berish» tugmasi va «savolim bor» tugmasi bo‘lsin. Uzun matn o‘rniga qisqa bloklar va tugmalar ishlating: telefon ekranida o‘qish shunday oson. Javobda narx o‘zgarsa, menyuni emas, faqat javob matnini yangilang.

## Ishga tushirishdan oldingi tekshiruv

Botni ro‘yxat bo‘yicha o‘tib chiqing: har bir buyruq javob beradimi, tugmalar kerakli joyga olib boradimi, operatorga xabar yetib boradimi, ikki tildagi tavsiflar xatosizmi va profilda botning vazifasi yozilganmi. Faqat shundan keyin bot havolasini reklama va postlarga qo‘ying.

## Savol-javob

### Buyruqni o‘chirib bo‘ladimi?

Ha: ro‘yxatni yangilab qayta yuboring yoki Bot API orqali o‘chiring. Eski ro‘yxat ustiga yangisi yoziladi.

### Menyu tugmasini mini ilovaga ulasam bo‘ladimi?

Ha, menyu tugmasi mini ilovani ochish uchun ham sozlanadi. Bu uchun mini ilovangiz tayyor bo‘lishi kerak.

### O‘zbek tilida buyruq nomi yozsa bo‘ladimi?

Nom faqat lotin harflaridan iborat. Tavsifni esa o‘zbek tilida yozish mumkin.

### Menyu guruhda ham ko‘rinadimi?

Guruh uchun alohida doira (scope) belgilash mumkin. Guruhda bot privacy mode sababli faqat o‘ziga qaratilgan buyruqlarni ko‘radi, shuning uchun /buyruq@botnomi ko‘rinishida yozish qulay. Guruhga qo‘shishdan oldin qaysi buyruqlar kerakligini belgilang.

## Xulosa

Qisqa ro‘yxat, aniq tavsif va ishlaydigan javoblar — yaxshi menyuning asosi. Avval /setcommands bilan boshlang, keyin til va rolga qarab moslang. Botdagi mijoz yo‘lini birga ko‘rish uchun [bepul audit](/ariza/) bor.

## Shu mavzuda yana

- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Telegram bot turlari: biznesga qaysi bot kerak](/blog/telegram-bot-turlari/)
- [Telegram buyurtma boti: menyu, savat va operator kartochkasi](/blog/telegram-buyurtma-boti/)
