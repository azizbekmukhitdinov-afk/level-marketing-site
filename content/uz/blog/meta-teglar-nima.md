---
title: Meta-teglar nima: turlari, namuna va SEO uchun ahamiyati
description: Meta-teglar nima: sahifa kodida qidiruv tizimi va brauzerga ma’lumot beruvchi qatorlar. Turlari, nusxalasa bo‘ladigan kod namunasi va tekshirish tartibi.
date: 2026-12-25
slug: meta-teglar-nima
type: article
tags: meta teg, SEO, sayt, HTML, Google
key: meta-teglar-nima
rubric: biznes
cohort: biz
---

Meta-teglar — bu sahifaning HTML kodidagi `<head>` qismida joylashgan va qidiruv tizimlari hamda brauzerlarga sahifa haqida ma’lumot beradigan qatorlar. Tashrif buyuruvchi ularni sahifada ko‘rmaydi, lekin ular qidiruvdagi tavsifga, indekslashga va telefonda ko‘rinishga ta’sir qilishi mumkin.

## Meta-teglar nima uchun kerak

Ular uch vazifani bajaradi: sahifani tasvirlaydi, qidiruv robotiga ko‘rsatma beradi va brauzerga sahifani qanday ochishni aytadi. Meta-teg sahifani o‘zi yuqoriga ko‘tarmaydi; noto‘g‘risi esa uni qidiruvdan butunlay chiqarib yuborishi mumkin.

## Meta-teglar turlari

Google qo‘llab-quvvatlaydigan teglar ro‘yxati [Search Central hujjatida](https://developers.google.com/search/docs/crawling-indexing/special-tags) berilgan. Asosiylari:

| Teg | Vazifasi | Kimga kerak |
|---|---|---|
| description | Sahifa tavsifi, qidiruv parchasida chiqishi mumkin | Har bir muhim sahifa |
| robots | Indekslash va havolalar bo‘yicha ko‘rsatma | Yopiladigan sahifalar |
| viewport | Telefonda to‘g‘ri ko‘rinish | Har bir sahifa |
| charset | Harflar kodlashi (UTF-8) | Har bir sahifa |
| google-site-verification | Search Console’da egalikni tasdiqlash | Bosh sahifa |

`<title>` texnik jihatdan meta-teg emas, alohida HTML elementi, lekin SEO’da odatda shu guruhda ko‘riladi va qidiruvdagi sarlavha uchun muhim manba hisoblanadi ([Google tavsiyalari](https://developers.google.com/search/docs/appearance/title-link)).

## Meta keywords kerakmi

Yo‘q, Google uni reytingda ishlatmaydi: buni kompaniya [2009-yildayoq e’lon qilgan](https://developers.google.com/search/blog/2009/09/google-does-not-use-keywords-meta-tag). Kalit so‘zlarni bu tegga yig‘ish o‘rniga ularni sahifa matni va sarlavhalariga tabiiy kiriting.

## Meta-teglar namunasi

Quyidagi kodni nusxalab, o‘z ma’lumotingizga moslang. Shartli misol: Toshkentdagi mebel ustaxonasi.

- `<meta charset="utf-8">`
- `<meta name="viewport" content="width=device-width, initial-scale=1">`
- `<title>Oshxona mebeli buyurtmaga, Toshkent | Ustaxona nomi</title>`
- `<meta name="description" content="Oshxona mebeli o‘lchamga qarab yasaladi. Bepul o‘lchov, narx so‘mda, Toshkent bo‘ylab o‘rnatish. Arizani qoldiring.">`
- `<meta property="og:title" content="Oshxona mebeli buyurtmaga">`
- `<meta property="og:description" content="Bepul o‘lchov va o‘rnatish.">`
- `<meta property="og:image" content="https://sayt.uz/rasm.jpg">`

`og:` bilan boshlanadigan teglar (Open Graph) havola Telegram yoki Facebook’da ulashilganda chiqadigan rasm va matnni belgilaydi. Tavsif yozish formulasi [meta description](/blog/meta-description-nima/) maqolasida.

## Level Marketing tajribasi: kod emas, va’da muhim

Biz Toshkentdagi 3 yillik marketing agentligimiz va 30 dan ortiq brend bilan ishonch asosida ishlaymiz; jarayonimiz brifdan yakuniy hisobotgacha olti bosqich. Meta-teg masalasida amaliy maslahatimiz — uni reklama matni kabi yozish.

Qidiruvdagi sarlavha va tavsif ham e’lon kabi: odam bir necha variantdan birini tanlaydi. Shuning uchun mijoz chindan so‘raydigan narsani oldinga chiqaring: xizmat, shahar, narx tartibi yoki muddat. Sahifada bo‘lmagan va’dani yozmang, chunki kirgan odam darrov chiqib ketadi. Reklamada yaxshi javob bergan savol va iboralarni organik sahifalarga ham ko‘chirib ko‘ring. Ariza kelgach, unga 30 daqiqa ichida javob berish qoidasini unutmang, aks holda eng yaxshi tavsif ham foyda bermaydi. Sahifalaringiz qanday ko‘rinayotganini tekshirishda yordam kerak bo‘lsa, [bepul auditga ariza qoldiring](/ariza/).

## Meta-teglarni qanday qo‘shish mumkin

Saytingiz qanday yig‘ilganiga bog‘liq.

1. CMS yoki konstruktorda (WordPress, Tilda, Wix) sahifa sozlamalaridagi SEO bo‘limida sarlavha va tavsifni yozing.
2. Onlayn do‘konda kategoriya va tovar uchun shablon sozlang: tovar nomi, narx, shahar.
3. Kod bilan yozilgan saytda dasturchiga tayyor jadval bering: URL, title, description.
4. O‘zgarishdan keyin Search Console’dagi URL tekshiruvi bilan sahifani ko‘rib chiqing.

## Meta-teglarni qanday tekshirish

Brauzerda sahifani ochib, «Kodni ko‘rish» (Ctrl+U) orqali `<head>` qismini qidiring. Quyidagi ro‘yxat bo‘yicha o‘ting:

- har sahifada title bor va takrorlanmaydi;
- description sahifa mazmuniga mos;
- ochiq bo‘lishi kerak sahifada `noindex` yo‘q;
- viewport qo‘yilgan;
- havolani Telegram’ga tashlaganda rasm va matn to‘g‘ri chiqadi.

Qolgan ichki optimallashtirish bandlari [sahifa ichki optimallashtirish](/blog/sahifa-ichki-optimallashtirish/) ro‘yxatida.

## Ko‘p uchraydigan xatolar

Eng xavflisi — sinov davrida qo‘yilgan `<meta name="robots" content="noindex">` tegi sayt ishga tushgach qolib ketishi: sahifalar qidiruvdan yo‘qoladi. Keyingilari: barcha sahifaga bitta tavsif nusxalash, kalit so‘zni takrorlab to‘ldirish va uzun sarlavha, u qidiruvda kesilib qoladi. Google sarlavha va tavsifni so‘rovga qarab o‘zi qayta tuzishi ham mumkin, buni xato deb o‘ylamang.

## Sahifa turiga qarab title va description jadvali

Har bir sahifa turi uchun qolip tayyorlasangiz, yozish tezlashadi va takror kamayadi. Quyidagi shartli misollarni o‘zingizga moslang.

| Sahifa | Title qolipi | Description’da nima bo‘lsin |
|---|---|---|
| Bosh sahifa | asosiy xizmat, shahar, brend | kimga, nima foyda, keyingi qadam |
| Xizmat | xizmat nomi + shahar | muddat, narx tartibi, ariza |
| Tovar | tovar nomi + narx so‘mda | yetkazish, bo‘lib to‘lash, kafolat |
| Maqola | mijoz savoli | javobning qisqa mazmuni |
| Aloqa | manzil va ish vaqti | mo‘ljal, telefon, xarita |

Dasturchiga beradigan jadvalda to‘rtta ustun yetadi: sahifa manzili, yangi title, yangi description va izoh. Avval eng ko‘p ko‘riladigan va ariza keltiradigan sahifalardan boshlang, ularni Search Console’dagi ko‘rishlar bo‘yicha tanlang. O‘zgarishdan keyin ikki-to‘rt hafta o‘tib, shu sahifalarning bosish ulushini avvalgi davr bilan solishtiring. Bir vaqtda o‘nlab sahifani o‘zgartirsangiz, sanasini yozib qo‘ying, aks holda o‘sish yoki pasayish sababini topolmaysiz. Ikki tilli saytda har til sahifasiga o‘z tilida title va description yozing.

## Title va meta description farqi

Title — sahifa nomi: u brauzer yorlig‘ida ko‘rinadi va qidiruvdagi sarlavhaga asos bo‘ladi. Description — sarlavha ostidagi qisqa izoh uchun taklif. Birinchisida asosiy so‘rov qisqa aytiladi, ikkinchisida nega aynan shu sahifani ochish kerakligi tushuntiriladi. Ikkalasida bir xil gapni takrorlamang.

## Savol-javob

### Meta-teglar o‘rinni oshiradimi?
Description reyting omili emas, lekin aniq tavsif bosishlarga yordam berishi mumkin. Title va sahifa mazmuni muhimroq.

### Har sahifaga yozish shartmi?
Muhim xizmat, kategoriya va maqolalarga yozing. Qolganlarida qidiruv tizimi matndan parcha oladi.

### Instagram sahifasida meta-teg bormi?
Uni siz boshqarmaysiz; o‘z saytingizda esa to‘liq nazorat qilasiz.

## Xulosa

Meta-teglar kichik, lekin muhim sozlama. Avval noindex va viewport’ni tekshiring, keyin eng muhim o‘nta sahifaga aniq sarlavha va tavsif yozing.

## Shu mavzuda yana
- [Meta description nima: tavsif yozish formulasi va misollar](/blog/meta-description-nima/)
- [Sahifa ichki optimallashtirish: 25 bandli SEO ro‘yxat](/blog/sahifa-ichki-optimallashtirish/)
- [SEO nima: saytni Google va Yandex’da qanday ko‘tarish](/blog/seo-nima/)
