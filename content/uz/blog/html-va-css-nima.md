---
title: HTML va CSS nima: farqi, misol kod va o‘rganish yo‘li
description: HTML va CSS nima: HTML sahifa tuzilishini, CSS ko‘rinishini belgilaydi. Oddiy misol kod, teglar jadvali, JavaScript bilan farqi va o‘rganish rejasi.
date: 2026-12-25
slug: html-va-css-nima
type: article
tags: HTML, CSS, veb-dasturlash, sayt
key: html-va-css-nima
rubric: biznes
cohort: biz
---

HTML — bu veb-sahifaning tuzilishini belgilaydigan belgilash tili: sarlavha, matn, rasm, havola, forma. CSS esa o‘sha elementlarning ko‘rinishini — rang, shrift, o‘lcham va joylashuvni — boshqaradigan uslublar tili. Ikkalasi birga brauzerda ko‘radigan sahifangizning skeleti va kiyimini tashkil qiladi.

## HTML nima va qanday ishlaydi

HTML teglardan iborat. Har bir teg elementning vazifasini aytadi. Masalan, `<h1>` asosiy sarlavha, `<p>` paragraf, `<a>` havola. Brauzer faylni yuqoridan pastga o‘qib, teglar bo‘yicha sahifani tuzadi. HTML dasturlash tili emas: u shart yoki hisob-kitob bajarmaydi.

## CSS nima va qanday ishlaydi

CSS qoidalardan iborat: avval qaysi element (selektor), keyin nimani o‘zgartirish (xossa va qiymat). Masalan, “barcha tugmalar ko‘k bo‘lsin”. Bitta CSS fayl butun saytga xizmat qiladi, shuning uchun rangni bir joyda o‘zgartirsangiz, hamma sahifada yangilanadi.

## Misol: oddiy sahifa

Quyidagi shartli namunani matn muharririda `index.html` nomi bilan saqlab, brauzerda ochishingiz mumkin:

```
<!doctype html>
<style>
  h1 { color: #1e40af; }
  button { padding: 12px 20px; }
</style>
<h1>Bepul konsultatsiya</h1>
<p>Telefon raqamingizni qoldiring.</p>
<button>Ariza qoldirish</button>
```

Bu yerda sarlavha, matn va tugma HTML, rang va bo‘shliq esa CSS.

## Eng ko‘p ishlatiladigan teglar va xossalar

| HTML teg | Vazifasi | CSS xossa | Vazifasi |
|---|---|---|---|
| `h1`–`h3` | sarlavhalar | `color` | matn rangi |
| `p` | paragraf | `font-size` | harf o‘lchami |
| `img` | rasm | `margin` | tashqi bo‘shliq |
| `a` | havola | `padding` | ichki bo‘shliq |
| `form`, `input` | ariza maydoni | `display: flex` | joylashtirish |

## HTML, CSS va JavaScript farqi

HTML — nima bor, CSS — qanday ko‘rinadi, JavaScript — nima sodir bo‘ladi. Tugma bosilganda oyna ochilishi JavaScript ishi.

## Mobil moslashuvchanlik nima

Sahifa telefon, planshet va kompyuterda o‘qishli bo‘lishi kerak. Buning uchun ekran kengligiga moslanadigan joylashuv va media-so‘rovlar ishlatiladi: keng ekranda uchta ustun, tor ekranda bitta. Rasmlar kenglikdan chiqmasligi, matn kattalashtirmasdan o‘qilishi va tugmalar barmoq bilan bosilishi kerak. Reklamadan kelgan tashrif ko‘pincha telefondan bo‘ladi, shuning uchun avval tor ekran dizaynini qiling, keyin kengaytiring. Tekshirishda haqiqiy telefondan foydalaning, faqat kompyuterdagi kichraytirilgan oyna bilan cheklanmang.

## Level Marketing tajribasi: sahifa tartibi arizaga ta’sir qiladi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, jamoada 25 dan ortiq mutaxassis bor. B2B va ishlab chiqarish sohasida reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi 1,89 dollar va bu nishada qo‘ng‘iroq tugmasi ko‘pincha formadan yaxshi ishlaydi. Shu sababli sahifada telefon tugmasi katta va bosishga qulay bo‘lishi CSS vazifasi bo‘lsa ham, natijaga bevosita ta’sir qiladi.

Maslahatimiz: avval oddiy va tez sahifa qiling, bezakni keyin qo‘shing. Sarlavha, taklif, dalil va bitta tugma yetarli boshlanish. Telefonda sinab ko‘ring va forma maydonlarini kam qoldiring. Landing va reklama mosligini [bepul auditda](/ariza/) tekshiramiz.

Uchinchi maslahat: sahifadagi har bir bo‘limni “mijoz bu yerda qanday savolga javob oladi?” deb tekshiring. Javobi yo‘q bo‘lim ortiqcha bezak va yuklanish vaqti xarajati.

## Semantika va qidiruv

To‘g‘ri teg qidiruv tizimi va ekran o‘qiydigan dasturga yordam beradi. Bitta `h1`, tartibli `h2`, rasmga `alt` matni va `title` yozing. Bu haqida [SEO nima](/blog/seo-nima/) maqolasida.

## O‘rganish rejasi

1. 1-hafta: asosiy teglar, havola va rasm.
2. 2-hafta: ro‘yxat, jadval, forma.
3. 3-hafta: CSS selektorlari, rang, shrift, bo‘shliq.
4. 4-hafta: flex va grid, telefon uchun moslashuvchanlik.
5. Keyin: kichik loyiha, so‘ng JavaScript.

Har kuni 30 daqiqa yozib mashq qilish videoni ko‘rishdan foydaliroq. Xato bo‘lsa, brauzerning tekshirish (Inspect) paneli yordam beradi.

## Qachon konstruktor yetarli

Kichik aksiya sahifasi uchun tayyor konstruktor ham bo‘ladi. Maxsus dizayn, tezlik yoki murakkab integratsiya kerak bo‘lsa, HTML/CSS biladigan mutaxassis foydaliroq.

## Ko‘p uchraydigan boshlovchi xatolari

Yopilmagan teglar, `id`ni takrorlash, CSS’ni har bir elementga alohida yozish va katta rasmni siqmasdan yuklash eng ko‘p uchraydi. Shuningdek, ranglar kontrasti past bo‘lsa, matn quyosh nurida o‘qilmaydi. Kodni bo‘limlarga bo‘lib izoh yozing va o‘zgarishlarni versiyalarda saqlang. Sahifani ishga tushirishdan oldin havolalar va forma ishlashini sinab ko‘ring.

## Sahifani ishga tushirishdan oldingi tekshiruv

Telefon va kompyuterda oching, barcha havolalarni bosing, formaga sinov arizasi yuboring va u CRM yoki pochtaga kelganini tekshiring. Rasm hajmini kamaytiring, sarlavha va tavsifni yozing. Matnni boshqa odamga o‘qittiring: u taklifni besh soniyada tushunsinmi, so‘rang. So‘ng analitika kodini ulang, aks holda reklama natijasini o‘lchay olmaysiz.

Natijani bir haftadan keyin ko‘rib chiqing va qaysi bo‘limda odamlar ketib qolayotganini aniqlang.

## Mashq uchun kichik loyiha

O‘rganishni mustahkamlash uchun o‘zingiz bilgan biznes uchun bir sahifa yasang: nonvoyxona, o‘quv markazi yoki usta. Sahifada sarlavha, uchta afzallik, narx jadvali, rasm va ariza formasi bo‘lsin. Avval qog‘ozda chizing, keyin HTML tuzing, so‘ng CSS bilan bezang. Tayyor ishni portfolioga qo‘shing va kamida bir kishidan tanqid so‘rang. Keyingi hafta shu sahifani telefonga moslashtiring va rasmlarni siqing. Shunday kichik loyiha o‘nlab darsdan ko‘proq tushuncha beradi.

Natijani boshqalarga ko‘rsatishdan uyalmang: fikr-mulohaza o‘rganishni tezlashtiradi va zaif joylarni ko‘rsatadi, keyin ularni birma-bir tuzating.

Tayyor sahifani tekshirish: [Sayt dizayni chek-listi: ishga tushirishdan oldin 30 punkt](/blog/sayt-dizayni-chek-list/).

## Savol-javob

### HTML dasturlash tilimi?

Yo‘q, belgilash tili.

### CSS’siz sayt ishlaydimi?

Ha, lekin oddiy ko‘rinishda.

### Qancha vaqtda o‘rganiladi?

Asoslarni bir oyga yaqin muntazam mashq bilan egallash mumkin, ustalik ancha uzoq.

### Ish topish uchun yetadimi?

Ko‘pincha JavaScript, Git va portfolio ham kerak bo‘ladi.

## Xulosa

HTML sahifaga tuzilish, CSS ko‘rinish beradi. Kichik sahifadan boshlang va telefonda sinang. Saytingiz reklama uchun ishlayaptimi, bepul auditda birga ko‘ramiz.

## Shu mavzuda yana

- [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/)
- [Brauzer nima: qanday ishlaydi, turlari va xavfsizlik](/blog/brauzer-nima/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
