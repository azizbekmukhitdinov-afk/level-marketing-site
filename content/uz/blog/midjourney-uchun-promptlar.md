---
title: Midjourney uchun promptlar: 25 ta tayyor prompt va parametrlar
description: Midjourney uchun promptlar: tuzilishi, parametrlar jadvali va mahsulot, taom, interyer, fon va banner uchun 25 ta tayyor prompt. Har biri uchun tekshiruv ro‘yxati.
date: 2026-12-11
updated: 2026-12-24
slug: midjourney-uchun-promptlar
type: article
tags: midjourney, prompt, ai rasm, reklama vizuali, brend
key: midjourney-uchun-promptlar
rubric: brend
---

Midjourney uchun prompt — bu rasmga aylanadigan qisqa matnli tavsif: predmet, joy, yorug‘lik, kamera va uslub, oxirida esa `--ar` kabi parametrlar. Yaxshi prompt 25–40 so‘zdan iborat bo‘ladi va bitta rasmni emas, bitta yo‘nalishni tasvirlaydi. Quyida tuzilma, parametrlar jadvali va biznes uchun 25 ta tayyor prompt.

## Midjourney prompti qanday tuziladi

Eng ishonchli tartib: kim yoki nima, qayerda, qanday yorug‘likda, qaysi kamera va uslubda. Parametrlar har doim oxirida turadi. Tartibni bir marta eslab qolsangiz, har bir yangi vazifa uchun prompt 2 daqiqada yig‘iladi.

| Blok | Nima yoziladi | Misol |
|---|---|---|
| Predmet | aniq narsa, rang, material | seramika choynak, matt oq |
| Joy / fon | qayerda turibdi | yorug‘ oshxona stoli, yog‘och |
| Yorug‘lik | yo‘nalish va xarakter | derazadan tushgan yumshoq ertalabki yorug‘lik |
| Kamera | obyektiv, kadr | 85 mm, kichik chuqurlik, yaqin plan |
| Uslub | janr va ranglar | tijoriy fotografiya, iliq bej palitra |
| Cheklov | nima bo‘lmasin | matnsiz, logotipsiz |
| Parametrlar | format va boshqalar | `--ar 4:5` |

Promptni ingliz tilida yozing: Midjourney inglizcha tavsifni eng barqaror tushunadi. Prompt tuzishning umumiy qoidalari (rol, kontekst, format) uchun [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/) maqolasiga qarang.

## Midjourney parametrlari: eng kerakli 8 tasi

Parametr nomlari va qiymatlari versiyalar bilan o‘zgaradi. Quyidagi ro‘yxat rasmiy [Parameter List](https://docs.midjourney.com/docs/parameter-list) sahifasiga asoslangan; ishlatishdan oldin joriy versiya uchun o‘sha sahifani tekshiring.

| Parametr | Nima qiladi | Qachon ishlatiladi |
|---|---|---|
| `--ar 4:5` | kadr nisbati | Instagram post `4:5`, Stories `9:16`, banner `16:9` |
| `--stylize` (`--s`) | badiiy ta’sir kuchi | past qiymat — promptga yaqin, yuqori — «chiroyliroq» |
| `--chaos` (`--c`) | variantlar orasidagi farq | g‘oya izlashda ko‘tariladi, aniq vazifada 0 |
| `--no` | nimani chiqarmaslik | `--no text, logo` |
| `--seed` | boshlang‘ich shovqin raqami | tajribada bir xil sharoitni takrorlash |
| `--style raw` | «go‘zallashtirish»ni kamaytiradi | haqiqiyroq mahsulot va foto uslubi |
| `--sref` | uslub namunasi (rasm havolasi) | butun lenta uchun bir xil ko‘rinish |
| `--oref` | obyekt yoki shaxs shakli namunasi | faqat o‘zingizning yoki roziligi bor odamning rasmi bilan |

`--oref` (Omni Reference) V7 versiyasi uchun chiqarilgan. Yangi versiyalarda u ishlamasligi mumkin: rasm bo‘yicha o‘zgartirish vazifasi tahrirlash modeliga o‘tgan. Xato chiqsa, `--v 7` bilan sinang yoki saytdagi tahrirlash bo‘limidan foydalaning.

Tarif narxlari va Stealth rejimi haqida [Midjourney biznes uchun](/blog/midjourney-biznes-uchun/) maqolasida yozganmiz; bu yerda faqat promptlarga e’tibor qaratamiz.

## Midjourney uchun tayyor promptlar: qanday foydalanish

Kvadrat qavsdagi so‘zlar — o‘zgaruvchi. [mahsulot] o‘rniga o‘z mahsulotingizni yozing. Har guruhdan keyin «nimani tekshirish kerak» qatori bor: Midjourney chiroyli rasm beradi, lekin haqiqatni tekshirish sizning ishingiz.

### Mahsulot uchun promptlar (1–5)

1. `Studio shot of [product] on a seamless [color] background, soft diffused light from the left, subtle shadow, 85mm lens, clean commercial photography, empty space at the top --ar 4:5 --style raw`
2. `[product] on a light oak table in a sunny apartment, morning window light, shallow depth of field, lifestyle photo, no text --ar 4:5`
3. `Flat lay of [product] with [2-3 related items] on a linen cloth, top view, soft shadows, muted beige and olive palette --ar 1:1`
4. `Macro close-up of the [material or texture of the product], dramatic side light, high detail, dark background --ar 3:4`
5. `[product] on a pastel [color] podium with simple geometric shapes, soft studio light, minimal advertising scene, copy space --ar 4:5`

Tekshiruv: real mahsulotning shakli, rangi, yozuvi va logotipi chiqqanmi? Odatda yo‘q. Shuning uchun bunday rasmni «ruhiy kayfiyat» yoki fon sifatida ishlating, mahsulot kartochkasida esa haqiqiy suratni qo‘ying ([AI bilan mahsulot fotosi](/blog/ai-mahsulot-fotosi/)).

### Taom va kafe uchun promptlar (6–9)

6. `Plate of [dish] on a ceramic plate, light steam rising, warm side light, rustic wooden table, 50mm lens, shallow depth of field, appetizing food photography --ar 4:5`
7. `Top view of a table with [3 dishes] and green tea in a ceramic bowl, warm evening light, hands reaching for food, cozy atmosphere --ar 3:2`
8. `Fresh [ingredient] splashing into water on a dark background, high-speed photography, frozen droplets --ar 1:1`
9. `Bakery counter with fresh [bread type] in paper bags, morning light, small cafe atmosphere, no text --ar 4:5`

Tekshiruv: menyudagi taom shunday ko‘rinadimi? Mijoz buyurtma qilib boshqa narsa olsa, ishonch yo‘qoladi. Bunday rasmlarni menyu uchun emas, atmosfera va kayfiyat uchun ishlating.

### Interyer va mebel uchun promptlar (10–13)

10. `Bright modern living room with [furniture style] sofa, large windows, natural light, wide-angle 24mm, interior magazine photo, neutral palette --ar 16:9`
11. `Children's bedroom in soft [color] tones, wooden bed, toys neatly arranged, daylight, cozy and safe mood --ar 4:3`
12. `Kitchen with [color] cabinets and a marble countertop, morning light, minimal decor, realistic interior photography --ar 3:2`
13. `Reception area of a [clinic or office type], white and mint palette, clean lines, plants, soft light, empty counter --ar 16:9`

Tekshiruv: bu loyiha emas, g‘oya. Mijozga «bizda shunday» deb ko‘rsatmang; «kayfiyat namunasi» deb ayting. Arxitektorlar uchun alohida maqola bor: [arxitektor uchun neyroset](/blog/arxitektor-uchun-neyroset/).

### Brend portretlari va personajlar uchun promptlar (14–17)

14. `Confident [profession] in a modern office, natural window light, 85mm lens, shallow depth of field, calm expression, editorial portrait --ar 4:5`
15. `Hands of a [craftsperson] working at a wooden table, close-up, warm light, documentary style, no face --ar 3:2`
16. `Silhouette of a person at a window at sunrise, large empty space for text on the right, soft golden light --ar 16:9`
17. `Friendly flat vector character of a [profession], simple shapes, brand colors [color1] and [color2], white background --ar 1:1 --no shadows`

Tekshiruv: bunday «odam» yo‘q. Uni jamoa a’zosi, mijoz yoki «shifokor» deb taqdim etish aldov. Haqiqiy odam rasmi kerak bo‘lsa, `--oref` bilan faqat o‘zingizning yoki yozma roziligi bor odamning fotosidan foydalaning.

### Fon va mavsumiy promptlar (18–21)

18. `Soft gradient texture in [color1] and [color2], fine grain, no objects, empty space for text --ar 9:16`
19. `Empty white marble surface with soft light streaks, center left free for product placement --ar 4:5`
20. `Spring holiday table scene without people: green wheat sprouts, tulips, ceramic dishes, bright festive light, empty space in the center --ar 9:16`
21. `Blurred evening city lights, warm gold and deep blue bokeh, calm premium background for a banner --ar 16:9`

Tekshiruv: bayram yoki milliy atributlar (liboslar, naqshlar, idishlar) noto‘g‘ri chiqishi mumkin. Rasmda xato naqsh yoki g‘alati harflar bo‘lsa, ishlatmang.

### Banner va postlar uchun promptlar (22–25)

22. `Wide banner background for a sale: bold diagonal shapes in [brand color] and white, clean geometric style, empty space for headline on the left --ar 16:9`
23. `Website hero image for [service]: a person working on a laptop in a bright office, natural light, copy space on the right, no text --ar 16:9`
24. `Square post background for an announcement: paper texture, light [color], subtle torn edge, empty center --ar 1:1`
25. `Story template background with a thin frame border, soft pastel palette, empty center for text and a button --ar 9:16`

Tekshiruv: matnni rasmga yozdirmang. Sarlavha, narx va tugmani Canva’da o‘zingiz qo‘shing ([Canva biznes uchun](/blog/canva-biznes-uchun/)).

## Midjourney uchun portret promptlari va ularning chegarasi

Portret promptlari chiroyli chiqadi, lekin biznes uchun uchta qoida bor. Birinchi: AI yaratgan «xodim» yoki «mijoz» suratini haqiqiy deb ko‘rsatmang. Ikkinchi: boshqa odamning yoki taniqli shaxsning yuzini so‘ramang. Uchinchi: ma’lumot va shaxsiy surat kiritishdan oldin [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasidagi qoidalarni o‘qing. Reklamada AI rasmni belgilash talablari uchun [AI va qonun](/blog/ai-va-qonun/) maqolasiga qarang.

## Midjourney bilan fotoni qayta ishlash

Midjourney yuklangan rasm asosida ham ishlaydi: rasmni havola sifatida berib, matn bilan yo‘nalish qo‘shasiz yoki rasmning bir qismini qayta chizasiz. Imkoniyat nomlari va ularning tarifga bog‘liqligi tez o‘zgaradi, shuning uchun rasmiy hujjatlardan tekshiring. Muhim qoida: mahsulotning o‘zini o‘zgartirmang, faqat atrofini. Mahsulot fonini almashtirish uchun [GPT Image](/blog/gpt-image-biznes-uchun/) yoki [Nano Banana](/blog/nano-banana-biznes-uchun/) ko‘pincha aniqroq natija beradi.

## Uslubni saqlash: `--sref` bilan yagona ko‘rinish

Instagram lentasi buzilishining asosiy sababi: har rasm boshqa uslubda. Yechim — bitta eng yaxshi rasmni tanlab, uni uslub namunasi qilish.

1. Uchta moodboard promptini ishga tushiring (minimal, premium qorong‘u, iliq).
2. Jamoa bilan bittasini tanlang.
3. Shu rasm havolasini `--sref` bilan keyingi barcha promptlarga qo‘shing.
4. Ranglar va kadr nisbatini (`--ar`) bir xil saqlang.
5. Eng yaxshi promptlarni jadvalga yozib boring: prompt, parametrlar, sana, natija.

Uchinchi qadamdagi uslub kuchini (`--sw`) hujjatlarda tekshiring va 2–3 qiymatni sinab ko‘ring.

## Midjourney promptlari: ishlangan misol hisob-kitob bilan

Shartli misol: Toshkentdagi kafe oyiga 20 ta Stories fonini xohlaydi. Standard tarif — $30 (narx «2026-yil dekabr holatiga», [rasmiy sahifa](https://docs.midjourney.com/docs/plans)). Har bir tayyor fon uchun o‘rtacha 8 urinish va 10 daqiqa ketadi deb olamiz.

| Ko‘rsatkich | Hisob | Natija |
|---|---|---|
| Vaqt | 20 × 10 daqiqa | ≈ 3,3 soat |
| Obuna narxi | $30 / 20 ta fon | $1,5 bitta fon |
| Soat narxi (shartli, 50 000 so‘m) | 3,3 × 50 000 | ≈ 165 000 so‘m |
| Jami | $30 ≈ 375 000 so‘m (12 500 so‘m/$ deb) + 165 000 | ≈ 540 000 so‘m |

Natija: bitta fon taxminan 27 000 so‘m. Dizayner bilan solishtirganda arzon, lekin shartli: asosiy tejash vaqtda. Eng muhimi, fonning o‘zi reklama emas — uni sinab ko‘rish kerak.

## Level Marketing tajribasi: chiroyli vizual va ishlaydigan reklama

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoamizda 25 dan ortiq mutaxassis (targetolog, SMM, video, analitik), 200 dan ortiq loyiha va Meta kabinetlarida $700 000 dan ortiq reklama byudjeti boshqarilgan.

Reklama tajribamizdan Midjourney bilan ishlaydiganlar uchun uchta xulosa.

Birinchi. Biz o‘zimizning taxminan 3 000 ta reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxini solishtirdik. Xulosa: odamni to‘xtatadigan narsa chiroyli kadr emas, birinchi soniyadagi aniq va’da. Shuning uchun Midjourney’dagi fon bu faqat ish materiali, taklif va sarlavhani siz yozasiz.

Ikkinchi. G‘oyalarni arzon test qiling. Bir xil taklifga 4–5 ta turli vizual qo‘yib solishtirish AI bilan bir necha soatlik ish. Aynan shu yerda promptlar to‘plami foyda beradi: ko‘p variant, tez tanlov.

Uchinchi. Reklamani rasm emas, tizim sotadi. CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Lidga 30 daqiqa ichida javob beramiz. Eng chiroyli banner ham javobsiz qolgan ariza oldida kuchsiz.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lead-form reklamalari, 2026-yil noyabrgacha): ta’lim — $1,59, mebel va interyer — $4,39, elektronika va asboblar do‘konlari — $0,39. Bu reklama raqamlari, sotuv emas. Raqamlar farqi shuni ko‘rsatadi: vizual bir xil sifatli bo‘lsa ham, nisha narxni belgilaydi.

Brendni shaxsiy ekspertlar uchun qanday yig‘ishimiz haqida [Shaxsiy brend keyslari: yuristlar, shifokorlar va ekspertlar](/blog/keys-shaxsiy-brend/) maqolasida yozganmiz. Kreativlaringiz reklamada ishlayaptimi — [bepul audit uchun ariza qoldiring](/ariza/), ko‘rib chiqamiz.

## Midjourney uchun promptlar: tipik xatolar

- **Bitta promptdan tayyor reklama kutish.** Odatda 8–15 urinish kerak.
- **Rasm ichiga matn so‘rash.** Harflar buziladi; matnni o‘zingiz qo‘shing.
- **Parametrlarni oldinga qo‘yish.** Ular har doim prompt oxirida turadi.
- **Har safar yangi uslub.** `--sref` va bir xil ranglar bilan lenta yaxlit bo‘ladi.
- **Haqiqiy mahsulotni «yaxshilash».** Do‘konda boshqasini ko‘rgan mijoz ishonchini yo‘qotadi.
- **Eski promptni ko‘r-ko‘rona nusxalash.** Versiya o‘zgarsa, natija ham o‘zgaradi: har bir yangi versiyada 5 ta sinov o‘tkazing.

## Savol-javob

### Midjourney uchun promptlar bepulmi?

Promptlarning o‘zi bepul, ularni yozish uchun obuna shart emas. Rasm yaratish esa Midjourney’ning pullik tarifini talab qiladi: rasmiy sahifada bepul tarif ko‘rinmaydi. «Bepul Midjourney» va’da qilgan saytlardan ehtiyot bo‘ling, kartani faqat midjourney.com’da kiriting.

### Midjourney’da o‘zbekcha prompt yozsa bo‘ladimi?

Ba’zan ishlaydi, lekin natija beqaror. Promptni inglizcha yozing, o‘zbekcha so‘z va yozuvlarni rasmga so‘ramang, ularni Canva’da qo‘shing.

### Midjourney rasmlarini reklamada ishlatish mumkinmi?

Pullik obunachilar uchun odatda tijorat foydalanishi ruxsat etiladi, lekin shartlar tarif va kompaniya daromadiga bog‘liq bo‘lishi mumkin. Joriy foydalanish shartlarini o‘qing, shubha bo‘lsa yurist bilan maslahatlashing.

### Prompt tayyor bo‘lsa, qaysi versiyada ishlatiladi?

Versiya raqami tez almashadi. Joriy versiya va uning parametrlarini rasmiy hujjatlardan tekshiring; promptlar tuzilishi esa deyarli o‘zgarmaydi.

## Xulosa

Yaxshi Midjourney prompti — predmet, yorug‘lik, kamera va bir nechta parametr. 25 ta shablonni o‘z mahsulotingizga moslang, bitta uslub namunasini tanlang va natijani haqiqiy reklamada sinang. Vizuallaringiz lid olib kelayaptimi — Level Marketing’ning bepul auditida birga ko‘ramiz.

## Shu mavzuda yana

- [Midjourney biznes uchun: tariflar, 3 ish va chegaralar](/blog/midjourney-biznes-uchun/)
- [Neyroset bilan rasm yaratish: biznes uchun qoidalar va promptlar](/blog/neyroset-bilan-rasm/)
- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
