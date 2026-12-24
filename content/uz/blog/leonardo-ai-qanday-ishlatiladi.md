---
title: Leonardo AI qanday ishlatiladi: qadamlar, prompt va namuna
description: Leonardo AI qanday ishlatiladi: ro‘yxatdan o‘tish, birinchi rasm, sozlamalar, tahrirlash va video. Mahsulot rasmi uchun tayyor prompt shabloni va so‘mdagi hisob.
date: 2026-12-24
slug: leonardo-ai-qanday-ishlatiladi
type: article
tags: Leonardo AI, AI rasm, prompt, mahsulot rasmi, neyrotarmoq
key: leonardo-ai-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Leonardo AI’dan foydalanish uchun [app.leonardo.ai](https://app.leonardo.ai) saytiga yoki «Leonardo.Ai» ilovasiga kiring, hisob oching, so‘rov maydoniga inglizcha tavsif (prompt) yozing va **Generate** tugmasini bosing. Rasm chiqqach, uni kattalashtirish, tahrirlash, videoga aylantirish yoki yuklab olish mumkin. Bepul rejada kuniga 150 token beriladi.

Bu mustaqil qo‘llanma, Leonardo.Ai sahifasi emas. Tugma nomlari va menyu 2026-yil dekabr holatiga [rasmiy yordam markazi](https://intercom.help/leonardo-ai/en/) bo‘yicha yozilgan; ekraningizda biroz farq qilishi mumkin.

## Leonardo AI qanday ishlatiladi: vazifaga qarab yo‘l

| Sizga kerak | Qayerdan boshlanadi | Nimaga e’tibor berish |
|---|---|---|
| Matndan rasm | bosh sahifadagi prompt maydoni | model va o‘lcham |
| Mahsulotni yangi fonga qo‘yish | namuna rasm yuklash | shakl va yozuv o‘zgarmaganini tekshirish |
| Tayyor rasmdagi bitta detalni tuzatish | rasm ustidagi **Edit** | o‘zgarishni bitta gap bilan yozish |
| Ortiqcha narsani o‘chirish | Canvas Editor | niqob yoki o‘chirgich |
| Qisqa video | **Video** bo‘limi | token sarfi yuqori |
| Kattaroq sifat | **Upscale** | faqat tanlangan variantga |

## Ro‘yxatdan o‘tish va kirish

1. app.leonardo.ai manzilini oching yoki ilovani o‘rnating. O‘rnatish qadamlari [Leonardo AI yuklab olish](/blog/leonardo-ai-yuklab-olish/) sahifasida.
2. Hisob oching: [rasmiy savol-javobda](https://intercom.help/leonardo-ai/en/articles/7051613-frequently-asked-questions) tashqi hisob (SSO) yoki elektron pochta bilan ro‘yxatdan o‘tish aytilgan, Google tavsiya qilinadi.
3. Foydalanuvchi nomini tanlang: 4–15 belgi, pastki chiziqdan boshqa maxsus belgi va bo‘sh joysiz.
4. Keyingi safar aynan o‘sha usul bilan kiring. Google bilan ochgan bo‘lsangiz, «parolni unutdim» xati kelmaydi.

Interfeys ingliz tilida. Tilni almashtirish haqida alohida yozdik: [Leonardo AI tilini o‘zgartirish](/blog/leonardo-ai-tilini-ozgartirish/).

## Birinchi rasm: olti qadam

1. Bosh sahifada prompt maydoni ostidagi **Image** ni tanlang yoki chap paneldan rasm yaratish bo‘limini oching.
2. **Models** menyusidan modelni tanlang. Bepul kunlik tokenlar bilan Auto Image ishlatiladi; boshqa modellar uchun pullik token kerak.
3. **Generation mode**: g‘oya qidirishda Fast, yakuniy variantda Ultra. Fast arzonroq.
4. **Image Dimensions**: post uchun kvadrat yoki 4:5 ga yaqin, Stories uchun tik format.
5. **Number of images**: sinovda bitta yoki ikkita yetadi.
6. **Private Mode** yoqilganini tekshiring, prompt yozing va **Generate** ni bosing. Token narxi tugmaning o‘zida ko‘rinadi.

Tayyor rasm yaratish lentasida va Library’da saqlanadi. Loyiha bo‘yicha ajratish uchun **Add to Collection** bor.

## Prompt qanday yoziladi

Leonardo’ning [prompt qo‘llanmasi](https://intercom.help/leonardo-ai/en/articles/8942657-how-to-write-great-text-to-image-prompts) yaxshi so‘rovning besh qismini ko‘rsatadi: mavzu, vosita (foto, chizma), uslub, kompozitsiya, rang va yorug‘lik. Nusxa olib to‘ldiring:

```
[mahsulot va uning rangi, materiali], [vosita: product photo],
[uslub: minimal, natural], [kompozitsiya: markazda, o‘ngda bo‘sh joy],
[yorug‘lik: soft morning light], no text, no extra logos
```

Qisqa fikringiz bo‘lsa, prompt maydoni yonidagi zar belgisi uni boyitib berishi mumkin (**Improve Prompt**). Natijani o‘qib chiqing: u siz so‘ramagan detallarni qo‘shadi.

## To‘ldirilgan namuna: asal do‘koni (shartli misol)

Vaziyat: kichik do‘kon 500 grammlik asal sotadi, Instagram uchun uchta rasm kerak.

| Urinish | Prompt (qisqartirilgan) | Nima tekshiriladi |
|---|---|---|
| 1. Katalog | product photo of a glass honey jar, plain warm beige background, soft shadow, centered, no text | banka shakli |
| 2. Hayotiy sahna | same honey jar on a wooden breakfast table, fresh bread, morning window light, empty space at top, no text | yozuv uchun joy |
| 3. Mavsumiy | same jar with a cup of hot tea, knitted cloth, cozy winter evening, warm light, no people, no text | rang haqiqiyga yaqinmi |

Haqiqiy bankangiz aynan ko‘rinishi kerak bo‘lsa, matn bilan cheklanmang: mahsulotni telefonda oddiy fonda suratga olib, namuna rasm sifatida yuklang va «keep the jar and label unchanged» deb qo‘shing. Narx, chegirma va o‘zbekcha yozuvni rasmga Canva yoki boshqa muharrirda qo‘ying: shunda o‘ va g‘ harflari buzilmaydi.

## Namuna rasm bilan ishlash (Image Guidance)

[Rasmiy qo‘llanmaga](https://intercom.help/leonardo-ai/en/articles/8497988-image-guidance) ko‘ra, yangi modellarda 6 tagacha rasm yuklab, ular qanday birlashishini oddiy gap bilan yozish mumkin (modelga bog‘liq).

1. Prompt maydoni chapidagi rasm belgisini bosing.
2. Namuna sifatida rasm yuklang.
3. Har bir rasmning vazifasini yozing: «product from image 1, background style from image 2».
4. **Generate** ni bosing va mahsulotni asl surat bilan yonma-yon solishtiring.

Boshqa odamning surati yoki begona brend materialini ruxsatsiz yuklamang. Yuklangan rasmlarni media oynasidan o‘chirish mumkin.

## Tahrirlash va video

**Edit.** Rasm ustiga olib borib tahrirlashni oching va o‘zgarishni yozing: «make the background light green», «remove the spoon». Bitta urinishda bitta o‘zgarish so‘rang, aks holda yaxshi qismlar ham almashadi.

**Canvas Editor.** Aniq joyni niqoblab qayta yaratish, o‘chirish yoki rasm chetini kengaytirish uchun ([qo‘llanma](https://intercom.help/leonardo-ai/en/articles/8093145-how-to-use-canvas-editor-tool)).

**Video.** **Video** bo‘limida matndan yoki tayyor rasmdan klip yasaladi; ayrim modellar boshlang‘ich va yakuniy kadrni qabul qiladi ([video qo‘llanmasi](https://intercom.help/leonardo-ai/en/articles/11027827-generating-video-on-leonardo-ai)). Ayrim modellar faqat pullik token bilan ishlaydi. Avval rasmni ma’qullab, keyin videoga o‘ting.

## Level Marketing tajribasi: rasmni emas, taklifni sinang

Biz Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz: 30 dan ortiq brend, 50 dan ortiq loyiha, Meta reklama kabinetlarida $600 000 dan ortiq byudjet. O‘z reklama videolarimizdan taxminan 3 000 tasini matnga o‘tkazib, hook rate, hold rate va lid narxini solishtirganmiz. Shu tajriba asosida AI rasm ishlatayotgan tadbirkorga maslahatimiz bitta: ichki yoqtirishga emas, raqamga qarang.

Reklama kabinetlarimiz bo‘yicha lid-forma arizasining o‘rtacha narxi nishaga qarab keskin farq qiladi:

| Nisha | O‘rtacha ariza narxi |
|---|---|
| Elektronika va asbob do‘konlari | $0,39 |
| Ta’lim | $1,59 |
| Mebel va interyer | $4,39 |

Bu reklama raqamlari, sotuv emas. Amaliy xulosa: ariza qimmat bo‘lgan nishada har bir zaif kreativ sezilarli pul yo‘qotadi, shuning uchun bir nechta variantni kichik byudjetda solishtirib, keyin kattasini yoqing. Sinovda bitta narsani o‘zgartiring, masalan faqat fonni, matn va narx o‘sha-o‘sha qolsin. Aks holda nima ishlaganini bilmaysiz. Ariza tushgach, tez javob ham muhim: biz 30 daqiqa ichida javob berishga intilamiz.

Biz ishlaydigan tartibni to‘liq ko‘chirish shart emas, lekin mantig‘i sodda: avval mijozga nima taklif qilayotganingizni bir gapda yozing, keyin shu gapga mos sahna o‘ylang va shundan keyingina prompt yozing. Masalan, «bugun buyurtma bersangiz, ertaga yetkazamiz» taklifi bo‘lsa, rasm chiroyli manzara emas, qadoqlangan mahsulot va yozuv uchun toza joy bo‘lishi kerak. Har bir variant yoniga prompt, sana va reklama natijasini yozib boring. Bir oydan keyin o‘z do‘koningizda qaysi sahna ariza keltirishini taxmin bilan emas, jadvaldan bilasiz.

Vizual va reklama natijasini birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Token va pul: so‘mda hisob

[Tokenlar bo‘yicha rasmiy sahifaga](https://intercom.help/leonardo-ai/en/articles/9044700-tokens-faq) ko‘ra, bepul rejada kuniga 150 token bor va ishlatilmagani keyingi kunga o‘tmaydi. Har bir harakat narxi model va sozlamaga bog‘liq.

Shartli misol: bitta urinish 25 token olsin. Bir kunda 6 ta urinish chiqadi. Uchta tayyor post uchun har biriga 4 urinish kerak bo‘lsa, 12 urinish, ya’ni 300 token, ikki kunlik bepul limit.

O‘zbekiston [App Store’sida](https://apps.apple.com/uz/app/leonardo-ai-image-generator/id1662773014) Essential obunasi oyiga $17,99 (2026-yil dekabr). 23-dekabr kursi 1 $ = 12 058 so‘m bo‘yicha taxminan 217 000 so‘m. Oyiga 30 ta tayyor rasm qilsangiz, bittasiga taxminan 7 200 so‘m to‘g‘ri keladi; 100 ta qilsangiz, 2 200 so‘m atrofida. Saytdagi narx do‘kondagidan farq qilishi mumkin.

To‘lov: rasmiy savol-javobda PayPal qabul qilinishi aytilgan. O‘zingizdagi karta o‘tishini oldindan kafolatlay olmaymiz. Chegaralarni aylanib o‘tish uchun begona hisob sotib olmang. Batafsil: [Leonardo AI bepulmi](/blog/leonardo-ai-bepul/) va [tariflar maqolasi](/blog/leonardo-ai-biznes-uchun/).

## Huquq va maxfiylik

[Tijoriy foydalanish sahifasiga](https://intercom.help/leonardo-ai/en/articles/8044018-can-i-use-the-images-i-create-commercially) ko‘ra, rasmlardan barcha rejalarda, shu jumladan bepulida ham tijoratda foydalanish mumkin. Faqat bepul token bilan yaratilgan rasm egasi Leonardo.Ai, sizga eksklyuziv bo‘lmagan litsenziya beriladi; pullik yaratilgani sizniki. O‘xshash natija boshqa foydalanuvchida ham chiqishi mumkin.

Ochiq rasmlarni boshqalar ko‘radi va kompaniya ularni modellarni o‘qitishda ishlatishi mumkin. Mijoz mahsuloti yoki hali e’lon qilinmagan kolleksiya bilan ishlaganda Private Mode yoqilgan bo‘lsin. Ma’lumot xavfsizligi bo‘yicha: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Ko‘p uchraydigan xatolar

| Xato | Oqibati | To‘g‘risi |
|---|---|---|
| Promptni uzun hikoya qilib yozish | asosiy narsa yo‘qoladi | besh qismli tuzilma |
| Birdaniga 4 variant va Ultra rejim | token tez tugaydi | Fast’da sinab, tanlanganini yaxshilash |
| Yozuvni AI’ga chizdirish | harflar buziladi | matnni muharrirda qo‘yish |
| Mahsulot o‘zgarganini sezmaslik | mijoz norozi | asl surat bilan solishtirish |
| Private Mode o‘chiq qolishi | ish ochiq lentada | har safar tekshirish |

Cheklovlar: qo‘l, mayda yozuv va logotip xato chiqishi mumkin; interfeys va yordam xizmati ingliz tilida. Sizga faqat katalog surati kerak bo‘lsa, [AI bilan mahsulot fotosi](/blog/ai-mahsulot-fotosi/) maqolasidagi yondashuv bilan solishtiring.

## Reklamaga qo‘yishdan oldingi tekshiruv

Rasmni to‘liq o‘lchamda oching va quyidagilarni birma-bir ko‘ring:

- qadoqdagi nom, hajm va ranglar asl mahsulot bilan bir xilmi;
- rasmda siz sotmaydigan narsa (qo‘shimcha idish, sovg‘a) paydo bo‘lib qolmaganmi, bo‘lsa mijoz uni to‘plamga kiradi deb o‘ylashi mumkin;
- odam tasvirida barmoqlar va yuz tabiiymi;
- matn uchun joy telefon ekranida ham yetarlimi;
- fayl nomida mahsulot, sana va variant raqami bormi.

Bittasiga «yo‘q» chiqsa, qayta generatsiya qilishdan oldin Edit bilan faqat o‘sha joyni tuzating.

## Savol-javob

### Leonardo AI’dan bepul qanday foydalaniladi?

Hisob oching va kunlik 150 token doirasida Auto Image bilan yarating. Token tugasa, yangilanishni kuting.

### O‘zbekcha prompt yozsa bo‘ladimi?

Yozib ko‘rish mumkin, ammo Leonardo imkoniyatlari ingliz tiliga moslanganini aytadi. Aniq natija uchun inglizcha yozing.

### Telefonda ishlaydimi?

Ha, Android va iPhone uchun rasmiy ilova bor; menyular joylashuvi saytdagidan farq qilishi mumkin.

### Yaratilgan rasmni qanday o‘chiraman?

Rasm ustidagi uch nuqtadan **Delete Image** ni tanlang. Bir nechtasini birdan o‘chirish pullik obunachilarga ochiq.

## Xulosa

Boshlash uchun bitta mahsulot, uchta prompt va bir kunlik bepul token yetadi. Natija asl mahsulotga mos va reklamada ishlasa, pullik rejani o‘ylang. Reklamangiz ariza keltirayotganini tekshirmoqchi bo‘lsangiz, Level Marketing’ning [bepul auditiga yoziling](/ariza/).

## Shu mavzuda yana

- [Leonardo AI bepulmi: kunlik token, huquqlar va chegaralar](/blog/leonardo-ai-bepul/)
- [Leonardo AI: tokenlar, tariflar va mahsulot rasmi uchun prompt](/blog/leonardo-ai-biznes-uchun/)
- [Ideogram qanday ishlatiladi: qadamlar, prompt va namuna](/blog/ideogram-qanday-ishlatiladi/)
