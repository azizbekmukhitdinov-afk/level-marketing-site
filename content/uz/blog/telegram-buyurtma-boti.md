---
title: Telegram buyurtma boti: menyu, savat va operator kartochkasi
description: Kafe yoki do‘kon uchun Telegram buyurtma boti: majburiy qadamlar, savat, yetkazib berish zonalari, operator kartochkasi, mijozlar tushib qoladigan joylar va ko‘rsatkichlar.
date: 2026-12-01
slug: telegram-buyurtma-boti
type: article
tags: telegram bot, buyurtma, yetkazib berish, kafe, onlayn savdo
key: telegram-buyurtma-boti
rubric: sotuv
---

O‘zbekistonda ko‘p kafe va do‘konlar buyurtmani Telegram’dagi yozishmada qabul qiladi: mijoz rasm so‘raydi, narx so‘raydi, manzilni ovozli xabarda aytadi. Kuniga 10 ta buyurtmada bu ishlaydi, 60 tada esa operator adashadi va javoblar kechikadi. Buyurtma boti bu jarayonni tartibga soladi — lekin faqat oqim to‘g‘ri qurilgan bo‘lsa. Quyida qanday qadamlar majburiy, operator nimani ko‘rishi kerak va qaysi ko‘rsatkichlarni kuzatish kerakligini ko‘rib chiqamiz.

## Buyurtma boti qachon kerak, qachon yo‘q

Bot o‘z-o‘zidan sotuvni oshirmaydi. U takrorlanadigan buyurtmani tezlashtiradi va xatolarni kamaytiradi. Qaror qabul qilish uchun oddiy qoidalar:

| Vaziyat | Tavsiya |
|---|---|
| Kuniga 20+ buyurtma, menyu barqaror | Buyurtma boti foydali |
| Har bir buyurtma individual (tort, mebel, parda) | Bot faqat ariza yig‘sin, narxni menejer aytadi |
| Menyuda 100+ pozitsiya, ko‘p rasm va filtr | Mini App ko‘rib chiqing |
| Kuniga 5–10 buyurtma | Yozishma va tayyor javoblar yetarli |

Individual buyurtmalar uchun ariza boti mos keladi — u haqda [Telegram bot orqali arizalarni yig‘ish](/blog/telegram-bot-orqali-arizalar/) maqolasida yozganmiz. Katta katalog uchun esa [Telegram Mini App](/blog/telegram-mini-app/) qulayroq bo‘lishi mumkin.

## Majburiy oqim: 9 qadam

Har bir qo‘shimcha savol konversiyani pasaytiradi, lekin kerakli ma’lumotsiz buyurtma operatorga qo‘ng‘iroq qilishga majbur qiladi. Muvozanat quyidagicha:

| Qadam | Bot nima so‘raydi | Qanday tugma |
|---|---|---|
| 1. Start | Til tanlash (o‘zbek/rus) | Inline tugmalar |
| 2. Menyu | Kategoriya | Inline tugmalar |
| 3. Mahsulot | Rasm, narx, tarkib, «+/−» | Inline tugmalar |
| 4. Savat | Ro‘yxat, jami summa, «Rasmiylashtirish» | Inline tugmalar |
| 5. Olib ketish yoki yetkazish | Usul | Inline tugmalar |
| 6. Manzil | Lokatsiya yoki matn | Lokatsiya yuborish tugmasi |
| 7. Telefon | Raqam | Kontakt yuborish tugmasi |
| 8. Vaqt va to‘lov usuli | «Hozir» yoki soat, naqd/karta/onlayn | Inline tugmalar |
| 9. Tasdiq | Yakuniy xulosa va «Tasdiqlash» | Inline tugma |

Telegram [Bot API](https://core.telegram.org/bots/api#keyboardbutton) bo‘yicha telefon raqami va lokatsiyani so‘raydigan maxsus tugmalar faqat bot bilan shaxsiy chatda ishlaydi. Shuning uchun buyurtma guruhda emas, botning o‘zida rasmiylashtiriladi. Inline tugma orqali yuboriladigan ichki ma’lumot 1–64 bayt bilan cheklangan — bu dasturchi uchun: tugmaga butun savatni emas, qisqa mahsulot ID’sini yozish kerak.

Botni noldan qanday yaratish haqida [Telegram bot yaratish](/blog/telegram-bot-yaratish/) qo‘llanmasiga qarang.

## Menyu va savat: 6 qoida

- **Kategoriyalar 8 tadan oshmasin.** Uzun ro‘yxat telefonda aylantirishni talab qiladi.
- **Har bir mahsulotda rasm va aniq narx.** «Narxi kelishiladi» buyurtma botida bo‘lmasligi kerak.
- **Savat doim ko‘rinib tursin.** Har bir ekranda «Savat (3) — 126 000 so‘m» tugmasi.
- **Minimal buyurtma summasini oldindan ayting.** Mijoz uni oxirgi qadamda bilsa, chiqib ketadi.
- **To‘xtatilgan pozitsiyalarni yashiring.** «Tugagan» mahsulot savatda qolsa, operator mijozga qo‘ng‘iroq qilishga majbur bo‘ladi.
- **Oldingi buyurtmani takrorlash tugmasi.** Doimiy mijozlar uchun eng tez yo‘l.

## Yetkazib berish zonalari

Zonalarni bot avtomatik aniqlay olsa, operator vaqti tejaladi va mijoz narxni oldindan ko‘radi. Oddiy variant — kafegacha masofaga qarab zonalar:

| Zona | Masofa | Yetkazish narxi | Minimal buyurtma | Vaqt |
|---|---|---|---|---|
| A | 0–3 km | bepul | 80 000 so‘m | 30–40 daqiqa |
| B | 3–7 km | 15 000 so‘m | 120 000 so‘m | 45–60 daqiqa |
| C | 7–12 km | 25 000 so‘m | 180 000 so‘m | 60–90 daqiqa |
| Zonadan tashqari | 12+ km | — | — | «Olib ketish» taklif qilinadi |

Bu jadval shartli misol, raqamlarni o‘z kuryer xarajatlaringizdan hisoblang. Lokatsiya yuborilsa, bot masofani hisoblaydi va zonani o‘zi tanlaydi. Matnli manzilda esa operator zonani qo‘lda tasdiqlaydi — bu kechikish manbai.

## Operator uchun buyurtma kartochkasi

Buyurtma ishchi guruhga yoki CRM’ga bir xil formatdagi kartochka sifatida tushishi kerak. Operator uni 5 soniyada o‘qishi lozim:

```
#1047 | YETKAZISH | Zona B
Mijoz: Dilshod, +998 90 *** ** 12 (3-buyurtma)
Manzil: lokatsiya + "Yunusobod 4, 12-uy, 3-podyezd"
Vaqt: hozir
— Lavash katta x2 — 64 000
— Choy limon x1 — 12 000
Yetkazish: 15 000
JAMI: 91 000 so‘m | To‘lov: naqd
Izoh: piyozsiz
Manba: kanal_post_28nov
[Qabul qildim] [Qo‘ng‘iroq] [Bekor qilish]
```

Kartochkadagi muhim elementlar: buyurtma raqami, mijozning nechanchi buyurtmasi, manba belgisi (qaysi post yoki reklamadan kelgani) va tezkor tugmalar. «Qabul qildim» bosilganda bot mijozga avtomatik xabar yuboradi va operator ismi kartochkada qoladi. Buyurtmalarni keyinchalik tahlil qilish uchun ularni CRM’ga yozish kerak — tizim tanlash haqida [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/) maqolasida.

## Mijozga statuslar

Mijoz bot ichida jarayonni ko‘rib tursa, «buyurtmam qayerda?» degan qo‘ng‘iroqlar kamayadi. Minimal to‘plam: «Qabul qilindi», «Tayyorlanmoqda», «Kuryer yo‘lda», «Yetkazildi», va yetkazilgandan 1–2 soat o‘tib qisqa baho so‘rovi. Bu xizmat xabarlari — reklama emas. Reklama rassilkalari uchun alohida qoidalar bor, ular haqida [Telegram botda rassilka](/blog/telegram-bot-rassilka-qoidalari/) maqolasida.

## Mijozlar qayerda tushib qoladi

Tajribada eng ko‘p yo‘qotish to‘rt joyda bo‘ladi:

- **Start → menyu.** Til tanlash yoki uzun salomlashuv. Yechim: bitta qisqa salom va darhol menyu.
- **Savat → rasmiylashtirish.** Minimal summa yoki yetkazish narxi kutilmaganda chiqadi. Yechim: ularni menyuda oldindan ko‘rsatish.
- **Manzil.** Mijoz uyidan uzoqda yoki lokatsiya yuborishni bilmaydi. Yechim: lokatsiya va matn variantlari, oldingi manzilni eslab qolish.
- **Telefon.** Mijoz raqamini berishni istamaydi. Yechim: kontakt tugmasi ostida «Faqat kuryer qo‘ng‘irog‘i uchun» degan izoh.

## Ko‘rsatkichlar jadvali

Har bir qadamga hodisa yozuvini qo‘ying (start, menyu ochildi, savatga qo‘shildi, rasmiylashtirish boshlandi, buyurtma, yetkazildi). Shunda qaysi qadam «teshik» ekanini ko‘rasiz.

| Ko‘rsatkich | Formula | Nima uchun |
|---|---|---|
| Menyuga o‘tish | menyu ochganlar / start | Salomlashuv sifati |
| Savatga konversiya | savatga qo‘shganlar / menyu ochganlar | Menyu va narxlar |
| Rasmiylashtirish | buyurtmalar / savatlar | Oqim qadamlari |
| Yetkazilgan ulushi | yetkazilgan / buyurtmalar | Operator va kuryer |
| O‘rtacha chek | tushum / yetkazilgan | Taklif va qo‘shimcha savdo |
| CPO | reklama xarajati / yetkazilgan | Reklama samaradorligi |
| Takroriy buyurtma | 30 kunda 2+ buyurtma qilganlar ulushi | Sodiqlik |

CPO hisoblash va maksimal qiymatni topish [CPO nima](/blog/cpo-buyurtma-narxi/) maqolasida batafsil.

## Ishlangan misol: kafe boti

Shartli misol. Toshkentdagi kafe bir oyda botga reklama va kanal orqali 1 800 ta start oladi. Reklama xarajati — 6 mln so‘m, o‘rtacha chek — 145 000 so‘m.

| Qadam | Oldin | Manzil qadami tuzatilgandan keyin |
|---|---|---|
| Start | 1 800 | 1 800 |
| Menyu ochildi (70%) | 1 260 | 1 260 |
| Savatga qo‘shildi (40%) | 504 | 504 |
| Buyurtma | 277 (55%) | 343 (68%) |
| Yetkazildi (92%) | 255 | 316 |
| Tushum | 36,98 mln so‘m | 45,82 mln so‘m |
| CPO | 23 529 so‘m | 18 987 so‘m |

Nima o‘zgardi: manzil qadamida faqat matn so‘ralardi va operator har bir buyurtmani qo‘lda zonaga ajratardi. Lokatsiya tugmasi, avtomatik zona va oldingi manzilni eslab qolish qo‘shildi. Reklama byudjeti o‘zgarmadi, lekin bir oyda 61 ta qo‘shimcha yetkazilgan buyurtma va 8,8 mln so‘m qo‘shimcha tushum paydo bo‘ldi.

## Ko‘p uchraydigan xatolar

- **Bot ichida «operator bilan bog‘lanish» tugmasi yo‘q.** Murakkab savol bilan kelgan mijoz chiqib ketadi.
- **Kartochkada manba yo‘q.** Qaysi post yoki reklama buyurtma olib kelganini bilmaysiz.
- **Ish vaqtidan tashqari buyurtma qabul qilinadi, lekin hech kim javob bermaydi.** Bot ish vaqtini va keyingi ochilish vaqtini aytsin.
- **Narx va menyu qo‘lda yangilanadi.** Kafeda tugagan taom botda ko‘rinib turadi.
- **Bekor qilingan buyurtmalar sababi yozilmaydi.** Sababsiz statistikadan foyda yo‘q.

## Savol-javob

### Botni kanal bilan qanday bog‘lash kerak?

Kanalda qadalgan postga «Buyurtma berish» tugmasini qo‘ying va har bir menyu postiga ham shunday tugma qo‘shing. Bu haqda [kanaldagi tugmali post](/blog/kanalda-tugmali-post/) maqolasida yozganmiz.

### Onlayn to‘lovni darhol ulash kerakmi?

Shart emas. Ko‘p kafelar naqd va karta orqali kuryerga to‘lov bilan boshlaydi. Onlayn to‘lov oldindan to‘lovni talab qiladigan holatlarda (katta buyurtma, uzoq zona) foydali — tafsilotlar [Telegram botda to‘lov](/blog/telegram-botda-tolov/) maqolasida.

### Bitta bot bir nechta filial uchun ishlay oladimi?

Ha. Lokatsiya bo‘yicha eng yaqin filialni aniqlang va buyurtmani o‘sha filial guruhiga yuboring. Har bir filial uchun alohida zonalar jadvali bo‘ladi.

### Qancha vaqtda buyurtmani tasdiqlash kerak?

Mijoz uchun eng muhimi — tez javob. Ichki qoida qo‘ying, masalan, «Qabul qildim» 3 daqiqa ichida bosilmasa, rahbarga ogohlantirish ketadi.

## Xulosa

Yaxshi buyurtma boti — bu chiroyli menyu emas, balki qisqa oqim, aniq operator kartochkasi va har bir qadamda o‘lchanadigan ko‘rsatkichlar. Avval eng ko‘p mijoz tushib qolayotgan qadamni toping, keyin uni tuzating. Level Marketing’ning bepul auditida botingiz va reklamangizni birga ko‘rib chiqib, buyurtmalar qayerda yo‘qolayotganini aniqlab beramiz.

## Shu mavzuda yana

- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Telegram Mini App biznes uchun: katalog, bron va to‘lov](/blog/telegram-mini-app/)
- [Telegram botda to‘lov: provayder, havola yoki Stars](/blog/telegram-botda-tolov/)
