---
title: Supabase bepul tarif: limitlar va loyiha to‘xtashi
description: Supabase bepul tarifi (2026-yil dekabr): baza, fayl va trafik limitlari, loyiha qachon to‘xtatiladi, zaxira nusxa yo‘qligi va bepul muqobillar.
date: 2026-12-24
slug: supabase-bepul
type: article
tags: Supabase, bepul tarif, ma’lumotlar bazasi, backend
key: supabase-bepul
rubric: biznes
cohort: reach
---

Supabase bepul tarifi bor: [supabase.com/pricing](https://supabase.com/pricing) sahifasida Free $0, 500 MB baza, 1 GB fayl ombori, oyiga 50 000 faol foydalanuvchi va 2 ta faol loyiha. Asosiy sharti: kam ishlatiladigan loyiha bir haftadan keyin to‘xtatilishi mumkin. Kirish shu rasmiy saytdan.

Bu mustaqil qo‘llanma, Supabase sahifasi emas.

## Bepul tarif limitlari

| Resurs | Free rejada |
|---|---|
| Ma’lumotlar bazasi | 500 MB, loyiha boshiga |
| Faol loyihalar | 2 ta |
| Faol foydalanuvchi (MAU) | 50 000 / oy |
| Fayl ombori | 1 GB, bitta fayl 50 MB gacha |
| Trafik | 5 GB va yana 5 GB keshlangan |
| Edge Functions | 500 000 chaqiruv |
| Realtime | 200 ta bir vaqtdagi ulanish, 2 mln xabar |
| Loglar | 1 kun |
| Avtomatik zaxira nusxa | yo‘q |

API so‘rovlari soni cheklanmagan. Raqamlar 2026-yil dekabr holatiga.

## Loyiha nega va qachon to‘xtatiladi

[Rasmiy hujjatga ko‘ra](https://supabase.com/docs/guides/platform/free-project-pausing), oxirgi 7 kunda bazaga faollik kam bo‘lsa, bepul loyiha to‘xtatiladi. Odatda har kuni bir nechta foydalanuvchi so‘rovi bo‘lsa, bu yetadi. Egasiga taxminan bir hafta oldin ogohlantirish xati, to‘xtagach esa tasdiq xati keladi.

Qayta ishga tushirish:

1. supabase.com boshqaruv paneliga kiring.
2. Tashkilotni va to‘xtagan loyihani tanlang.
3. **Resume project** tugmasini bosing.

To‘xtagan loyihani 1 yil ichida tiklash mumkin. Pullik rejadagi loyihalar faolsizlik uchun to‘xtatilmaydi.

## Ikki loyiha qoidasi

Bepul loyihalar chegarasi ega yoki administrator bo‘lgan barcha tashkilotlar bo‘yicha hisoblanadi, ya’ni ikkinchi tashkilot ochish bilan ko‘paytirib bo‘lmaydi. To‘xtatilgan loyihalar bu hisobga kirmaydi.

## Baza 500 MB ga yetsa

Kvota oshsa, Supabase [adolatli foydalanish cheklovini](https://supabase.com/docs/guides/platform/database-size) qo‘yishi va so‘rovlar 402 kodini qaytarishi mumkin; hisob davr bo‘yicha o‘rtacha kunlik hajmga qaraydi. Alohida holat: bepul loyihaning 2 GB diski 95% ga to‘lsa, baza faqat o‘qish rejimiga o‘tadi.

Shartli hisob: bitta ariza yozuvi indekslar bilan 2 KB bo‘lsa, 500 MB ga taxminan 250 000 yozuv sig‘adi. Oddiy lid jadvaliga bu uzoq yetadi; rasm va hujjatlarni bazaga emas, fayl omboriga qo‘ying.

## Zaxira nusxani o‘zingiz oling

Bepul rejada avtomatik zaxira yo‘q. Haftada bir marta `supabase db dump` buyrug‘i yoki `pg_dump` bilan nusxa oling va uni boshqa joyda saqlang. Jadvallarda **Row Level Security** yoqilganini tekshiring: bu bepul va pullik rejada ham sizning mas’uliyatingiz. Kalitlar va xavfsizlik haqida [Supabase nima](/blog/supabase-biznes-uchun/) maqolasida.

## Bepul rejada nimani sinash mumkin

Bepul tarif prototip va o‘rganish uchun qulay: ro‘yxatdan o‘tish formasi, kichik katalog, ichki jadval yoki AI quruvchida yig‘ilgan ilovaning birinchi versiyasi. Ikki loyiha chegarasini shunday ishlating: biri sinov uchun, ikkinchisi haqiqiy ma’lumot turadigani.

Ishga tushirishdan oldingi qisqa ro‘yxat:

- har bir jadvalda Row Level Security yoqilgan;
- sayt kodida faqat ochiq (publishable) kalit bor;
- oxirgi zaxira nusxa qayta tiklab tekshirilgan;
- ogohlantirish xatlari keladigan pochta har kuni o‘qiladi.

Oxirgi band oddiy ko‘rinadi, lekin to‘xtash haqidagi xat eski pochtaga borsa, ilova ishlamay qolganini mijozdan eshitasiz.

## Level Marketing tajribasi: ariza saqlanadigan joy

Level Marketing — Toshkentdagi 3 yoshli marketing agentligi, 200 dan ortiq loyiha va 25 dan ko‘p mutaxassis. Landing yoki bot arizalari bepul bazaga yozilsa, ikki narsani tekshiring. Birinchi: baza uxlab qolsa, forma ishlamaydi, reklama puli esa ketaveradi. Ikkinchi: ariza menejerga xabar bo‘lib borsin, jadvalda jim yotmasin.

Biz arizaga 30 daqiqada javob berishni qoida qilganmiz. Kabinetlarimiz bo‘yicha ta’lim sohasida o‘rtacha lid narxi $1,59 (lid formali Meta reklamalari): shunday 100 ta ariza yo‘qolsa, taxminan $159 behuda ketadi. Bu reklama raqami, sotuv emas. Reklama yurayotgan loyiha uchun pullik rejani oldindan rejalashtiring. Ariza yo‘lingizni birga tekshirish uchun [bepul auditga yoziling](/ariza/).

## Pro rejaga qachon o‘tish kerak

Pro oyiga $25 dan (24.12.2026 [kursida](https://cbu.uz/uz/arkhiv-kursov-valyut/) taxminan 302 000 so‘m): 8 GB disk, 100 000 MAU, 100 GB fayl, kunlik zaxira 7 kun saqlanadi va faolsizlik uchun to‘xtash yo‘q. Qoida: loyihadan mijoz yoki pul o‘tayotgan bo‘lsa, Free yetmaydi.

## Bepul muqobillar

| Xizmat | Bepul rejada | Eslab qoling |
|---|---|---|
| [Neon](https://neon.com/pricing) | loyiha boshiga 1 GB, 100 CU-soat | 5 daqiqada uyquga ketadi |
| [Firebase Spark](https://firebase.google.com/pricing) | Firestore 1 GiB, kuniga 50 000 o‘qish | SQL emas; [Firebase nima](/blog/firebase-biznes-uchun/) |
| [O‘z serveringizda Supabase](https://supabase.com/docs/guides/self-hosting) | dastur bepul | server va yangilash sizda |

## Muammo va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| Ilova ma’lumot ko‘rsatmayapti | loyiha to‘xtagan | Resume bosing |
| Yozib bo‘lmayapti | faqat o‘qish rejimi yoki cheklov | hajmni tekshiring, keraksiz ma’lumotni tozalang |
| Yangi loyiha ochilmayapti | ikkita faol loyiha bor | bittasini to‘xtating yoki o‘chirmasdan avval nusxa oling |
| Fayl yuklanmayapti | 50 MB dan katta | faylni kichraytiring |

**Ehtiyot bo‘ling:** «Supabase Pro bepul», crack va tayyor akkaunt takliflariga ishonmang. `service_role` kalitini hech kimga yubormang va sayt kodiga qo‘ymang.

## Savol-javob

### Supabase bepulmi?

Free reja bor, limitlari yuqoridagi jadvalda.

### Bepul loyiha o‘chib ketadimi?

O‘chirilmaydi, to‘xtatiladi; bir yil ichida tiklash mumkin.

### Bepul saqlash hajmi qancha?

500 MB baza va 1 GB fayl ombori.

### Karta kerakmi?

Bepul reja uchun rasmiy sahifada to‘lov aytilmagan; ro‘yxatdan o‘tish oynasini o‘qing.

## Shu mavzuda yana

- [Supabase nima: narxi, xavfsizligi va Lovable bilan aloqasi](/blog/supabase-biznes-uchun/)
- [Firebase nima: Spark va Blaze narxi, push-xabar va analitika](/blog/firebase-biznes-uchun/)
- [n8n bepul: nimasi tekin, qachon pul to‘lanadi](/blog/n8n-bepul/)
