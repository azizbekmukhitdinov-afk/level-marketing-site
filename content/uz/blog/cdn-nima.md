---
title: CDN nima: qanday ishlaydi, sayt tezligiga foydasi
description: CDN nima: sayt fayllarini foydalanuvchiga yaqin serverlardan tarqatadigan tarmoq. Ishlash sxemasi, kesh, qachon kerakligi va tekshiruv ro‘yxati.
date: 2026-12-25
slug: cdn-nima
type: article
tags: CDN, sayt tezligi, kesh, hosting
key: cdn-nima
rubric: biznes
cohort: biz
---

CDN (Content Delivery Network) — bu sayt rasmlari, video, CSS va JavaScript fayllarini dunyoning turli joylaridagi serverlarda saqlab, foydalanuvchiga eng qulay nuqtadan uzatadigan tarmoq. Natijada fayl uzoq asosiy serverdan emas, yaqinroq nuqtadan keladi va sahifa tezroq ochiladi, asosiy serverga yuk ham kamayadi.

## CDN qanday ishlaydi

Saytingiz asosiy serverda (origin) turadi. CDN nuqtalari (edge) fayl nusxalarini saqlaydi. Birinchi tashrif buyuruvchi so‘rasa, nuqta faylni asosiy serverdan olib, o‘zida saqlaydi. Keyingi odamlarga nusxadan beradi. Nusxaning saqlanish muddati sarlavhalar (cache-control) orqali belgilanadi.

Faylni yangilasangiz, eski nusxa bir muddat qolishi mumkin. Shu sababli kesh tozalash (purge) yoki fayl nomiga versiya qo‘shish kerak bo‘ladi.

## Kesh qilinadigan va qilinmaydigan narsalar

| Kontent | CDN keshiga | Sabab |
|---|---|---|
| Rasm, shrift, CSS, JS | ha | hammaga bir xil |
| Video | ha | hajmi katta |
| Bosh sahifa HTML’i | shartli | tez-tez o‘zgarsa qisqa muddat |
| Shaxsiy kabinet, savat | yo‘q | har kimniki boshqa |
| To‘lov sahifasi | yo‘q | xavfsizlik |

Noto‘g‘ri kesh bir odamning ma’lumotini boshqasiga ko‘rsatishi mumkin, shuning uchun shaxsiy sahifalarni istisno qiling.

## CDN nimani tezlashtiradi, nimani yo‘q

CDN uzoqlik bilan bog‘liq kechikishni va fayl yetkazishni yaxshilaydi. Ammo sahifa og‘ir rasmlar, ortiqcha skriptlar yoki sekin ma’lumotlar bazasi tufayli sekin bo‘lsa, CDN to‘liq yordam bermaydi. Avval sababni o‘lchang: [sayt tezligi](/blog/sayt-tezligi/) haqidagi maqola shu haqda.

## Qachon kerak

Auditoriyangiz bir necha mamlakatda bo‘lsa, ko‘p rasm va video bo‘lsa, aksiya vaqtida tashriflar keskin oshsa yoki hujumlardan qo‘shimcha himoya kerak bo‘lsa. Faqat Toshkentda ishlaydigan kichik sayt uchun yaxshi mahalliy hosting ham yetishi mumkin. Domen va hosting asoslari: [domen va hosting](/blog/domen-va-hosting-nima/).

## CDN xizmatini tanlash mezonlari

Faqat narxga qaramang. Mijozlaringiz joylashgan hududga yaqin nuqta bormi, bepul SSL sertifikati beriladimi, keshni qo‘lda tozalash mumkinmi, statistika qanchalik tushunarli va qo‘llab-quvvatlash qaysi tilda ishlaydi — shularni so‘rang. Hujumdan himoya kerakmi yoki faqat tezlikmi, aniqlab oling. Sinov davri bo‘lsa, avval bitta kichik bo‘limda tekshiring va natijani o‘lchovlar bilan solishtiring, his-tuyg‘u bilan emas. Shartnomada ortiqcha trafik uchun to‘lov qanday hisoblanishini ham aniqlab qo‘ying.

## Level Marketing tajribasi: sekin sahifa reklama pulini yeydi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: jamoada 25 dan ortiq mutaxassis bor, reklama kabinetlarimizda 600 000 dollardan ortiq byudjet boshqarilgan. Ko‘chmas mulk va qurilish nishasida o‘rtacha lid narximiz 2,02 dollar, butun mamlakat bo‘yicha 1,29, hududlarda 2,75. Ya’ni auditoriya keng bo‘lsa, sahifa uzoq hududdagi telefonda ham tez ochilishi kerak.

Maslahatimiz: reklama ishga tushishidan oldin sahifani mobil internetda sinang, rasmlarni siqing va shundan keyin CDN’ni ko‘rib chiqing. Arizaga 30 daqiqa ichida javob berish tartibini ham qo‘ying. Landing va reklama yo‘lini [bepul auditda](/ariza/) birga tekshiramiz.

Tekshiruvni bir marta emas, aksiya oldidan ham takrorlang: tashrif ko‘paygan kuni sahifa sekinlashsa, reklama byudjeti behuda ketadi.

Tezlikni yaxshilash natijani kafolatlamaydi, lekin keraksiz yo‘qotishni kamaytiradi.

## Ulash bosqichlari

1. Joriy tezlikni o‘lchab yozing.
2. Rasmlarni siqing va keraksiz skriptni olib tashlang.
3. Xizmatni tanlang: narx, nuqtalar, SSL, hujumdan himoya.
4. DNS yozuvlarini ko‘rsatmaga muvofiq o‘zgartiring.
5. Kesh qoidalarini sozlang, shaxsiy sahifalarni chiqaring.
6. Qayta o‘lchang va forma ishlashini tekshiring.

Tariflar tez o‘zgaradi, amaldagi shartni xizmatning rasmiy sahifasidan ko‘ring.

## Xavf va cheklovlar

DNS xato sozlansa, sayt ochilmay qoladi — eski yozuvlarni saqlab qo‘ying. Uchinchi tomon xizmati ishlamasa, sayt ham ta’sirlanadi. Ma’lumot qaysi mamlakatlar orqali o‘tishi shaxsiy ma’lumot qoidalari nuqtai nazaridan ham ahamiyatli bo‘lishi mumkin.

## Natijani qanday o‘lchash kerak

Ulashdan oldin va keyin bir xil sahifani bir xil sharoitda bir necha marta o‘lchang: yuklanish vaqti, asosiy rasm qachon ko‘rindi va forma qachon ishlaydi. Turli shahar va mobil aloqadan sinab ko‘ring. Server jurnalida so‘rovlarning qancha qismi keshdan berilayotganini ko‘ring. Raqam yaxshilanmasa, muammo boshqa joyda bo‘lishi mumkin. Keyin kampaniya natijasini solishtiring: sahifaga kelganlarning qancha qismi ariza qoldirmoqda.

## Keng tarqalgan xatolar

Birinchisi — kesh muddatini juda uzun qo‘yib, yangilangan narxni mijozga kech ko‘rsatish. Ikkinchisi — shaxsiy kabinetni keshlab qo‘yish. Uchinchisi — SSL sozlamasini chala qoldirib, brauzer ogohlantirishiga sabab bo‘lish. To‘rtinchisi — CDN ulab, og‘ir rasmni siqmaslik. Ulaganingizdan keyin bir necha kun xatolar jurnalini kuzating.

Muammo chiqsa, keshni vaqtincha o‘chirib tekshirish sababni topishga yordam beradi.

## Kichik biznes uchun sodda tartib

Agar IT mutaxassisingiz bo‘lmasa, avval hosting provayderidan CDN yoqish imkoniyati borligini so‘rang: ko‘pincha bitta tugma bilan yoqiladi. Yoqqandan keyin bosh sahifa, mahsulot sahifasi va ariza formasini tekshiring. Muammo chiqsa, o‘chirib qo‘yish oson bo‘lishi uchun qayerda o‘chirilishini oldindan yozib oling. Sozlamalarga kirish huquqi kompaniyada qolsin, faqat pudratchida emas. Har yarim yilda tarif va foydalanish hisobotini ko‘rib chiqing. Ortiqcha xizmatga pul to‘lamayotganingizga ishonch hosil qiling.

Shunday tartib bilan hatto texnik bo‘lmagan rahbar ham xizmat foyda berayotganini yoki yo‘qligini tushunib oladi va qaror qabul qiladi.

Qo‘llanmani bir joyda saqlang.

Sahifalar qidiruvda ko‘rinishi: [Sayt indeksatsiyasi: sahifa nega Google’da chiqmaydi](/blog/sayt-indeksatsiyasi/). Sahifani ishga tushirishdan oldingi tekshiruv: [Sayt dizayni chek-listi: ishga tushirishdan oldin 30 punkt](/blog/sayt-dizayni-chek-list/).

## Savol-javob

### CDN hosting o‘rnini bosadimi?

Yo‘q, asosiy server kerak; CDN unga yordam beradi.

### CDN bepulmi?

Ayrim xizmatlarda bepul tarif bor, shartlari cheklangan.

### SEO’ga ta’sir qiladimi?

Tezlik yaxshilansa foydali, lekin reytingni kafolatlamaydi.

### Kesh nima uchun tozalanadi?

Yangilangan fayl darhol ko‘rinishi uchun.

## Xulosa

CDN — fayllarni foydalanuvchiga yaqinlashtiruvchi tarmoq. U tezlik muammosining hammasini yechmaydi, avval o‘lchang. Reklama bilan sayt birga ishlashini tekshirish uchun bepul auditdan foydalaning.

## Shu mavzuda yana

- [Domen nima, hosting nima: farqi, .uz olish va yillik xarajat](/blog/domen-va-hosting-nima/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
- [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/)
