---
title: Progressive web app nima: imkoniyatlar, misol va tanlash
description: Progressive web app nima: brauzerdan o‘rnatiladigan veb-ilova. Qanday ishlaydi, native ilovadan farqi, talablar, biznes misoli va xarajat hisobi.
date: 2026-12-27
slug: progressive-web-app-nima
type: article
tags: PWA, veb-ilova, mobil ilova, sayt, biznes
key: progressive-web-app-nima
rubric: biznes
cohort: biz3
---

Progressive web app (PWA) — bu oddiy sayt kabi brauzerda ochiladigan, ammo telefonning bosh ekraniga o‘rnatilib, ilovaga o‘xshab alohida oynada ishlaydigan veb-ilova. U bitta koddan turli qurilmalarda ishlaydi, do‘kondan yuklashni talab qilmaydi va to‘g‘ri sozlansa, internet uzilganda ham ayrim sahifalarni ko‘rsatadi.

[web.dev ta’rifiga](https://web.dev/articles/what-are-pwas) ko‘ra, yaxshi PWA uch xususiyatga ega bo‘lishi kerak: imkoniyatli, ishonchli va o‘rnatiladigan.

## PWA qanday ishlaydi

Uning ortida uch narsa turadi. Birinchisi — HTTPS orqali ochiladigan sayt. Ikkinchisi — manifest fayli: ilova nomi, belgisi, ranglari va ochilish ko‘rinishi shu yerda yoziladi. Uchinchisi — service worker deb ataladigan fon skripti: u sahifalarni keshda saqlaydi, shu bois sekin tarmoqda tezroq ochilishi va oflayn xabar ko‘rsatishi mumkin. Push bildirishnomalar ham shu mexanizm orqali ishlaydi.

[MDN hujjatiga](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable) ko‘ra, o‘rnatiladigan bo‘lishi uchun sayt HTTPS orqali (yoki ishlab chiqishda localhost’da) berilishi kerak.

## Telefonga qanday o‘rnatiladi

Android’da Chrome odatda «ilovani o‘rnatish» yoki «bosh ekranga qo‘shish» taklifini ko‘rsatadi. iPhone’da esa MDN ma’lumotiga ko‘ra iOS 16.4 va undan yuqori versiyalarda Safari, Chrome, Edge, Firefox va Orion’ning «Ulashish» menyusi orqali o‘rnatiladi; iOS 16.3 va pastida faqat Safari bilan. Ko‘pchilik bu tugmani bilmaydi, shuning uchun saytingizda 2–3 qatorlik ko‘rsatma bering.

## PWA, native ilova va oddiy sayt farqi

| Mezon | Oddiy sayt | PWA | Native ilova |
|---|---|---|---|
| Ochilishi | havola orqali | havola yoki belgi | belgi orqali |
| Do‘kon tekshiruvi | yo‘q | yo‘q | bor |
| Oflayn ishlash | odatda yo‘q | sozlansa qisman | yaxshi |
| Qurilma funksiyalari | cheklangan | brauzerga bog‘liq | to‘liq |
| Kod | bitta | bitta | ko‘pincha ikkita |
| Yangilanish | darhol | darhol | do‘kon orqali |

Ilovalar haqida umumiy tushuncha [mobil ilova nima](/blog/mobil-ilova-nima/) maqolasida.

## Toshkentdagi biznes uchun misol (shartli)

Novvoyxona har kuni bir xil mijozlardan ertalabki buyurtma oladi. Telefon orqali yozib olish xatoga olib keladi. PWA’da mijoz bir marta belgini bosh ekranga qo‘yadi, kechki buyurtmani uch bosishda yuboradi. Internet sekin bo‘lsa ham menyu ochiladi, buyurtma esa tarmoq qaytganda jo‘natiladi (bu funksiya alohida dasturlanadi va sinovdan o‘tkaziladi). Alohida ilova chiqarishga qaraganda boshlanishi arzonroq.

## Level Marketing tajribasi: o‘rnatish emas, ariza muhim

Level Marketing — Toshkentda 3 yildan beri ishlaydigan marketing agentligi; bizga 30 dan ortiq brend ishonadi va lid formali reklama bo‘yicha raqamlarimizni kabinetlardan kuzatamiz. Masalan, mebel va interyer yo‘nalishida bitta lid o‘rtacha 4,39 dollar, elektronika do‘konlarida esa 0,39 dollar bo‘lgan. Bu reklama arizasi narxi, sotuv emas.

Bundan PWA uchun amaliy xulosa: reklamadan kelgan yangi odamdan darhol o‘rnatishni so‘ramang. U avval narx va shartni ko‘rsin, ariza qoldirsin. O‘rnatish taklifini takroriy xaridor uchun, masalan, ikkinchi buyurtmadan keyin ko‘rsating. Shunda o‘rnatish soni kamroq bo‘lsa ham, ko‘proq foydali bo‘ladi.

Natijani ikki raqam bilan kuzating: necha kishi belgini o‘rnatdi va ulardan necha nafari qaytib buyurtma berdi. Faqat o‘rnatish soni hech narsani anglatmaydi.

Reklamadan arizagacha yo‘lni birga tahlil qilish uchun [bepul auditga yoziling](/ariza/).

## Qachon PWA yetmaydi

Bluetooth qurilmalari, murakkab kamera ishlovi, doimiy fon rejimi yoki og‘ir grafika kerak bo‘lsa, native yo‘lni ko‘rib chiqing. Shuningdek mijozlaringiz ilovani faqat do‘kondan qidirishga odatlangan bo‘lsa, PWA’ni do‘konlarga joylash uchun qo‘shimcha ish kerak bo‘ladi.

## Dasturchiga topshiriq namunasi

> Saytimizni PWA qilmoqchimiz. Kerak: manifest (nom, belgi, rang), service worker (menyu va katalog keshda), oflayn holat uchun tushunarli xabar, iPhone uchun o‘rnatish ko‘rsatmasi, bildirishnoma faqat foydalanuvchi ruxsat bergach. Natija Android va iPhone’da sinab ko‘rsatiladi. Kesh yangilanishi qanday bo‘lishi alohida yozilsin.

Oxirgi band muhim: kesh noto‘g‘ri sozlansa, mijoz eski narxni ko‘rib qolishi mumkin.

## Xarajatni solishtirish (shartli misol)

| Band | PWA | Ikkita native ilova |
|---|---|---|
| Ishlab chiqish | 15 000 000 so‘m | 45 000 000 so‘m |
| Oylik qo‘llab-quvvatlash | 1 000 000 so‘m | 3 000 000 so‘m |
| Birinchi yil jami | 27 000 000 so‘m | 81 000 000 so‘m |

Bu raqamlar bozor narxi emas, hisoblash tartibini ko‘rsatish uchun. Hisob: PWA uchun 15 000 000 + 12 × 1 000 000 = 27 000 000; ikki ilova uchun 45 000 000 + 12 × 3 000 000 = 81 000 000 so‘m.

## PWA’ning afzallik va kamchiliklari

Afzalliklari: bitta kod va bitta jamoa, havola orqali tarqatish, yangilanishni do‘kon tasdig‘isiz chiqarish, qidiruv tizimlari sahifalarni ko‘ra olishi, telefonda kam joy egallashi. Kichik biznes uchun eng sezilarlisi — sayt bilan ilovani alohida yuritish shart emas.

Kamchiliklari: o‘rnatish tugmasi ko‘pchilikka notanish, brauzerlar imkoniyati bir xil emas, do‘konda qidiruvchi mijoz sizni topmaydi, oflayn rejim alohida ish va test talab qiladi. Shuning uchun PWA «arzon native ilova» emas, balki yaxshilangan sayt deb rejalashtirilsa, hafsala pir bo‘lmaydi.

## Ishga tushirishdan oldin tekshiruv

- sayt HTTPS orqali ochiladi va sertifikat muddati kuzatilmoqda;
- manifestda qisqa nom va aniq belgi bor;
- internetni o‘chirib ochganda tushunarli xabar chiqadi;
- narx va qoldiq keshdan eski ko‘rsatilmaydi;
- bildirishnoma so‘rovi sahifa ochilishi bilanoq chiqmaydi;
- Android va iPhone’da haqiqiy telefonda o‘rnatib ko‘rilgan;
- analitikada o‘rnatilgan belgidan kirish alohida belgilanadi.

Oxirgi band uchun manifestdagi boshlang‘ich manzilga UTM belgisi qo‘shish mumkin: shunda hisobotda qaytgan mijozlar ajralib turadi.

## Savol-javob

### PWA’ni Play Market’dan yuklab bo‘ladimi?

Asosiy yo‘l — brauzerdan o‘rnatish. Do‘konga joylash mumkin, ammo alohida qadoqlash va do‘kon qoidalari talab qilinadi.

### PWA oflayn to‘liq ishlaydimi?

Faqat oldindan keshlangan qism va yozib qo‘yilgan amallar. To‘lov va jonli qoldiq internet talab qiladi.

### Oddiy saytni PWA qilsa bo‘ladimi?

Ko‘pincha ha: HTTPS, manifest va service worker qo‘shiladi. Sayt avval telefonga mos bo‘lishi kerak — buni [adaptivlikni tekshirish](/blog/adaptiv-dizayn-nima-va-uni-qanday-tekshirish/) maqolasi bilan ko‘ring.

### Push bildirishnomalar iPhone’da ishlaydimi?

Yangi iOS versiyalarida bosh ekranga o‘rnatilgan veb-ilovalar uchun imkoniyat bor, ammo eski qurilmalarda ishlamasligi mumkin. Loyihada sinab ko‘ring.

## Xulosa

PWA — do‘konsiz tez boshlash yo‘li. Takroriy buyurtma yoki yozilish bo‘lsa, sinab ko‘rishga arziydi; qurilma imkoniyatlari muhim bo‘lsa, native ilovani tanlang.

## Shu mavzuda yana

- [Mobil ilova nima: turlari, narxi nimadan va qachon kerak](/blog/mobil-ilova-nima/)
- [Domen nima, hosting nima: farqi, .uz olish va yillik xarajat](/blog/domen-va-hosting-nima/)
- [SSL sertifikat nima: turlari, muddati va qanday o‘rnatiladi](/blog/ssl-sertifikat-nima/)
