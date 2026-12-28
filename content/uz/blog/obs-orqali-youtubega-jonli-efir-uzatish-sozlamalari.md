---
title: OBS orqali YouTube’ga jonli efir uzatish sozlamalari
description: OBS orqali YouTube’ga jonli efir uzatish sozlamalari: stream key, bitreyt jadvali, ovoz va kodek, sinov tartibi hamda ko‘p uchraydigan muammolar.
date: 2026-12-27
slug: obs-orqali-youtubega-jonli-efir-uzatish-sozlamalari
type: article
tags: obs, youtube, jonli efir, sozlamalar
key: obs-orqali-youtubega-jonli-efir-uzatish-sozlamalari
rubric: video
cohort: biz3
---

OBS orqali YouTube’ga jonli efir uzatish sozlamalari quyidagicha: YouTube’da efirni yoqib stream key oling, OBS’da «Stream» bo‘limida YouTube xizmatini tanlab kalitni kiriting, so‘ng internet tezligiga mos bitreyt va 2 soniyalik kalit kadr oralig‘ini qo‘ying. E’londan oldin sinov efiri qiling.

## Boshlashdan oldin nima kerak

Kompyuter, barqaror internet, mikrofon va tasdiqlangan YouTube kanali kerak. YouTube yordam markaziga ko‘ra, efirni birinchi marta yoqish 24 soatgacha cho‘zilishi mumkin, kanalda oxirgi 90 kunda efir cheklovi bo‘lmasligi va efirchi kamida 16 yoshda bo‘lishi kerak ([Get started](https://support.google.com/youtube/answer/2474026), 2026-yil dekabr). OBS Studio bepul, ochiq kodli dastur; u haqda [OBS Studio nima: ekranni yozish va jonli efir, sozlamalar](/blog/obs-studio-biznes-uchun/) maqolasida yozilgan.

## Stream key’ni olish va OBS’ga ulash

YouTube yordamiga ko‘ra [enkoder bilan efir](https://support.google.com/youtube/answer/2907883) shunday boshlanadi:

1. YouTube Studio’da «Create» → «Go live» ni bosing.
2. «Stream» bo‘limini oching va efir sarlavhasi, ko‘rinish turini kiriting.
3. Stream key’ni nusxalang.
4. OBS’da «Settings» → «Stream», xizmat sifatida YouTube’ni tanlab kalitni qo‘ying.
5. OBS’da «Start Streaming» bosing, YouTube’da tasvir ko‘ringach «Go live» bosing.

Stream key — parol kabi. Uni ekran yozuvida, chatda yoki boshqa odamga ko‘rsatmang. Sizib chiqqan deb gumon qilsangiz, yangisini yarating.

## Video bitreyti va sifatini tanlash

Sifat internetning yuborish tezligiga bog‘liq. YouTube’ning [bitreyt jadvali](https://support.google.com/youtube/answer/2853702) bo‘yicha H.264 uchun:

| Ruxsat va kadr | Minimal | Tavsiya etilgan |
|---|---|---|
| 1080p, 60 kadr | 6 Mbit/s | 17 Mbit/s |
| 1080p, 30 kadr | 5 Mbit/s | 14 Mbit/s |
| 720p, 60 kadr | 3 Mbit/s | 8 Mbit/s |
| 720p, 30 kadr | 3 Mbit/s | 8 Mbit/s |

Upload tezligingizdan bitreytni ancha past tanlang, chunki bir qism zaxira kerak. Bitreyt kodlash turi — CBR, kalit kadr oralig‘i — 2 soniya (4 dan oshmasin). Kodek H.264, H.265 yoki AV1; ovoz AAC yoki MP3, stereo uchun 128 kbit/s. Bu qiymatlar OBS’da «Output» sozlamalarida kiritiladi, batafsil rejimda ko‘rinadi. Ruxsat va kadrlar «Video» bo‘limida. Bo‘lim nomlari OBS versiyasiga qarab biroz farq qilishi mumkin.

## Level Marketing tajribasi: efirdan lidgacha

Level Marketing Toshkentda 3 yildan beri ishlaydi, jamoada 25 dan ortiq mutaxassis bor va 200 dan ortiq loyiha qilingan. Ishimiz olti qadamda ketadi: brif, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Efir ham shu tartibda rejalashtirilsa, sozlamalarga sarflangan vaqt behuda ketmaydi.

Maslahatimiz: OBS’ni sozlashdan oldin efir nima uchun kerakligini yozing. Masalan, 30 daqiqalik dars va oxirida ariza shakli. Shunda ekranga qaysi manzil, qaysi matn qo‘yilishi aniq bo‘ladi. Har bir sahnada ortiqcha bezak emas, tomoshabin qiladigan bitta harakat ko‘rinib tursin. Lidga 30 daqiqa ichida javob berish qoidasiga amal qiling: efir tugagach, savol qoldirgan odamga tez yozing. Reklama bilan bog‘lash uchun [bepul audit so‘rang](/ariza/). Efir orqali sotish haqida [Jonli efir orqali sotuv: Instagram va TikTok’da live savdo](/blog/jonli-efir-sotuv/) maqolasi bor.

## Sahna va manbalarni tayyorlash

OBS’da «Sources» oynasidagi «+» orqali manbalar qo‘shiladi: kamera (Video Capture Device), ekran, rasm va matn. Rasmiy [boshlash qo‘llanmasida](https://obsproject.com/kb/quick-start-guide) avval Auto-Configuration Wizard (Tools menyusida) ishlatish taklif qilinadi: u kompyuter va tarmoqqa mos sozlamalarni tanlaydi. Ovoz mikserida ustunlar harakatlanayotganini tekshiring, aks holda «Settings» → «Audio» da qurilmani qo‘lda tanlang. Kamida ikkita sahna yarating: «boshlovchi» va «ekran + boshlovchi». Shartli misol: o‘quv markazi darsida birinchi sahnada o‘qituvchi, ikkinchisida slayd va kichik kamera oynasi turadi.

## Ko‘p uchraydigan muammolar

| Belgi | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Tasvir uzilib qoladi | Bitreyt juda baland | Bitreytni pasaytiring, 720p tanlang |
| Ovoz yo‘q | Noto‘g‘ri mikrofon | Audio sozlamasida qurilmani tanlang |
| Qora ekran | Manba ruxsati yo‘q | Manbani qayta qo‘shing, tizim ruxsatini tekshiring |
| Kompyuter qotadi | Yuk katta | Kadr va ruxsatni pasaytiring |

## Sinov va efirdan keyin

Efirni avval yopiq rejimda 10 daqiqa sinang va yozuvni tomosha qiling. Efirdan keyin yozuvni tekshiring, kerakli parchalarni kesib olish uchun vaqtlarini belgilang. Stream key’ni jamoada faqat mas’ul odam saqlasin.

## Efirga qancha trafik ketadi: hisob

Trafikni oddiy formula bilan hisoblang: bitreyt (Mbit/s) × soniya ÷ 8 = megabayt. Mobil internetdan efir qilsangiz, bu hisob paket tugab qolishining oldini oladi.

| Bitreyt | 30 daqiqa | 1 soat |
|---|---|---|
| 3 Mbit/s | taxminan 0,7 GB | taxminan 1,4 GB |
| 8 Mbit/s | taxminan 1,8 GB | taxminan 3,6 GB |
| 14 Mbit/s | taxminan 3,2 GB | taxminan 6,3 GB |

Bunga ovoz va zaxira uchun yana bir oz qo‘shing. Misol: 8 Mbit/s × 3600 soniya ÷ 8 = 3600 MB, ya’ni 3,6 GB atrofida. Paketda 5 GB qolgan bo‘lsa, bir soatlik efirga 720p bilan yetadi, lekin sinov efiri ham trafik yeyishini unutmang.

## Efir kuni tartibi

1. Efirdan 1 soat oldin kompyuterni qayta ishga tushiring va ortiqcha dasturlarni yoping.
2. Bulutga yuklash va yangilanishlarni to‘xtating: ular yuborish tezligini egallaydi.
3. OBS’da sahnalarni bir marta almashtirib ko‘ring.
4. Mikrofon ko‘rsatkichi harakatlanishini tekshiring.
5. YouTube’da sarlavha, muqova va ko‘rinish turi to‘g‘riligini qarang.
6. Boshlang va ikkinchi qurilmadan bir daqiqa tinglang.

Izohlarni o‘qish uchun alohida ekran yoki telefon bo‘lsin, aks holda boshlovchi OBS oynasi ortida qolgan savollarni ko‘rmaydi.

## Ssenariy va texnik varaqni birlashtiring

Efir varag‘i bitta sahifada bo‘lsin: daqiqa, gapiriladigan blok, OBS’dagi sahna nomi va ekranga chiqadigan matn. Masalan: 0–3 daqiqa «boshlovchi» sahnasi va sarlavha; 3–20 daqiqa «ekran + boshlovchi»; oxirgi 5 daqiqa yana «boshlovchi» va ariza manzili. Yordamchi shu varaqqa qarab sahnani almashtiradi, boshlovchi esa texnikaga chalg‘imaydi. Varaqni keyingi efir uchun saqlab qo‘ying.

## Savol-javob

### OBS’da stream key’siz efir qilsa bo‘ladimi

OBS’da ba’zi versiyalarda akkauntni bog‘lash varianti ham bor, lekin kalit usuli universal. Qaysi biri ko‘rinsa, rasmiy ko‘rsatmaga amal qiling.

### Qaysi sifatni tanlash kerak

Internetingiz beqaror bo‘lsa, 720p va 30 kadrdan boshlang. Sinovdan keyin oshiring.

### Telefondan OBS ishlatsa bo‘ladimi

OBS Studio kompyuter dasturi. Telefondan efir uchun YouTube ilovasi bor, unda kamida 50 obunachi talab qilinadi.

### Efir kechikishini kamaytirsa bo‘ladimi

YouTube’da kechikish rejimini tanlash mumkin. Past kechikish izohga tezroq javob beradi, lekin tarmoqqa talab oshadi.

## Xulosa

Kalitni xavfsiz saqlang, bitreytni tezlikka moslang va har doim sinov qiling. Efirlar mijozga aylanayotganini ko‘rmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [OBS Studio nima: ekranni yozish va jonli efir, sozlamalar](/blog/obs-studio-biznes-uchun/)
- [Jonli efirda ovoz va internetni oldindan tekshirish ro‘yxati](/blog/jonli-efirda-ovoz-va-internetni-oldindan-tekshirish/)
- [Restream nima: bir vaqtda bir nechta platformaga jonli efir](/blog/restream-biznes-uchun/)
