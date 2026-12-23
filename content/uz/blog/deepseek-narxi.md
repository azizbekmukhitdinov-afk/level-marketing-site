---
title: DeepSeek narxi: chat bepulmi, API qancha turadi
description: DeepSeek narxi 2026-yil dekabr holatida: chat bepul, API tokenlari narxi dollar va so‘mda, Toshkent vaqti bilan qimmat soatlar, hisob-kitob va to‘lov.
date: 2026-12-23
updated: 2026-12-23
slug: deepseek-narxi
type: article
tags: deepseek narxi, deepseek api, tokenlar, sun’iy intellekt
key: deepseek-narxi
rubric: biznes
cohort: reach
---

DeepSeek narxi ikki qismdan iborat. Veb-chat va rasmiy ilova bepul, API esa ishlatilgan tokenlar uchun pullik: eng arzon Flash modelida 1 million kirish tokeni 0,15–0,30 dollar, javob tokeni 0,60–1,20 dollar (2026-yil dekabr). Oylik obunani rasmiy sahifalarda topmadik. Narxlar [rasmiy narx sahifasida](https://api-docs.deepseek.com/quick_start/pricing).

Bu mustaqil qo‘llanma, DeepSeek kompaniyasining sahifasi emas. API kaliti va karta ma’lumotlarini bizga yubormang.

## Nima bepul, nima pullik

| Nima | Narx | Kimga |
|---|---|---|
| chat.deepseek.com va mobil ilova | bepul | oddiy foydalanuvchi |
| API (dasturga ulash) | token bo‘yicha, oldindan to‘ldirilgan balans | dasturchi, biznes integratsiyasi |
| DeepSeek Harness (ochiq kodli agent) | kodi bepul (MIT), model so‘rovlari tanlangan API bo‘yicha | dasturchilar |

Rasmiy ilova App Store’da «bepul» deb tavsiflangan. Bepul rejim chegaralari [DeepSeek bepul](/blog/deepseek-bepul/) maqolasida; bu yerda to‘lov masalasi.

## API narxi: dollar va so‘mda

Narx 1 million token uchun. So‘mga o‘tkazish taxminiy: 1 $ ≈ 12 058 so‘m, Markaziy bankning 2026-yil 23-dekabrdagi kursi ([cbu.uz](https://cbu.uz/ru/arkhiv-kursov-valyut/)).

| Model va token turi | Arzon soatlar | Qimmat soatlar | Qimmat soatda so‘mda |
|---|---|---|---|
| Flash, kirish (keshsiz) | 0,15 $ | 0,30 $ | ≈ 3 617 |
| Flash, kirish (keshdan) | 0,003 $ | 0,006 $ | ≈ 72 |
| Flash, javob | 0,60 $ | 1,20 $ | ≈ 14 470 |
| V4 Pro, kirish (keshsiz) | 0,66 $ | 1,32 $ | ≈ 15 917 |
| V4 Pro, kirish (keshdan) | 0,022 $ | 0,044 $ | ≈ 531 |
| V4 Pro, javob | 1,98 $ | 3,96 $ | ≈ 47 750 |

«Flash» hujjatda `deepseek-flash`, kuchliroq model `deepseek-v4-pro` deb yoziladi. Eski `deepseek-v4-flash` nomi ham qabul qilinadi va Flash narxida hisoblanadi. R1 va Coder nomlari narx jadvalida yo‘q: ularga alohida tarif izlamang.

## Toshkent vaqti bilan qimmat soatlar

Rasmiy sahifada qimmat soatlar dushanba–juma kunlari 01:00–04:00 va 06:00–10:00 UTC. Toshkent UTC+5, demak bu **06:00–09:00 va 11:00–15:00**. Dam olish kunlari va Xitoy bayramlarida butun kun arzon tarif amal qiladi. Ommaviy vazifalarni (masalan, sharhlarni tasniflash) kechqurunga rejalashtirsangiz, narx ikki barobar kamayadi.

## Hisob-kitob: bir oyda qancha ketadi

Shartli misol: kuniga 20 ta so‘rov, har birida 2 000 kirish va 500 javob tokeni, oyiga 22 ish kuni. Jami 880 000 kirish va 220 000 javob tokeni.

| Model | Qimmat soatlarda | Arzon soatlarda |
|---|---|---|
| Flash | 0,53 $ ≈ 6 367 so‘m | 0,26 $ ≈ 3 183 so‘m |
| V4 Pro | 2,03 $ ≈ 24 512 so‘m | 1,02 $ ≈ 12 256 so‘m |

Hisobda kesh hisobga olinmagan. Uzun hujjat va uzun javoblar tokenni tez oshiradi. Hujjatda taxminiy nisbat berilgan: 1 inglizcha belgi ≈ 0,3 token. O‘zbek matni uchun nisbat ko‘rsatilmagan, shuning uchun o‘z matningizda sinab, javobdagi haqiqiy token sonini ko‘ring.

## Level Marketing tajribasi: avval bitta vazifani hisoblang

Level Marketing — Toshkentdagi agentlik, 25 dan ortiq mutaxassis. O‘z CRM’imizda savdo qo‘ng‘iroqlari sifatini tekshiradigan AI yordamchi bor. AI’ni biznesga ulash haqida maslahatimiz: modelni tanlashdan oldin bitta aniq vazifani va uning oylik hajmini yozing.

Tartib:

1. 20 ta real, shaxsiy ma’lumotsiz namuna oling.
2. Flash va V4 Pro’da sinang, natijani odam baholasin.
3. Token sonini yozib, oylik summani yuqoridagi jadval bo‘yicha hisoblang.
4. Arzon model yetarli bo‘lsa, qimmatini ishlatmang.

Mijozning ismi va telefonini tashqi xizmatga yubormang. Sotuv jarayonida AI qayerda yordam berishini ko‘rib chiqish uchun [bepul auditga ariza](/ariza/) qoldiring.

## Qanday to‘lanadi va qanday to‘xtatiladi

1. Rasmiy platformaga ([platform.deepseek.com](https://platform.deepseek.com)) kirib, balansni to‘ldirasiz. Mavjud to‘lov usullari platformada ko‘rsatiladi; O‘zbekiston kartalari qabul qilinishini tasdiqlay olmadik.
2. So‘rovlar balansdan yechiladi. Balans tugasa, API **402 Insufficient Balance** xatosini qaytaradi.
3. Obuna yo‘q, demak bekor qiladigan narsa ham yo‘q: to‘ldirmasangiz, pul yechilmaydi. Keraksiz API kalitini o‘chiring.

[Platforma shartlariga](https://cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html) ko‘ra, sarflanmagan qoldiqni qaytarish uchun so‘rov berish mumkin: kompaniya ko‘rib chiqadi, xarajatlarni ushlab qoladi va qoldiqni bir yo‘la qaytaradi. Qisman qaytarish yo‘q, sarflangan summa qaytmaydi.

## Muammo, sabab va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| 402 xatosi | balans tugagan | platformada balansni tekshiring |
| 429 xatosi | so‘rov limiti oshgan | so‘rovlarni sekinlashtiring |
| 503 xatosi | server band | keyinroq qayta urining |
| Hisob kutilgandan katta | qimmat soat, uzun javoblar | vaqtni o‘zgartiring, javob uzunligini cheklang |

## Soxta «DeepSeek obunasi»

Kimdir oylik «DeepSeek Premium» yoki «Plus» sotsa, ehtiyot bo‘ling: bunday tarifni rasmiy sahifalarda topmadik. Faqat **deepseek.com** domenlaridan foydalaning, begona botga karta bermang va ulashilgan API kalitini sotib olmang. DeepSeek’ni biznes vazifalarida ishlatish: [DeepSeek biznes uchun](/blog/deepseek-biznes-uchun/). Ro‘yxatdan o‘tish va kirish: [DeepSeek ro‘yxatdan o‘tish](/blog/deepseek-royxatdan-otish/).

## Savol-javob

### DeepSeek obunasi qancha turadi?

Rasmiy sahifalarda chat uchun obuna topmadik: chat bepul, pullik qism API.

### DeepSeek V4 Pro qancha turadi?

Keshsiz kirish 0,66–1,32 $, javob 1,98–3,96 $ (1 million token uchun, 2026-yil dekabr).

### DeepSeek Flash va R1 farqi narxda bormi?

R1 hozirgi narx jadvalida ko‘rsatilmagan. Jadvalda Flash va V4 Pro bor.

### DeepSeek Harness pullikmi?

Dastur kodi ochiq va bepul. Model ishlashi uchun tanlagan API xizmatiga to‘laysiz.

## Shu mavzuda yana

- [DeepSeek biznes uchun: narx, xavfsizlik va 3 ish](/blog/deepseek-biznes-uchun/)
- [DeepSeek ishlamayapti: status sahifasi, xatolar va yechim](/blog/deepseek-ishlamayapti/)
- [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/)
