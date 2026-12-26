---
title: Keyframe nima: animatsiyada kalit kadr va misol
description: Keyframe nima: kalit kadr qanday ishlaydi, easing turlari, zoom va matn animatsiyasi misollari, telefondagi tartib va kodekdagi ma’nosi.
date: 2026-12-26
slug: keyframe-nima
type: article
tags: keyframe, montaj, animatsiya, video
key: keyframe-nima
rubric: video
cohort: biz2
---

Keyframe (kalit kadr) — bu o‘zgarishning boshi yoki oxiri belgilangan nuqta: siz obyektning shu lahzadagi joyi, o‘lchami yoki shaffofligini yozasiz, dastur esa ikki nuqta orasidagi harakatni o‘zi hisoblaydi. Masalan, 0-soniyada o‘lcham 100 %, 3-soniyada 120 % bo‘lsa, rasm sekin yaqinlashadi.

## Keyframe qanday ishlaydi

Animatsiyani kadrma-kadr chizish shart emas. Ikki kalit kadr qo‘yilsa, oradagi holatlar avtomatik hisoblanadi (bu «interpolyatsiya» deyiladi). Shartli hisob: 30 fps videoda 3 soniyalik yaqinlashtirish 90 ta kadrdan iborat. Siz 2 ta nuqtani qo‘yasiz, qolganini dastur bajaradi.

| Vaqt | O‘lcham | Kim qo‘ygan |
|---|---|---|
| 0,0 s | 100 % | siz (kalit kadr) |
| 1,5 s | 110 % | dastur hisoblagan |
| 3,0 s | 120 % | siz (kalit kadr) |

## Qaysi parametrlarni animatsiya qilish mumkin

- joylashuv (position);
- o‘lcham (scale);
- aylanish (rotation);
- shaffoflik (opacity);
- ovoz balandligi;
- effekt kuchi, rang qiymatlari, maska shakli.

Qaysilari mavjudligi dasturga bog‘liq. Parametr yonidagi romb belgisi ko‘p tahrirlovchilarda kalit kadr qo‘yish uchun ishlatiladi.

## Keyframe turlari: linear, ease in, ease out

| Tur | Harakat | Qachon |
|---|---|---|
| Linear | bir xil tezlik | mexanik harakat, matn lentasi |
| Ease in | sekin boshlanib tezlashadi | kadrdan chiqib ketish |
| Ease out | tez boshlanib sekinlashadi | kadrga kirib kelish |
| Ease in out | ikki uchi yumshoq | kamera yaqinlashuvi |
| Hold | birdan sakraydi | yonib-o‘chish, sanagich |

Hayotda narsalar birdaniga to‘xtamaydi, shuning uchun yumshatilgan harakat tabiiyroq ko‘rinadi.

## Keyframe misollari

**Narx chiqishi.** 1-nuqtada yozuv ekran pastida va shaffof, 0,3 soniyadan keyin o‘z joyida va to‘liq ko‘rinadi.

**Mahsulotga yaqinlashish.** Harakatsiz fotoni 100 % dan 110 % ga sekin kattalashtiring — rasm «jonlanadi».

**Ovozni pasaytirish.** Gapiruvchi boshlashidan oldin musiqani 100 % dan 25 % ga tushiring, tugagach qaytaring.

**Yuzni yashirish.** Harakatlanayotgan obyektga xiralik qo‘yib, bir necha nuqtada maskani siljitasiz.

## Telefonda keyframe qanday qo‘yiladi

Umumiy tartib mobil tahrirlovchilarda o‘xshash; tugma nomi va joyi versiyaga qarab farq qiladi:

1. Klip yoki matnni tanlang.
2. Ko‘rsatkichni boshlang‘ich vaqtga olib boring va keyframe belgisini bosing.
3. Parametrni o‘rnating.
4. Ko‘rsatkichni oxirgi vaqtga suring va parametrni o‘zgartiring — ikkinchi nuqta paydo bo‘ladi.
5. Ko‘rib chiqing va nuqtalar orasini qisqartiring yoki uzaytiring.

Boshlovchilar uchun [telefonda video montaj qilish](/blog/telefonda-video-montaj-qilish/) qo‘llanmasi, chuqurroq animatsiya uchun [After Effects](/blog/after-effects-biznes-uchun/) va [motion-dizayn](/blog/motion-dizayn-nima/) maqolalari bor.

## Kodekdagi keyframe: boshqa ma’no

Video siqishda ham «keyframe» (I-kadr) atamasi bor: bu to‘liq saqlanadigan kadr, undan keyingilari faqat o‘zgarishlarni yozadi. Shuning uchun ba’zan videoni kesish faqat shunday kadrlarda aniq bo‘ladi va jonli efir sozlamasida «keyframe interval» so‘raladi. Montajdagi animatsiya nuqtasi bilan adashtirmang.

## Level Marketing tajribasi: harakat ma’no uchun

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, bizga 30 dan ortiq brend ishonadi. Biz 3 000 ga yaqin reklama videomizni o‘rganib, matnlarini yozib oldik hamda hook rate, ushlab qolish va ariza narxini solishtirdik. Shu ish natijasida boshlanish va davomiylik bo‘yicha qoidalarimiz shakllangan.

Animatsiyaga doir maslahatimiz: har bir harakat bitta savolga javob bersin — tomoshabin qayerga qarashi kerak? Narx chiqsa, e’tibor narxga; mahsulot yaqinlashsa, detalga. Bir kadrda uchta narsa harakatlansa, ko‘z qaysisini tanlashni bilmaydi. Yangi effektni reklamaga qo‘yishdan oldin oddiy variant bilan yonma-yon sinang: chiroyli animatsiya arizani arzonlashtirmasligi ham mumkin. Natijani oddiy jadvalga yozib boring: qaysi variant, qancha sarflandi, nechta ariza keldi. Shunda keyingi safar didga emas, raqamga suyanasiz. Animatsiyani reklamaga qo‘yishdan oldin telefonda ovozsiz ham ko‘rib chiqishni maslahat beramiz.

Videolaringizda nima diqqatni tortib, nima chalg‘itayotganini [bepul auditda](/ariza/) ko‘rib chiqamiz.

## Montajchiga beriladigan animatsiya topshirig‘i

«Jonliroq qiling» degan so‘z o‘rniga har bir harakatni vaqti bilan yozing. Shartli namuna:

| Vaqt | Element | Harakat | Maqsad |
|---|---|---|---|
| 0–1 s | mahsulot | 100 % dan 115 % ga yaqinlashish | diqqatni tortish |
| 2–3 s | narx | pastdan chiqib kelish | narxni o‘qitish |
| 8–10 s | telefon raqami | yengil paydo bo‘lish | harakatga chaqirish |

Bunday jadval ikki tomonga ham qulay: buyurtmachi nima olishini biladi, montajchi esa taxmin qilmaydi. Tuzatish kerak bo‘lsa, «uchinchi qatorni 1 soniya oldin boshlang» deyish kifoya, butun rolik haqida bahslashishga hojat yo‘q.

## Keng tarqalgan xatolar

- Hamma narsani harakatlantirish.
- Linear harakatni mahsulot va matnda ishlatish — qo‘pol ko‘rinadi.
- Juda sekin animatsiya: tomoshabin kutmaydi.
- Matn harakatlanayotganda o‘qishga vaqt bermaslik.
- Keyframe nuqtalarini tasodifan qo‘shib, «sakrash» hosil qilish.

## Misol: 15 soniyalik mebel roligi

Shartli misol. Oshxona mebeli reklamasi uchun uchta foto va bitta qisqa video bor. Animatsiya rejasi shunday tuziladi:

1. 0–4 soniya: umumiy ko‘rinish, 100 % dan 108 % ga sekin yaqinlashish.
2. 4–8 soniya: tokcha tomonga gorizontal siljish, ikki nuqta orasida yumshatilgan harakat.
3. 8–12 soniya: furnitura detali, harakatsiz — tomoshabin ko‘rib olsin.
4. 12–15 soniya: narx oralig‘i va telefon raqami pastdan chiqadi.

Bu yerda keyframe atigi uch joyda ishlatildi, ammo fotolar slayd-shouga o‘xshamaydi. Uchinchi kadrdagi tinchlik ham ataylab: doimiy harakat ko‘zni charchatadi. Tayyor rolikni ovozsiz tomosha qiling — nima taklif qilinayotgani baribir tushunilsa, animatsiya o‘z vazifasini bajargan.

## Nuqtalarni tartibda saqlash

Loyiha kattalashgach, o‘nlab nuqtalar ichida adashish oson. Har bir qatlamga tushunarli nom bering, takrorlanadigan harakatni shablon sifatida saqlang va ishlatilmagan nuqtalarni o‘chiring. Boshqa montajchi faylni ochganda nimani o‘zgartirish kerakligini tushunsa, tuzatishlar tez bajariladi.

## O‘rganishni qayerdan boshlash kerak

Bir kechada barcha effektni o‘rganishga urinmang. Birinchi kuni bitta foto ustida o‘lchamni, ikkinchi kuni matnning joylashuvini, uchinchi kuni shaffoflikni mashq qiling. Har safar natijani telefonda ko‘ring va sekinlik yoki tezlikni nuqtalar orasini o‘zgartirib moslang. Bir haftada shu uch mashq kichik biznes roliklari uchun yetarli ko‘nikma beradi.

## Savol-javob

### Keyframe o‘chirilsa nima bo‘ladi?

Qolgan nuqtalar orasidagi harakat qayta hisoblanadi. Bitta nuqta qolsa, parametr o‘zgarmas bo‘ladi.

### Nechta keyframe kerak?

Oddiy harakatga ikkita yetadi. Murakkab yo‘lga ko‘proq, lekin har biri sababli bo‘lsin.

### Hamma montaj dasturida bormi?

Ko‘pchiligida bor, lekin qaysi parametrda ishlashi har xil.

### Keyframe va o‘tish (transition) farqi?

Transition ikki klip orasidagi tayyor effekt, keyframe esa istalgan parametrni o‘zingiz boshqarishingiz.

## Xulosa

Ikki nuqta, bitta harakat: shuni o‘zlashtirsangiz, animatsiyaning katta qismi ochiladi. Yumshatishni qo‘llang va harakatni faqat e’tiborni yo‘naltirish uchun ishlating.

## Shu mavzuda yana

- [Motion-dizayn nima: turlari, dasturlar va reklamada foydasi](/blog/motion-dizayn-nima/)
- [After Effects nima: narxi, Premiere farqi va animatsiya brifi](/blog/after-effects-biznes-uchun/)
- [Telefonda video montaj qilish: 7 qadamli qo‘llanma](/blog/telefonda-video-montaj-qilish/)
