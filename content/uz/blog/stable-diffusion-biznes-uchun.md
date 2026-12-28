---
title: Stable Diffusion nima: kompyuterda rasm yaratish va litsenziya
description: Stable Diffusion nima, kompyuterga qanday o‘rnatiladi, ComfyUI va Forge, 2026-yil dekabr holatiga litsenziya chegarasi ($1 mln) va bulut bilan solishtirish hisobi.
date: 2026-12-10
slug: stable-diffusion-biznes-uchun
type: article
tags: Stable Diffusion, ComfyUI, lokal AI, AI rasm, Stability AI litsenziyasi
key: stable-diffusion-biznes-uchun
rubric: brend
---

Stable Diffusion — Stability AI kompaniyasining ochiq vazn (open weights) bilan chiqarilgan rasm modeli: uni o‘z kompyuteringizda ishga tushirsangiz, har bir rasm uchun obuna to‘lamaysiz. Buning evaziga video kartaga, o‘rnatishga va litsenziya qoidalariga e’tibor berasiz. Quyida kerakli qurilma, dasturlar, 2026-yil dekabr holatiga litsenziya va oddiy hisob: qachon o‘z kompyuteringizda yaratish foydali, qachon bulut yoki boshqa xizmat arzonroq.

## Stable Diffusion nima va «stable diffusion ai» nimani anglatadi

Stable Diffusion — bitta ilova emas, model oilasi. Modelni yuklab olasiz va uni boshqaruvchi dastur (veb-interfeys) orqali ishlatasiz. Rasmiy litsenziya sahifasida hozirgi bepul «Core» modellar ro‘yxatida Stable Diffusion 3.5 to‘plami, SDXL Turbo, Stable Audio 3.0 va Stable Fast 3D ko‘rsatilgan.

«Stable diffusion online» deb qidirsangiz, ko‘pincha uchinchi tomon saytlariga tushasiz: ular modelni o‘z serverida ishlatib, obuna yoki kredit bilan sotadi. Bu mahsulot Stability AI’ning o‘zi emas, shuning uchun ularning shartlarini alohida o‘qing.

## Stable Diffusion webui forge va ComfyUI: qaysi dasturni tanlash

Modelni ishlatish uchun interfeys kerak. Ikki mashhur variant:

- **ComfyUI** — tugunlar (node) orqali ish jarayoni quriladi. Rasmiy GitHub sahifasi Windows, Linux va macOS’ni, NVIDIA, AMD, Intel Arc va Apple Silicon’ni qo‘llashini yozadi, SD 1.5, SDXL, SD 3.5 va Flux modellari ro‘yxatda bor. Dastur GPL-3.0 litsenziyasi ostida. Sahifa «4 GB video xotira + 8 GB operativ xotira» bilan ham katta modellarni ishga tushirish mumkinligini da’vo qiladi, lekin bu eng yengil holat.
- **WebUI Forge** — oddiyroq, forma ko‘rinishidagi interfeys. Uning qaysi modellarni qo‘llashi versiyaga bog‘liq va loyiha tarmoqlari (fork) o‘zgarib turadi: o‘rnatishdan oldin loyihaning GitHub README’sini o‘qing.

Qaysi biri sizga mos: kuniga bir xil formatda ko‘p rasm kerak bo‘lsa, ComfyUI’da ish jarayonini bir marta quribsiz va qayta ishlatasiz. Faqat ba’zan rasm kerak bo‘lsa, oddiy interfeys yetadi.

## Kompyuter talablari: video xotira qancha kerak

Asosiy chegara — video kartaning xotirasi (VRAM). Stability AI SD 3.5 Medium uchun taxminan 9,9 GB deb yozgan, lekin bu matn kodlovchilarsiz hisob, to‘liq ish uchun ko‘proq kerak. SDXL uchun Stability aniq minimum e’lon qilmagan, hamjamiyat odatda 8 GB ni quyi chegara deb hisoblaydi. SD 3.5 Large og‘irroq. Bu raqamlar taxminiy: konkret kartangiz uchun model sahifasi va dastur hujjatini tekshiring.

| Vazifa | Taxminiy video xotira | Izoh |
|---|---|---|
| Eski modellar, kichik o‘lcham | 4–6 GB | juda sekin bo‘lishi mumkin |
| SDXL | 8–12 GB | jamoa tajribasiga ko‘ra |
| SD 3.5 Medium | taxminan 10 GB | Stability’ning o‘z raqami 9,9 GB matn kodlovchisiz |
| SD 3.5 Large | 12–16 GB va undan ko‘p | siqilgan variantlarda kamroq |

Bu jadval ishonchli o‘lchov emas, yo‘nalish. Kartani sotib olishdan oldin model hujjati bilan solishtiring.

## Litsenziya: Stable Diffusion tijorat maqsadida bepulmi (2026-yil dekabr holatiga)

Stability AI sahifasiga ko‘ra Community License tadqiqotchilar, dasturchilar, kichik biznes va ijodkorlar uchun, yillik daromadi 1 million dollardan kam bo‘lgan tashkilotlarga bepul. Daromad miqdori 1 million dollardan oshsa, korxona litsenziyasi (Enterprise) kerak, narxi alohida kelishiladi.

Muhim jihatlar:

- hisob bitta modelden emas, tashkilotning umumiy yillik daromadidan olinadi;
- litsenziya matni ta’sirlangan (affiliate) kompaniyalar daromadini ham tilga oladi, shartnomaning o‘zini o‘qing;
- yaratilgan rasmlar egaligi, Stability’ning ma’lumotiga ko‘ra, sizda qoladi, agar qonun va Acceptable Use Policy’ga rioya qilsangiz;
- bu faqat Stability AI modellariga tegishli. Boshqa modellar (masalan, [Flux AI nima: biznes uchun rasm modeli, narx va ishlatish](/blog/flux-ai-biznes-uchun/)) alohida litsenziyaga ega.

Rasmiy manba: stability.ai/license. Sizning yillik aylanmangiz 1 mln dollardan oshsa, yurist bilan maslahatlashing: biz huquqiy xulosa bermaymiz.

## O‘zbekistonda: qaysi qismi cheklanishi mumkin

Modelni o‘z kompyuteringizga yuklab olgach, u internet talab qilmaydi, ya’ni hudud cheklovi asosan yuklab olish va yangilanishda bo‘ladi. Modelning o‘zbekcha promptni tushunishi cheklangan: ingliz tilida yozish ishonchliroq. Rasm ichidagi o‘zbekcha yozuv (o‘ va g‘ harflari) ko‘pincha xato chiqadi, matnni alohida dasturda qo‘shing.

## Level Marketing tajribasi: o‘z qurilmangizda AI qachon o‘zini oqlaydi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz. 25 dan ortiq mutaxassisimiz bor, 200 dan ortiq loyiha qilganmiz va Meta reklama kabinetlarida 700 000 dollardan ortiq byudjetni boshqarganmiz.

O‘z reklama videolarimizdan taxminan 3 000 tasini transkripsiya qilib, hook rate, hold rate va lid narxini solishtirganmiz. Bu ish bizga raqamsiz «chiroyli» kreativga ishonmaslikni o‘rgatdi. Lokal model «kuniga yuzlab rasm» kerak bo‘lgan jamoaga mantiqli, lekin ko‘pchilik kichik biznesda to‘siq rasm soni emas, tekshiruv va qaror vaqti.

Bizning CRM’imizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni eslatadigan AI yordamchi bor. Bu bizda ham AI «hamma narsani yasash» uchun emas, nazorat va tezlik uchun ishlatilishini ko‘rsatadi. Rasm uchun ham shunday qoida: avtomatlashtirishdan oldin vazifa qaysi ko‘rsatkichni yaxshilashini belgilang.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi nishaga qarab farq qiladi:

| Nisha | O‘rtacha lid narxi (Meta lid-forma reklamasi) |
|---|---|
| Elektronika va asbob do‘konlari | taxminan $0,39 |
| B2B va ishlab chiqarish | taxminan $1,89 |
| Mebel va interer | taxminan $4,39 |

Bular reklama raqamlari, sotuv emas. Xulosa: lid narxi $0,4 bo‘lgan nishada rasm uchun 1–2 dollarlik xarajat ham sezilarli bo‘lishi mumkin, shuning uchun avval hisoblang. Biz bilan kreativ strategiyani ko‘rib chiqmoqchi bo‘lsangiz, [bepul audit uchun ariza](/ariza/) qoldiring. Elektronika sohasidagi real misol: [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/).

## Lokal yoki bulut: hisob-kitob

Shartli misol (raqamlar o‘ylab topilgan, o‘zingizniki bilan almashtiring): do‘kon oyiga 600 ta katalog rasmi yaratadi.

- Bulut yoki API: rasm uchun 0,03 dollar bo‘lsa, 600 × 0,03 = 18 dollar, ya’ni 1 dollar = 12 500 so‘m deb olsak, taxminan 225 000 so‘m.
- Lokal: video kartali kompyuter (aytaylik, 15 000 000 so‘m) oyiga 225 000 so‘mni qoplash uchun 66 oy kerak, agar faqat shu uchun sotib olinsa.

Demak, oyiga bir necha yuz rasm uchun lokal sozlama iqtisodiy jihatdan ko‘pincha yutqazadi. Lokal model quyidagi hollarda mantiqli:

1. kompyuter allaqachon bor (dizayner yoki video montajchida);
2. oyiga minglab rasm kerak;
3. mijoz ma’lumotlari yoki rasmlari serverdan chiqmasligi shart;
4. aniq uslubni takrorlash kerak (o‘z fine-tune yoki LoRA).

Boshqa lokal modellar va xarajat tuzilmasi haqida [Lokal AI modellar: biznesga qachon kerak va qancha turadi](/blog/lokal-ai-modellar/) maqolasida yozganmiz.

## O‘rnatishdan oldin chek-list

- Video kartangiz xotirasini bilib oling (Windows’da Vazifalar dispetcheri, GPU bo‘limi).
- Diskda kamida bir necha o‘nlab gigabayt bo‘sh joy qoldiring: modellar katta fayllar.
- Faqat rasmiy manbadan yuklang va litsenziya sahifasini o‘qing.
- Birinchi sinov uchun bitta model va bitta prompt bilan 10 ta rasm yarating, vaqtni o‘lchang.
- Natijani qo‘lda tekshiring: qo‘l barmoqlari, yozuv va mahsulot shakli xato bo‘ladigan joylar.

## Biznes uchun 3 ta vazifa

1. **Mahsulot fonini sinash.** Bir mahsulot, 5 xil muhit. Prompt: «a ceramic mug on a light oak table, soft window light, shallow depth of field, no text». Mahsulot shakli buzilmaganini tekshiring; aniq mahsulot kerak bo‘lsa, [AI bilan mahsulot fotosi: studiyasiz katalog](/blog/ai-mahsulot-fotosi/) yo‘li ishonchliroq.
2. **Reklama kreativi g‘oyalari.** Bir xil kompozitsiyaning 10 ta rangli varianti, kichik auditoriyada sinash uchun.
3. **Ichki hujjatlar uchun rasm.** Prezentatsiya fonlari va maqola muqovalari. Bu yerda xato narxi past.

Yuz, hujjat va mijoz ma’lumotlari bilan ishlaganda lokal model ma’lumot chiqib ketish xavfini kamaytiradi, lekin ishonch uchun [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/) maqolasini ham ko‘ring.

## Stable Diffusion, Midjourney va Flux: qaysi vazifaga

| Mezon | Stable Diffusion (lokal) | Midjourney | Flux |
|---|---|---|---|
| To‘lov | model bepul (shartlar bilan), qurilma sizniki | obuna | odatda rasm uchun to‘lov |
| Sozlash | qiyin | oson | o‘rtacha |
| Nazorat va maxfiylik | yuqori | past | o‘rtacha |
| Uslub | LoRA va fine-tune bilan | o‘z uslubi tayyor | kuchli realizm |

Batafsil: [Midjourney biznes uchun: tariflar, 3 ish va chegaralar](/blog/midjourney-biznes-uchun/).

## Savol-javob

### Stable Diffusion skachat qilish (yuklab olish) xavfsizmi?

Faqat rasmiy manbalardan oling: Stability AI sahifasi, Hugging Face’dagi rasmiy modellar sahifasi va dasturlarning rasmiy GitHub’i. Noma’lum «o‘rnatuvchi» fayllar viruslarni tarqatishi mumkin.

### Stable Diffusion bepulmi?

Model yuklab olish bepul, yillik daromadi 1 million dollardan kam tashkilot uchun tijorat foydalanish ham bepul, 2026-yil dekabr holatiga. Qurilma, elektr va vaqt xarajatlari sizniki.

### Video kartasiz ishlaydimi?

Texnik jihatdan ba’zi dasturlar protsessorda ishlaydi, lekin juda sekin. Amalda video kartasiz bulut xizmatidan foydalanish qulayroq.

### Stable Diffusion 3.5 va Flux farqi nima?

Ikkalasi ham rasm modeli, lekin turli kompaniyalardan va turli litsenziya bilan. Sifatni o‘z mahsulotingiz bilan solishtirib ko‘ring.

## Xulosa

Stable Diffusion — nazorat va maxfiylik kerak, rasm soni ko‘p, kompyuter tayyor bo‘lgan jamoa uchun. Oyiga bir necha yuz rasm kerak bo‘lsa, bulut yoki tayyor xizmat odatda arzonroq. Qaysi yo‘l sizga to‘g‘ri kelishini Level Marketing’ning bepul auditida birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Lokal AI modellar: biznesga qachon kerak va qancha turadi](/blog/lokal-ai-modellar/)
- [Flux AI nima: biznes uchun rasm modeli, narx va ishlatish](/blog/flux-ai-biznes-uchun/)
- [Midjourney biznes uchun: tariflar, 3 ish va chegaralar](/blog/midjourney-biznes-uchun/)
