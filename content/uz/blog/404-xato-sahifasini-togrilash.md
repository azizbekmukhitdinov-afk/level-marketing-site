---
title: 404 xato sahifasini to‘g‘rilash: saytdagi tartib
description: 404 xato sahifasini to‘g‘rilash: buzilgan havolalarni topish, 301 yo‘naltirish qachon kerak, foydali 404 sahifa namunasi va Search Console tekshiruvi.
date: 2026-12-27
slug: 404-xato-sahifasini-togrilash
type: article
tags: 404 xato, texnik seo, sayt, yo‘naltirish
key: 404-xato-sahifasini-togrilash
rubric: biznes
cohort: biz3
---

404 xato sahifasini to‘g‘rilash uch holatga bog‘liq: sahifa ko‘chgan bo‘lsa, eski manzildan yangisiga 301 yo‘naltirish qo‘yiladi; havola xato yozilgan bo‘lsa, havolaning o‘zi tuzatiladi; sahifa rostdan o‘chirilgan bo‘lsa, 404 qoldiriladi va mehmonga foydali yo‘l ko‘rsatiladi. Har bir 404’ni yo‘qotishga urinish shart emas.

## 404 xato nimani anglatadi

404 — server «bunday sahifa topilmadi» degan javob. Bu sayt buzilgan degani emas: o‘chirilgan mahsulot manzilida 404 chiqishi to‘g‘ri holat. Muammo odamlar yoki qidiruv tizimi kerakli sahifaga borolmaganda boshlanadi.

[Google hujjatiga ko‘ra](https://developers.google.com/search/docs/crawling-indexing/http-network-errors), 4xx javobli manzil (429 dan tashqari) indeksga olinmaydi, oldin olingan bo‘lsa, indeksdan chiqariladi. 410 javobi «sahifa butunlay olib tashlandi» degan ma’noni beradi.

## Qaysi holatda nima qilish kerak

Avval 404 sababini aniqlang, keyin mos amalni tanlang.

| Holat | Amal |
|---|---|
| Sahifa yangi manzilga ko‘chgan | Eskidan yangisiga 301 yo‘naltirish |
| Sayt ichida havola xato | Havolani to‘g‘rilash |
| Tashqi sayt yoki reklama xato manzilga boradi | Havolani almashtirish, imkoni bo‘lmasa yo‘naltirish |
| Mahsulot tugagan, o‘xshashi bor | Eng yaqin o‘rinbosarga yo‘naltirish yoki sahifani «sotuvda yo‘q» deb qoldirish |
| Mahsulot o‘chirilgan, o‘rni yo‘q | 404 yoki 410 qoldirish |
| Spam yoki tasodifiy manzil | E’tibor bermaslik |

Hamma eski manzilni bosh sahifaga yo‘naltirmang: odam qidirgan narsasini topmaydi, qidiruv tizimi esa buni xato sahifa deb hisoblashi mumkin.

## Buzilgan havolalarni qanday topish mumkin

Asosiy manba — [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/). Unda sahifalarni indekslash hisobotida «Topilmadi (404)» holatidagi manzillar ro‘yxati bor. Har bir manzilni bosib, qayerdan topilganini ko‘ring.

Qo‘shimcha manbalar:

1. Server jurnali — qaysi manzillar haqiqatan so‘ralayotganini ko‘rsatadi.
2. Analitika — sarlavhasi «sahifa topilmadi» bo‘lgan sahifaga kirishlar.
3. Havola tekshiruvchi dastur — sayt ichidagi uzilgan havolalarni topadi.
4. Reklama kabineti va Instagram bio — e’londagi havolalarni qo‘lda bosib chiqing.

Ro‘yxatni jadvalga yozing: eski manzil, manba, kirishlar soni, qaror, mas’ul, sana. Avval ko‘p odam kirayotgan va reklama ulangan manzillarni tuzating.

## 301 yo‘naltirishni qo‘yish

301 doimiy ko‘chishni bildiradi, va Google buni yangi manzilni asosiy deb hisoblash uchun signal sifatida ishlatadi ([yo‘naltirishlar bo‘yicha qo‘llanma](https://developers.google.com/search/docs/crawling-indexing/301-redirects)). Sozlash usuli platformaga bog‘liq: ko‘p CMS’da plagin yoki maxsus bo‘lim bor, serverda esa sozlama fayli orqali qilinadi.

Nginx uchun bitta manzil namunasi:

```
location = /eski-sahifa/ {
    return 301 /yangi-sahifa/;
}
```

Zanjir yaratmang: A sahifa B ga, B esa C ga yo‘naltirilsa, A ni to‘g‘ridan-to‘g‘ri C ga o‘tkazing. O‘zgarishdan keyin har bir manzilni brauzerda ochib tekshiring.

## Level Marketing tajribasi: reklama havolasi ham tekshiriladi

Level Marketing — Toshkentdagi marketing agentligi, biz 200 dan ortiq loyiha ustida ishlaganmiz va Meta reklama kabinetlarimiz orqali 700 000 dollardan ortiq byudjet o‘tgan. Ish jarayonimiz olti bosqichdan iborat: brif, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Saytga trafik yuboradigan har qanday reklamada ishga tushirish bosqichi havola ochilishidan boshlanishi kerak.

Maslahatimiz oddiy: e’lonni yoqishdan oldin uning havolasini telefonda o‘zingiz bosing, UTM belgilari bilan birga. Sahifa 404 bersa, to‘langan har bir bosish havoga ketadi, va buni faqat bir necha kundan keyin raqamlardan sezib qolasiz.

Katalogda mahsulot tez almashadigan biznesda bu tekshiruvni har hafta qiladigan odam belgilang.

Tekshiruv bir necha daqiqa oladi, o‘tkazib yuborilgani esa butun kunlik byudjetga tushishi mumkin.

Sayt va reklama yo‘lini birga ko‘zdan kechirishni istasangiz, [bepul auditga yoziling](/ariza/).

## Foydali 404 sahifa namunasi

Yaxshi 404 sahifa uzr so‘rab to‘xtamaydi, balki keyingi qadamni beradi. Namuna matn (shartli misol):

| Qism | Matn |
|---|---|
| Sarlavha | «Bu sahifa topilmadi» |
| Izoh | «Manzil o‘zgargan yoki mahsulot sotuvdan chiqqan bo‘lishi mumkin.» |
| Havolalar | Katalog, mashhur bo‘limlar, bosh sahifa |
| Qidiruv | Sayt bo‘ylab qidiruv maydoni |
| Aloqa | Telefon va Telegram |

Muhim texnik shart: sahifa dizayni chiroyli bo‘lsa ham, server 404 kodini qaytarishi kerak. Agar 200 kodi bilan «topilmadi» matni ko‘rsatilsa, Search Console uni «soft 404» deb belgilashi mumkin.

## Reklama va katalogda 404 xavfini kamaytirish

Muammoni keyin qidirgandan ko‘ra oldini olish arzon. Mahsulot o‘chirishdan oldin unga qaysi e’lon, post yoki sahifa havola berayotganini tekshiring. Manzil (URL) ni o‘zgartirsangiz, yo‘naltirishni shu kuniyoq qo‘ying. Aksiya sahifalarini muddati tugagach o‘chirib tashlamang: «aksiya yakunlandi» deb yozib, joriy takliflarga havola qoldiring, chunki eski postlar hali ham odam olib kelishi mumkin.

Chop etilgan materiallardagi QR kodlarga alohida e’tibor bering: qog‘ozni qayta chop etib bo‘lmaydi, shuning uchun kodni o‘zingiz boshqaradigan qisqa manzilga bog‘lang. Keyin manzilni istalgan vaqtda boshqa sahifaga yo‘naltirasiz.

## Tuzatgandan keyin nima qilinadi

Yo‘naltirishlar qo‘yilgach, sayt xaritasini yangilang: unda faqat ochiladigan manzillar qolsin. Search Console’da muammo sahifasida «tuzatishni tekshirish» tugmasini bosing; tekshiruv odatda ikki haftagacha, ba’zan undan ko‘p davom etadi. Ro‘yxatni oyda bir marta qayta ko‘ring, ayniqsa katalog yangilangandan keyin. Sayt ko‘chirilayotgan bo‘lsa, manzillar xaritasini oldindan tuzing; bu jarayonning bir ko‘rinishi [Saytni HTTPS ga o‘tkazish tartibi: bosqichma-bosqich](/blog/saytni-https-ga-otkazish-tartibi/) maqolasida berilgan.

## Kichik sayt uchun haftalik tartib

Katta vositalar shart emas. Haftada yigirma daqiqa ajrating: bosh sahifadan asosiy bo‘limlarga bosib chiqing, formani sinang, reklamadagi va ijtimoiy tarmoqlardagi havolalarni oching, Search Console’da yangi 404 paydo bo‘lganini ko‘ring. Topilgan har bir muammoni jadvalga yozib, kim va qachon tuzatishini belgilang. Keyingi hafta shu ro‘yxatdan boshlang.

Saytni qayta yasayotgan bo‘lsangiz, eski manzillar ro‘yxatini oldin yuklab oling: yangi sayt ochilgandan keyin eski tuzilmani tiklash ancha qiyin. Aynan shu paytda ko‘p sahifa bir vaqtda yo‘qoladi va ular qidiruvdan kelayotgan odamlarni ham olib ketadi.

## Savol-javob

### 404 sahifalar saytning qidiruvdagi o‘rnini tushiradimi?

O‘chirilgan sahifaning 404 berishi tabiiy holat. Zarar kerakli sahifalar yoki ko‘p havolali manzillar yo‘qolganda bo‘ladi.

### 301 yoki 302?

Sahifa butunlay ko‘chgan bo‘lsa 301, vaqtincha almashtirilgan bo‘lsa 302.

### Yo‘naltirishni qancha saqlash kerak?

Google iloji boricha uzoq, odatda kamida bir yil saqlashni tavsiya qiladi.

### Telefonda 404 chiqsa-yu, kompyuterda ochilsa-chi?

Mobil versiya manzillari alohida bo‘lishi mumkin. Havolani ikkala qurilmada tekshiring va keshni tozalang.

## Xulosa

Sababni aniqlang, ko‘chgan sahifani yo‘naltiring, xato havolani tuzating, o‘chirilganini 404 holida qoldiring va foydali sahifa bering. Saytingizdan ariza kelmayotgan bo‘lsa, [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [Sitemap.xml nima: sayt xaritasini to‘g‘ri tuzish va yuborish](/blog/sitemap-xml/)
- [Redirekt nima: 301 va 302 farqi, sozlash va xatolar](/blog/redirekt-nima/)
