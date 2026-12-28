---
title: Qwen bepul: chat limiti, API kvotasi va qayerda pullik
description: Qwen bepulmi: chat bepul, Lite $4 dan pullik tariflar bor; API’da yangi foydalanuvchiga 90 kunlik kvota. Limitlar, hisob va to‘lovdan saqlanish.
date: 2026-12-23
slug: qwen-bepul
type: article
tags: Qwen, bepul AI, API, limit
key: qwen-bepul
rubric: biznes
cohort: reach
---

Qwen bepul boshlanadi: [chat.qwen.ai](https://chat.qwen.ai/) va Qwen ilovasida chatdan to‘lovsiz foydalanasiz, limitni oshirish uchun pullik tariflar bor. Dasturchi API’si esa boshqa narsa: Alibaba Cloud yangi foydalanuvchiga vaqtincha bepul kvota beradi, keyin token uchun haq oladi. Bu mustaqil qo‘llanma, Qwen sahifasi emas.

## Chatda nima bepul

[Rasmiy Qwen ilovasi sahifasida](https://apps.apple.com/uz/app/id6757738627) «bepul boshlang, ko‘proq kerak bo‘lsa yangilang» deb yozilgan. Ilova chat, tarjima, rasm yaratish va tahrirlash, video yaratish kabi imkoniyatlarni sanaydi.

Bepul foydalanishda kuniga nechta xabar, rasm yoki video berilishini aniq raqam bilan rasmiy manbada topmadik. Demak internetdagi «kuniga falon ta» degan raqamlarga tayanmang: limitga yetganda ekranda chiqadigan xabar asosiy manba.

## Pullik tariflar qayerdan boshlanadi

2026-yil dekabrda O‘zbekiston App Store sahifasida ilova ichidagi xaridlar:

| Tarif | Narx (App Store) | Ilova sahifasida aytilgan qo‘shimcha |
|---|---|---|
| Qwen Lite | $4,00 | chat limiti yuqoriroq, oyiga 400 kredit, qo‘shimcha rasm |
| Qwen Plus | $19,00 | kengaytirilgan kvota, oyiga 2 000 kredit |
| Qwen Pro | $99,00 | ustuvor kirish, 10 500 kredit, video va rasm uchun eng yuqori limit |

Markaziy bankning 23-dekabr kursi bo‘yicha (1 dollar = 12 058 so‘m, [cbu.uz](https://cbu.uz/uz/arkhiv-kursov-valyut/)) Lite taxminan 48 200 so‘m. Saytdagi va do‘kondagi narx farq qilishi mumkin. Tariflar va bekor qilish: [Qwen narxi](/blog/qwen-narxi/).

## Bepul video generatsiya

Qidiruvda «qwen free video generator» ko‘p so‘raladi. Qwen ilovasi video yaratishni taklif qiladi, lekin bepul foydalanuvchiga nechta rolik berilishi e’lon qilinmagan. Amalda avval qisqa, past o‘lchamli bitta sinov qiling va natijani mijozga ko‘rsatishdan oldin tekshiring. «Cheksiz bepul video» va’da qiladigan saytlar Qwen nomidan foydalanayotgan begona xizmat bo‘lishi mumkin.

## API: bepul kvota shartlari

[Alibaba Cloud Model Studio hujjatiga](https://www.alibabacloud.com/help/en/model-studio/new-free-quota) ko‘ra:

- kvota faqat **Singapur** hududida va xizmatni birinchi yoqqanda beriladi;
- har bir modelning o‘z kvotasi bor, odatda 1 million token;
- muddati 90 kun, ishlatilmagani kuyadi;
- yangi akkaunt ochish bilan ikkinchi kvota olinmaydi;
- kvota tugasa, hisob avtomatik pullikka o‘tadi.

Pul ketmasligi uchun konsolda **Free Quota Only** tugmasini o‘zingiz yoqing: u dastlab o‘chiq. Yoqilgan bo‘lsa, kvota tugaganda so‘rov 403 xatosi bilan to‘xtaydi.

Kvota ro‘yxati o‘zgaradi: [o‘chirilgan kvotalar sahifasi](https://www.alibabacloud.com/help/en/model-studio/removed-free-quotas) bo‘yicha qwen3.7-max uchun 19-noyabrdan, qwen3.7-plus uchun 23-dekabrdan yangi foydalanuvchiga bepul kvota yo‘q. [Narx sahifasida](https://www.alibabacloud.com/help/en/model-studio/model-pricing) qwen4-max va qwen3.8-flash uchun 1 million token kvota ko‘rsatilgan.

## Qaysi yo‘l sizga mos

| Sizning vazifangiz | Yo‘l |
|---|---|
| Matn, tarjima, rasm sinovi | bepul chat |
| Har kuni ko‘p rasm yoki video | Lite yoki Plus tarifini hisoblang |
| Dastur yoki botga ulash | API, avval Free Quota Only’ni yoqing |
| Ma’lumot kompaniyadan chiqmasin | ochiq modelni o‘z serveringizda |

## Level Marketing tajribasi: bepul limitni rejaga qo‘shmang

Level Marketing Toshkentdagi marketing agentligi: jamoada 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Bizning maslahatimiz: bepul chatni sinov va qoralama uchun ishlating, muddati qat’iy ishni unga bog‘lamang. Limit ish o‘rtasida tugashi mumkin.

Tekshirish oson: bir hafta davomida xodim bepul chat bilan qaysi vazifalarni bajarganini va necha marta limitga urilganini yozib boring. Hafta oxirida limit ishni to‘xtatgan bo‘lsa, pullik tarif narxini tejalgan soat bilan solishtiring. Mijoz telefoni, shartnoma va to‘lov ma’lumotlarini chatga yuklamang.

Reklamadan kelgan arizalarga javob jarayonini birga ko‘rmoqchi bo‘lsangiz, [bepul audit so‘rang](/ariza/).

## API xarajati: shartli misol

Kvota tugagach qwen3.8-flash xalqaro narxi 1 million tokenga kirish $0,15, chiqish $0,47. 200 ta mahsulot tavsifi uchun 100 000 kirish va 80 000 chiqish tokeni ketadi, deb olsak: 0,1 × 0,15 + 0,08 × 0,47 ≈ $0,05, ya’ni taxminan 630 so‘m. Haqiqiy token soni matnga bog‘liq. qwen4-max’da narx yuqori: $1,5 va $4,5.

## Kodlash uchun bepul Qwen

Qwen Code’ning eski bepul OAuth kvotasi [rasmiy hujjatga](https://qwenlm.github.io/qwen-code-docs/en/users/support/tos-privacy/) ko‘ra 2026-yil 15-aprelda to‘xtatilgan. Eski videolardagi «kuniga bepul so‘rovlar» endi ishlamaydi. Ochiq modellarni esa o‘z kompyuteringizda ishlatish mumkin: [Qwen yuklab olish](/blog/qwen-yuklab-olish/).

## Muammo, sabab va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| Limit tugadi degan xabar | bepul chat limiti | ko‘rsatilgan vaqtni kuting yoki tarif oling |
| API 403 AllocationQuota.FreeTierOnly | kvota tugagan, himoya yoqilgan | to‘lovni davom ettirmoqchi bo‘lsangiz, tugmani o‘chiring |
| Kvota ko‘rinmayapti | endigina yoqilgan | ikki soatgacha kuting |
| Kutilmagan hisob | himoya o‘chiq edi | kalitni o‘chiring, hisobni konsolda tekshiring |

## Soxta «Qwen Pro bepul»dan saqlaning

APK, «limitsiz akkaunt» sotuvchisi yoki sizdan API kalit so‘raydigan «bepul» saytlardan uzoqroq turing. Rasmiy manzillar qwen.ai, chat.qwen.ai va alibabacloud.com. Kirish tartibi: [Qwen kirish](/blog/qwen-kirish/).

## Savol-javob

### Qwen bepulmi yoki pullikmi?

Ikkalasi ham: chatni bepul boshlaysiz, yuqori limit va kredit pullik tarifda.

### Qwen API kaliti bepulmi?

Kalit ochishning o‘zi emas, chaqiruvlar hisoblanadi: yangi foydalanuvchi kvotasi tugagach, token uchun to‘lov olinadi.

### Bepul sinov (free trial) qancha?

API kvotasi 90 kun amal qiladi. Chat tariflari uchun alohida sinov muddati e’lon qilinganini topmadik.

### Bepul limit qachon yangilanadi?

Chat uchun jadval e’lon qilinmagan. API kvotasi yangilanmaydi.

## Shu mavzuda yana

- [Qwen AI nima: bepul chat, o‘zbek tili va ochiq modellar](/blog/qwen-biznes-uchun/)
- [Qwen kirish: Qwen Chat’ga kirish va ro‘yxatdan o‘tish](/blog/qwen-kirish/)
- [Qwen ishlamayapti: xato matnlari va yechimlar](/blog/qwen-ishlamayapti/)
