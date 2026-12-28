---
title: DNS yozuvlari nima va qanday sozlanadi: A, CNAME, MX, TXT
description: DNS yozuvlari nima va qanday sozlanadi: A, AAAA, CNAME, MX, TXT yozuvlari jadvali, pochta himoyasi, o‘zgartirish tartibi, TTL va tipik xatolar.
date: 2026-12-27
slug: dns-yozuvlari-nima-va-qanday-sozlanadi
type: article
tags: DNS, domen, hosting, MX, sayt sozlash
key: dns-yozuvlari-nima-va-qanday-sozlanadi
rubric: biznes
cohort: biz3
---

DNS yozuvlari — domen nomini kerakli serverga va xizmatlarga bog‘laydigan qoidalar ro‘yxati: A yozuvi saytni IP manzilga, CNAME bir nomni boshqa nomga, MX pochtani pochta serveriga, TXT esa tasdiqlash va himoya matnlarini belgilaydi. Ular DNS boshqaruvi turgan joyda (ro‘yxatchi, hosting yoki CDN paneli) qo‘shiladi.

Domen va hosting farqini avval [alohida maqolada](/blog/domen-va-hosting-nima/) o‘qib oling.

## Asosiy DNS yozuvlari jadvali

Yozuv turlari [Cloudflare hujjatida](https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/) batafsil berilgan.

| Yozuv | Vazifasi | Qiymat namunasi (shartli) | Qachon kerak |
|---|---|---|---|
| A | nomni IPv4 manzilga bog‘laydi | 203.0.113.10 | saytni serverga ulash |
| AAAA | IPv6 manzilga bog‘laydi | 2001:db8::10 | server IPv6 bersa |
| CNAME | nomni boshqa nomga yo‘naltiradi | shop.example.net | subdomen, tashqi xizmat |
| MX | pochtani qabul qiluvchi serverni ko‘rsatadi | mail.example.net, ustuvorlik 10 | korporativ pochta |
| TXT | matnli ma’lumot | tasdiqlash kodi, SPF | egalik va pochta himoyasi |
| NS | domen DNS’i qayerda boshqarilishi | ns1.example.net | DNS’ni ko‘chirish |

Yozuvdagi «@» belgisi ko‘pincha asosiy domenni, «www» yoki «shop» esa subdomenni bildiradi.

## DNS qayerda sozlanadi

Avval DNS’ingiz qayerdaligini aniqlang: NS yozuvlari buni ko‘rsatadi. Domenni bir joydan sotib olib, DNS’ni boshqa joyda yuritish mumkin. Ko‘p chalkashlik shu yerdan chiqadi: odam yozuvni hosting panelida o‘zgartiradi, ammo domen boshqa DNS serverlarga qarab turadi va hech narsa o‘zgarmaydi.

## Qanday sozlanadi: tartib

1. Hozirgi barcha yozuvlarni skrinshot yoki jadvalga ko‘chirib oling.
2. Xizmat bergan qiymatni rasmiy yo‘riqnomadan oling, qo‘lda yozmasdan nusxalang.
3. Bir vaqtda faqat bitta o‘zgarish kiriting.
4. TTL qiymatiga e’tibor bering: u yozuv keshda qancha turishini belgilaydi.
5. Saqlang, keyin sayt va pochtani tekshiring.
6. Ishlamasa, eski qiymatni qaytaring.

[TTL haqidagi hujjatda](https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/) aytilishicha, uzun TTL qidiruvni tezlatadi, ammo o‘zgarishlar foydalanuvchilarga kechroq yetadi. Ko‘chirishdan oldin TTL’ni kamaytirib qo‘yish foydali. O‘zgarish bir necha daqiqada ham, bir necha soatda ham ko‘rinishi mumkin.

## Pochta uchun: SPF, DKIM va DMARC

Korporativ pochtadan yuborilgan xat spamga tushmasligi va sizning nomingizdan soxta xat qiyinlashishi uchun uchta TXT asosidagi sozlama kerak. SPF qaysi serverlar domeningiz nomidan yuborishga haqli ekanini yozadi. DKIM xatga raqamli imzo qo‘yadi. DMARC tekshiruvdan o‘tmagan xat bilan nima qilishni aytadi. Google Workspace ishlatsangiz, [SPF sozlash yo‘riqnomasida](https://support.google.com/a/answer/33786) namunaviy yozuv va tekshirish tartibi bor; unga ko‘ra SPF ishlay boshlashi 48 soatgacha cho‘zilishi mumkin.

Bitta domen uchun SPF yozuvi bitta bo‘lishi kerak: ikkinchi xizmat qo‘shilsa, uni mavjud yozuv ichiga qo‘shasiz.

## Level Marketing tajribasi: domenni tasdiqlash reklamada ham kerak

Level Marketing — 3 yildan beri Toshkentda ishlaydigan marketing agentligi; 200 dan ortiq loyihada qatnashganmiz va Meta reklama kabinetlarida 700 000 dollardan ortiq budjet boshqarganmiz. DNS faqat dasturchining ishi emas: reklama platformasida domenni tasdiqlash ham ko‘pincha TXT yozuvi orqali qilinadi.

Maslahatimiz: domen va DNS kirishlari biznesning o‘z nomida tursin, pudratchining shaxsiy akkauntida emas. Kirish, to‘lov sanasi va yozuvlar ro‘yxatini bitta hujjatda saqlang. Pudratchi almashganda bu hujjat bir necha kunlik qidiruvdan qutqaradi. Tasdiqlash yo‘llari [Meta’da domenni tasdiqlash](/blog/meta-domen-tasdiqlash/) maqolasida.

Yana bir odat: DNS’da har qanday o‘zgarishdan keyin saytni, korporativ pochtani va reklama formasidan kelgan arizani sinab ko‘ring. Faqat saytni ochib ko‘rish yetarli emas, chunki pochta jim ishlamay qolishi mumkin.

Sayt va reklama ulanishlarini birga tekshirish uchun [bepul auditga yoziling](/ariza/).

## Uchta keng uchraydigan vazifa

**Saytni yangi hostingga ko‘chirish.** Avval yangi serverda saytni to‘liq tayyorlang va tekshiring. Keyin TTL’ni kamaytiring, A yozuvidagi manzilni yangisiga almashtiring. Eski serverni darhol o‘chirmang: keshda eski manzil qolgan foydalanuvchilar hali u yerga boradi. SSL sertifikati yangi serverda ishlayotganini ham ko‘ring, bu haqda [SSL sertifikat nima](/blog/ssl-sertifikat-nima/) maqolasida.

**Korporativ pochtani ulash.** Pochta xizmati bergan MX yozuvlarini kiritasiz, eski MX’larni olib tashlaysiz, so‘ng SPF, DKIM va DMARC’ni sozlaysiz. Tekshirish uchun tashqi manzilga xat yuboring va javob oling.

**Subdomen ochish.** Do‘kon yoki ariza sahifasi boshqa xizmatda tursa, odatda shop yoki promo nomiga CNAME qo‘shiladi. Xizmat panelida ham o‘sha manzilni ko‘rsatish kerak, aks holda sahifa xato beradi.

## Yozuvlar ro‘yxati namunasi

| Turi | Nomi | Qiymati | Nima uchun | Kim qo‘shgan | Sana |
|---|---|---|---|---|---|
| A | @ | 203.0.113.10 | asosiy sayt | dasturchi | ____ |
| CNAME | shop | shop.example.net | do‘kon | marketolog | ____ |
| TXT | @ | tasdiqlash kodi | reklama kabineti | marketolog | ____ |

Qiymatlar shartli. Bunday jadval bo‘lsa, olti oydan keyin «bu yozuv nima edi?» degan savolga javob tayyor bo‘ladi.

## Tipik xatolar

- eski A yozuvini o‘chirmasdan yangisini qo‘shish — tashrif ikki serverga bo‘linadi;
- DNS’ni ko‘chirganda MX yozuvlarini ko‘chirmaslik — pochta kelmay qoladi;
- bitta nomga CNAME bilan boshqa yozuvni birga qo‘yish;
- qiymat oxirida ortiqcha bo‘sh joy yoki domenning ikki marta yozilishi;
- tasdiqlash TXT yozuvini «keraksiz» deb o‘chirib tashlash.

## Dasturchiga so‘rov namunasi

> [domen] uchun DNS qayerda boshqarilayotganini va barcha yozuvlar ro‘yxatini yuboring. Har biri nima uchun kerakligini bir qatorda yozing. Ro‘yxatchi va DNS paneliga kompaniya nomidagi kirish oching. SPF, DKIM va DMARC holatini alohida ko‘rsating.

Ko‘chirish yoki katta o‘zgarishni juma kechqurunga qoldirmang: muammo chiqsa, hosting va pochta yordami bilan bog‘lanish qiyinlashadi.

## Savol-javob

### Nega o‘zgarish darhol ko‘rinmadi?

Oldingi qiymat keshda TTL tugaguncha turadi. Telefon va kompyuteringiz ham keshlaydi.

### DNS’ni Cloudflare’ga ko‘chirish shartmi?

Yo‘q. Himoya va tezlik uchun qulay, batafsil [Cloudflare nima](/blog/cloudflare-biznes-uchun/) maqolasida.

### DNS sayt fayllarini saqlaydimi?

Yo‘q. U faqat qayerga borish kerakligini aytadi, fayllar hostingda.

### MX yozuvida ustuvorlik raqami nima?

Kichik raqam avval ishlatiladi; qolganlari zaxira.

## Eski yozuvlarni tozalash

Yiliga bir marta ro‘yxatni ko‘rib chiqing. Ishlatilmayotgan xizmatga qaragan subdomen qolib ketsa, uni avval egasi bilan tasdiqlang, keyin o‘chiring.

## Xulosa

Avval ro‘yxatni saqlang, rasmiy qiymatlarni nusxalang, bittadan o‘zgartiring va tekshiring. DNS kirishlari o‘zingizda bo‘lsin.

## Shu mavzuda yana

- [Domen nima, hosting nima: farqi, .uz olish va yillik xarajat](/blog/domen-va-hosting-nima/)
- [Meta’da domenni tasdiqlash: DNS, meta teg yoki fayl orqali](/blog/meta-domen-tasdiqlash/)
- [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/)
