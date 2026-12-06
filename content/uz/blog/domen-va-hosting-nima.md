---
title: Domen nima, hosting nima: farqi, narxi va chek-list
description: Domen nima va hosting nima: oddiy misol, sayt qanday ochiladi, .uz domenini olish qoidalari, bir yillik xarajat hisobi va pudratchiga yuboriladigan tayyor xabar.
date: 2026-12-06
slug: domen-va-hosting-nima
type: article
tags: domen, hosting, sayt, uz domeni, biznes uchun sayt
key: domen-va-hosting-nima
rubric: biznes
---

Domen — bu saytning internetdagi manzili, masalan `levelm.uz`. Hosting (xosting) esa sayt fayllari saqlanadigan va kechayu kunduz yoqilgan server joyi. Domen — uyning manzili, hosting — uyning o‘zi. Sayt ochilishi uchun ikkalasi ham kerak: manzil bo‘lmasa topib bo‘lmaydi, uy bo‘lmasa boradigan joy yo‘q.

## Domen va hosting farqi: uy misolida

| Tushuncha | Uy misolida | Aslida nima | To‘lanmasa nima bo‘ladi |
|---|---|---|---|
| Domen | Ko‘cha va uy raqami | Nomdan foydalanish huquqi, kamida 1 yilga | Nom bo‘shaydi, uni boshqa odam olishi mumkin |
| Hosting | Uyning o‘zi | Serverdagi joy, xotira va trafik | Sayt ochilmaydi, fayllar o‘chirilishi mumkin |
| DNS | Manzillar kitobi | Domenni server raqamiga (IP) bog‘laydigan yozuvlar | Manzil bor, lekin yo‘l ko‘rsatilmagan |
| SSL sertifikat | Eshikdagi qulf | Sayt va mijoz orasidagi himoyalangan ulanish (https) | Brauzer «xavfsiz emas» deb ogohlantiradi |
| Sayt | Uy ichidagi mebel | Matn, rasm, forma, savat | Uy bor, lekin ichi bo‘sh |

Amaliy xulosa: bu besh narsa alohida sotiladi va alohida buziladi. «Sayt ishlamayapti» degan gap ularning qaysi biri ekanini aytmaydi.

## Domen nomi nima va u nimadan iborat

Domen nomi — raqamli IP manzil o‘rniga yoziladigan so‘z. `shop.levelm.uz` uch qismdan tuzilgan: `.uz` — zona, `levelm` — siz tanlagan nom, `shop` — subdomen. Subdomenni egasi o‘z DNS panelida qo‘shimcha to‘lovsiz yaratadi.

Domen butunlay sotib olinmaydi. Siz undan ma’lum muddat foydalanish huquqini olasiz va uni uzaytirib turasiz. Nomni qanday tanlash va qaysi zonani olish [domen tanlash](/blog/domen-tanlash/) maqolasida alohida yozilgan.

## Hosting nima va uning turlari

Hosting — sayt turadigan serverning ijarasi. Turlari orasidagi asosiy farq bitta: server resursini necha kishi bilan bo‘lishasiz.

| Tur | Uy misolida | Kimga mos | Cheklovi |
|---|---|---|---|
| Umumiy (shared, web hosting) | Yotoqxona | Vizitka, landing, kichik katalog | Qo‘shni saytga yuk tushsa, sizniki ham sekinlashadi |
| VPS / VDS | Kvartira | Onlayn do‘kon, CRM bilan bog‘langan sayt | Sozlashni biladigan odam kerak |
| Bulut (cloud) | Xonasini kengaytirsa bo‘ladigan uy | Trafik keskin oshadigan loyiha | Hisob oyma-oy o‘zgaradi |
| Alohida server | Hovli | Katta portal, maxsus xavfsizlik talabi | Qimmat, ma’mur kerak |
| Konstruktor ichidagi hosting | Mebelli ijara | Bir kechada ochiladigan oddiy sayt | Saytni boshqa joyga ko‘chirish qiyin |

Tanlash qoidasi: reklama bilan ishlaydigan oddiy sayt uchun umumiy hosting yetadi. Savat, to‘lov va mahsulot qoldig‘i bo‘lsa, VPS’dan boshlang. Qaror qabul qilishda joy hajmiga emas, zaxira nusxaga, yordam xizmati tezligiga va [sayt tezligiga](/blog/sayt-tezligi/) qarang.

## Sayt qanday ochiladi va nega ochilmay qoladi

Mijoz manzilni yozgandan sahifa ko‘ringuncha bir soniya atrofida quyidagilar sodir bo‘ladi:

1. Brauzer DNS’dan so‘raydi: bu domen qaysi serverda?
2. [DNS](https://www.icann.org/resources/pages/dns-2022-09-13-en) server raqamini qaytaradi.
3. Brauzer o‘sha serverga ulanadi va SSL sertifikatni tekshiradi.
4. Server sahifani yuboradi, brauzer uni chizadi.

Har bir bosqichning o‘z xatosi bor. Quyidagi jadval bilan aybdorni dasturchisiz aniqlaysiz.

| Ekranda nima ko‘rinadi | Qaysi bosqich buzilgan | Kimga murojaat qilish |
|---|---|---|
| «Server IP manzili topilmadi» (DNS_PROBE…) | Domen muddati tugagan yoki DNS yozuvi yo‘q | Domen registratori |
| «Ulanish xavfsiz emas» | SSL muddati tugagan | Hosting |
| 500, 502, 503 xatolari | Server yoki dastur ishlamayapti | Hosting, keyin dasturchi |
| 404 «Sahifa topilmadi» | Faqat shu sahifa o‘chirilgan yoki ko‘chirilgan | Dasturchi yoki kontent-menejer |
| «Account suspended» | Hosting to‘lovi o‘tmagan | Buxgalteriya |
| Sayt sizda ochiladi, mijozda yo‘q | DNS yangi almashtirilgan yoki mijozning keshi eski | Biroz kuting, boshqa tarmoqda tekshiring |

## .uz domenini qanday olish mumkin

.uz domeni rasmiy registrator orqali olinadi: ro‘yxat [cctld.uz](https://cctld.uz/reg/) saytida turadi. Qoidalar [1830-sonli Nizomda](https://lex.uz/docs/1368177) yozilgan, 2026-yil dekabr holatiga muhimlari quyidagilar:

- **Kim oladi.** Millati va yashash joyidan qat’i nazar, istalgan jismoniy yoki yuridik shaxs.
- **Nomda nima bo‘ladi.** Lotin harflari, raqamlar va defis, kamida ikki belgi. Nom defis bilan boshlanmaydi va tugamaydi.
- **Muddat.** Kamida bir yil; [cctld.uz savol-javoblariga](https://new.cctld.uz/faq) ko‘ra, 10 yilgacha olish mumkin.
- **Ogohlantirish.** Registrator muddat tugashidan ikki oy oldin arizadagi kontaktlarga xabar yuborishga majbur. Demak, arizada eski xodimning pochtasi tursa, xabar sizga yetib kelmaydi.
- **Muddat o‘tsa.** Domen o‘chiriladi va yana yetti kun sizga tegishli bo‘lib turadi. Keyin bo‘shaydi.
- **Egasini almashtirish.** Faqat ro‘yxatdan o‘tganidan olti oy o‘tgach va muddat tugashiga kamida 30 kun qolganda. Sud nizosi davomida mumkin emas.

Oxirgi band ko‘pchilikka noma’lum. Biznesni sotayotgan yoki domenni sobiq pudratchidan qaytarayotgan bo‘lsangiz, oxirgi oyga qoldirmang: avval uzaytirasiz, keyin qayta rasmiylashtirasiz.

## Domen va hosting narxi: bir yillik hisob

Narxni har bir registrator va hosting o‘zi belgilaydi. Quyida xarajat tuzilmasi ko‘rsatilgan, **raqamlar shartli misol**, o‘z taklifingizni qo‘yib hisoblang.

| Qator | Hisob | Yiliga, so‘m |
|---|---|---|
| .uz domeni | 1 yil | 120 000 |
| Himoya uchun .com | 1 yil | 200 000 |
| Umumiy hosting | 60 000 × 12 | 720 000 |
| SSL | [Let’s Encrypt](https://letsencrypt.org/) kabi bepul sertifikat | 0 |
| Zaxira nusxa | 20 000 × 12 | 240 000 |
| Korporativ pochta, 3 ta quti | 3 × 40 000 × 12 | 1 440 000 |
| **Jami, texnik yordamsiz** | | **2 720 000** |
| Texnik yordam | 300 000 × 12 | 3 600 000 |
| **Jami, yordam bilan** | | **6 320 000** |

Domenning o‘zi bu summaning 2 foizidan kam, lekin eng katta zarar aynan undan keladi. Shartli hisob: kuniga 300 000 so‘mlik reklama ishlayapti, domen to‘lanmagani uchun sayt uch kun ochilmadi. Yo‘qotish 900 000 so‘m, ya’ni yillik domen narxidan 7,5 barobar ko‘p. Bunga kelmagan [lidlar](/blog/lid-nima/) hali qo‘shilmagan.

Saytni ishlab chiqish bu hisobga kirmaydi, u alohida: [sayt narxi](/blog/sayt-narxi/).

## Domen kimning nomida bo‘lishi kerak

Domen egasi kompaniya yoki asoschining o‘zi bo‘lishi kerak, dasturchi emas. Nizom tilida bu odam «domen nomining ma’muri» deyiladi: kim shunday yozilgan bo‘lsa, huquq o‘shaniki. Pudratchiga texnik kirish yetadi.

| Kirish | Egasi | Pudratchi |
|---|---|---|
| Registrator kabineti | Asoschi, kompaniya pochtasi | Yo‘q |
| DNS paneli | Asoschi | Vaqtincha |
| Hosting paneli | Kompaniya | Alohida login |
| Sayt admin paneli | Kompaniya, to‘liq huquq | Muharrir yoki vaqtincha admin |

Hozir kimda nima turganini bilmasangiz, pudratchiga shu xabarni yuboring:

> Assalomu alaykum! Saytimiz hujjatlarini tartibga solyapmiz. Iltimos, juma kunigacha yozib bering: 1) domen qaysi registratorda, kimning nomida va qachongacha to‘langan; 2) hosting qayerda, tarifi va keyingi to‘lov sanasi; 3) DNS qayerda boshqariladi; 4) oxirgi zaxira nusxa qachon olingan va qayerda turibdi; 5) kimlarda admin huquqi bor. Domen boshqa nomda bo‘lsa, uni kompaniyamizga qayta rasmiylashtirish uchun qanday hujjat kerakligini ham yozing.

## Sozlash chek-listi

1. Domenni kompaniya yoki asoschi nomiga oling, arizada xodim almashsa ham qoladigan pochtani ko‘rsating.
2. Avtouzaytirishni yoqing va kalendarga muddatdan 60 hamda 30 kun oldingi eslatmani qo‘ying.
3. Hostingni sayt turiga qarab tanlang va avval bir oyga oling.
4. Registrator panelida hostingning NS-serverlarini yozing.
5. SSL’ni o‘rnating, `http` manzil `https`ga o‘tishini tekshiring.
6. `www` bilan va `www`siz yozilganda ham bitta sahifa ochilsin.
7. Kunlik zaxira nusxani yoqing va bir marta uni tiklab ko‘ring.
8. Domen pochtasini oching va xat spamga tushmasligi uchun SPF, DKIM yozuvlarini so‘rang.
9. Reklama bersangiz, [domenni Meta’da tasdiqlang](/blog/meta-domen-tasdiqlash/).
10. Barcha login va to‘lov sanalarini bitta jadvalga yozing.

## Savol-javob

### Domenni bir joydan, hostingni boshqa joydan olsa bo‘ladimi?

Ha. Domenni registratordan olib, hostingni boshqa kompaniyada tutish mumkin, ular NS-yozuv orqali bog‘lanadi. Bu xavfni ham kamaytiradi: hosting bilan kelishmovchilik bo‘lsa, domen sizda qoladi.

### Bepul domen bormi?

Uchinchi darajali bepul manzillar bor: masalan, cctld.uz `.for.uz` zonasida bepul nom taklif qiladi. Sinov yoki o‘quv loyihasi uchun yetadi. Biznes uchun esa o‘z nomingiz kerak: reklama, vizitka va qidiruvdagi obro‘ o‘sha manzilda to‘planadi.

### Domenni boshqa registratorga ko‘chirsa bo‘ladimi?

Ha. Nizomga ko‘ra, talabingizni olgan registrator ikki ish kuni ichida zarur ishlarni bajarishi kerak. Ko‘chirishdan oldin DNS yozuvlaridan nusxa oling, aks holda pochta to‘xtab qolishi mumkin.

### Sayt hali yo‘q, domenni hozir olish kerakmi?

Ha, nom bo‘sh bo‘lsa, kutmang. Domen saytsiz ham turaveradi. Sayt umuman kerakligini esa [biznesga sayt kerakmi](/blog/biznesga-sayt-kerakmi/) maqolasidagi mezonlar bilan tekshiring.

## Xulosa

Domen — manzil, hosting — joy, DNS — ularni bog‘laydigan yozuv. Arzoni domen, lekin eng qimmat xato ham o‘shanda: uni o‘z nomingizga oling, muddatini kalendarga yozing, kirishlarni qaytarib oling. Saytingiz tayyor, lekin ariza kam bo‘lsa, Level Marketing bepul audit qiladi: sayt, reklama va arizalar yo‘lini ko‘rib, qayerda mijoz yo‘qolayotganini aytamiz.

## Shu mavzuda yana

- [Domen tanlash: .uz yoki .com, nom va egalik qoidalari](/blog/domen-tanlash/)
- [Sayt narxi O‘zbekistonda: landing, korporativ sayt va do‘kon](/blog/sayt-narxi/)
- [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/)
