---
title: Wan AI nima: Alibaba video modeli, narx va 3 ta biznes ish
description: Wan AI nima, wan.video va API narxi, ochiq vaznlar litsenziyasi, Kling va Veo bilan farqi hamda reklama uchun 3 ta tayyor prompt va klip byudjeti hisobi.
date: 2026-12-11
updated: 2026-12-25
slug: wan-ai-biznes-uchun
type: article
tags: wan ai, ai video, alibaba, video generator, reklama videosi
key: wan-ai-biznes-uchun
rubric: video
---

Wan AI — bu Alibaba kompaniyasi yaratgan video generatsiya modellari oilasi: matn yoki rasmdan bir necha soniyalik klip yasaydi. Wan’ni rasmiy saytda, pullik API orqali yoki (2.1 va 2.2 versiyalari) o‘z kompyuteringizda ochiq vaznlar bilan ishlatish mumkin. Quyida narx, litsenziya, cheklovlar va reklama uchun tayyor promptlar bor. Ma’lumotlar 2026-yil dekabr holatiga.

## Wan AI video nima va kim yaratgan

Wan — Alibaba’ning video modeli. Ismi «Wan» (Tongyi Wanxiang) nomidan olingan, rasmiy sayti wan.video. Model oilasi bir nechta versiyadan iborat: 2.1 va 2.2 versiyalari ochiq vaznlar bilan chiqqan, keyingi versiyalar (2.5, 2.6, 2.7, 3.0) haqida bizga ishonchli ma’lumot shuni ko‘rsatadiki, ular asosan xizmat sifatida, ya’ni sayt va API orqali beriladi. Eng yangisi — [Wan3.0](https://www.alibabacloud.com/blog/alibaba-unveils-wan3-0-with-twice-as-long-video-outputs-from-a-richer-variety-of-inputs_603439), 2026-yil avgustda chiqdi: bitta klip 30 soniyagacha, kirishga matn, rasm, audio va videodan tashqari PDF, taqdimot va veb-sahifa ham beriladi.

Muhim nuqta: «Wan AI video generator» deb qidirsangiz, ko‘plab uchinchi tomon saytlari chiqadi. Ularning ko‘pi Wan’ni qayta sotadi, o‘z kreditlari va o‘z narxi bilan. Bu qonuniy bo‘lishi mumkin, lekin rasmiy xizmat emas. To‘lov kartangizni kiritishdan oldin domen kimniki ekanini tekshiring.

Wan nimaga qodir (rasmiy GitHub sahifasiga ko‘ra, [Wan2.2 repozitoriyasi](https://github.com/Wan-Video/Wan2.2)):

- matndan video (text-to-video);
- rasmdan video (image-to-video) — mahsulot suratini jonlantirish;
- audio asosida video (speech-to-video) va personaj animatsiyasi (Animate) — bular alohida modellar;
- 480P va 720P chiqish, 5B modelda 24 kadr/s.

## Wan AI free: bepul variant bormi

Bepul ishlatishning ikki yo‘li bor, ikkalasi ham shartli. Birinchisi — wan.video saytida kunlik yoki boshlang‘ich kreditlar. Bunday bonuslar tez-tez o‘zgaradi, shuning uchun aniq raqam yozmaymiz: saytga kirib ro‘yxatdan o‘tgach, hisobingizdagi kreditlarni o‘zingiz ko‘ring. Ikkinchisi — Wan 2.1/2.2 vaznlarini o‘z kompyuteringizda ishga tushirish: model bepul, lekin kuchli videokarta kerak.

Bepul variantlarning tartibi:

1. **Rasmiy sayt kreditlari** — sinash uchun yetarli, ishlab chiqarish uchun odatda yetmaydi.
2. **Hugging Face Spaces** — jamoa ishga tushirgan demolar; navbat uzun, sifat kafolatlanmagan, maxfiy materialni yuklamang.
3. **Lokal ishga tushirish** — [ComfyUI](https://docs.comfy.org/tutorials/video/wan/wan2_2) orqali. Rasmiy README’ga ko‘ra, 5B model RTX 4090 kabi oddiy iste’molchi kartasida ham ishlaydi. Katta 14B modellar ko‘proq xotira talab qiladi.

Qaysi yo‘l bo‘lmasin, «bepul» degani vaqtingiz bepul degani emas: bitta yaxshi klipga odatda bir necha urinish ketadi.

## Wan AI apk download va ilova: ehtiyot bo‘ling

«Wan AI apk download» deb qidirganlar ko‘p. Haqiqat shu: Wan asosan brauzerda ishlaydi. Rasmiy ilovalar bor-yo‘qligini faqat wan.video saytidagi havolalar orqali tekshiring. Noma’lum saytdan .apk fayl yuklash telefoningizga zararli dastur tushirishi, Instagram va bank ilovalaringizdagi ma’lumotlarni o‘g‘irlatishi mumkin. Biznes akkauntlaringiz uchun bu jiddiy xavf. Qoida: faqat do‘kon (Google Play, App Store) yoki rasmiy sayt havolasi.

## Wan AI narxi: API va kreditlar

Alibaba Cloud Model Studio video uchun soniya bo‘yicha haq oladi. [Rasmiy narxlar sahifasida](https://www.alibabacloud.com/help/en/model-studio/model-pricing) wan3.0-video xalqaro tarifi (Singapur): 480p da soniyasiga $0,05, 720p da $0,10, 1080p da $0,20; qimmatroq wan3.0-video-prime varianti ham bor. Wan3.0 da siz yuklagan video soniyalari ham hisobga qo‘shiladi. Yangi foydalanuvchiga Singapur hududida 30 soniyalik bepul kvota ko‘rsatilgan. Tarif tez o‘zgaradi, to‘lashdan oldin sahifani qayta oching. Qayta sotuvchilarda narx boshqa: kreditlar paketi bilan, ba’zan arzonroq, ba’zan qimmatroq.

### Klip byudjetini qanday hisoblash kerak (shartli misol)

Reklama videosi uchun bitta ishlatiladigan klip uchun emas, urinishlar uchun to‘laysiz. Formula:

**Foydali klip narxi = soniya narxi × klip uzunligi × urinishlar soni**

Shartli misol: soniyasiga $0,10, klip 5 soniya, har bir foydali klipga o‘rtacha 4 urinish ketadi.

| Ko‘rsatkich | Qiymat |
|---|---|
| Bitta urinish | 5 s × $0,10 = $0,50 |
| 4 urinish = 1 foydali klip | $2,00 |
| 8 ta klipli reklama roligi | $16 |
| Shartli kurs 1 $ = 12 500 so‘m | ≈ 200 000 so‘m |

Mahsulotingiz uchun 200 000 so‘mga 8 ta klip: video suratga olish studiyasiga qaraganda arzon, lekin «tayyor video» emas, faqat xom material. Montaj, ovoz, matn va logotip baribir kerak. Urinishlar sonini kamaytirishning eng ishonchli yo‘li — yaxshi boshlang‘ich rasm va qisqa, aniq prompt.

## Wan AI litsenziya: reklamada ishlatish mumkinmi

Bu savol ko‘pincha unutiladi. Rasmiy GitHub’da Wan 2.2 [Apache 2.0 litsenziyasi](https://github.com/Wan-Video/Wan2.2/blob/main/LICENSE.txt) bilan tarqatilgan: vaznlarni yuklab, ishlatishga, jumladan tijoriy maqsadda ham, ruxsat berilgan. Lekin ikkita ogohlantirish.

- Apache 2.0 faqat ochiq vaznli versiyalarga tegishli. Keyingi, yopiq versiyalar (2.5 va undan keyingilar) uchun shartlar xizmat qoidalarida yoziladi, ular sayt yoki API provayderiga qarab farq qiladi.
- Qayta sotuvchi saytda yaratgan videoingiz huquqlari o‘sha sayt shartlariga bog‘liq. Pullik tarifda tijoriy foydalanish bandini o‘qing.

Mijozga video yetkazib beradigan bo‘lsangiz, qaysi xizmat va qaysi tarifda yaratilganini yozib qo‘ying. Shu tartib bahsda sizni himoya qiladi. Umuman olganda mualliflik huquqi masalalari uchun [kontentga mualliflik huquqi haqidagi maqolamizga](/blog/kontent-mualliflik-huquqi/) qarang.

## O‘zbekistondan Wan ishlaydimi

Rasmiy hujjatlarda O‘zbekiston bo‘yicha aniq cheklov yoki ruxsat haqida yozuv topmadik. Shuning uchun va’da bermaymiz: o‘zingiz wan.video’ga kirib, ro‘yxatdan o‘tishni sinab ko‘ring. To‘lov masalasi alohida: Alibaba Cloud odatda xalqaro kartani so‘raydi, qayta sotuvchilar esa turli usul qo‘llaydi. Karta orqali xalqaro to‘lov qoidalari uchun [kartadan to‘lov haqidagi maqolamizni](/blog/kartadan-tolov-qabul-qilish/) ham ko‘ring. Lokal variantda (ComfyUI) to‘lov umuman kerak emas, faqat kompyuter.

Prompt tili: Wan asosan ingliz va xitoy tilidagi tavsiflar bilan yaxshi ishlaydi. O‘zbekcha prompt natijasi barqaror emas, shuning uchun prompt’ni inglizcha yozing, ekrandagi matnni esa keyin montajda qo‘shing (video ichidagi generatsiya qilingan yozuvlarga ishonmang).

## Level Marketing tajribasi: AI klip va reklama natijasi

Biz Toshkentdagi marketing agentligimiz: uch yildan beri ishlaymiz, 25 dan ortiq mutaxassis (target, SMM, video, analitika), Meta reklama kabinetlarida 600 000 dollardan ortiq byudjetni boshqarganmiz. Reels’ni 48 soat ichida tayyorlaymiz.

O‘z reklama videolarimizning taxminan 3 000 tasini transkripsiyaga aylantirib, hook rate, hold rate va lid narxini solishtirdik. Bundan AI klipga nisbatan bitta amaliy qoida chiqadi: videoning dastlabki soniyalari ushlab turadimi, shuni tekshiring; klip chiroyli ko‘rinishi hech narsani isbotlamaydi. Shuning uchun biz AI klipni asosan b-roll sifatida, ya’ni gapiruvchi odam yoki real mahsulot kadrlari orasidagi qo‘shimcha lavha sifatida ishlatishni tavsiya qilamiz. Real bino, real mahsulot va real odam o‘rnini bosuvchi AI klip ishonchni pasaytirishi mumkin. Bu mavzuni [B-roll nima](/blog/b-roll-nima/) maqolasida batafsil yozganmiz.

Raqamlar Meta lid-forma reklamalaridan, reklama kabinetlarimiz bo‘yicha o‘rtacha, ular savdo emas, faqat reklama ko‘rsatkichi:

| Soha | Lid o‘rtacha narxi |
|---|---|
| Elektronika va asbob do‘konlari | $0,39 |
| Klinikalar va tibbiyot | $0,49 |
| B2B va ishlab chiqarish | $1,89 |

Xulosa: lid narxi sohaga qarab 5 baravargacha farq qiladi, video generatsiya narxi esa deyarli bir xil. Shuning uchun AI klip uchun byudjetni avval lid narxi va tushumingizga qarab belgilang, keyin vositani tanlang. Organik video natijasi uchun [iTOPS keysini](/blog/keys-itops/) ko‘ring: bu yerda asosiy ish mazmun va sur’atda bo‘lgan. [Bepul auditga ariza qoldiring](/ariza/): reklama va video rejangizni birga ko‘rib chiqamiz.

## Wan AI bilan reklama uchun 3 ta ish

Pastdagi promptlar nusxa ko‘chirib ishlatish uchun, lekin birinchi urinishda mukammal chiqishini kutmang.

### 1. Mahsulot fotosidan jonlantirilgan kadr

Rasmiy mahsulot suratini yuklab, image-to-video rejimida ishlating. Misol (kofe do‘koni, shartli):

```
A paper cup of coffee on a wooden table, soft morning light, steam rising slowly, slow camera push-in, shallow depth of field, no text, no people
```

Natija 3–5 soniyalik kadr, uni Instagram Reels boshiga yoki e’lon fonida ishlating. Mahsulot shakli o‘zgarib ketmasligini tekshiring: logotip yoki yozuv buzilgan bo‘lsa, kadrni ishlatmang.

### 2. Reels uchun b-roll

Gapiruvchi odamning real videosi orasiga 2 soniyalik illyustrativ lavhalar qo‘shing: «ofis», «shahar», «yetkazib berish». Prompt:

```
Aerial view of a modern city street at golden hour, light traffic, gentle drone movement, cinematic, no text, no logos
```

Bunday lavha so‘zning tasviri bo‘ladi, lekin biror real joy yoki raqobatchini ko‘rsatmaydi.

### 3. Taklif e’loni uchun fon

Aksiya e’lonida harakatlanuvchi fon (masalan, oqib tushayotgan konfetti yoki yorug‘lik) e’tiborni ushlaydi. Prompt:

```
Abstract soft gradient background with slowly floating light particles, loop-friendly, calm, no text
```

Matn va narxni video muharririda (CapCut, Canva) o‘zingiz yozing: modelga yozdirmang. Mijoz ko‘radigan narx noto‘g‘ri chiqsa, mas’uliyat sizda.

## Wan, Kling va Veo: qaysi biri qachon

Quyidagi jadval sifat reytingi emas, tanlash mantiqi. Aniq narx va imkoniyatlarni har bir xizmatning rasmiy sahifasidan tekshiring.

| Mezon | Wan | Kling | Veo |
|---|---|---|---|
| Egasi | Alibaba | Kuaishou | Google |
| Lokal ishga tushirish | 2.1/2.2 vaznlari bilan mumkin | Yo‘q | Yo‘q |
| Qanday ishlatiladi | sayt, API, qayta sotuvchi | sayt, kreditlar | Google mahsulotlari orqali |
| Kimga mos | texnik jamoa, eksperiment | tayyor interfeys izlovchi | Google ekotizimidagi jamoa |

Batafsil: [Kling AI narxlari va kreditlari](/blog/kling-ai-biznes-uchun/), [Veo (hozir Gemini Omni)](/blog/veo-biznes-uchun/), shuningdek Alibaba’ning matn modeli haqida [Qwen AI maqolasi](/blog/qwen-biznes-uchun/). Umumiy ko‘rinish uchun [AI bilan reklama videosi yasash](/blog/ai-bilan-reklama-videosi/) maqolasini o‘qing.

## Cheklovlar va maxfiylik

- **Qisqa klip.** Odatda 5–10 soniya, Wan3.0 da 30 soniyagacha; uzun hikoya uchun bir nechta klip va montaj kerak.
- **Barqarorlik.** Odamning yuzi, qo‘llari va yozuvlar buzilishi mumkin; har bir kadrni ko‘zdan kechiring.
- **Rasm huquqi.** Odamning yuzi yoki mijoz mahsulotini yuklashdan oldin ruxsat oling. Bu haqida [UGC ruxsati](/blog/instagram-ugc-ruxsat/) maqolasida yozilgan.
- **Maxfiylik.** Hisobot, shartnoma, mijozlar bazasi va narx ro‘yxatini hech qaysi bepul Spaces yoki qayta sotuvchi saytga yuklamang. Faqat reklamada ko‘rinadigan materialni yuklang.
- **Cheklovlar o‘zgaradi.** Versiyalar va tariflar tez almashadi; qaror qabul qilishdan oldin rasmiy sahifani qayta tekshiring.

## Savol-javob

### Wan AI bepulmi?

Qisman. Ochiq vaznli Wan 2.1 va 2.2 bepul, lekin kompyuter kerak. Saytdagi kreditlar va API pullik; bonus kreditlar o‘zgaradi, hisobingizdan ko‘ring.

### Wan AI Kling’dan yaxshimi?

Bir javob yo‘q. Wan’ning afzalligi lokal ishga tushirish imkoniyati, Kling’ning afzalligi tayyor interfeys. O‘z mahsulotingizning bitta rasmi bilan ikkalasini sinab, natijani solishtiring.

### Wan bilan yaratilgan videoni reklamada ishlatsam bo‘ladimi?

Ochiq vaznli versiyalar Apache 2.0 ostida. Xizmat orqali yaratganingizda esa o‘sha xizmat shartlari amal qiladi. Tijoriy foydalanish bandini o‘qing va yaratilgan faylni, tarifni saqlab qo‘ying.

### Wan AI o‘zbekcha prompt’ni tushunadimi?

Kafolat yo‘q. Barqaror natija uchun prompt’ni inglizcha yozing, o‘zbekcha matnni esa montajda qo‘shing.

## Xulosa

Wan — qiziqarli va ochiq yo‘nalishdagi video model, lekin reklama uchun unda «bitta tugma» yo‘q: byudjetni urinishlar bo‘yicha hisoblang, AI klipni b-roll sifatida ishlating, huquq va maxfiylikni oldindan hal qiling. Reklama va video rejangizni birga ko‘rib chiqish uchun Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Kling AI: narxlar, kreditlar va biznes uchun video](/blog/kling-ai-biznes-uchun/)
- [Veo 3.1 endi Gemini Omni: biznes uchun narx va imkoniyat](/blog/veo-biznes-uchun/)
- [AI bilan reklama videosi yasash: vositalar va chegaralar](/blog/ai-bilan-reklama-videosi/)
