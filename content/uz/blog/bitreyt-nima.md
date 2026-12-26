---
title: Bitreyt nima: video sifati, fayl hajmi va eksport sozlamasi
description: Bitreyt nima: Mbps qanday o‘qiladi, fayl hajmi formulasi, CBR va VBR farqi, YouTube tavsiyalari jadvali va eksport uchun amaliy qoidalar.
date: 2026-12-26
slug: bitreyt-nima
type: article
tags: bitreyt, video, eksport, montaj, YouTube
key: bitreyt-nima
rubric: video
cohort: biz2
---

Bitreyt (bitrate) — bu videoning har bir soniyasiga ajratiladigan ma’lumot miqdori, odatda megabit/soniya (Mbps) bilan o‘lchanadi. Bitreyt qancha yuqori bo‘lsa, tasvirda detal shuncha ko‘p saqlanadi, lekin fayl ham kattalashadi. Juda past bitreytda harakatli sahnalarda «kvadratchalar» va xiralik paydo bo‘ladi.

## Bitreyt, resolution va kadr chastotasi farqi

Bu uchtasi alohida narsa. Resolution — kadrdagi piksellar soni (1080p), kadr chastotasi — soniyadagi kadrlar (fps), bitreyt — shularni yozishga sarflanadigan ma’lumot. 1080p video past bitreytda 720p’dan ham yomon ko‘rinishi mumkin. Kadr chastotasi ikki baravar oshsa, o‘sha sifatni saqlash uchun bitreyt ham oshirilishi kerak.

Audio bitreyt alohida yoziladi va odatda kbps bilan o‘lchanadi.

## CBR va VBR: bitreyt turlari

| Tur | Qanday ishlaydi | Qachon mos |
|---|---|---|
| CBR (doimiy) | har soniyaga bir xil miqdor | jonli efir |
| VBR (o‘zgaruvchan) | murakkab sahnaga ko‘proq, oddiyga kamroq | tayyor videoni eksport qilish |

VBR da ko‘pincha «target» (o‘rtacha) va «maximum» (eng yuqori) qiymatlar ko‘rsatiladi. Gapirayotgan odam va oq devor kam ma’lumot talab qiladi, shamolda qimirlayotgan barglar yoki sport sahnasi esa ko‘p.

## YouTube uchun tavsiya etilgan bitreyt

YouTube [rasmiy yordam sahifasida](https://support.google.com/youtube/answer/1722171) SDR videolar uchun quyidagi tavsiyalarni beradi (2026-yil dekabr holatiga). Sahifada bitreytning qat’iy cheklovi yo‘qligi va qiymatlar mo‘ljal ekani ham yozilgan.

| Sifat | 24–30 fps | 48–60 fps |
|---|---|---|
| 2160p (4K) | 35–45 Mbps | 53–68 Mbps |
| 1440p | 16 Mbps | 24 Mbps |
| 1080p | 8 Mbps | 12 Mbps |
| 720p | 5 Mbps | 7,5 Mbps |

Boshqa platformalar yuklangan faylni o‘zicha qayta siqadi va o‘z talablarini beradi — ularning yordam markazini tekshiring.

## Fayl hajmini hisoblash formulasi

Hajm (MB) ≈ (video bitreyt + audio bitreyt, Mbps) × davomiylik (soniya) ÷ 8. Shartli misol: 1080p, 30 fps rolik, video 8 Mbps, audio 0,384 Mbps, davomiyligi 60 soniya. (8 + 0,384) × 60 ÷ 8 ≈ 62,9 MB. Xuddi shu rolik 16 Mbps bilan taxminan 123 MB bo‘ladi: hajm deyarli ikki baravar, ko‘zga ko‘rinadigan farq esa kichik bo‘lishi mumkin.

| Davomiylik | 5 Mbps | 8 Mbps | 12 Mbps |
|---|---|---|---|
| 30 soniya | ≈ 19 MB | ≈ 30 MB | ≈ 45 MB |
| 1 daqiqa | ≈ 38 MB | ≈ 60 MB | ≈ 90 MB |
| 10 daqiqa | ≈ 375 MB | ≈ 600 MB | ≈ 900 MB |

Jadval faqat video oqimi uchun hisoblangan, audio qo‘shilsa biroz oshadi.

## Eksport uchun amaliy qoidalar

1. Manba videoning bitreytidan ancha yuqori qiymat qo‘yish sifatni qaytarmaydi.
2. Kadr chastotasini suratga olingandek qoldiring.
3. Kodek sifatida H.264 keng qo‘llab-quvvatlanadi; YouTube tavsiyasida ham shu ko‘rsatilgan.
4. Messenjerga video sifatida yuborsangiz, u siqilishi mumkin; asl sifat kerak bo‘lsa, fayl sifatida yuboring.
5. Eksportdan keyin telefonda ko‘rib chiqing.

Dasturlarning o‘zi haqida [video montaj dasturlari](/blog/video-montaj-dasturlari/) va [DaVinci Resolve](/blog/davinci-resolve-biznes-uchun/) maqolalarida o‘qing.

## Level Marketing tajribasi: fayldan ko‘ra birinchi soniya muhim

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, bizga 30 dan ortiq brend ishonadi va jamoada 25 dan ortiq mutaxassis ishlaydi. Biz 3 000 ga yaqin reklama videomizni matnga aylantirib, hook rate, ushlab qolish va ariza narxini solishtirganmiz. Shu tajribadan maslahat: texnik sozlamani bir marta to‘g‘rilab qo‘ying va e’tiborni mazmunga qarating.

Amalda bu shunday ko‘rinadi: jamoa uchun bitta eksport shabloni saqlanadi (masalan, «Reels 1080×1920, H.264, VBR»), har bir montajchi shundan foydalanadi. Keyin tahlil vaqti sifat haqidagi bahsga emas, boshlanish, taklif va chaqiriqqa sarflanadi. Reelsni 48 soatda tayyorlaydigan tartibda shablon xatolarni va qayta eksportni kamaytiradi. Sozlamani o‘zgartirish kerak bo‘lsa, buni har bir montajchi alohida emas, jamoa bilan bir marta kelishib oling va shablonni yangilang.

Videolaringiz va reklamangizdagi zaif joyni topish uchun [bepul auditga yoziling](/ariza/).

## Sifat yomon bo‘lsa, sababni qanday topish kerak

Muammo har doim ham bitreytda emas. Ketma-ket tekshiring:

| Belgi | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Kvadratchalar harakatda | past bitreyt | qiymatni oshiring |
| Butun kadr xira | past resolution yoki fokus | manbani tekshiring |
| Qorong‘ida donalar | yorug‘lik kam | chiroq qo‘shing |
| Harakat uzuq-yuluq | fps mos emas | asl chastotani saqlang |
| Yuklangach yomonlashdi | platforma qayta siqdi | biroz kutib, sifat sozlamasini tanlang |

Ba’zi platformalarda yuqori sifat yuklashdan keyin biroz vaqt o‘tib paydo bo‘ladi. Shuning uchun e’lon qilishdan oldin video qayta ishlanib bo‘lishini kuting.

## Misol: kurs darsi va reklama roligi

Shartli misol. O‘quv markaz 20 daqiqalik yozib olingan dars va 30 soniyalik reklama tayyorladi. Darsda o‘qituvchi va taqdimot slaydlari bor, harakat kam. Reklamada esa tez almashadigan kadrlar.

| Fayl | Sozlama | Taxminiy hajm | Nega shunday |
|---|---|---|---|
| Dars, 1080p | 5 Mbps | ≈ 750 MB | sahna tinch, hajm muhim |
| Reklama, 1080×1920 | 8–10 Mbps | ≈ 30–38 MB | kadr tez o‘zgaradi |

Darsni 16 Mbps bilan eksport qilsangiz, fayl taxminan 2,4 GB bo‘ladi va o‘quvchilar mobil internetda yuklab olishga qiynaladi. Bitta darsni ikki xil sozlama bilan chiqarib, telefonda solishtiring: farq ko‘rinmasa, kichigini tanlang.

## Montajchidan so‘raladigan narsalar

Bitreytni bilish buyurtmachiga ham foydali. Ishni qabul qilishda quyidagilarni so‘rang: asosiy eksport fayli (yuqori sifatda), platforma uchun tayyor versiyalar, subtitrsiz nusxa va loyiha arxivi. Asosiy fayl saqlansa, keyin boshqa format kerak bo‘lganda siqilgan nusxadan qayta siqishga hojat qolmaydi. Har bir qayta siqishda sifat bir oz yo‘qoladi.

Saqlash joyini ham hisoblang. Oyiga 30 ta bir daqiqalik 1080p rolik 8 Mbps da taxminan 1,8 GB joy oladi, xom videolar esa bundan bir necha barobar ko‘p bo‘lishi mumkin. Arxivni bulutda yoki tashqi diskda saqlash tartibini oldindan kelishing.

## Savol-javob

### Bitreyt qancha bo‘lsa yaxshi?

Platformaga va formatga bog‘liq. 1080p 30 fps uchun YouTube 8 Mbps ni mo‘ljal qiladi.

### Yuqori bitreyt videoni yaxshilaydimi?

Faqat manbada detal bo‘lsa. Yomon olingan kadr katta faylda ham yomon qoladi.

### Mbps va MB/s farqi nima?

Mbps — megabit, MB/s — megabayt. 8 megabit 1 megabaytga teng.

### Faylni kichraytirish uchun nima qilish kerak?

Bitreytni yoki resolution’ni kamaytiring, keraksiz qismlarni kesing.

## Xulosa

Bitreyt — sifat va hajm orasidagi muvozanat. Platforma tavsiyasini mo‘ljal oling, formuladan hajmni oldindan hisoblang va natijani telefonda tekshiring.

## Shu mavzuda yana

- [Video montaj uchun dasturlar: telefon va kompyuter uchun 2026](/blog/video-montaj-dasturlari/)
- [DaVinci Resolve nima: bepul va Studio farqi, Reels va subtitr](/blog/davinci-resolve-biznes-uchun/)
- [Telefonda video montaj qilish: 7 qadamli qo‘llanma](/blog/telefonda-video-montaj-qilish/)
