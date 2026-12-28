---
title: Kling AI qanday ishlatiladi: qadamlar va tayyor misol
description: Kling AI qanday ishlatiladi: kling.ai’da rasmdan va matndan video, rejim va sozlamalar jadvali, to‘ldirilgan prompt, kredit hisobi so‘mda va xatolar.
date: 2026-12-24
slug: kling-ai-qanday-ishlatiladi
type: article
cohort: quality
tags: Kling AI, AI video, rasmdan video, prompt, reklama videosi
key: kling-ai-qanday-ishlatiladi
rubric: biznes
---

Kling AI qanday ishlatiladi: [kling.ai](https://kling.ai) saytida yoki rasmiy ilovada akkauntga kiring, video yaratish bo‘limida model tanlang, rasm yuklang yoki sahnani matn bilan yozing, davomiylik va sifatni belgilang, kredit narxini tekshirib **Generate** tugmasini bosing. Tayyor klipni ko‘rib chiqing va yuklab oling.

Biz Kling emasmiz: bu mustaqil qo‘llanma, login, kod yoki to‘lov so‘ramaymiz. Ma’lumotlar 2026-yil dekabr holatiga; Kling interfeysini tez-tez yangilaydi, sizdagi tugma nomlari va imkoniyatlar boshqacha bo‘lishi mumkin.

## Kling AI’dan foydalanish: 6 qadam

1. **Kiring.** [kling.ai](https://kling.ai) manzilini o‘zingiz yozing. Akkaunt ochish va kirish usullari alohida sahifada: [Kling AI kirish](/blog/kling-ai-kirish/). Telefonda qulayroq bo‘lsa, [rasmiy ilovani yuklab oling](/blog/kling-ai-yuklab-olish/).
2. **Video yaratish bo‘limini oching** (saytda Video Generation). Rasm yaratish, harakatni ko‘chirish (Motion Control) va boshqa vositalar alohida bo‘limlarda turadi.
3. **Model tanlang.** Kling 4.0 va Video 3.0 oilasi bor. Qaysilari sizga ochiqligi reja va akkauntga bog‘liq.
4. **Materialni bering.** Mahsulot yoki odam suratini yuklang yoki faqat matn yozing. Matnda nima bo‘layotgani, kamera qanday yurgani va nima o‘zgarmasligi aytilsin.
5. **Sozlang:** davomiylik, sifat, kadr nisbati, ovoz. Tugmani bosishdan oldin ekrandagi kredit narxini o‘qing.
6. **Generate’ni bosing, natijani oxirigacha ko‘ring** va ma’qul bo‘lsa Download bilan saqlang. Bo‘lmasa, promptda bitta narsani o‘zgartirib qayta urining.

Kling’ning [rasmdan video sahifasida](https://kling.ai/feature/image-to-video) aynan shu uch bosqich ko‘rsatilgan: surat yuklash, harakatni tasvirlash, yaratib yuklab olish.

## Qaysi rejimni tanlash kerak

Rejimni noto‘g‘ri tanlash kreditni bekorga sarflaydi. Avval natijada nima o‘zgarmasligi kerakligini o‘ylang.

| Vazifa | Rejim | Nima berasiz | Qachon mos |
|---|---|---|---|
| G‘oyani tez ko‘rish | matndan video | faqat matn | storyboard, fon sahnasi |
| Mahsulot o‘zgarmasin | rasmdan video (Start Frame) | 1 ta surat + harakat | do‘kon tovari, taom, mebel |
| Aniq boshlanish va tugash | Start va End Frame | 2 ta surat + o‘tish tavsifi | «oldin va keyin», qadoq ochilishi |
| Bitta personaj yoki buyum bir necha klipda | Elements yoki Omni Reference | bir necha rasm yoki video | seriyali reklama, maskot |
| Bir klipda bir necha kadr | Multi-Shot | har kadr matni va davomiyligi | qisqa ssenariy |
| Harakatni namunadan ko‘chirish | Motion Control | rasm + namuna video | raqs, qo‘l harakati |

Bitta cheklovni bilib qo‘ying: [Kling’ning API hujjatiga](https://kling.ai/document-api/api/video/3-0-omni/image-to-video) ko‘ra birinchi kadrsiz faqat oxirgi kadr berib video yaratib bo‘lmaydi.

## Sozlamalar: davomiylik, sifat, nisbat, ovoz

- **Davomiylik.** [Kling ma’lumotiga ko‘ra](https://kling.ai/feature/image-to-video) Kling 4.0 3 soniyadan 30 soniyagacha, Video 3.0 esa 15 soniyagacha klip yasaydi. Sinovni 5 soniyadan boshlang.
- **Sifat.** 720p sinov uchun, 1080p va undan yuqorisi yakuniy variant uchun. Yuqori sifat pullik reja talab qilishi mumkin.
- **Kadr nisbati.** Reels va Stories uchun 9:16, post uchun 1:1, YouTube uchun 16:9.
- **Ovoz.** Native Audio yoqilsa, ovoz video bilan birga yaratiladi va kredit ko‘proq ketadi. Narx, chegirma va o‘zbekcha matnni ovozga ishonmang: ularni montajda qo‘shing.

Rasmga talab (Omni 3.0 yo‘riqnomasi bo‘yicha): JPG yoki PNG, har tomoni kamida 300 piksel, hajmi 10 MB gacha, video bermasangiz 7 tagacha rasm. Bu haqida batafsil: [rasmiy yo‘riqnoma](https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide).

## Kling AI bilan ishlash: to‘ldirilgan misol

Shartli misol. Toshkentdagi do‘kon termos sotadi, 5 soniyalik vertikal klip kerak.

**Tayyorgarlik.** Termos oq stolda, yon tomondan yorug‘lik bilan suratga olinadi. Qo‘l, narx yorlig‘i va boshqa buyum kadrda yo‘q.

**Sozlama.** Rasmdan video, 5 soniya, 9:16, 720p, ovozsiz.

**Prompt (nusxa oling va moslang):**

> The black thermos from the image stands on a wooden table by a window. Thin steam rises from the open cup next to it. The camera slowly pushes in, warm morning light. Keep the thermos shape, color and logo unchanged. No text, no people, no extra objects.

O‘zbekcha ma’nosi: rasmdagi qora termos deraza yonidagi stolda turibdi, yonidagi ochiq piyoladan bug‘ ko‘tariladi, kamera sekin yaqinlashadi, termos shakli, rangi va logotipi o‘zgarmaydi.

**Tekshiruv ro‘yxati (klipni ko‘rgach):**

- termos qopqog‘i va tugmalari suratdagidek;
- logotip harflari buzilmagan;
- kadrga ortiqcha buyum qo‘shilmagan;
- harakat birinchi soniyada boshlanadi;
- kadr chetlarida interfeys yopadigan muhim narsa yo‘q.

Bittasi bajarilmasa, klipni reklamaga qo‘ymang. Ko‘proq namuna kerak bo‘lsa, [Kling uchun 20 ta prompt](/blog/kling-uchun-promptlar/) tayyor.

## Level Marketing tajribasi: generatordan oldin qaror, keyin sinov

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Reels’ni 48 soatda tayyorlaymiz, o‘zimizning taxminan 3 000 ta reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxini solishtirganmiz. Shundan kelib chiqqan hook va video uzunligi qoidalarimiz AI klipga ham bir xil tegishli.

Ish tartibi bo‘yicha maslahatimiz uchta savoldan boshlanadi. Birinchisi: klip nimani isbotlashi kerak — mahsulot ko‘rinishinimi, hajminimi yoki ishlatilishinimi? Javob bo‘lmasa, rejim tanlanmaydi. Ikkinchisi: birinchi 2 soniyada ko‘rinadigan narsa taklif bilan bog‘liqmi? Chiroyli tuman yoki aylanma harakat o‘zi savol tug‘dirmaydi. Uchinchisi: klipdan keyin odam nima qiladi — lid shakli, qo‘ng‘iroq yoki profil?

Kredit sarfini lid narxi bilan yonma-yon ko‘rish foydali. Meta lid-forma reklamalarimiz bo‘yicha o‘rtacha: tibbiyot va klinikalarda $0,49, ta’limda $1,59, tayyor mebel va matraslarda taxminan $0,2–3. Bular reklama raqamlari, sotuv emas. Amaliy qoida: bitta yaroqli klip uchun ketgan pul bir necha lid narxidan oshib ketsa, AI o‘rniga telefonda 15 daqiqada haqiqiy mahsulotni suratga oling.

Sinovda bir vaqtda bitta o‘zgaruvchini taqqoslang: bir xil taklif, bir xil auditoriya, faqat video boshlanishi boshqa. Aks holda qaysi qism ishlaganini bilmaysiz. Organik videoda nima berishini [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/) maqolasida ko‘rasiz. Reklama videolaringizni birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Kling AI qancha kredit sarflaydi: so‘mda hisob

Aniq narx tugmani bosishdan oldin ekranda ko‘rsatiladi. Rejalashtirish uchun Kling Video 3.0 Omni [yo‘riqnomasidagi](https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide) soniyalik tariflardan foydalandik (kirishga video bermasdan). Boshqa model, jumladan Kling 4.0, boshqacha hisoblanishi mumkin.

| Klip | Kredit/soniya | Jami kredit | Dollarda | So‘mda (taxminan) |
|---|---|---|---|---|
| 5 soniya, 720p, ovozsiz | 6 | 30 | $0,45 | 5 500 |
| 5 soniya, 1080p, ovozsiz | 8 | 40 | $0,61 | 7 300 |
| 10 soniya, 720p, ovoz bilan | 9 | 90 | $1,36 | 16 500 |
| 10 soniya, 1080p, ovoz bilan | 12 | 120 | $1,82 | 21 900 |

Hisob asosi: Standard rejasi oyiga $10 uchun 660 kredit (ro‘yxat narxi), 1 dollar = 12 064,88 so‘m (Markaziy bankning 2026-yil 24-dekabr kursi). Soliq va karta konvertatsiyasi hisobga olinmagan.

Eng muhimi yaroqlilik ulushi. Shartli ravishda har 3 urinishdan 1 tasi chiqsa, 720p’dagi bitta tayyor 5 soniyalik klip 90 kredit, taxminan 16 500 so‘m bo‘ladi. Standard’ning 660 krediti shunday 7 ta yaroqli klipga yetadi. Shuning uchun g‘oyani 720p’da sinang, 1080p’ga faqat tanlangan variantni chiqaring. Tariflar va obuna tafsiloti: [Kling AI narxlari va kreditlari](/blog/kling-ai-biznes-uchun/). Bepul rejada nima bor-yo‘qligi: [Kling AI bepul](/blog/kling-ai-bepul/).

## Natija yomon chiqsa: sabab va tuzatish

| Muammo | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Mahsulot shakli o‘zgardi | harakat juda murakkab | matndan emas, suratdan boshlang; bitta sekin harakat |
| Yozuv va logotip buzildi | model harflarni rasm kabi chizadi | logotipni montajda ustiga qo‘ying |
| Kamera kutilmagan tomonga ketdi | promptda kamera aytilmagan | «slow push-in» yoki «static camera» deb yozing |
| Kadrda ortiqcha narsalar | sahna juda ochiq tasvirlangan | «no extra objects» qo‘shing |
| Klip juda «silliq» va sun’iy | studiya uslubi haddan oshgan | oddiy yorug‘lik va haqiqiy fon yozing |
| Generatsiya uzoq turibdi | navbat | kuting, bir so‘rovni ketma-ket yubormang |

Har urinishda faqat bitta narsani o‘zgartiring va yaxshi chiqqan prompt, surat hamda sozlamani bitta jadvalga yozib boring.

## Huquq va maxfiylik: reklamadan oldin o‘qing

[Kling foydalanish shartlari](https://kling.ai/docs/user-policy) reklama beruvchiga muhim to‘rt narsani aytadi:

- yuklagan surat, video va ovozga huquqingiz yoki egasining ruxsati bo‘lishi shart;
- yozma ruxsatsiz natijani tijoriy maqsadda ishlatib bo‘lmaydi; rasmiy tarif jadvalida tijoriy foydalanish Standard va undan yuqori rejalarda ko‘rsatilgan;
- Kling ruxsatisiz natijani tarqatganda uni «Kling AI» belgisi yoki yozuvi bilan belgilash talab qilinadi, shuning uchun reklamaga chiqarishdan oldin o‘z rejangizda suv belgisisiz yuklash va belgilash shartini tekshiring;
- yuklagan va yaratgan kontentingizdan Kling platformani rivojlantirish va targ‘ib qilish uchun foydalanish huquqiga ega, shuning uchun maxfiy narsa yuklamang.

Xizmatdan 13 yoshdan kichiklar foydalana olmaydi. Mijoz yuzi, hujjat yoki shartnoma suratini yuklamaslik haqida: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/). AI klipni haqiqiy tasvir deb ko‘rsatmang.

## O‘zbekistonda nimani oldindan tekshirish kerak

Rasmiy sahifalarda O‘zbekiston bo‘yicha alohida va’da yoki to‘lov kartalari ro‘yxatini topmadik. Shuning uchun xizmat ochilishini bepul rejada sinang, to‘lashdan oldin esa to‘lov oynasidagi usulni va yakuniy summani ko‘ring. Cheklovni VPN yoki begona akkaunt bilan chetlab o‘tishni maslahat bermaymiz. So‘rovni inglizcha yozish ko‘pincha qulayroq, lekin o‘zbekchada ham sinab ko‘rishingiz mumkin.

## Savol-javob

### Kling AI’dan bepul foydalansa bo‘ladimi?

Mos akkauntlar ayrim generatsiyalar uchun bepul kreditdan foydalanishi mumkin, qoldiq akkauntda ko‘rinadi. Bepul rejada tijoriy foydalanish ko‘rsatilmagan.

### Kling AI’da video necha soniya bo‘ladi?

Kling 4.0 bilan 30 soniyagacha, Video 3.0 bilan 15 soniyagacha. Qaysi davomiylik ochiqligi rejangizga bog‘liq.

### Kling AI telefonda ishlaydimi?

Ha, Android va iPhone uchun rasmiy ilova bor. Ishlab chiqaruvchi nomini tekshiring va fayllarni faqat do‘kondan o‘rnating.

### Kling AI’ni qanday to‘lash mumkin?

To‘lov sayt yoki do‘kon ichidagi obuna orqali. O‘zbekiston kartalari qabul qilinishini rasmiy manbada tasdiqlay olmadik; to‘lov oynasida tekshiring.

## Xulosa

Kling’da natija promptdan oldin boshlanadi: aniq surat, to‘g‘ri rejim va bitta harakat. 5 soniyalik 720p sinovlar bilan boshlang, kredit narxini har safar ko‘ring va klipni mahsulot bilan solishtiring. Video reklama arizaga aylanishini tekshirmoqchi bo‘lsangiz, Level Marketing’dan bepul audit so‘rang.

## Shu mavzuda yana

- [Kling uchun promptlar: formula va 20 ta tayyor prompt](/blog/kling-uchun-promptlar/)
- [Kling AI: narxlar, kreditlar va biznes uchun video](/blog/kling-ai-biznes-uchun/)
- [Sun’iy intellekt orqali video yasash: 6 qadamli yo‘riqnoma](/blog/suniy-intellekt-orqali-video-yasash/)
