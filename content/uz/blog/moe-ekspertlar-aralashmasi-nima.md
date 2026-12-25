---
title: MoE ekspertlar aralashmasi nima: sun’iy intellektda
description: MoE (ekspertlar aralashmasi) — model ichida har bir so‘z uchun faqat ayrim bloklar ishlaydigan arxitektura. Qanday ishlashi, misol va biznesga ta’siri.
date: 2026-12-25
slug: moe-ekspertlar-aralashmasi-nima
type: article
tags: MoE, mixture of experts, til modeli, sun’iy intellekt
key: moe-ekspertlar-aralashmasi-nima
rubric: biznes
cohort: biz
---

MoE (mixture of experts, ekspertlar aralashmasi) — neyron tarmoq ichida bir nechta alohida blok (“ekspert”) bo‘lib, har bir so‘z bo‘lagi uchun ulardan faqat ayrimlari ishlaydigan arxitektura. Kichik yo‘naltiruvchi qism qaysi blok kerakligini tanlaydi. Natijada model katta bo‘lsa ham, bitta javob uchun hisoblash kamroq sarflanadi.

## MoE qanday ishlaydi

Model matnni mayda bo‘laklarga (tokenlarga) bo‘lib ishlaydi. Har bir qatlamda yo‘naltiruvchi (router) tokenni ko‘rib, eng mos bir nechta ekspertni tanlaydi. Qolganlari shu qadamda hisobga qatnashmaydi. Tanlangan ekspertlar natijasi qo‘shiladi va keyingi qatlamga o‘tadi.

Muhim nuqta: “ekspert” deganda huquqshunos yoki shifokor tushunilmaydi. Bu matematik blok, uning “ixtisosligi” odam tilida aniq nomlanmaydi va o‘qitish jarayonida o‘zi shakllanadi.

## Misol: Mixtral modelining raqamlari

Mistral jamoasining [Mixtral of Experts maqolasi](https://arxiv.org/abs/2401.04088)da Mixtral 8x7B modeli tasvirlangan: har qatlamda 8 ta ekspert bor, router har token uchun 2 tasini tanlaydi. Maqolaga ko‘ra, har token 47 milliard parametrga “yetib bora oladi”, lekin hisoblashda atigi 13 milliard faol parametr ishlatiladi.

| Ko‘rsatkich | Qiymat (maqola bo‘yicha) |
|---|---|
| Qatlamdagi ekspertlar | 8 |
| Bir tokenga tanlanadigan | 2 |
| Umumiy foydalaniladigan parametrlar | 47 mlrd |
| Bir tokendagi faol parametrlar | 13 mlrd |

13 ni 47 ga bo‘lsak, taxminan 28 foiz chiqadi. Ya’ni har qadamda parametrlarning to‘rtdan biridan sal ko‘pi ishlaydi.

## Zich model va MoE farqi

Zich (dense) modelda har bir token uchun barcha parametrlar ishlaydi. MoE’da faqat tanlangan qism.

| Belgisi | Zich model | MoE model |
|---|---|---|
| Bir javobdagi hisoblash | to‘liq | qisman |
| Xotira talabi | parametrlar soniga mos | barcha ekspertlar ham yuklanishi kerak |
| O‘qitish | sodda | yo‘naltirishni muvozanatlash kerak |
| Sifat | o‘lchamga bog‘liq | o‘lcham va router sifatiga bog‘liq |

Ko‘pchilik uchun asosiy xato shu: “13 milliard faol” degani kichik kompyuterda ishlaydi degani emas. Og‘irliklar hammasi xotirada turishi kerak. O‘z kompyuteringizda model ishlatish haqida [lokal AI modellar](/blog/lokal-ai-modellar/) maqolasida yozganmiz.

## Biznesga nima foyda

MoE nomi mahsulot sahifasida ko‘rsatilsa, undan sifat haqida xulosa chiqarmang. Biznes uchun muhimi boshqa: javob sifati o‘z tilingizda, tezlik, narx va ma’lumot qayerda saqlanishi.

Tanlashda quyidagi jadvaldan foydalaning:

| Savol | Nimani tekshirasiz |
|---|---|
| O‘zbek va rus tilida sifat | 20 ta haqiqiy misol |
| Tezlik | bir xil so‘rovga javob vaqti |
| Narx | bitta vazifaga taxminiy xarajat |
| Maxfiylik | ma’lumotlardan foydalanish shartlari |
| Barqarorlik | bir savolni 3 marta berish |

## Level Marketing tajribasi: arxitektura emas, natija

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 30 dan ortiq brend bizga ishonadi, jamoada 25 dan ortiq mutaxassis bor. Reklamada ham, AI vositalarida ham bir xil yondashamiz: texnologiya nomi emas, o‘lchangan natija muhim. Masalan, biz o‘zimizning 3 000 ga yaqin reklama videomizni o‘rganganimizda ham, xulosani videoning nomiga emas, ilmoq, ushlab turish va ariza narxiga qarab chiqargan edik.

Maslahatimiz: modelni tanlashda o‘z vazifangizdan 20 ta misol yig‘ing, ikkita-uchta xizmatda sinang va baholarni bir jadvalga yozing. Shundan so‘ng “MoE” yoki boshqa so‘z qiziqarli ma’lumot bo‘lib qoladi, qaror esa sizning jadvalingizga tayanadi. Marketing jarayoniga AI qayerda foyda berishini [bepul auditda](/ariza/) ko‘rib chiqamiz.

Shu bilan birga natijani yozib borishni maslahat beramiz: sana, xizmat nomi, so‘rov va baho. Bir oydan keyin model yangilansa, eski jadval bilan solishtirib, sifat o‘sdimi yoki yo‘qmi, aniq ko‘rasiz. Reklamada ham xuddi shunday: xulosa bitta taassurotga emas, bir xil sharoitda olingan raqamlarga tayanishi kerak.

## Oddiy o‘xshatish: poliklinika registraturasi

Tasavvur qiling, katta poliklinikada o‘nlab mutaxassis bor. Har bir bemor hammasining qabulidan o‘tsa, navbat cheksiz bo‘lardi. Registratura bemorni ikki-uch kerakli shifokorga yo‘naltiradi. MoE’dagi router shunga o‘xshaydi. O‘xshatishning chegarasi ham bor: modelda yo‘naltirish butun savol uchun bir marta emas, har bir token va har bir qatlam uchun qaytadan amalga oshiriladi. Shuning uchun bitta gapning o‘zida turli bo‘laklar turli ekspertlarga borishi mumkin.

## Shartli hisob: hisoblash qanchaga kamayadi

Quyidagi raqamlar faqat tushuntirish uchun olingan. Modelda 16 ta bir xil ekspert bor va har tokenga 2 tasi ishlaydi deylik. Shunda ekspert qismida 16 ta o‘rniga 2 ta blok hisoblanadi, ya’ni sakkizdan bir qismi. Butun modelda tejam bundan kam bo‘ladi, chunki umumiy qatlamlar va router ham ishlaydi. Xotirada esa baribir 16 ta blokning hammasi turadi.

| Nima | Ekspertlar qismi | Xotira |
|---|---|---|
| 16 tadan 2 tasi ishlaydi | 1/8 hisoblash | 16 tasi ham yuklangan |
| 16 tadan 16 tasi ishlaydi | to‘liq hisoblash | 16 tasi ham yuklangan |

## MoE nima uchun paydo bo‘ldi

Katta modellar ko‘proq bilim va ko‘nikma sig‘diradi, lekin har bir javob uchun hisoblash ham ortadi. MoE shu ikki ehtiyoj o‘rtasidagi murosa: umumiy sig‘im katta, ishlayotgan qism esa kichik. Bu foydalanuvchiga tezroq yoki arzonroq xizmat sifatida yetib kelishi mumkin, ammo kafolat yo‘q, chunki narxni kompaniyalar o‘zi belgilaydi.

Kamchiliklari ham bor. Router ba’zi ekspertlarni ko‘p, ba’zilarini kam yuklasa, resurs behuda ketadi. O‘qitish murakkablashadi. Kichik qurilmada barcha og‘irliklarni joylash qiyin bo‘lishi mumkin.

## Atamalar lug‘ati

| Atama | Ma’nosi |
|---|---|
| Parametr | modelning o‘rganilgan sonli qiymati |
| Token | matnning model ishlaydigan bo‘lagi |
| Router | tokenni qaysi ekspertga yuborishni tanlaydigan qism |
| Faol parametr | shu qadamda hisobda qatnashgan parametr |
| Inferens | tayyor modeldan javob olish jarayoni |

Boshqa texnologiyalar sharhi: [Sun’iy intellekt texnologiyalari: 9 ta asosiy turi va misollar](/blog/suniy-intellekt-texnologiyalari/). Aniq xizmatlardan biri haqida: [DeepSeek biznes uchun: narx, xavfsizlik va 3 ish](/blog/deepseek-biznes-uchun/).

## Savol-javob

### MoE model har doim tezroqmi?

Yo‘q. Tezlik uskuna, xizmat yuklamasi va model o‘lchamiga ham bog‘liq.

### Ekspertlar aniq sohalarga bo‘linganmi?

Kafolatlanmagan. Ixtisoslashuv o‘qitishda o‘zi shakllanadi va odam tushunadigan toifaga to‘g‘ri kelmasligi mumkin.

### Kichik kompyuterda MoE ishlaydimi?

Faqat xotira yetsa. Faol parametr kam bo‘lishi xotira talabini yo‘qotmaydi.

### Men bilishim shartmi?

Kundalik foydalanish uchun shart emas. Modelni o‘zingiz joylashtirmoqchi bo‘lsangiz, foydali.

## Xulosa

MoE — katta modelni tejamkorroq ishlatishga yordam beradigan tuzilma. Undan kerakli narsa natijani tekshirishni o‘rgatadi: nomga emas, o‘z misollaringizga ishoning. Vazifalaringizni ko‘rib chiqish uchun [bepul audit](/ariza/) oling.

## Shu mavzuda yana

- [Lokal AI modellar: biznesga qachon kerak va qancha turadi](/blog/lokal-ai-modellar/)
- [Sun’iy intellekt qanday ishlaydi: oddiy tilda, jadval va 7 qoida](/blog/suniy-intellekt-qanday-ishlaydi/)
- [Sun’iy intellekt turlari: 8 tur, misollar va qaysi biri kerak](/blog/suniy-intellekt-turlari/)
