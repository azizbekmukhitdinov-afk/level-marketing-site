---
title: iiko nima: restoran dasturi, narxi va haftalik hisobotlar
description: iiko nima, rasmiy saytdagi modullar va tariflar (2026-yil dekabr), AI yordamchi haqida tasdiqlangan gap, egasi uchun hisobotlar va implementatorga 10 savol.
date: 2026-12-12
slug: iiko-biznes-uchun
type: article
tags: iiko, restoran dasturi, food-cost, ABC tahlil, restoran avtomatlashtirish
key: iiko-biznes-uchun
rubric: biznes
---

iiko — restoran, kafe va yetkazib berish xizmatini boshqarish tizimi: kassa, oshxona, ombor, food-cost, yetkazib berish va sodiqlik dasturi bitta tizimda. Rasmiy sayt (iiko.ru) tariflarni rubl bilan oyiga 2 700 dan 11 100 rublgacha ko‘rsatadi va ko‘pchilik tariflarga “Ayka” nomli AI-yordamchi kiritilganini yozadi (2026-yil dekabr holatiga). O‘zbekiston haqida saytda gap yo‘q — narx va ulanishni implementator orqali aniqlash kerak.

## iiko nima va qaysi modullardan iborat

Rasmiy saytga ko‘ra, iiko quyidagilarni qamrab oladi:

- kassa, shu jumladan iOS/Android’dagi mobil kassa (food-truck va qahvaxona tariflarida);
- oshxona ekrani (planshet yoki telefonda), bosqichli tayyorlash, ovozli signal;
- ombor va mobil inventarizatsiya;
- yetkazib berish: o‘z kuryerlari, kassa va agregatorlar orqali, veb-ofisdan sozlanadigan yetkazib berish sayti;
- sodiqlik: mehmon kartasi, bonus darajalari, mehmonlar bazasi, aksiya konstruktori;
- analitika: mobil hisobotlar, bulutli biznes hisobotlari, ABC/XYZ tahlil;
- qo‘shimchalar: o‘z-o‘ziga xizmat kioski, mijoz ekrani, buyurtma tablosi, ish vaqtini hisobga olish.

Saytda ayrim narsalar Rossiyaga xos (EGAIS, markirovka, EDI). O‘zbekistonda ular ishlamaydi yoki boshqacha bo‘lishi mumkin, shuning uchun qaysi modul sizning mamlakatingizda ishlashini implementatordan yozma ravishda so‘rang.

## iiko O‘zbekistonda: nima tasdiqlangan, nima yo‘q

iiko.ru saytida O‘zbekiston tilga olinmagan; kompaniya manzili — Moskva, narxlar rublda. O‘zbekistondagi hamkorlar mustaqil e’lonlarda uchraydi, ammo biz ularning rasmiy maqomini iiko’ning o‘z saytida tasdiqlay olmadik. Shuning uchun amaliy yo‘l: implementatordan iiko bilan hamkorlik guvohnomasini, so‘mdagi narxni, to‘lov usulini va texnik yordam tilini yozma ravishda so‘rang. Narx modulga, kassa soniga va hamkor xizmatiga qarab farq qiladi.

## Narx va litsenziya modeli: 2026-yil dekabr

Rasmiy saytda tariflar oylik ko‘rsatilgan (r/oy). Bu rublda va Rossiya sahifasi uchun; O‘zbekiston narxi emas, faqat tarif tuzilishini tushunish uchun mo‘ljal.

| Tarif guruhi | Oyiga (rubl) | Qayd |
|---|---|---|
| Food-truck, qahvaxona, kichik biznes | 2 700 | saytda 14 kun bepul |
| Kafe | 5 500 | ombor va mobil inventarizatsiya |
| Restoran, fast food, yetkazib berish, bar, oshxona | 9 000 | |
| Restoranlar tarmog‘i | 11 100 | |

Saytda mahalliy versiyadan bulutga o‘tish haqida aytilgan, lekin litsenziya shartlari batafsil yozilmagan. Shuning uchun “obuna yoki bir martalik litsenziya”, “kassa uchun alohida to‘lov”, “qo‘llab-quvvatlash narxi” savollarini implementatorga bering.

Bitta amaliy maslahat: narxni so‘rashda faqat oylik to‘lovni emas, birinchi yilgi umumiy xarajatni hisoblang. Unga kassa soni, qo‘shimcha modullar (yetkazib berish, sodiqlik, kioskalar), uskuna, o‘rnatish, xodimlarni o‘qitish va texnik yordam kiradi. Kichik kafe uchun oyiga bir necha yuz ming so‘m bo‘lgan obuna, uskuna va sozlash bilan birinchi yilda ancha qimmatlashishi mumkin. Shuning uchun taklifni yozma shaklda, har bir band bo‘yicha oling.

## AI funksiyalari: nima tasdiqlangan

iiko.ru saytiga ko‘ra: ko‘pchilik tariflarga o‘rnatilgan AI biznes-yordamchi kiradi (nomi “Ayka”), kafe, qahvaxona va food-truck tariflarida u tez boshlash uchun ishlatiladi; yangiliklarda Telegram’dagi AI-yordamchi tilga olingan; sodiqlik ilovasida “AI-marketolog” hali “tez orada” holatida. Bularning O‘zbekistonda, o‘zbek yoki rus tilida ishlashini sayt aytmaydi — demoda ko‘rsatishlarini so‘rang.

Qolgan tahlilni eksport qilingan hisobot ustida tashqi AI bilan qilish mumkin; bu haqda [restoran uchun sun’iy intellekt](/blog/restoran-uchun-suniy-intellekt/) maqolasida yozganmiz. Prompt: «Quyida oxirgi 30 kunlik taomlar bo‘yicha jadval: taom, sotilgan soni, narx, tannarx. ABC tahlil qiling: A guruhga daromadning 80 % ini beruvchi taomlar. Tannarxi menyu narxining 38 % dan yuqori taomlarni alohida ro‘yxat qiling va narx yoki retsept o‘zgarishini taklif qiling». Mehmonlarning ism va telefonlarini jadvaldan olib tashlang.

## Egasi har hafta o‘qishi kerak bo‘lgan hisobotlar

1. **Food-cost.** Tannarx / sotuv narxi. Shartli misol: 1 porsiya palov uchun masalliq 18 400 so‘m, menyu narxi 48 000 so‘m. Food-cost = 18 400 / 48 000 = 38,3 %. Nishon qoidasi sizning formatingizga bog‘liq, lekin 30–35 % dan oshganini ko‘rib chiqish kerak. Retsept, chiqindi va porsiya o‘lchamini tekshiring.
2. **O‘rtacha chek.** Tushum / cheklar soni. Aksiya cheki oshirdimi — shu yerda ko‘rinadi.
3. **Taomlar ABC tahlili.** A — daromadning 80 % beradigan taomlar, C — oxirgi 5 %. C guruhini menyudan chiqarish yoki almashtirish ombor va oshxonani yengillashtiradi.
4. **Soatlar bo‘yicha yuklama.** Qaysi soatlarda bo‘sh o‘rin ko‘p — aksiya shu vaqtga qo‘yiladi.
5. **Ro‘yxatdan o‘tmagan chek ulushi.** Mehmon kartasiz chek qancha — shuncha ma’lumot yo‘qoladi.

Menyuni qayta tuzish haqida batafsil: [menyu uchun neyroset](/blog/menyu-uchun-neyroset/).

Bir odat foydali: haftada bir marta A guruhidagi 5–10 taomning retsepti, xarid narxi va porsiya chiqishini tekshiring. Restoranlarda ko‘pincha dastur emas, ma’lumot kiritish xato bo‘ladi: tex-kartalar to‘liq emas, xarid narxlari yangilanmaydi. Natijada hisobotdagi food-cost haqiqiydan farq qiladi.

## Level Marketing tajribasi: restoran ma’lumotlari reklama qarorlariga qanday aylanadi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, Meta kabinetlarida $700 000 dan ortiq reklama byudjetini boshqarganmiz, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Restoran, oziq-ovqat va mehmonxona bizneslari bilan 10 dan ortiq loyihada ishlaganmiz.

Amaliy qoida birinchi: reklama oldidan ma’lumot tayyorlang. iiko’dan so‘nggi 60 kunning ABC tahlilini olib, A guruhidan 3–5 taomni tanlang: Reels va reklama shu taomlar atrofida bo‘lsin, chunki ularning marjasi va oshxona tezligi sinalgan. Food-costi yuqori taomni reklama qilmang: ko‘p sotilsa ham, har bir portsiya pul yeydi.

Ikkinchi qoida: mehmon bazasi. Reklamadan kelgan mijoz telefon orqali iiko’dagi mehmon kartasiga yozilsa, 30–60 kundan keyin uning qaytganini yoki qaytmaganini ko‘rasiz. Bu — reklama samarasining eng halol ko‘rsatkichi, lid narxidan ham muhimroq. Biz lidga 30 daqiqa ichida javob berishni talab qilamiz; restoranda bu bron so‘rovi uchun ham ishlaydi.

Uchinchi: kontent. Biz o‘zimizning taxminan 3 000 reklama videosini transkripsiya qilib, hook va ushlab turish ko‘rsatkichlarini taqqosladik; shuning uchun birinchi soniyalarga alohida e’tibor beramiz. Maslahat: taomning eng yaxshi kadrini videoning boshiga qo‘ying. Reels’ni 48 soatda tayyorlaymiz, har oy hisobotni mijoz ofisida taqdim etamiz. O‘z restoraningiz uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Implementatorga 10 savol

1. Siz iiko’ning O‘zbekistondagi hamkori ekaningizni qaysi hujjat tasdiqlaydi?
2. Narx so‘mda yoki rublda, kursga bog‘liqmi, kim va qanday to‘lanadi?
3. Litsenziya modeli: oylik obuna yoki boshqa? Kassa, ombor va yetkazib berish modullari alohida to‘lanadimi?
4. O‘zbekistonda fiskal chek va soliq tizimi bilan ulanish qaysi uskuna bilan ishlaydi?
5. Yetkazib berish agregatorlari (Uzum Tezkor, Yandex Eats va boshqalar) bilan ulanish bormi?
6. Qo‘llab-quvvatlash tili, ish vaqti va javob muddati qanday?
7. O‘rnatish va o‘qitish muddati hamda narxi qancha?
8. Hisobotlar va mehmonlar bazasini Excel/CSV’ga yuklab olish mumkinmi?
9. Retseptlar (tex-karta) va tannarxni kim kiritadi, xato bo‘lsa kim javobgar?
10. Shartnoma tugasa ma’lumotlar kimda qoladi?

## iiko ma’lumotlari marketingga qanday xizmat qiladi

Birinchi — mehmon bazasi: telefon, tashrif soni, oxirgi tashrif sanasi, o‘rtacha chek. Shu ma’lumotlardan [takroriy sotuv va LTV](/blog/takroriy-sotuv-ltv/) hisoblanadi: 60 kundan beri kelmagan mehmonlarga alohida taklif yuboriladi. Ikkinchi — aksiyani baholash: aksiya kunlari cheklar soni, o‘rtacha chek va food-cost oldingi haftalar bilan solishtiriladi. Uchinchi — [sodiqlik dasturi](/blog/sodiqlik-dasturi/) natijasi: bonus ishlatilgan cheklar ulushi.

Yana bir xato: reklama xarajatini umumiy tushum bilan bog‘lash. Tashrif kunlari va soatlari bo‘yicha qiyoslang; shartli misol: 4 hafta reklamasiz o‘rtacha 62 chek/kun, reklamali 4 hafta 71 chek/kun — farq 9 chek, chek 95 000 so‘m bo‘lsa kuniga 855 000 so‘m qo‘shimcha tushum. Bu hisobni reklama xarajati bilan solishtirib, qaror qilasiz. Boshqa xatolar uchun [restoran va kafe marketingidagi 10 xato](/blog/restoran-marketing-xatolari/) maqolasini ko‘ring.

## Savol-javob

### iiko nima uchun kerak?

Restoran jarayonlarini (buyurtma, oshxona, ombor, yetkazib berish, hisobot) bitta tizimda yuritish uchun. Narx va moslik sizning formatingizga, kassalar soniga va tanlangan modullarga bog‘liq.

### iiko O‘zbekistonda ishlaydimi?

Rasmiy iiko.ru saytida O‘zbekiston tilga olinmagan. Mahalliy hamkorlar orqali ulanadi; maqomini implementatordan yozma ravishda so‘rang.

### iiko’da AI bormi?

Rasmiy saytda “Ayka” nomli AI-yordamchi ko‘pchilik tariflarga kirishi yozilgan. O‘zbekistonda va qaysi tilda ishlashini demoda tekshiring.

### iiko narxi qancha?

Rasmiy saytda oyiga 2 700 dan 11 100 rublgacha, tarifga qarab. O‘zbekiston narxi hamkordan so‘raladi.

## Xulosa

iiko restoran uchun to‘liq tizim; uni tanlashdan oldin O‘zbekistondagi hamkor, so‘mdagi narx, fiskal chek va AI-yordamchining ishlashini yozma tasdiqlating. Keyin haftalik 5 ta hisobotni (food-cost, o‘rtacha chek, ABC, soatlar, kartasiz cheklar) o‘qishni odat qiling va ularni reklama qarorlariga ulang. Reklama va restoran ma’lumotlarini birga ko‘rib chiqish uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Restoran uchun sun’iy intellekt: menyu, sharh, bron, food-cost](/blog/restoran-uchun-suniy-intellekt/)
- [Restoran va kafe marketingidagi 10 xato va ularni tuzatish](/blog/restoran-marketing-xatolari/)
- [Sodiqlik dasturi: mijozni qaytaradigan bonus va keshbek tizimi](/blog/sodiqlik-dasturi/)
