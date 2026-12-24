---
title: Sora qanday ishlatiladi: xizmat yopilgan, o‘rniga qadamlar
description: Sora qanday ishlatiladi: xizmat 2026-yil aprelda yopilgan. Matn va rasmdan videoni Google Flow’da yasash qadamlari, tayyor prompt va kredit hisobi.
date: 2026-12-24
slug: sora-qanday-ishlatiladi
type: article
tags: Sora, Sora qanday ishlatiladi, AI video, Google Flow, video yaratish
key: sora-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Sora’ni hozir ishlatib bo‘lmaydi: [OpenAI yordam sahifasiga](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) ko‘ra veb-versiya va ilova 2026-yil 26-aprelda, API esa 24-sentabrda to‘xtatilgan. Sora’da qilinadigan ishni, ya’ni matn yoki rasmdan qisqa video yasashni, masalan [Google Flow](https://labs.google/fx/tools/flow)’da bajarish mumkin. Quyida aynan shu tartib.

Bu OpenAI yoki Google sahifasi emas, mustaqil qo‘llanma. Ma’lumotlar 2026-yil 24-dekabr holatiga.

## Sora qanday ishlagan va uning o‘rnini nima bosadi

Sora’da ish uch qismdan iborat edi: sahnani so‘z bilan tasvirlaysiz yoki rasm yuklaysiz, model qisqa klip yaratadi, yoqmasa, matnni tuzatib qayta urinasiz. Bu mantiq bitta dasturga bog‘liq emas. Shuning uchun eski video darsliklaridagi fikrlash tartibi foydali, faqat tugmalar va narx boshqa.

| Sora’da qilmoqchi bo‘lganingiz | Hozir qayerda | Eslatma |
|---|---|---|
| Matndan video | Google Flow, Gemini ilovasi, Kling AI | Gemini’da video uchun Google AI obunasi kerak |
| Rasmni jonlantirish | Flow’da «Frames» rejimi | yordam sahifasiga ko‘ra bu rejim hozir faqat veb-versiyada |
| Bir qahramonni bir necha klipda saqlash | Flow’da «Ingredients» | mahsulot yoki odam rasmi namuna bo‘ladi |
| Tayyor videoni matn bilan o‘zgartirish | Omni Flash bilan video-to-video | ayrim imkoniyatlar mintaqaga qarab farq qiladi |
| Eski Sora videolari | sora.chatgpt.com/sunset | eksport haqida [Sora kirish](/blog/sora-kirish/) sahifasida |

Sora’ni yuklab olish yoki «ochiq versiyasini topish»ga vaqt ketkazmang: bu haqda [Sora yuklab olish](/blog/sora-yuklab-olish/) maqolasida alohida yozganmiz.

## Google Flow’ni kim ishlata oladi

[Flow yordam sahifasiga](https://support.google.com/flow/answer/16353333) ko‘ra shartlar quyidagicha:

- yoshi 18 dan katta va yosh tasdiqlangan bo‘lishi kerak;
- qo‘llab-quvvatlanadigan mintaqada bo‘lish kerak; O‘zbekiston [rasmiy ro‘yxatda](https://support.google.com/flow/answer/16353544) bor;
- Google akkaunt bilan kiriladi;
- eng yaxshi natija kompyuterda, Chrome yoki Edge kabi Chromium asosidagi brauzerda;
- telefon uchun Google Flow ilovasi ham bor, lekin kuchli tahrirlash imkoniyatlari kompyuterda.

Obunasiz foydalanuvchiga kuniga 50 ta Flow krediti beriladi. Ishlatilmagan kunlik kredit keyingi kunga o‘tmaydi, yangilanish esa birinchi generatsiyangizdan keyin hisoblanadi ([kreditlar sahifasi](https://support.google.com/flow/answer/16526234)). Ya’ni pul to‘lamasdan sinab ko‘rish mumkin, lekin ko‘p urinish uchun joy tor.

## Matndan video yasash: qadamlar

[Rasmiy yo‘riqnoma](https://support.google.com/flow/answer/16353334) bo‘yicha oddiy prompt oynasida tartib shunday:

1. Kompyuterda Google Flow’ni oching va Google akkauntingiz bilan kiring.
2. Mavjud loyihani oching yoki yangisini boshlang.
3. Prompt maydoniga sahnani batafsil yozing: kim, nima qiladi, qayerda, qanday yorug‘likda, qanday uslubda.
4. Model nomini bosing. Standart holatda Nano Banana Pro, ya’ni rasm modeli turadi.
5. **Video** ni tanlang.
6. Kadr nisbati, natijalar soni, model va davomiylikni belgilang.
7. **Generate** tugmasini bosing va natijani kuting.

4-qadamni o‘tkazib yuborish eng ko‘p uchraydigan xato: video o‘rniga rasm chiqadi.

Flow’da «Agent» rejimi ham bor: uni yoqib, bitta sahnaning bir necha variantini so‘rash mumkin, masalan yorug‘likni o‘zgartirib. Kreditingiz kam bo‘lsa, variant sonini bittadan boshlang.

## Rasmdan video: mahsulot suratini jonlantirish

Do‘kon egasi uchun eng foydali yo‘l — bor suratni harakatga keltirish. Tartib:

1. Loyihani oching, model nomini bosing.
2. **Video**, keyin **Frames** ni tanlang.
3. Suratni «+ Add start frame» ustiga torting. Kerak bo‘lsa, «+ Add end frame» ga yakuniy kadrni qo‘ying.
4. Promptda faqat harakatni yozing: kamera sekin yaqinlashadi, bug‘ ko‘tariladi, mato shamolda qimirlaydi.
5. Sozlamalarni tanlab, **Generate** tugmasini bosing.

Suratni o‘zingiz olgan bo‘lsin yoki ishlatishga huquqingiz bo‘lsin. Mahsulot yorug‘, oddiy fonda, butun ko‘rinsa, natija barqarorroq. Google maslahati ham shunday: namuna rasmlarda mahsulotni sodda yoki ajratilgan fonda bering.

## Tayyor prompt: to‘ldirilgan namuna

Formula: **ob’ekt + harakat + joy + yorug‘lik + kamera + uslub + nima bo‘lmasin**.

Shartli misol — Toshkentdagi qandolatchilik:

> Yog‘och stol ustida oq likopda asalli tort. Qo‘l bir bo‘lakni sekin ko‘taradi, qatlamlar ko‘rinadi. Ertalabki deraza yorug‘ligi, fon xira. Kamera yuqoridan 45 daraja, asta yaqinlashadi. Real suratga olish uslubi, vertikal 9:16. Yozuv, logotip va narx bo‘lmasin.

Nega yozuv so‘ramaymiz: AI kadr ichidagi harflarni ko‘pincha buzib yozadi. Narx, manzil va do‘kon nomini montajda qo‘shing. O‘zbekcha prompt natijasini sinab ko‘ring; ingliz tilidagi variant bilan solishtirish foydali. Qo‘shimcha tayyor matnlar: [Sora uchun promptlar](/blog/sora-uchun-promptlar/) va [Veo uchun promptlar](/blog/veo-uchun-promptlar/).

## Kredit hisobi: bepul 50 kredit nimaga yetadi

Flow yordam sahifasidagi narxlar (2026-yil dekabr):

| Model va sifat | Davomiylik | Kredit | 50 kreditga |
|---|---|---|---|
| Omni Flash 1.2, 360p | 10 soniya | 10 (1 kredit/soniya) | 5 ta urinish |
| Omni Flash 1.2, 720p | 10 soniya | 30 (3 kredit/soniya) | 1 ta urinish |
| Veo 3.1 Lite, 720p | 4, 6 yoki 8 soniya | 10 (Ultra’dan boshqa hamma uchun) | 5 ta urinish |

Bundan oddiy taktika chiqadi: avval g‘oyani 360p’da sinang, ma’qul bo‘lgan variantni 720p’da qayta yarating.

**Shartli misol.** 30 soniyali reklama uchun 4 ta sahna kerak, har biriga o‘rtacha 3 urinish ketadi: jami 12 generatsiya. Veo Lite’da 12 × 10 = 120 kredit. Kuniga 50 kredit bilan bu 3 kun. Agar xodimning bir soati shartli 40 000 so‘m tursa va kuniga bir soat sarflasa, vaqt xarajati 3 × 40 000 = 120 000 so‘m. Demak, «bepul» video ham pul turadi: uni mobilograf yoki telefonda oddiy suratga olish bilan solishtiring.

Tugmani bosishdan oldin sozlamalardagi amaldagi kredit narxini tekshiring: Google chegaralar istalgan paytda o‘zgarishi mumkinligini yozadi. Muvaffaqiyatsiz generatsiya krediti, yordam sahifasiga ko‘ra, bir soat ichida qaytadi.

## Level Marketing tajribasi: AI klipni reklamaga aylantirishdan oldin

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassisimiz bor, 30 dan ortiq brend bizga ishonadi. Reels’ni 48 soatda tayyorlaymiz, o‘zimizning 3 000 ga yaqin reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxini solishtirganmiz. Video uzunligi va birinchi soniyalar bo‘yicha qoidalarimiz shu tahlildan kelgan.

AI video vositasini tanlayotgan tadbirkorga maslahatimiz tartib haqida. Avval birinchi uch soniyada tomoshabin nimani ko‘rishi va eshitishi kerakligini yozing, keyin vositani oching. Chiroyli, lekin mahsulot ko‘rinmaydigan klip reklamada yordam bermaydi. Bitta g‘oyani ikki variantda chiqaring: biri AI klip, biri telefonda olingan haqiqiy kadr. Qaysi biri arzonroq ariza keltirsa, o‘shani ko‘paytiring.

Ishni ikki kishiga bo‘lish ham foydali: biri sahnani yozadi va generatsiya qiladi, ikkinchisi mahsulotni biladigan odam sifatida natijani tekshiradi. Shakl, rang yoki o‘lcham haqiqiysidan farq qilsa, klip chiroyli bo‘lsa ham chiqarilmaydi, chunki mijoz aynan ko‘rganini kutadi.

Arizani baholash uchun yo‘nalishingizdagi o‘rtacha raqam kerak bo‘ladi. Reklama kabinetlarimiz bo‘yicha lid-forma reklamalarida o‘rtacha lid narxi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| Klinika va tibbiyot | $0,49 |
| Mebel va interyer | $4,39 |

Bu reklama ko‘rsatkichlari, sotuv emas, sizda boshqacha chiqishi mumkin. Yana bir amaliy qoida: ariza kelsa, tez javob bering — biz 30 daqiqa ichida javob berishga intilamiz. Videolaringiz va reklama kabinetingizni ko‘rib chiqishimizni istasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

Sinovni yozib borish uchun oddiy jadval yetadi: sahna, prompt, model, kredit, natija (ishladi yoki yo‘q) va sababi. Bir haftadan keyin qaysi ibora sizning mahsulotingizda barqaror ishlashini ko‘rasiz va kreditni taxminlarga sarflamaysiz. Bu jadval vosita almashsa ham o‘zingizda qoladi.

## Flow, Gemini yoki Kling: qaysi birini tanlash

| Sizning holatingiz | Tanlov |
|---|---|
| Pul to‘lamasdan sinab ko‘rmoqchisiz | Flow’dagi kunlik 50 kredit |
| Google AI obunangiz bor va chat ichida ishlamoqchisiz | [Gemini ilovasi](https://support.google.com/gemini/answer/16126339): **Create video** |
| Bir nechta sahnadan rolik yig‘ish kerak | Flow |
| Google’dan tashqari variant ham kerak | [Kling AI](/blog/kling-ai-biznes-uchun/) |
| Gapiradigan boshlovchi kerak | [HeyGen kirish](/blog/heygen-kirish/) |

Gemini yordam sahifasiga ko‘ra shaxsiy akkauntda video yaratish uchun Google AI tarifi kerak, 18 yoshga to‘lmaganlar foydalana olmaydi. Gemini’da video 3 dan 10 soniyagacha, AI Ultra obunachilarida 15 soniyagacha. Model va narx haqida batafsil: [Veo va Gemini Omni](/blog/veo-biznes-uchun/).

## Ko‘p uchraydigan xatolar

| Xato | Oqibat | Tuzatish |
|---|---|---|
| Promptda 5 ta voqea | Model aralashtirib yuboradi | Bitta klip — bitta harakat |
| Video rejimini tanlamaslik | Rasm chiqadi | Model nomi → **Video** |
| Birinchi urinishdayoq 720p | Kredit bir zumda tugaydi | 360p’da sinov |
| Mahsulot yozuvini AI’ga qoldirish | Harflar buziladi | Matnni montajda qo‘shing |
| Begona odam yuzini yuklash | Huquq va ishonch muammosi | Faqat yozma rozilik bilan |
| Natijani tekshirmasdan e’lon qilish | Noto‘g‘ri shakl yoki rang | Telefonda to‘liq ko‘rib chiqing |

## Cheklovlar va huquqiy ehtiyot

Flow’da yaratilgan hamma natijada ko‘rinmas SynthID belgisi bor. Ko‘rinadigan suv belgisini profil menyusidagi «Visible watermarking» sozlamasi boshqaradi, ayrim davlatlarda u avtomatik qo‘yiladi. Tijorat maqsadida ishlatishdan oldin Google xizmat shartlarini va taqiqlangan foydalanish siyosatini o‘qing: yordam sahifasida Google yaratgan kontentingizga egalik da’vo qilmasligi yozilgan, lekin yuklagan rasm va ovozlar uchun javobgarlik sizda.

AI klipni haqiqiy mijoz fikri, haqiqiy natija yoki «oldin-keyin» surati sifatida ko‘rsatmang. Bu aldash hisoblanadi va ishonchni buzadi.

VPN bilan qo‘llab-quvvatlanmaydigan mintaqani chetlab o‘tishga urinmang: Google bu yordam bermasligini yozgan, «noodatiy faollik» xabari chiqqanda esa VPN va proksini o‘chirishni tavsiya qiladi.

## Savol-javob

### Sora’dan qanday foydalaniladi?

Hozir foydalanib bo‘lmaydi: OpenAI xizmatni yopgan. «Sora ishlayapti» degan sayt va botlarga login yoki pul bermang.

### Sora’da rasmdan qanday video qilinadi?

Sora’da endi qilinmaydi. Google Flow’da **Video → Frames** rejimida suratni boshlang‘ich kadr sifatida yuklang va harakatni yozing.

### Sora’ni bepul ishlatsa bo‘ladimi?

Yo‘q. Bepul muqobillar va ularning chegarasi [Sora bepulmi](/blog/sora-bepul/) sahifasida.

### Videoni yuklab olib reklamaga qo‘ysa bo‘ladimi?

Avval shartlarni va reklama platformasi qoidalarini o‘qing. Klipdagi mahsulot haqiqiy mahsulotga mosligini tekshiring.

## Xulosa

Sora yopilgan, ish tartibi esa qolgan: aniq sahna, arzon sinov, keyin sifatli variant. Bugun bitta mahsulot suratini Flow’da 360p’da jonlantiring va natijani telefonda ko‘ring. Videoni sotuvga bog‘lashda yordam kerak bo‘lsa, Level Marketing’ga [bepul audit uchun yozing](/ariza/).

## Shu mavzuda yana

- [Sora yopildi: biznes uchun o‘rniga nima bor](/blog/sora-biznes-uchun/)
- [Sora uchun promptlar: 18 ta shablon va Sora yopilgani](/blog/sora-uchun-promptlar/)
- [Veo 3.1 endi Gemini Omni: biznes uchun narx va imkoniyat](/blog/veo-biznes-uchun/)
