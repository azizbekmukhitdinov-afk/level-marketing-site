---
title: Veo 3.1 endi Gemini Omni: biznes uchun narx va imkoniyat
description: Veo 3.1 o‘rnini Gemini ilovasida Gemini Omni egalladi. 2026-yil dekabr holatiga Google AI obuna narxi so‘mda, tovushli video, API holati va reklama uchun tayyor prompt.
date: 2026-12-10
updated: 2026-12-24
slug: veo-biznes-uchun
type: article
tags: Veo 3.1, Gemini Omni, Google AI, AI video, reklama videosi
key: veo-biznes-uchun
rubric: video
---

Veo 3.1 — Google’ning video yasovchi modeli. Rasmiy Gemini sahifasiga ko‘ra, Gemini ilovasida Veo o‘rniga endi Gemini Omni ishlaydi: u rasmlardan va matndan tovushli video yasaydi, videoni tahrirlaydi. Foydalanish uchun Google AI obunasi kerak. 2026-yil dekabr holatiga O‘zbekistonda Plus obunasi oyiga 59 880 so‘m, Pro — 239 880 so‘m.

## Veo 3.1 nima edi va Gemini Omni nima

Veo 3.1 — Google’ning oldingi video modeli: matn yoki rasmdan tovushli qisqa klip. Gemini sahifasi yozadi: «Gemini Omni will replace Veo in the Gemini app», ya’ni Omni 1.1 Flash avvalgi Veo 3.1 o‘rnini bosadi. Rasmiy sahifada ko‘rsatilgan imkoniyatlar quyidagicha:

| Imkoniyat | Gemini Omni (Gemini ilovasi) |
|---|---|
| Klip uzunligi | 10 soniyagacha |
| Tovush | mahalliy (native) audio bilan |
| Rasm bo‘yicha video | 5 tagacha surat |
| Sahnani cho‘zish | bor (scene extension) |
| Videoni tahrirlash | video-to-video, ko‘p bosqichli tahrir |
| Avatar | ixtiyoriy, o‘zingizning raqamli nusxangiz |

Manba: [gemini.google/overview/video-generation](https://gemini.google/overview/video-generation/). Sahifada yana yozilgan: obuna kerak, xususiyatlar tarif va hududga qarab farq qiladi, 18+.

## Veo 3 Gemini, Veo 3 Flow, Veo 3 API: hozir qayerdan foydalaniladi

Veo 3 Gemini ilovasida — endi Gemini Omni. Dasturchilar uchun ham o‘zgarish bor: Gemini API hujjatida «Veo 3.1 Preview Gemini API’da o‘chirilgan» deb yozilgan va uning o‘rniga `gemini-omni-1.2-flash` modeli ko‘rsatilgan: u 3 dan 15 soniyagacha video, mahalliy audio va 6 tagacha referens rasm bilan ishlaydi ([hujjat](https://ai.google.dev/gemini-api/docs/video)). Ya’ni Veo 3.1’ga API orqali bog‘langan bot yoki xizmatingiz bo‘lsa, uni yangilash kerak.

Flow — Google’ning alohida video studiyasi ([flow.google.com](https://flow.google.com)). Obunali va obunasiz hammaga kuniga 50 Flow krediti beriladi; Veo 3.1 Lite klipi 10 kredit turadi (Ultra uchun 5). Tirband soatlarda obunasiz video yaratilmasligi mumkin ([Google’ning kredit sahifasi](https://support.google.com/flow/answer/16526234?hl=en)).

## Gemini Omni narxi: Google AI obunasi O‘zbekistonda

Veo 3.1 narxi qancha edi va hozir Omni qancha turadi? Gemini ilovasida video alohida sotilmaydi, u Google AI obunasiga kiradi. Google rasmiy sahifasida O‘zbekiston uchun 2026-yil dekabr holatiga quyidagi narxlar ko‘rsatilgan:

| Tarif | Narx (oyiga) | Saqlash | Izoh |
|---|---|---|---|
| Google AI Plus | 59 880 so‘m | 400 GB | Gemini’ga ko‘proq kirish |
| Google AI Pro | 239 880 so‘m | 5 TB | kengaytirilgan limitlar, Gemini’ning chuqur tahlil modeli |
| Google AI Ultra | 1 199 880 so‘mdan | 20 TB | Pro’dan 5 baravar yuqori limit |

Manba: [one.google.com/about/google-ai-plans](https://one.google.com/about/google-ai-plans/). Qaysi tarifda oyiga nechta video yasash mumkinligini rasmiy sahifada topa olmadik, shuning uchun limitni ilovaning o‘zida tekshiring. Videoning API narxi alohida ([Gemini API narxlari](https://ai.google.dev/gemini-api/docs/pricing)).

## Gemini Omni O‘zbekistonda ishlaydimi

Google’ning Gemini sahifasidagi hududlar ro‘yxatida O‘zbekiston bor, Google One sahifasi esa O‘zbekiston uchun so‘mdagi narxlarni ko‘rsatadi. Lekin «video yaratish» aynan sizning akkauntingizda ochilganini bu bildirmaydi: xususiyatlar hududga qarab farq qiladi. Shuning uchun obunadan oldin Gemini ilovasida video tugmasi borligini tekshiring, so‘ng bir oylik tarifni oling. O‘zbek tilidagi prompt’ni ham sinab ko‘ring; rasmiy sahifada o‘zbek tilidagi video tovush sifati haqida ma’lumot yo‘q, shuning uchun o‘zbekcha ovozni montajda alohida qo‘shish xavfsizroq ([AI ovoz va dublyaj reklamada](/blog/ai-ovoz-reklamada/)).

## Hisob-kitob: bitta klip qancha turadi

Shartli misol (limitlar rasmiy tasdiqlanmagan): Pro obuna oyiga 239 880 so‘m. Faraz qilaylik, oy davomida 30 ta ishlatishga yaroqli 8–10 soniyalik klip yasadingiz (har 3 urinishdan 1 tasi yaroqli, ya’ni ~90 urinish).

- Bitta yaroqli klip: 239 880 ÷ 30 = **7 996 so‘m**.
- 15 ta yaroqli bo‘lsa: 15 992 so‘m, ya’ni narx ikki baravar oshadi.
- Oddiy qoida: obuna narxi ÷ yaroqli klip soni. Yaroqli klipni emas, urinishni sanash noto‘g‘ri hisob beradi.

Taqqoslash uchun, Reels uchun suratga olish xarajati odam, joy va montajga bog‘liq: [reklama videosi narxi](/blog/reklama-videosi-narxi/). Omni uni almashtirmaydi: u «B-roll» materialni arzonlashtiradi. Boshqa xizmat bilan solishtirish uchun — [Kling AI narxlari](/blog/kling-ai-biznes-uchun/).

## Level Marketing tajribasi: AI video va reklama natijasi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25+ mutaxassis, 30+ brend, 200 dan ortiq loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet boshqarilgan. Reels’ni 48 soatda tayyorlaymiz va lidga 30 daqiqa ichida javob beramiz.

Biz 3 000 ga yaqin o‘z reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxini solishtirgan edik. Qoidalarimiz shundan: birinchi soniyalardagi taklif — sahnaning chiroyidan muhimroq. Shuning uchun Omni kabi vositani biz «reklama» emas, «material» deb ko‘ramiz: hook matnini, narx va chaqiruvni inson yozadi, Omni esa B-roll klip yoki fon sahna beradi. Klip reklamaga chiqishidan oldin kichik byudjetda hook va hold bo‘yicha tekshiriladi, qaror shu raqamga qarab olinadi. Mutaxassislarimizning bonusi mijoz hamkorlikni davom ettirishiga bog‘liq, shuning uchun chiroyli video emas, natija muhim.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lid-forma reklamalari, 2026-yil noyabrgacha):

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asboblar do‘konlari | $0,39 |
| Ta’lim | $1,59 |
| Mebel va interyer | $4,39 |

Bular reklama raqamlari, sotuv emas. Organik video bo‘yicha ochiq keysimiz — [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/). Biznesingizda AI-video qayerda foyda berishini ko‘rish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Gemini Omni bilan reklama: 3 ta ish va tayyor prompt

Hammasini inglizcha yozish aniqroq natija beradi (o‘zbekchasini ham sinab ko‘ring).

**1. Taom yoki mahsulot fon-sahnasi.** «A steaming plate of plov on a wooden table, slow push-in camera, warm restaurant light, shallow depth of field, natural kitchen sounds, 8 seconds». Narx va manzilni montajda yozing.

**2. Ta’lim markazi uchun qisqa kirish.** «Bright classroom, students raising hands, camera moves slowly along the desks, calm background music, no text». Haqiqiy o‘quvchilar o‘rniga umumiy sahna: ularning yuzini AI’da «yaratib» ota-onaga o‘quvchi sifatida ko‘rsatmang.

**3. Rasmdan harakat.** Mahsulot rasmini yuklang: «Slowly rotate the product 360 degrees, soft studio light, quiet ambient sound». Natijani asl mahsulot bilan solishtiring: rang, yozuv va tugmalar buzilishi mumkin.

Bunday klipni reklamaga kiritish tartibi — [AI bilan reklama videosi yasash](/blog/ai-bilan-reklama-videosi/) va [mahsulot videosi: 7 xato](/blog/mahsulot-videosi/). Rasmdan videoga o‘tish haqida — [fotodan video](/blog/fotodan-video-neyroset/).

## Cheklovlar, avatar va maxfiylik

- **Klip qisqa:** ilovada 10 soniyagacha. Uzun video uchun sahnalarni montajda yig‘ing.
- **Avatar.** Google «avatar» xususiyatini ixtiyoriy deb yozadi: u sizga o‘xshash raqamli nusxa. Mijoz yoki xodim yuzini ularning roziligisiz yuklamang.
- **Belgi.** Google Gemini ilovasidagi yaratilgan videolarga ko‘rinmas SynthID belgisi qo‘shilishini yozadi; reklamada «AI yasagan» ekanini yashirmang. Qonuniy jihat — [AI va qonun](/blog/ai-va-qonun/).
- **Maxfiylik.** Hujjat, shartnoma, mijoz suratini kiritmang: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).
- **Tez o‘zgaradi.** Bir yil ichida Veo Omni’ga almashdi: vositaga bog‘lanib qolmang, [Sora misolida](/blog/sora-biznes-uchun/) ko‘rsatilganidek, klip va prompt’larni o‘z diskingizda saqlang.

## Google AI obunasini olishdan oldin ro‘yxat

1. Gemini ilovasida video tugmasi borligini va akkauntingizdan ishlashini tekshiring.
2. Bir oylik tarifdan boshlang va haqiqiy suratlaringizdan 10 ta sinov klipi yasang.
3. Yaroqli klipga nechta urinish ketganini yozing va yuqoridagi formula bilan narxini hisoblang.
4. Qaysi sahnalarni avvalgidek suratga olishni, qaysilarini AI’dan B-roll sifatida olishni hal qiling.
5. Klip va prompt’larni o‘zingizda saqlang, avtomatik uzaytirishdan oldin eslatma qo‘ying.

## Savol-javob

### Veo 3.1 bepulmi?

Gemini ilovasida video Google AI pullik obunasini talab qiladi (O‘zbekistonda Plus — oyiga 59 880 so‘m). Bepul sinov yoki limit bor-yo‘qligini ilovada tekshiring.

### Veo 3 Gemini’da hali bormi?

Rasmiy Gemini sahifasiga ko‘ra, Gemini ilovasida Veo o‘rniga Gemini Omni keldi. API’da esa Veo 3.1 Preview o‘chirilgan.

### Veo 3 Flow nima?

Flow — Google’ning video studiyasi. U kredit bilan ishlaydi: hammaga kuniga 50 kredit, Veo 3.1 Lite klipiga 10 kredit ([Google yordami](https://support.google.com/flow/answer/16526234?hl=en)).

### Gemini Omni reklama uchun mos keladimi?

B-roll, fon sahna va mahsulotni harakatga keltirish uchun mos. Narx, aksiya va manzil kabi matnni montajda qo‘shing.

## Xulosa

Veo 3.1 endi Gemini Omni nomi ostida: tovushli video, rasmdan harakat va tahrir bitta obunada. Qiymatni obuna narxi ÷ yaroqli klip soni formulasi bilan hisoblang va natijani hook-hold bo‘yicha tekshiring. Level Marketing bilan bepul audit orqali AI-videoni reklamangizga qanday kiritishni muhokama qiling.

## Shu mavzuda yana

- [Kling AI: narxlar, kreditlar va biznes uchun video](/blog/kling-ai-biznes-uchun/)
- [Sora yopildi: biznes uchun o‘rniga nima bor](/blog/sora-biznes-uchun/)
- [ChatGPT yoki Gemini: biznes uchun qaysi AI](/blog/chatgpt-yoki-gemini/)
