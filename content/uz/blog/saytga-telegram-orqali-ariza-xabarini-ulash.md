---
title: Saytga Telegram orqali ariza xabarini ulash: qadamlar
description: Saytga Telegram orqali ariza xabarini ulash: bot yaratish, chat ID olish, server kodi namunasi, xavfsizlik va tekshiruv ro‘yxati bitta qo‘llanmada.
date: 2026-12-27
slug: saytga-telegram-orqali-ariza-xabarini-ulash
type: article
tags: telegram bot, saytdan ariza, lidlar, integratsiya
key: saytga-telegram-orqali-ariza-xabarini-ulash
rubric: biznes
cohort: biz3
---

Saytga Telegram orqali ariza xabarini ulash uchun to‘rtta narsa kerak: BotFather’da yaratilgan bot, xabar boradigan guruh, o‘sha guruhning chat ID raqami va formadagi ma’lumotni Telegram Bot API’ning sendMessage usuliga yuboradigan server kodi. Bot tokeni hech qachon sahifa kodida ko‘rinmasligi shart.

## Ulash qanday ishlaydi

Zanjir oddiy: odam formani to‘ldiradi, ma’lumot sizning serveringizga boradi, server uni tekshiradi va botdan guruhga xabar yuboradi. Brauzer Telegram’ga to‘g‘ridan-to‘g‘ri murojaat qilmasligi kerak, chunki token sahifada ochilib qoladi va boshqalar botingiz nomidan yozishi mumkin.

| Usul | Kimga mos | Ehtiyot jihati |
|---|---|---|
| O‘z server kodingiz | Dasturchi bor sayt | Xatoni kuzatib borish kerak |
| Sayt konstruktoridagi tayyor integratsiya | Konstruktorda qilingan lending | Imkoniyatlari tarifga bog‘liq |
| Integratsiya xizmati | Bir necha tizimni bog‘lash | Ma’lumot uchinchi tomondan o‘tadi |

Meta reklamasidagi formalar uchun alohida yo‘l bor, tashqi xizmat orqali; misol — [Albato nima: Meta lid formasidan CRM va Telegram’gacha, narxi](/blog/albato-biznes-uchun/).

## Botni yaratish va chat ID olish

Birinchi qadam — bot. Telegram’da @BotFather’ni oching, `/newbot` buyrug‘ini yuboring, nom bering va tokenni saqlang. Batafsil tartib [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/) maqolasida.

Keyin quyidagilarni bajaring:

1. Arizalar uchun yopiq guruh oching va botni qo‘shing.
2. Guruhda botga qaratilgan biror buyruq yozing, masalan `/start@botingiz_nomi`.
3. Brauzerda `https://api.telegram.org/bot<TOKEN>/getUpdates` manzilini oching.
4. Javobdagi `chat` ichidagi `id` raqamini yozib oling; guruhlarda u manfiy son bo‘ladi.

getUpdates javobi bo‘sh bo‘lsa, guruhda yangi buyruq yuboring. Bu usul [rasmiy Bot API hujjatida](https://core.telegram.org/bots/api) tasvirlangan; bot uchun webhook yoqilgan bo‘lsa, getUpdates ishlamaydi.

## Server kodi namunasi

Quyidagi qisqa PHP namunasi formadan ism va telefonni olib, guruhga yuboradi. Uni dasturchiga bering yoki o‘z xostingingizga moslang.

```php
<?php
$token = getenv('TG_TOKEN');
$chat  = getenv('TG_CHAT');
$name  = trim($_POST['name'] ?? '');
$phone = trim($_POST['phone'] ?? '');
if ($name === '' || $phone === '') { http_response_code(400); exit; }
$text = "Yangi ariza\nIsm: $name\nTelefon: $phone";
$ch = curl_init("https://api.telegram.org/bot$token/sendMessage");
curl_setopt($ch, CURLOPT_POSTFIELDS, ['chat_id' => $chat, 'text' => $text]);
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
$res = curl_exec($ch);
$ok = $res !== false && !empty(json_decode($res, true)['ok']);
if (!$ok) error_log('Telegram: ' . ($res === false ? curl_error($ch) : $res));
echo $ok ? 'ok' : 'error';
```

Token va chat ID muhit o‘zgaruvchisida yoki veb-papkadan tashqaridagi sozlama faylida turadi. Bitta xabar matni 4096 belgigacha bo‘lishi mumkin, oddiy ariza uchun bu ortig‘i bilan yetadi.

## Level Marketing tajribasi: xabar kelishi yetarli emas

Level Marketing — Toshkentda 3 yildan beri ishlayotgan marketing agentligi, jamoada target, SMM, video va analitika bo‘yicha 25 dan ortiq mutaxassis bor. Biz lidga 30 daqiqa ichida javob berishni standart qilib olganmiz. Telegram’dagi xabar shu tezlikka yordam beradi, lekin guruhga tushgan ariza kimdir uni o‘ziga olmaguncha hech kimniki bo‘lib qoladi.

Amalda bu degani: xabar kelishi texnik vazifa, javob berish esa jamoa intizomi.

Shuning uchun CRM tizimimizda qo‘ng‘iroq qilinmagan lidlar haqida eslatadigan sun’iy intellekt yordamchisi bor, va u savdo qo‘ng‘iroqlari sifatini ham tekshiradi. Kichik biznesda oddiyroq tartib ham ishlaydi: guruhda «men oldim» deb belgilash va kunning oxirida ochiq qolganlarini sanash. Reklama va ariza yo‘lini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Amaliy maslahat: xabarga manbani ham qo‘shing. Ariza qaysi sahifadan va qaysi e’londan kelgani ko‘rinsa, menejer suhbatni to‘g‘ri mavzudan boshlaydi, egasi esa qaysi reklama ishlayotganini taxmin qilmaydi. Buning uchun havoladagi UTM belgilarini formaning yashirin maydoniga yozib, serverda xabar matniga qo‘shing.

## Xatolarni qanday ushlash kerak

Telegram har bir so‘rovga javob qaytaradi: muvaffaqiyatli bo‘lsa `ok` qiymati rost bo‘ladi, aks holda xato tavsifi keladi. Kod shu javobni tekshirib, muvaffaqiyatsiz holatni jurnalga yozishi kerak. Aks holda forma «yuborildi» deb ko‘rsatadi, guruhda esa hech narsa yo‘q bo‘ladi.

Yana ikkita holatni oldindan hal qiling. Birinchisi — Telegram vaqtincha javob bermasa: ariza bazada saqlanib, keyinroq qayta yuborilsin. Ikkinchisi — bir odam tugmani uch marta bossa: tugma yuborilgach o‘chiq holatga o‘tsin yoki server bir xil raqamli takrorni birlashtirsin. Haftada bir marta saytdagi formadan o‘zingiz sinov arizasi yuborib turing, chunki sayt yangilanganda integratsiya sezilmasdan uzilib qolishi mumkin.

## Xavfsizlik va shaxsiy ma’lumot

Eng muhim qoida: token — parol. U sahifaning JavaScript kodiga, ochiq omborga yoki skrinshotga tushmasin. Tushib qolsa, BotFather orqali darrov yangi token oling.

Formani spamdan himoyalang: yashirin «tuzoq» maydoni, bir manzildan so‘rovlar sonini cheklash va serverda raqam formatini tekshirish. Guruhga faqat arizalar bilan ishlaydigan xodimlar kirsin, ishdan ketganlarni chiqarib tashlang. Mijoz ma’lumotini yig‘ishda rozilik belgisini qo‘ying: [shaxsga doir ma’lumotlar to‘g‘risidagi qonun](https://lex.uz/docs/4396419) rozilikni ishlov berish asoslaridan biri sifatida belgilaydi (2026-yil dekabr holatiga).

## Ishga tushirishdan oldingi tekshiruv

Xabar matni menejerga darrov qo‘ng‘iroq qilish uchun yetarli bo‘lishi kerak. Namuna:

| Qator | Misol |
|---|---|
| Sarlavha | Yangi ariza — parda o‘lchovi |
| Ism | Sardor |
| Telefon | +998 90 000 00 00 (shartli) |
| Sahifa | /parda-olchov |
| Manba | utm_source=instagram |
| Vaqt | 2026-12-27 14:05 |

Tekshiruv tartibi: telefondan sinov arizasi yuboring; xabar necha soniyada kelganini ko‘ring; o‘zbekcha apostrofli ism to‘g‘ri chiqishini tekshiring; maydonlarni bo‘sh qoldirib ko‘ring; bot guruhdan chiqarilsa nima bo‘lishini o‘ylang.

Ariza faqat Telegram’da qolmasin. Uni bir vaqtda jadvalga yoki CRM bazasiga ham yozing: xabar yetib bormasa, mijoz yo‘qolmaydi. Yozib oluvchi botning o‘zi kerak bo‘lsa, [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/) maqolasi mos keladi.

## Savol-javob

### Dasturchisiz ulash mumkinmi?

Ayrim konstruktorlarda Telegram integratsiyasi yoki tashqi xizmat orqali ulash bor. O‘z konstruktoringizning yordam sahifasidan tekshiring.

### Shaxsiy chatga yuborsa bo‘ladimi?

Ha, lekin avval siz botga /start yozgan bo‘lishingiz kerak. Jamoa uchun guruh qulayroq: bir xodim band bo‘lsa, boshqasi oladi.

### Xabarlar kelmay qolsa, nimani tekshirish kerak?

Token almashmaganini, bot guruhda qolganini, chat ID o‘zgarmaganini va serverning Telegram javobidagi xato matnini.

### Bu pullikmi?

Bot API orqali xabar yuborishning oddiy rejimi uchun Telegram haq olmaydi; xarajat server yoki integratsiya xizmatiga bog‘liq.

## Xulosa

Bot, guruh, chat ID va server kodi — ulashning to‘rt qismi. Tokenni yashiring, arizani zaxiraga ham yozing va mas’ul xodimni belgilang. Arizalar kelyapti-yu, sotuv yo‘q bo‘lsa, [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [Telegram bot orqali arizalarni yig‘ish: biznes uchun qo‘llanma](/blog/telegram-bot-orqali-arizalar/)
- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Lidlarga AI bilan javob berish: ariza → CRM → birinchi javob](/blog/lidlarga-ai-bilan-javob-berish/)
