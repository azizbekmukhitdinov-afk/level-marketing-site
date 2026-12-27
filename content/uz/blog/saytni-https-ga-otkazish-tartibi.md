---
title: Saytni HTTPS ga o‘tkazish tartibi: bosqichma-bosqich
description: Saytni HTTPS ga o‘tkazish tartibi: sertifikat olish, o‘rnatish, 301 yo‘naltirish, aralash kontentni tuzatish va Google Search Console tekshiruvi.
date: 2026-12-27
slug: saytni-https-ga-otkazish-tartibi
type: article
tags: https, ssl sertifikat, texnik seo, sayt
key: saytni-https-ga-otkazish-tartibi
rubric: biznes
cohort: biz3
---

Saytni HTTPS ga o‘tkazish tartibi besh qadamdan iborat: zaxira nusxa olish, TLS (SSL) sertifikatini o‘rnatish, sayt ichidagi barcha havolalarni https ga almashtirish, HTTP so‘rovlarni 301 bilan yo‘naltirish va Google Search Console’da natijani kuzatish. Domen o‘zgarmaydi, faqat manzil boshi o‘zgaradi.

## HTTPS nima uchun kerak

HTTPS brauzer va server orasidagi ma’lumotni shifrlaydi, shuning uchun formaga yozilgan telefon raqami yo‘lda o‘qib bo‘lmaydi. Brauzerlar himoyalanmagan sahifani «xavfsiz emas» deb belgilaydi, bu mijoz ishonchiga ta’sir qiladi.

Google [sahifa qulayligi bo‘yicha qo‘llanmasida](https://developers.google.com/search/docs/appearance/page-experience) sahifaning HTTPS orqali berilishini tekshirishni tavsiya qiladi. Bu o‘z-o‘zidan yuqori o‘rin kafolati emas, lekin bugungi saytning asosiy talabi. Sertifikat turlari haqida [SSL sertifikat nima: turlari, muddati va qanday o‘rnatiladi](/blog/ssl-sertifikat-nima/) maqolasida yozilgan.

## Tayyorgarlik: zaxira va ro‘yxat

O‘zgartirishdan oldin fayllar va ma’lumotlar bazasidan nusxa oling va qaytarish yo‘lini tekshiring. So‘ng quyidagi jadvalni to‘ldiring.

| Nimani yozib olish kerak | Nega |
|---|---|
| Barcha domen va subdomenlar | Sertifikat hammasini qoplashi kerak |
| Sayt ichidagi absolyut havolalar | http bilan qolganlari ogohlantirish beradi |
| Tashqi skriptlar va shriftlar | https versiyasi bo‘lishi shart |
| To‘lov va integratsiya manzillari | Eski webhook ishlamay qolishi mumkin |
| Reklama va ijtimoiy tarmoq havolalari | Keyin yangilanadi |

Ishni tashrif eng kam bo‘ladigan paytga rejalashtiring.

## Sertifikat olish va o‘rnatish

Ko‘p xostinglarda bepul sertifikat bitta tugma bilan yoqiladi. [Let’s Encrypt](https://letsencrypt.org/docs/faq/) bepul sertifikat beradi; standart sertifikat muddati 90 kun va u avtomatik yangilanishi kerak (2026-yil dekabr holatiga). Muddat qisqaradi: [Let’s Encrypt rejasiga ko‘ra](https://letsencrypt.org/2025/12/02/from-90-to-45), 2027-yil 10-fevraldan standart sertifikat 64 kun, 2028-yil fevraldan 45 kun bo‘ladi. Batafsil [Let’s Encrypt nima va qanday ishlatiladi: bepul SSL](/blog/lets-encrypt-nima-va-qanday-ishlatiladi/) maqolasida.

Tartib:

1. Xosting panelida SSL bo‘limini toping.
2. Asosiy domen va www variantini tanlang.
3. Sertifikat chiqqach, `https://domeningiz.uz` manzilini oching.
4. Avtomatik yangilanish yoqilganini tekshiring.

Cloudflare kabi xizmat orqali ham ulash mumkin, bunda [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/) qo‘llanmasidagi shifrlash rejimiga e’tibor bering.

## Yo‘naltirish va aralash kontent

Barcha http manzillar mos https manzilga 301 bilan o‘tishi kerak, bitta sakrashda. Nginx namunasi:

```
server {
    listen 80;
    server_name domeningiz.uz www.domeningiz.uz;
    return 301 https://domeningiz.uz$request_uri;
}
```

Keyin aralash kontentni qidiring: https sahifada http orqali yuklanayotgan rasm, skript yoki shrift. Brauzer konsoli ogohlantirishni ko‘rsatadi. Ma’lumotlar bazasidagi eski manzillarni almashtirish, canonical teglar, sitemap va robots.txt’ni yangilash shu bosqichga kiradi.

## Level Marketing tajribasi: o‘tishdan keyin reklama yo‘lini tekshiring

Biz Toshkentda joylashgan, 3 yillik marketing agentlikmiz, jamoada target, SMM, video va analitika mutaxassislari bor. Ishimiz olti bosqichda boradi, ishga tushirish va optimallashtirishdan keyin hisobot chiqadi. Sayt texnik o‘zgarganda aynan shu bosqichlar xavf ostida qoladi: e’lon eski manzilga qaraydi, analitika ma’lumoti uziladi.

Shu sababli o‘tish kunining o‘zida reklama havolalarini telefonda bosib chiqishni, UTM belgilari yo‘naltirishdan keyin ham saqlanayotganini tekshirishni va sinov arizasini yuborishni maslahat beramiz. Forma eski http manziliga yuborayotgan bo‘lsa, ariza jimgina yo‘qolishi mumkin. Lidlar soni tushsa, sababi reklama emas, sayt bo‘lishi mumkin.

O‘tishdan keyin arizalar kamaysa, [bepul auditga yoziling](/ariza/).

Ish kunidan keyin bir haftagacha har kuni arizalar sonini oldingi hafta bilan solishtiring.

## Search Console va tekshiruv

[Google Search Console: biznes egasi uchun qo‘llanma](/blog/google-search-console/)’da https variantini tasdiqlang; domen turidagi mulk barcha variantlarni qamraydi. Google’ning [sayt ko‘chirish qo‘llanmasiga ko‘ra](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes), http’dan https’ga o‘tishda «manzil o‘zgarishi» vositasidan foydalanish shart emas. Yo‘naltirishlarni iloji boricha uzoq, odatda kamida bir yil saqlang.

Bir necha hafta davomida indekslash hisoboti va qidiruv trafikini kuzating. Qisqa tebranish bo‘lishi mumkin, chunki Google har bir manzilni alohida qayta ko‘rib chiqadi.

## O‘tishda uchraydigan muammolar

| Belgi | Ehtimoliy sabab | Yechim |
|---|---|---|
| «Yo‘naltirishlar juda ko‘p» xatosi | Server va proksi bir-biriga qarshi yo‘naltiradi | Shifrlash rejimi va server qoidasini moslang |
| Qulf belgisi yo‘q | Sahifada http resurs qolgan | Konsoldagi manzillarni almashtiring |
| Sertifikat boshqa nomga | Subdomen qoplanmagan | Sertifikatni qayta chiqaring |
| Faqat bosh sahifaga o‘tyapti | Qoida yo‘lni saqlamagan | Yo‘naltirishga so‘rov yo‘lini qo‘shing |

Uchinchi tomon xizmatlarini ham unutmang: Google Biznes Profili, Telegram kanal tavsifi, Instagram bio va chop etilgan QR kodlardagi havolalar eski manzilda qolishi mumkin. Yo‘naltirish ularni ishlatib turadi, lekin imkon bo‘lgan joyda yangi manzilni yozib qo‘yish kerak.

## Yakuniy tekshiruv ro‘yxati

- http va www variantlari bitta https manzilga bir qadamda o‘tadi;
- sertifikat ogohlantirishsiz ochiladi va yangilanishi avtomatik;
- konsolda aralash kontent yo‘q;
- forma, to‘lov va Telegram integratsiyasi sinovdan o‘tgan;
- sitemap, canonical va ichki havolalar https bilan;
- analitika ma’lumot yig‘ayapti.

Barcha bandlar bajarilgach, brauzerlarga saytni faqat https orqali ochishni buyuradigan HSTS sozlamasini yoqish mumkin. Uni shoshmasdan qo‘shing: xato bo‘lsa, ortga qaytish qiyinroq.

## Kim bajaradi va qancha vaqt ketadi

Vaqt saytning tuzilishiga bog‘liq: konstruktorda qilingan lendingda ko‘pincha sozlamani yoqish yetadi, eski katalog yoki o‘zi yozilgan tizimda esa havolalarni tozalash bir necha kun olishi mumkin. Dasturchiga topshiriq berayotganda natijani aniq yozing: barcha variantlar bitta manzilga o‘tsin, konsolda ogohlantirish bo‘lmasin, formalar va to‘lov sinovdan o‘tsin, sertifikat o‘zi yangilansin.

Kirish huquqlarini ham oldindan yig‘ing: domen paneli, xosting, Search Console va analitika. Ko‘pincha ish kod uchun emas, parol topilmagani uchun to‘xtab qoladi. Domen kompaniya nomiga yoki ishonchli mas’ul shaxsga yozilganini ham shu paytda tekshiring.

## Savol-javob

### HTTPS pullikmi?

Sertifikatning o‘zi bepul variantda ham bor. Pul odatda xosting yoki dasturchi ishiga ketadi, ba’zan kengaytirilgan sertifikatga.

### O‘tishda qidiruvdagi o‘rin yo‘qoladimi?

301 yo‘naltirishlar to‘g‘ri qo‘yilsa, Google’ga ko‘ra, ular sahifa vaznini yo‘qotmaydi. Qisqa muddatli tebranish ehtimoli bor.

### Sertifikat muddati tugasa nima bo‘ladi?

Mehmon ogohlantirish ko‘radi va ko‘pchilik saytga kirmaydi. Avtomatik yangilanishni tekshirib turing.

### Kichik lending uchun ham kerakmi?

Ha, ayniqsa formasi bo‘lsa: telefon raqami shifrlanib yuborilishi kerak.

## Xulosa

Nusxa oling, sertifikatni o‘rnating, bir qadamli 301 qo‘ying, aralash kontentni tozalang va formani sinang. Saytingizdan kelayotgan arizalarni ham birga tekshirish uchun [bepul audit](/ariza/) so‘rang.

## Shu mavzuda yana

- [SSL sertifikat nima: turlari, muddati va qanday o‘rnatiladi](/blog/ssl-sertifikat-nima/)
- [Let’s Encrypt nima va qanday ishlatiladi: bepul SSL](/blog/lets-encrypt-nima-va-qanday-ishlatiladi/)
- [Redirekt nima: 301 va 302 farqi, sozlash va xatolar](/blog/redirekt-nima/)
