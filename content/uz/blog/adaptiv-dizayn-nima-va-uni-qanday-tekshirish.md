---
title: Adaptiv dizayn nima va uni qanday tekshirish: 4 usul
description: Adaptiv dizayn nima va uni qanday tekshirish: telefonda qo‘lda sinov, Chrome DevTools, Lighthouse, Search Console va 12 bandli tekshiruv ro‘yxati.
date: 2026-12-27
slug: adaptiv-dizayn-nima-va-uni-qanday-tekshirish
type: article
tags: adaptiv dizayn, mobil sayt, SEO, Lighthouse, tekshiruv
key: adaptiv-dizayn-nima-va-uni-qanday-tekshirish
rubric: biznes
cohort: biz3
---

Adaptiv dizayn — sahifa ekran kengligiga moslashib, telefonda ham, kompyuterda ham o‘qiladigan va bosiladigan bo‘lishi. Uni tekshirish uchun saytni haqiqiy telefonda oching, Chrome’ning qurilma rejimida turli kengliklarni ko‘ring, Lighthouse hisobotini ishga tushiring va Search Console’da sahifani Google qanday ko‘rayotganini tekshiring.

Muhim o‘zgarish: Google’ning eski «Mobile-Friendly Test» vositasi va Search Console’dagi «Mobile Usability» hisoboti [2023-yil 1-dekabrdan yopilgan](https://developers.google.com/search/blog/2023/04/page-experience-in-search). Bu mobil qulaylik endi ahamiyatsiz degani emas.

## Adaptiv dizayn nima uchun kerak

Google saytlarni asosan mobil versiyasi bo‘yicha indekslaydi, bu haqda [mobil birinchi indekslash qo‘llanmasida](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) yozilgan. Reklamadan keladigan ko‘p odam ham sahifani telefonda ochadi. Matn mayda, tugma chetga chiqib ketgan yoki forma klaviatura ostida qolsa, odam ariza qoldirmay chiqib ketadi.

## 1-usul: haqiqiy telefonda tekshirish

Eng ishonchli yo‘l shu. Kamida ikkita qurilma oling: kichik ekranli arzon Android va iPhone. Mobil internetda (Wi-Fi’siz) oching. Bosh sahifadan ariza yuborguncha butun yo‘lni o‘zingiz bosib chiqing. Saytni biladigan odam kamchilikni ko‘rmay qolishi mumkin, shuning uchun tanishingizga telefonni berib, «narxni toping va ariza qoldiring» deng va jim kuzating.

## 2-usul: Chrome DevTools qurilma rejimi

Kompyuterda Chrome’da saytni oching, dasturchi vositalarini ishga tushiring va qurilma belgisini bosing. Ekran kengligini va tayyor telefon o‘lchamlarini almashtirib ko‘rasiz. [Rasmiy hujjat](https://developer.chrome.com/docs/devtools/device-mode) buni haqiqiy qurilmaning taxminiy ko‘rinishi deb ataydi: protsessor va brauzer xatti-harakati to‘liq takrorlanmaydi. Shuning uchun bu tezkor tekshiruv, yakuniy hukm emas.

## 3-usul: Lighthouse hisoboti

DevTools ichidagi Lighthouse bo‘limida «Mobile» tanlovi bilan hisobot oling. U tezlik, qulaylik va SEO bo‘yicha kamchiliklarni ko‘rsatadi. Balni maqsad qilib olmang: har bir ogohlantirishni o‘qib, mijozga ta’sir qiladiganlarini avval tuzating.

## 4-usul: Search Console’da URL tekshiruvi

Sayt egasi sifatida ulangan bo‘lsangiz, [URL Inspection vositasi](https://support.google.com/webmasters/answer/9012289) bilan sahifani tekshiring. «Live test» sahifaning Google ko‘radigan suratini beradi. Suratda matn kesilgan, tugma yo‘q yoki oq ekran bo‘lsa, muammo bor.

## 12 bandli tekshiruv jadvali

| № | Nimani ko‘rish kerak | Yaxshi holat |
|---|---|---|
| 1 | Gorizontal siljitish | yo‘q |
| 2 | Asosiy matn | kattalashtirmasdan o‘qiladi |
| 3 | Menyu | ochiladi va yopiladi |
| 4 | Tugmalar | barmoq bilan adashmay bosiladi |
| 5 | Telefon raqami | bosilganda qo‘ng‘iroq qiladi |
| 6 | Forma maydoni | to‘g‘ri klaviatura chiqadi |
| 7 | Forma yuborish | tasdiq xabari ko‘rinadi |
| 8 | Rasmlar | ekrandan chiqmaydi |
| 9 | Jadval | o‘qiladi yoki ichida siljiydi |
| 10 | Qalqib chiquvchi oyna | yopish tugmasi ko‘rinadi |
| 11 | Narx va manzil | 2–3 siljitishda topiladi |
| 12 | Yotiq holat | sahifa buzilmaydi |

## Level Marketing tajribasi: reklama telefonda ko‘riladi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi; bizga 30 dan ortiq brend ishonadi va Meta reklama kabinetlarida 600 000 dollardan ortiq budjet boshqarganmiz. Lid formali reklama bo‘yicha mebel va interyer yo‘nalishida bitta lid o‘rtacha 4,39 dollar, B2B va ishlab chiqarishda 1,89 dollar tushgan.

Reklama arizasi shunchalik turganida, saytga olib kelingan odamni siqiq tugma sabab yo‘qotish qimmat. Maslahatimiz: har yangi reklamani ishga tushirishdan oldin o‘sha reklamaning havolasini telefondan bosing va formani to‘liq yuboring. Ariza qayerga tushganini ham tekshiring. Bu besh daqiqa oladi.

Tekshiruvni bir kishiga biriktiring va natijani sana bilan yozib boring: qaysi telefonda, qaysi sahifada, nima buzilgan. Keyingi safar reklama arizasi kamaysa, avval shu qaydga qarab sahifadagi o‘zgarishni topasiz.

Reklama va sahifa orasidagi uzilishlarni birga qidirish uchun [bepul auditga yoziling](/ariza/).

## Ko‘p uchraydigan xatolar va tuzatish

- **Sahifa kichrayib ochiladi.** Ko‘pincha viewport meta tegi yo‘q: unda kenglik qurilma kengligiga teng (device-width) deb ko‘rsatilishi kerak.
- **Gorizontal siljitish.** Qat’iy pikselli kenglik berilgan blok yoki rasm; maksimal kenglik 100 foiz qilinadi.
- **Sekin ochilish.** Katta rasmlar siqilmagan.
- **Forma noqulay.** Telefon maydoni uchun raqamli klaviatura belgilanmagan, majburiy maydonlar ko‘p.

Konstruktor ishlatsangiz ham avtomatik moslashuvga ishonib qolmang. Sahifa yaratish yo‘llari [sayt yaratish uchun neyroset](/blog/sayt-yaratish-uchun-neyroset/) maqolasida.

## Dasturchiga xato hisobotining namunasi

> Qurilma: [model], brauzer: [nomi]. Sahifa: [havola]. Nima qildim: «Narxlar» bo‘limida formani to‘ldirdim. Nima bo‘ldi: «Yuborish» tugmasi klaviatura ostida qoldi. Kutgan natija: tugma ko‘rinsin. Skrinshot ilovada.

Bunday yozilgan xato «telefonda ishlamayapti» degan xabardan ancha tez tuzatiladi.

## Natijani qanday baholash kerak (shartli misol)

Topilgan kamchiliklarni hammasini birdan tuzatib bo‘lmaydi, shuning uchun ularni ta’siriga qarab saralang:

| Kamchilik | Ta’siri | Navbat |
|---|---|---|
| Forma yuborilmaydi | ariza butunlay yo‘qoladi | o‘sha kuni |
| Telefon raqami bosilmaydi | qo‘ng‘iroq qilish qiyinlashadi | shu hafta |
| Rasm sekin yuklanadi | ayrim odamlar kutmaydi | shu oy |
| Pastki qismdagi bezak siljigan | sezilmas noqulaylik | keyinroq |

Masalan, sahifaga kuniga 200 kishi telefondan kirsa va 4 foizi ariza qoldirsa, bu 8 ta ariza. Formadagi nosozlik tufayli ulush 2 foizga tushsa, ariza 4 taga tushadi, ya’ni bir oyda taxminan 120 ta ariza kam bo‘ladi. Sonlar shartli, ammo tuzatish navbatini nega forma boshlashi shundan ko‘rinadi. O‘z sahifangizdagi ulushni analitikadan oling va tuzatishdan oldingi hamda keyingi haftani solishtiring.

## Kim tekshiradi va qachon

Vazifa egasiz qolsa, tekshiruv bir marta o‘tkaziladi va unutiladi. Oddiy taqsimot: yangi sahifa chiqqanda dasturchi Chrome rejimida ko‘radi, marketolog haqiqiy telefonda formani yuboradi, sotuvchi esa ariza kelganini tasdiqlaydi.

## Savol-javob

### Adaptiv va alohida mobil sayt farqi nima?

Adaptiv saytda bitta manzil va bitta kontent bor, ko‘rinishi ekranga moslanadi. Alohida mobil sayt ikkinchi versiyani yuritishni talab qiladi.

### Qanchalik tez-tez tekshirish kerak?

Har bir o‘zgarishdan keyin asosiy yo‘lni, oyiga bir marta esa butun ro‘yxatni.

### Lighthouse 100 ball shartmi?

Yo‘q. Mijoz ishlata oladigan sahifa muhimroq.

### Instagram ichidagi brauzerda ham ko‘rish kerakmi?

Ha. Ijtimoiy tarmoqdan bosilgan havola ilova ichida ochiladi va ba’zan forma boshqacha ishlaydi.

## Qayta tekshiruv

Tuzatishdan keyin aynan o‘sha telefonda va o‘sha yo‘lda yana sinang: bir blokni tuzatish boshqasini siljitib yuborishi mumkin.

## Xulosa

Haqiqiy telefonda to‘liq yo‘lni bosib chiqing, vositalar bilan qolganini toping va har yangilanishdan keyin takrorlang.

## Shu mavzuda yana

- [Sayt yaratish uchun neyroset: 3 yo‘l va tekshiruv ro‘yxati](/blog/sayt-yaratish-uchun-neyroset/)
- [Landing sahifa: ariza olib keladigan tuzilma](/blog/landing-sahifa/)
- [Domen nima, hosting nima: farqi, .uz olish va yillik xarajat](/blog/domen-va-hosting-nima/)
