---
title: Saytni domenga ulash bosqichlari: DNS sozlash
description: Saytni domenga ulash bosqichlari: A va CNAME yozuvlari, hosting turiga qarab sozlash, HTTPS, pochtani saqlab qolish, tekshirish va xatolar jadvali.
date: 2026-12-27
slug: saytni-domenga-ulash-bosqichlari
type: article
tags: domen, DNS, hosting, sayt
key: saytni-domenga-ulash-bosqichlari
rubric: biznes
cohort: biz3
---

Saytni domenga ulash uchun hostingda domen nomini qo‘shasiz, so‘ng domen boshqaruv panelida hosting bergan DNS yozuvlarini (odatda A va CNAME) kiritasiz yoki nameserverlarni almashtirasiz. Yozuvlar tarqalgach, HTTPS yoqiladi. Jarayon ko‘pincha bir necha daqiqadan 24 soatgacha davom etadi.

## Boshlashdan oldin nima kerak

Uch narsaga kirish huquqi bo‘lsa, ish oson ketadi.

1. Domen ro‘yxatdan o‘tkazilgan joydagi akkaunt (registrator).
2. Sayt turgan hosting yoki konstruktor akkaunti.
3. Domen kimning nomiga ekanini bilish. Domen kompaniyangiz yoki o‘zingiz nomida bo‘lsin, ishchi yoki pudratchi nomida emas.

Domen va hosting farqi: [domen va hosting nima](/blog/domen-va-hosting-nima/). Hali nom tanlamagan bo‘lsangiz: [domen tanlash](/blog/domen-tanlash/).

## DNS yozuvlari nima qiladi

DNS — domen nomini server manziliga bog‘laydigan manzillar kitobi.

| Yozuv | Vazifasi | Misol |
|---|---|---|
| A | Nomni IPv4 manzilga yo‘naltiradi | example.uz → server IP |
| CNAME | Nomni boshqa nomga yo‘naltiradi | www.example.uz → sayt.platforma.com |
| ALIAS / ANAME | Asosiy domen uchun CNAME’ga o‘xshash | example.uz → platforma manzili |
| MX | Pochta qayerga kelishini belgilaydi | Pochta serveri |
| TXT | Tekshiruv va pochta himoyasi | Tasdiqlash kodi |

Asosiy domenga (www siz) odatda oddiy CNAME qo‘yib bo‘lmaydi, shuning uchun A yoki ALIAS ishlatiladi. Subdomen uchun (www, blog, shop) CNAME mos.

## Bosqichma-bosqich

1. Hosting panelida «Add domain» yoki «Custom domain» bo‘limiga domeningizni yozing.
2. Hosting ko‘rsatgan yozuvlarni nusxalab oling.
3. Registrator panelida DNS boshqaruviga kiring.
4. Eski, zid yozuvlarni (bir xil nom uchun boshqa A yoki CNAME) o‘chiring.
5. Yangi yozuvlarni aynan ko‘rsatilganidek kiriting.
6. Saqlang va tarqalishini kuting.
7. Hosting panelida HTTPS (SSL) holatini tekshiring va majburiy HTTPS’ni yoqing.
8. `https://` bilan asosiy va www manzillarini oching.

O‘zgartirishdan oldin eski yozuvlarning suratini oling: xato bo‘lsa, qaytarasiz.

## Platformalar bo‘yicha farq

**GitHub Pages.** [Rasmiy hujjatga](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) ko‘ra, asosiy domen uchun A yozuvlari 185.199.108.153, 185.199.109.153, 185.199.110.153 va 185.199.111.153 ga yo‘naltiriladi; www uchun CNAME `foydalanuvchi.github.io` ga. DNS o‘zgarishi 24 soatgacha ketishi mumkin.

**Netlify.** [Hujjatda](https://docs.netlify.com/manage/domains/configure-domains/configure-external-dns/) subdomen uchun CNAME sayt manziliga, asosiy domen uchun esa ALIAS/ANAME yozuvi tavsiya etiladi.

**Cloudflare Pages.** [Hujjatga](https://developers.cloudflare.com/pages/configuration/custom-domains/) ko‘ra, asosiy domen uchun domen Cloudflare’ga zona sifatida qo‘shilib, nameserverlar almashtiriladi; subdomen uchun CNAME yetarli.

Boshqa hosting va konstruktorlarda qiymatlar boshqacha — panelda ko‘rsatilganini oling.

## Shartli misol: landingni ulash

Toshkentdagi o‘quv markazi `markaz.uz` domenini sotib olgan, sahifa esa platformada `markaz.platforma.app` manzilida turibdi. Qadamlar: platformaga `markaz.uz` va `www.markaz.uz` qo‘shiladi; panel ko‘rsatgan yozuvlar registratorga kiritiladi; pochta yozuvlari o‘zgarmay qoladi; bir necha soatdan keyin ikkala manzil telefonda ochib ko‘riladi; reklama havolasiga UTM qo‘shiladi. Butun ishning eng ko‘p vaqti kutishga ketadi, shuning uchun uni e’londan kamida bir kun oldin bajaring.

## Level Marketing tajribasi: domen reklamadan oldin tekshirilsin

Level Marketing — Toshkentdagi marketing agentligi, 3 yoshda, 30 dan ortiq brend bizga ishonadi. Meta reklama kabinetlarimiz orqali 700 000 dollardan ortiq byudjet boshqarilgan. Shundan kelib chiqib maslahat: e’lon yoqishdan oldin havolani telefonda mobil internet orqali oching, www va www siz ikkala ko‘rinishini tekshiring va formaga sinov arizasi yuboring.

Domen ulanayotgan kunda reklama boshlamang: yozuvlar tarqalguncha ayrim odamlar eski yoki ochilmaydigan sahifani ko‘rishi mumkin. Meta’da konversiya yig‘moqchi bo‘lsangiz, [domenni tasdiqlash](/blog/meta-domen-tasdiqlash/) ni ham rejaga qo‘shing. Biz arizaga 30 daqiqa ichida javob berishni maqsad qilamiz, shuning uchun sayt ishlagach xabarnoma kimga borishini ham belgilang.

Saytga trafik yo‘naltirishdan oldin voronkani ko‘rib chiqishni istasangiz, [bepul auditga yoziling](/ariza/).

## Pochtani buzib qo‘ymaslik

Ko‘p uchraydigan xato: nameserverlarni almashtirib, eski MX yozuvlarini ko‘chirmaslik. Natijada kompaniya pochtasi kelmay qoladi. Almashtirishdan oldin barcha MX va TXT yozuvlarini yozib oling va yangi joyga aynan ko‘chiring. Keyin o‘zingizga sinov xati yuboring. Pochta allaqachon ishlayotgan bo‘lsa, faqat A va CNAME’ni o‘zgartirish odatda xavfsizroq.

## Tekshirish va xatolar

| Belgi | Ehtimoliy sabab | Yechim |
|---|---|---|
| Sayt ochilmaydi | Yozuv hali tarqalmagan | Bir necha soat kuting, qiymatni tekshiring |
| Eski sayt ochiladi | Kesh yoki eski A yozuvi | Boshqa qurilmada oching, eski yozuvni o‘chiring |
| www ishlaydi, www siz yo‘q | Asosiy domen yozuvi yo‘q | A yoki ALIAS qo‘shing |
| Sertifikat ogohlantirishi | SSL hali chiqmagan | Biroz kuting, HTTPS sozlamasini tekshiring |
| Pochta kelmaydi | MX yo‘qolgan | Eski MX yozuvlarini qaytaring |

DNS javobini kompyuterda `nslookup example.uz` buyrug‘i bilan ko‘rish mumkin; natija hosting ko‘rsatgan qiymatga mos kelsinmi, solishtiring.

## Ulagandan keyin nima qilish

Domen muddati tugaydigan sanani taqvimga yozing va avtomatik yangilashni yoqing. Registrator va hosting akkauntlarida ikki bosqichli himoyani yoqing. Kirish ma’lumotlarini kompaniya parol menejerida saqlang, bitta xodimning telefonida emas. Sayt ko‘chirilsa, eski hostingni yangi sayt to‘liq ishlamaguncha o‘chirmang. Qidiruv tizimlari uchun bitta asosiy manzilni tanlang (www yoki www siz) va ikkinchisini unga yo‘naltiring.

## Pudratchiga beradigan topshiriq

Ishni o‘zingiz qilmasangiz, qisqa yozma topshiriq bering: domen kompaniya nomida qolsin; kirish ma’lumotlari sizga topshirilsin; o‘zgartirishdan oldingi DNS yozuvlari saqlansin; pochta ishlashi tekshirilsin; www va www siz manzil HTTPS bilan ochilsin. Ish tugagach, shu besh bandni birga ko‘rib chiqing.

## Savol-javob

### DNS qancha vaqtda yangilanadi?

Ko‘pincha tez, lekin GitHub hujjatida 24 soatgacha cho‘zilishi mumkinligi yozilgan. Shoshilmay kuting.

### Domenni boshqa registratorga ko‘chirish shartmi?

Yo‘q. Ko‘p hollarda DNS yozuvlarini o‘zgartirish yetarli.

### .uz domeni uchun farq bormi?

DNS yozuvlari tamoyili bir xil. .uz domeni ro‘yxati haqida: [cctld.uz](/blog/cctld-uz-biznes-uchun/).

### HTTPS uchun alohida to‘lash kerakmi?

Ko‘p platformalar sertifikatni o‘zi beradi; hostingingiz shartini tekshiring.

## Xulosa

Ulash ketma-ketligi oddiy: hostingda domen qo‘shish, DNS yozuvlari, HTTPS, tekshirish. Eng katta xavf — pochta yozuvlarini yo‘qotish va domenni begona nomga qoldirish. Har o‘zgartirishdan oldin eski holatni saqlang.

## Shu mavzuda yana

- [Domen nima, hosting nima: farqi, .uz olish va yillik xarajat](/blog/domen-va-hosting-nima/)
- [Tayyor saytni bepul hostingga joylash: variantlar](/blog/tayyor-saytni-bepul-hostingga-joylash/)
- [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/)
