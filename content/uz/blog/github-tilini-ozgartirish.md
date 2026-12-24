---
title: GitHub tilini o‘zgartirish: o‘zbek va rus tili bormi
description: GitHub tilini o‘zgartirish mumkinmi: sayt faqat inglizcha, mobil ilovada 7 til, brauzer tarjimasi, Trending tili, repozitoriy tili va kerakli atamalar lug‘ati.
date: 2026-12-24
slug: github-tilini-ozgartirish
type: article
tags: GitHub tili, GitHub o‘zbekcha, GitHub Mobile, brauzer tarjimasi, Linguist
key: github-tilini-ozgartirish
rubric: biznes
cohort: reach
---

[github.com](https://github.com/) saytining interfeys tilini o‘zgartirib bo‘lmaydi: sozlamalarda bunday band yo‘q, menyular inglizcha. O‘zbek va rus tili ham yo‘q. Sahifani o‘qish uchun brauzer tarjimasidan foydalaning. Telefondagi GitHub Mobile ilovasida esa yetti tildan birini tanlash mumkin.

Bu mustaqil qo‘llanma, GitHub’ning sahifasi emas.

## Qayerda qaysi til bor

| Joy | Tilni o‘zgartirsa bo‘ladimi |
|---|---|
| github.com sayti | yo‘q, inglizcha |
| GitHub Mobile | ha, qo‘llanadigan tillar ichidan |
| GitHub Desktop | rasmiy o‘zbek yoki rus tili yo‘q |
| Repozitoriy matni (README, izoh) | muallif qaysi tilda yozgan bo‘lsa, shunda |

## GitHub Mobile’da tilni o‘zgartirish

[Rasmiy hujjatga](https://docs.github.com/en/get-started/using-github/github-mobile) ko‘ra ilova quyidagi tillarda ishlaydi: ingliz, ispan, yapon, portugal (Braziliya), soddalashtirilgan xitoy, koreys va nemis.

1. Telefon tilingiz shu ro‘yxatda bo‘lsa, ilova o‘zi o‘sha tilda ochiladi.
2. Boshqa tanlash uchun GitHub Mobile’ni oching.
3. Ilovaning **Settings** menyusiga kiring.
4. Til bandida kerakli tilni belgilang.

Ilovani faqat rasmiy do‘kondan o‘rnating: [GitHub yuklab olish](/blog/github-yuklab-olish/).

## Saytni o‘zbek yoki rus tiliga tarjima qilish

**Chrome, kompyuter:**

1. Kerakli GitHub sahifasini oching.
2. Sahifaning bo‘sh joyida sichqonchaning o‘ng tugmasini bosing.
3. Tarjima qilish bandini tanlang.
4. Tarjima oynasidagi menyudan maqsad tilni o‘zbek yoki rus qiling.

Batafsil: [Chrome yordam sahifasi](https://support.google.com/chrome/answer/173424?hl=uz). Edge va Safari’da ham tarjima funksiyasi bor, tillar ro‘yxati farq qiladi.

**Ehtiyot bo‘ling:**

- Kod, buyruq va fayl nomlarini tarjima qilingan sahifadan nusxalamang: tarjimon so‘zni o‘zgartirib qo‘yishi mumkin. Avval asl tilga qayting.
- **Delete**, **Archive**, **Make public** kabi xavfli tugmalarni faqat inglizcha asl nomi bo‘yicha bosing.

## GitHub’dagi asosiy so‘zlar lug‘ati

| Inglizcha | Ma’nosi |
|---|---|
| Repository | loyiha papkasi va uning tarixi |
| Commit | saqlangan o‘zgarish |
| Branch | alohida ish tarmog‘i |
| Pull request | o‘zgarishni qo‘shish so‘rovi |
| Issue | vazifa yoki xato haqida yozuv |
| Fork | boshqa loyihaning o‘zingizdagi nusxasi |
| Clone | loyihani kompyuterga ko‘chirish |
| Settings | sozlamalar |

Shu sakkiz so‘zni bilsangiz, menyuda adashish ancha kamayadi.

## «Spoken Language» nima

[Trending sahifasida](https://github.com/trending) **Spoken Language** filtri bor. U mashhur repozitoriylarni yozilgan inson tili bo‘yicha saralaydi. Bu interfeys tilini o‘zgartirmaydi.

## Repozitoriyning dasturlash tili

«GitHub tili» deb ba’zan loyiha sahifasidagi **Languages** chizig‘i nazarda tutiladi. U fayllar tarkibiga qarab avtomatik hisoblanadi. Noto‘g‘ri chiqsa, repozitoriyga `.gitattributes` fayli bilan ayrim papkalarni hisobdan chiqarish mumkin, masalan:

```
docs/** linguist-documentation
vendor/** linguist-vendored
```

Bu loyiha egasining ishi; boshqa odamning repozitoriyida o‘zgartirib bo‘lmaydi.

Boshqa odamlarning loyihasini dasturlash tili bo‘yicha topish uchun GitHub qidiruviga `language:python` yoki `language:javascript` kabi filtr qo‘shing. Masalan, `telegram bot language:python` so‘rovi Python’da yozilgan botlarni ko‘rsatadi. Inson tili bo‘yicha natija kerak bo‘lsa, qidiruv so‘zining o‘zini o‘sha tilda yozib ko‘ring.

## O‘z repozitoriyingizni o‘zbek yoki rus tilida yuritish

Menyu inglizcha bo‘lsa ham, mazmunni istalgan tilda yozasiz: README, izoh, Issue va Pull request tavsifi Unicode matnni qabul qiladi. Ikki tilli loyiha uchun oddiy tuzilma:

```
README.md       (asosiy til)
README.ru.md    (ruscha nusxa)
```

README boshiga bir qator havola qo‘ying:

```
[O‘zbekcha](README.md) | [Ruscha](README.ru.md)
```

Qoida sifatida kod nomlari, o‘zgaruvchilar va buyruqlarni inglizcha qoldiring, tushuntirishni jamoa o‘qiydigan tilda yozing. Buyurtmachi dasturchi bo‘lmasa, undan README ichida uch narsani so‘rang: sayt qanday ishga tushiriladi, parollar qayerda saqlanadi (matnning o‘zida emas), muammo chiqsa kimga yoziladi.

## Level Marketing tajribasi: inglizcha menyu va biznes egasi

Biz Toshkentdagi 3 yillik marketing agentligimiz, 50 dan ortiq loyihada ishlaganmiz. GitHub’da sayt yoki bot kodi turadigan biznes egasiga maslahatimiz: interfeysni tarjima qilishga emas, egalikka e’tibor bering. Akkaunt yoki tashkilot kompaniya pochtasiga ochilganini, ikki bosqichli himoya yoqilganini va tiklash kodlari sizda ekanini tekshiring.

Dasturchi bilan ishni ham aniq kelishing: har bir o‘zgarish Issue yoki qisqa izoh bilan yozilsin, izoh siz tushunadigan tilda bo‘lsin. Shunda menyuni tarjima qilmasdan ham nima qilingani va qachon qilinganini ko‘rasiz, boshqa mutaxassisga o‘tganda esa hammasi qayta so‘ralmaydi.

Sayt formasi ishlamay qolsa, arizalar yo‘qoladi; lidga 30 daqiqada javob berishni maqsad qilgan bo‘lsangiz, avval forma ishlayotganini har kuni sinab ko‘ring. Saytdagi ariza yo‘lini birga tekshirish uchun [bepul auditga ariza qoldiring](/ariza/).

## Muammo va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| Sozlamalarda til bandi yo‘q | sayt faqat inglizcha | brauzer tarjimasi |
| Tarjima taklif qilinmayapti | brauzerda o‘chirilgan | Chrome sozlamalaridagi tillar bo‘limida yoqing |
| Tugmalar siljib yoki ishlamay qoldi | tarjima sahifani buzgan | asl tilga qayting |
| Mobil ilova inglizcha | telefon tili ro‘yxatda yo‘q | bu kutilgan holat |

## Soxta «ruslashtirgich»lardan saqlaning

«GitHub Desktop rus tilida» deb tarqatiladigan o‘zgartirilgan o‘rnatuvchilar yoki notanish kengaytmalar parol va tokenni o‘g‘irlashi mumkin. Desktop jamoasi boshqa tillarni hozircha qo‘sha olmasligini [ochiq yozgan](https://github.com/desktop/desktop/issues/21943). Parolni faqat github.com da kiriting. Kirish muammosi bo‘lsa — [GitHub kirish](/blog/github-kirish/), sayt ochilmasa — [GitHub ishlamayapti](/blog/github-ishlamayapti/).

## Savol-javob

### GitHub’da o‘zbek tili bormi?

Yo‘q, na saytda, na mobil ilova tillari ro‘yxatida.

### GitHub’ni rus tiliga qanday o‘tkazaman?

Sayt sozlamasi bilan bo‘lmaydi. Brauzer orqali sahifani tarjima qiling.

### GitHub Desktop rus tilidami?

Rasmiy rus tili qo‘shilmagan. Ilova tilini almashtirish bandini kutmang.

### Profil sozlamasidagi til nimaga kerak?

U interfeys tili emas: til bilan bog‘liq tanlov faqat ko‘rsatiladigan loyihalar ro‘yxatiga ta’sir qiladi.

## Shu mavzuda yana

- [GitHub ro‘yxatdan o‘tish: akkaunt ochish qadamlari](/blog/github-royxatdan-otish/)
- [GitHub yuklab olish: Desktop, telefon va ZIP fayl](/blog/github-yuklab-olish/)
- [GitHub bepulmi: Free rejaga nima kiradi va limitlar](/blog/github-bepul/)
