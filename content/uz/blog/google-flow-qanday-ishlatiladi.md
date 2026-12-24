---
title: Google Flow qanday ishlatiladi: qadamlar va prompt shabloni
description: Google Flow qanday ishlatiladi: loyiha ochish, video rejimi, kadr va materiallar, tahrir, Scenebuilder, yuklab olish. Ichida tayyor prompt shabloni va namuna.
date: 2026-12-24
slug: google-flow-qanday-ishlatiladi
type: article
tags: Google Flow, AI video, prompt shabloni, Veo, Omni Flash
key: google-flow-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Google Flow’dan foydalanish tartibi qisqa: [flow.google.com](https://flow.google.com) saytiga Google akkaunti bilan kiring, yangi loyiha oching, so‘rov oynasida model nomini bosib **Video** rejimini tanlang, sahnani yozing, format va davomiylikni belgilang va **Generate** tugmasini bosing. Xizmat 18 yoshdan, O‘zbekiston ro‘yxatda bor.

Bu mustaqil qo‘llanma, Google sahifasi emas. Tugma va imkoniyatlar [Google’ning yordam markazi](https://support.google.com/flow/answer/16353334) bo‘yicha 2026-yil dekabr holatiga yozilgan. Interfeys tiliga qarab tugma nomlari tarjima qilingan bo‘lishi mumkin.

## Google Flow’dan foydalanishdan oldin nima kerak

To‘rtta shart bor:

- shaxsiy yoki ish Google akkaunti, yoshi 18 dan katta ekani tasdiqlangan;
- [qo‘llab-quvvatlanadigan davlatlar](https://support.google.com/flow/answer/16353544) ro‘yxatidagi hudud;
- Chromium asosidagi brauzer (Chrome yoki Edge), eng yaxshisi kompyuterda;
- kredit: obunasiz har kuni 50 ta beriladi.

Telefon uchun rasmiy ilova ham bor, ammo ayrim imkoniyatlar, masalan kadrlardan video qilish, hozircha faqat veb-versiyada. O‘rnatish yo‘li [Google Flow yuklab olish](/blog/google-flow-yuklab-olish/) sahifasida, kredit limitlari esa [Google Flow bepul](/blog/google-flow-bepul/) maqolasida.

## Birinchi video: 8 qadam

1. [flow.google.com](https://flow.google.com) saytini oching va akkauntga kiring.
2. **+ New project** tugmasini bosing yoki mavjud loyihani oching.
3. So‘rov oynasida model nomini bosing. Boshida rasm modeli (Nano Banana) tanlangan bo‘ladi, shuning uchun **Video** ga o‘ting.
4. Sahnani yozing: kim yoki nima, qanday harakat, qayerda, yorug‘lik va uslub.
5. Tomonlar nisbatini tanlang: Reels uchun vertikal, YouTube uchun gorizontal.
6. Model va davomiylikni belgilang (Omni Flash 1.2 yoki Veo 3.1 Lite).
7. Natijalar sonini 1 ga qo‘ying: har qo‘shimcha variant kredit yeydi.
8. **Generate** tugmasini bosing va natijani loyiha ichida ko‘ring.

Ko‘p yangi foydalanuvchi uchinchi qadamni o‘tkazib yuboradi: video o‘rniga rasm chiqadi va u «Flow ishlamayapti» deb o‘ylaydi. Boshqa nosozliklar uchun [Google Flow ishlamayapti](/blog/google-flow-ishlamayapti/) sahifasiga qarang.

## Qaysi rejimni tanlash kerak

Flow’da video bir necha yo‘l bilan boshlanadi. Tanlov sizda qanday material borligiga bog‘liq.

| Sizda nima bor | Rejim | Nima uchun qulay |
|---|---|---|
| Faqat g‘oya | matndan video (Text to Video) | eng tez sinov |
| Mahsulot yoki joy surati | boshlang‘ich kadr (Video Frames) | birinchi kadr sizning suratingiz bo‘ladi |
| Boshlanish va yakun suratlari | boshlang‘ich va yakuniy kadr | «oldin va keyin» o‘tishi |
| Qahramon, buyum, fon alohida rasmlarda | materiallar (Video Ingredients) | bir xil ko‘rinish bir necha klipda saqlanadi |
| Tayyor video | yuklab tahrirlash | yorug‘lik, fon yoki detalni almashtirish |
| Nima so‘rashni bilmaysiz | Flow Agent | reja va prompt yozishda yordam |

Materiallar uchun Google maslahati: mahsulot yoki odam surati oddiy, toza fonda bo‘lsin, fon rasmida esa ortiqcha narsa bo‘lmasin. Matn rasmga zid bo‘lmasin: suratda ko‘k idish turib, promptda «qizil idish» desangiz, natija chalkashadi.

## Kadr va materiallar bilan ishlash

**Kadrdan video:** model nomini bosing, **Video Frames** ni tanlang, rasmni «+ Add start frame» ustiga torting. Kerak bo‘lsa «+ Add end frame» ga yakuniy rasmni qo‘ying. Matnda ikki kadr orasida nima sodir bo‘lishini yozing, rasmni qayta tasvirlab o‘tirmang.

**Materiallardan video:** **Video Ingredients** ni tanlang, rasmlarni torting yoki **Add** orqali yuklang. So‘rovda loyihadagi faylni **@** belgisi va nomi bilan chaqirishingiz mumkin. Masalan: `@banka stol ustida turibdi, kamera sekin yaqinlashadi`.

**Doimiy qahramon:** chap tomondagi **Characters** bo‘limida personaj yaratib, unga nom va ovoz bering, keyin so‘rovda `@Nom` deb yozing. Bu har klipda boshqa odam chiqishi muammosini kamaytiradi.

**Ovoz:** Omni Flash’da materiallar rejimida **Add Voices** orqali tayyor ovoz tanlash mumkin. Ovoz havolasi faqat materiallar bilan yaratilgan videolarda ishlaydi.

## Prompt shabloni va to‘ldirilgan namuna

Promptni ingliz tilida yozgan ma’qul: Google boshqa tillarda sifat farq qilishi mumkinligini aytadi. Quyidagi shablonni nusxalab, qavs ichini to‘ldiring:

```
[Shot type], [subject] [one action] in [place].
[Lighting and time of day]. [Style].
Camera: [movement]. Sound: [ambient sound or music mood].
No text on screen.
```

To‘ldirilgan namuna (shartli qahvaxona):

```
Close-up, a barista pours milk into a cup of coffee in a small cafe.
Soft morning window light. Realistic commercial style.
Camera: slow push-in. Sound: quiet cafe ambience.
No text on screen.
```

O‘zbekcha ma’nosi: barista kofega sut quymoqda, kamera sekin yaqinlashadi, ekranda yozuv yo‘q. Narx, manzil va chaqiriqni montajda o‘zingiz qo‘shasiz, chunki AI harflarni ko‘pincha buzadi.

Uchta qoida natijani yaxshilaydi: bitta klipda bitta harakat, aniq ot va fe’llar («chiroyli» emas, «bug‘ ko‘tarilyapti»), va bir urinishda faqat bitta narsani o‘zgartirish. Ko‘proq tayyor matnlar [Veo uchun promptlar](/blog/veo-uchun-promptlar/) sahifasida.

## Flow Agent bilan ishlash

So‘rov oynasida **Agent** tugmasini yoqsangiz, g‘oyani suhbat orqali sahnalarga bo‘lish, bir nechta variant so‘rash va fayllarni tartiblash mumkin. Agent bilan yozishishning o‘zi kredit olmaydi (kunlik so‘rovlar soni cheklangan), lekin u yaratgan rasm va video kredit yechadi.

Sozlamalarda **Confirm before generating** bandi bor. Uni **Always** holatida qoldiring: **Never** tanlansa, Agent kreditni sizdan so‘ramay sarflaydi.

## Videoni tahrirlash, sahna yig‘ish va yuklab olish

Yaratilgan klipni ochib, o‘zgarishni matn bilan yozsangiz (masalan, `change the lighting to sunset`), yangi versiya paydo bo‘ladi, asl nusxa esa **History** panelida qoladi. O‘z videongizni ham yuklash mumkin: MP4, MOV, AVI yoki WMV, 60 soniyagacha va 1 GB gacha. Obunasiz bir tahrirda 10 soniyalik bo‘lak tanlanadi. Tahrir imkoniyati ayrim davlatlarda yopiq; Yevropa Iqtisodiy Hududi, Shveytsariya va Britaniyada yuklangan videoni tahrirlab bo‘lmaydi.

Bir nechta klipni bitta rolikka yig‘ish uchun:

1. Klip ustida **More → Add to Scene** ni bosing.
2. Scenebuilder’da kliplarni kerakli tartibga torting.
3. Boshi va oxiridagi ortiqcha soniyalarni qirqing.
4. Butun ketma-ketlikni ko‘rib chiqib, sahnani yuklab oling.

Alohida klipni yuklash: fayl ustida **More → Download** va formatni tanlang. 270p varianti GIF beradi. Klipni uzaytirish (**Extend**) va yuqori sifatga ko‘tarish obunachilar uchun.

## Level Marketing tajribasi: AI kadrni reklama videosiga aylantirish

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25 dan ortiq mutaxassis, 30 dan ortiq brend bizga ishongan. Video bilan ishlashda asosiy tayanchimiz o‘z ma’lumotimiz: taxminan 3 000 ta reklama videomizni matnga o‘girib, hook rate (odam to‘xtaydimi), hold rate (ko‘rib turadimi) va lid narxini solishtirganmiz. Reels’ni 48 soatda tayyorlaymiz.

Flow’da ishlayotgan tadbirkorga shu tajribadan kelib chiqadigan maslahatlarimiz:

- Avval ssenariy yozing, keyin generatsiya qiling. Birinchi soniyada nima ko‘rinishi va aytilishi qog‘ozda tayyor bo‘lsa, kredit tasodifiy kliplarga ketmaydi.
- Bitta taklifga ikki xil boshlanish tayyorlang va ikkalasini reklamada sinang. Qaysi biri yaxshi ekanini didingiz emas, ariza narxi aytadi.
- Mahsulot, qadoq va narx real bo‘lsin. AI fon va atmosfera uchun yaxshi yordamchi, lekin mijoz sotib oladigan buyumni o‘ylab topmasligi kerak.
- Har klip yoniga prompt va model nomini yozib qo‘ying. Bir haftadan keyin yaxshi ishlagan variantni takrorlash oson bo‘ladi.

| Bosqich | Flow’da | Odam qiladi |
|---|---|---|
| Ssenariy | Agent variant beradi | taklif va faktlarni tekshiradi |
| Kadr | klip yaratadi | mahsulotga mosligini ko‘radi |
| Montaj | sahnaga teradi | matn, narx, chaqiriq qo‘shadi |
| Sinov | — | reklamada ikki variantni solishtiradi |

Rolikning birinchi soniyalarini tahlil qilish uchun [Meta video reklama metrikalari](/blog/meta-video-metrikalari/) qo‘l keladi. Kreativlaringizni birga ko‘rishni istasangiz, [bepul auditga ariza qoldiring](/ariza/).

## Bir kunlik ish rejasi va kredit hisobi

Shartli misol: qahvaxona 8 soniyalik bitta yakuniy klip tayyorlamoqchi. [Rasmiy narxlar](https://support.google.com/flow/answer/16526234) bo‘yicha Omni Flash 1.2 da 360p soniyasiga 1 kredit, 720p 3 kredit.

| Ish | Hisob | Kredit |
|---|---|---|
| 2 ta qoralama, 360p, 8 soniya | 2 × 8 × 1 | 16 |
| 1 ta yakuniy, 720p, 8 soniya | 8 × 3 | 24 |
| Jami | | 40 |

Bepul 50 kreditdan 10 tasi qoladi. So‘mda taxmin qilish uchun $100 lik Ultra paketidagi bir kredit ulushini olsak ($100 / 10 000 = $0,01) va Markaziy bankning 2026-yil 24-dekabrdagi kursini (1 $ = 12 064,88 so‘m) qo‘llasak, 40 kredit taxminan 4 800 so‘mga teng. Bu faqat solishtirish uchun hisob, obunaning narxi emas. Kechki cheklovni ham unutmang: taxminan 14:00–17:00 UTC (Toshkentda 19:00–22:00) da obunasiz video yaratilmasligi mumkin.

## Google Flow O‘zbekistonda, Rossiyada va Belarusda

O‘zbekiston rasmiy ro‘yxatda bor, Qozog‘iston va Qirg‘iziston ham. Rossiya va Belarus bu ro‘yxatda yo‘q. Google alohida yozadi: VPN qo‘llab-quvvatlanmagan hududda kirishni ochib bermaydi. Shu sababli aylanma yo‘llar, sotib olingan akkaunt yoki chet el raqamini tavsiya qilmaymiz. O‘zbekistonda turgan bo‘lsangiz va sahifa ochilmasa, avval yosh tasdiqlanganini va brauzerni tekshiring.

## Ko‘p uchraydigan xatolar

| Xato | Oqibati | To‘g‘risi |
|---|---|---|
| Video o‘rniga rasm rejimi qoldi | rasm chiqadi | model nomini bosib **Video** ni tanlang |
| Bitta promptda besh xil harakat | chalkash kadr | har harakatga alohida klip |
| Birdan 4 ta natija | kredit tez tugaydi | 1 ta natijadan boshlang |
| Birinchi urinishda 720p | har sinov qimmat | 360p’da sinab, keyin 720p |
| Ekrandagi matnni AI’ga yozdirish | harflar buziladi | matnni montajda qo‘shing |
| Generatsiya xatosidan keyin darhol vahima | — | kredit bir soat ichida qaytadi |

## Chegaralar va xavfsizlik

Flow yaratgan har bir natijada ko‘rinmas SynthID belgisi bor. Taniqli odamlarning videosini yaratish taqiqlangan, yuklangan videoda odam aytayotgan gapni o‘zgartirib ham bo‘lmaydi. Mijoz yoki xodim suratini roziliksiz yuklamang, shartnoma va narx jadvalini promptga yozmang. Reklamada ishlatishdan oldin Google’ning joriy shartlarini o‘qing.

## Savol-javob

### Google Flow’dan bepul foydalansa bo‘ladimi?

Ha, obunasiz kuniga 50 kredit bor. Videoni uzaytirish, 1080p va 4K kabi imkoniyatlar obuna talab qiladi.

### O‘zbek tilida prompt yozsam bo‘ladimi?

O‘zbek tili Flow tillari ro‘yxatida bor, ammo Google ingliz tilidagi promptdan yaxshiroq natija kutishni aytadi.

### Telefonda ishlasa bo‘ladimi?

Ha, rasmiy ilova va mobil brauzer bor. Tahrirning to‘liq imkoniyatlari kompyuterda qulayroq.

### Tayyor reklama bir tugmada chiqadimi?

Yo‘q. Flow klip va sahna beradi; ssenariy, aniq mahsulot kadri, matn va sinov sizning ishingiz.

## Xulosa

Flow’ni o‘rganishning eng qisqa yo‘li: bitta loyiha, bitta harakatli qisqa sahna, 360p’da ikki sinov va bitta yakuniy klip. Shundan keyin kadr, materiallar va Scenebuilder’ga o‘ting. AI videoni reklama rejasiga qanday qo‘shishni birga ko‘rish uchun Level Marketing’ning [bepul auditiga](/ariza/) yozing.

## Shu mavzuda yana

- [Google Flow AI nima: bepul kreditlar va reklama hisobi](/blog/google-flow-ai-biznes-uchun/)
- [AI bilan reklama videosi yasash: vositalar va chegaralar](/blog/ai-bilan-reklama-videosi/)
- [Mahsulot videosi: marketplace va reklama uchun 7 xato](/blog/mahsulot-videosi/)
