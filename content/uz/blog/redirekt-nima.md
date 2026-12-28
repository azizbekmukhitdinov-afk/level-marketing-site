---
title: Redirekt nima: 301 va 302 farqi, sozlash va xatolar
description: Redirekt nima: foydalanuvchini eski manzildan yangisiga yo‘naltirish, 301 va 302 farqi, .htaccess namunasi, sayt ko‘chirish rejasi.
date: 2026-12-26
slug: redirekt-nima
type: article
tags: redirekt, 301, SEO, sayt
key: redirekt-nima
rubric: target
cohort: biz2
---

Redirekt — bu brauzer yoki qidiruv roboti bitta manzilni so‘raganda uni avtomatik ravishda boshqa manzilga yo‘naltirish. Sahifa ko‘chganda, o‘chirilganda yoki domen almashganda redirekt odamni to‘g‘ri joyga olib boradi va qidiruv tizimiga yangi manzilni ko‘rsatadi.

## Redirekt qachon kerak

- sahifa manzili (URL) o‘zgarganda;
- eski domendan yangisiga ko‘chganda;
- saytni `http` dan `https` ga o‘tkazganda;
- `www` li va `www` siz variantlardan bittasini tanlaganda;
- o‘chirilgan mahsulot o‘rniga mos sahifa bo‘lganda;
- vaqtinchalik aksiya yoki texnik ishlar paytida.

## Turlari: doimiy va vaqtinchalik

Google ikki guruhni ajratadi: doimiy yo‘naltirishni u yangi manzil asosiy (kanonik) bo‘lishi kerakligi haqidagi signal sifatida ishlatadi, vaqtinchaligini esa bunday signal deb hisoblamaydi ([Google qo‘llanmasi](https://developers.google.com/search/docs/crawling-indexing/301-redirects)).

| Kod | Ma’nosi | Qachon |
|---|---|---|
| 301 | doimiy ko‘chdi | manzil butunlay o‘zgardi |
| 308 | doimiy (so‘rov usuli saqlanadi) | texnik jamoa tanlasa |
| 302 | vaqtincha topildi | qisqa muddatli o‘zgarish |
| 307 | vaqtinchalik (usul saqlanadi) | vaqtinchalik texnik holat |

Google iloji boricha server tomonidagi redirektni tavsiya qiladi; sahifadagi meta refresh yoki JavaScript yo‘li ishonchliligi pastroq.

## Sozlash namunasi

Apache serverida `.htaccess` fayliga yoziladigan sodda namuna:

```
Redirect 301 /eski-sahifa/ https://example.uz/yangi-sahifa/
```

Nginx va boshqa serverlarda sintaksis boshqacha, shuning uchun dasturchingizga eski va yangi manzillar jadvalini bering. CMS (masalan, WordPress) ishlatsangiz, redirekt uchun plagin mavjud bo‘lishi mumkin; o‘zgartirishdan oldin zaxira nusxa oling.

## Sayt ko‘chirishda redirekt xaritasi

Domen yoki struktura o‘zgarsa, hamma narsani bosh sahifaga yo‘naltirmang. Har bir muhim eski sahifa mazmunan eng yaqin yangi sahifaga borsin. Jadval namunasi:

| Eski manzil | Yangi manzil | Kod |
|---|---|---|
| /mahsulot/stol | /mebel/stollar/ | 301 |
| /aksiya-yoz | /aksiyalar/ | 302 |
| /kontakt.php | /aloqa/ | 301 |

Ishlangan misol (shartli): do‘kon 200 sahifali katalogni yangilaydi. Avval eng ko‘p tashrif va havola olgan 40 sahifa uchun alohida moslik tuziladi, qolganlari toifa sahifalariga ulanadi. Ishga tushirishdan keyin ro‘yxatdagi har bir manzil bitta-bitta tekshiriladi.

## Ko‘p uchraydigan xatolar

- **Zanjir:** A → B → C. To‘g‘ridan-to‘g‘ri A → C qiling.
- **Halqa:** sahifa o‘ziga qaytadi va ochilmaydi.
- **Hammasi bosh sahifaga:** odam qidirgan narsasini topolmaydi.
- **Vaqtinchalik kod doimiy o‘zgarishga:** signal chalkashadi.
- **Ichki havolalar eskicha qoladi:** ularni ham yangilang.
- **Reklama havolalari eskicha:** e’lon manzillarini tekshiring.

## Qanday tekshirish

Brauzerda eski manzilni ochib, yakuniy sahifa to‘g‘riligini ko‘ring. Brauzerning dasturchi oynasidagi Network bo‘limida javob kodi va zanjir ko‘rinadi. [Google Search Console](/blog/google-search-console/) esa indekslash hisobotlarida muammoli sahifalarni ko‘rsatadi. Ko‘chirishdan keyin bir necha hafta trafik va xatolarni kuzating. Ichki bog‘lanishni [ichki havolalar](/blog/ichki-havolalar/) qo‘llanmasi bilan tartibga soling.

## Level Marketing tajribasi: reklama havolasi ham sahifa

Biz Toshkentdagi marketing agentlikmiz: 200 dan ortiq loyihada qatnashganmiz va Meta kabinetlarida 700 000 dollardan ortiq byudjet bilan ishlaganmiz. Bunday reklamada bosilgan havola ochilmasa yoki boshqa sahifaga sakrab ketsa, pul behuda ketadi, shuning uchun sayt manzillari o‘zgarganda reklama havolalarini ham birga tekshirish kerak.

Amaliy maslahatimiz: kampaniyani yoqishdan oldin havolani telefondan bosib ko‘ring; redirekt UTM-belgilarni yo‘qotmayotganini tekshiring (manzil oxiridagi parametrlar yangi manzilda ham qolsin). Lid formasi ishlatsangiz, sayt muammosi ariza yig‘ishga ta’sir qilmaydi, lekin “batafsil” havolalari baribir ishlashi kerak. Saytingiz va reklama yo‘lini [bepul audit](/ariza/)da tekshirib beramiz.

Kampaniya uzoq davom etsa, manzillarni har oy bir marta qayta ochib ko‘ring.

O‘zgarishlarni kim tekshirganini va qachonligini yozib boring, keyin muammo chiqsa, sabab tez topiladi.

## Ko‘chirishdan oldingi tayyorgarlik

Redirekt ishini yangi sayt tayyor bo‘lgach emas, undan oldin boshlang. Birinchi navbatda hozirgi manzillar ro‘yxatini yig‘ing: sayt xaritasi (sitemap), Search Console’dagi ko‘rsatiladigan sahifalar, reklama va ijtimoiy tarmoqdagi havolalar, QR kodli bosma materiallar. QR kod eski manzilni ko‘rsatsa, uni qayta chop etish o‘rniga redirekt ishlaydi.

Keyin har bir manzilga mas’ul belgilang va test muhitida sinang. Ishga tushirish kunini band mavsumdan uzoqroq tanlang: aksiya yoki bayram oldi emas. Orqaga qaytish rejasi ham bo‘lsin: xatolik topilsa, kim va qanday eski holatni tiklaydi. Ishga tushirilgach, birinchi kunning o‘zida ro‘yxatdagi eng muhim 20 manzilni qo‘lda ochib chiqing, formalar va to‘lov tugmasini sinab ko‘ring. Keyingi haftalarda 404 xatolari paydo bo‘lsa, ularning manbasini aniqlab, mos sahifaga yo‘naltiring. Jadvalni o‘chirmang: u keyingi o‘zgarishda ham kerak bo‘ladi.

## Kim nima qiladi

Kichik kompaniyada ham vazifalarni ajratish foydali. Egasi yoki marketing mas’uli eski sahifalar ro‘yxati va har birining yangi o‘rnini tasdiqlaydi; dasturchi server sozlamasini yozadi; reklama mutaxassisi e’lon manzillari va UTM’larni yangilaydi; menejer ishga tushirishdan keyin ariza formasini sinaydi. Har bir bandda sana va ism yozilsa, «kim qilgan edi» degan savol qolmaydi. Shartnoma bo‘yicha pudratchi ishlasa, redirekt jadvali topshirilishi kerak bo‘lgan natija sifatida yozilsin.

Redirekt mazmun o‘rnini bosmaydi: yangi sahifa eskisidan qashshoq bo‘lsa, manzil to‘g‘ri bo‘lsa ham natija pasayishi mumkin.

Bir oydan keyin trafik va arizalarni ko‘chishdan oldingi davr bilan mavsumni hisobga olib solishtiring.

Natijani reja bilan yozma solishtiring va ochiq qolgan vazifalarni mas’ul xodimlarga topshiring, aks holda mayda xatolar oylab qolib ketadi.

Kichik saytda ham shu tartib o‘zini oqlaydi: bir soatlik tekshiruv yo‘qolgan mijozlardan arzonroq.

## Savol-javob

### 301 va 302 ning farqi nima?

301 — sahifa doimiy ko‘chdi, 302 — vaqtincha. Google 301 ni yangi manzil asosiy ekani haqidagi signal deb oladi.

### Redirekt SEO’ga zarar qiladimi?

To‘g‘ri sozlangan doimiy redirekt ko‘chishning odatiy qismi. Zanjir va noto‘g‘ri moslik muammo keltiradi.

### Qancha vaqt saqlash kerak?

Iloji boricha uzoq, hech bo‘lmasa eski manzillarga tashrif va havolalar kelayotgan davrda.

### O‘chirilgan sahifaga mos o‘rin yo‘q bo‘lsa?

Sahifa haqiqatan yo‘q bo‘lsa, 404 yoki 410 javobi begona sahifaga yo‘naltirishdan yaxshiroq.

## Xulosa

Redirekt — manzil o‘zgarganda odam va robotni yo‘qotmaslik usuli. Doimiy o‘zgarishga 301, vaqtinchalikka 302 ishlating, zanjirlardan saqlaning va har bir manzilni tekshiring. Ko‘chish rejasini birga ko‘rib chiqishimizni istasangiz, bepul auditga yozing.

## Shu mavzuda yana

- [Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)
- [Canonical teg: dublikat sahifalarni qanday birlashtirish](/blog/canonical-teg/)
- [Ichki havolalar: sayt sahifalarini to‘g‘ri bog‘lash qo‘llanmasi](/blog/ichki-havolalar/)
