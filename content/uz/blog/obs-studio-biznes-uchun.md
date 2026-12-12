---
title: OBS Studio nima: ekranni yozish va jonli efir, sozlamalar
description: OBS Studio nima, qayerdan xavfsiz yuklanadi, sahna sozlash, yozuv jadvali (hajm hisobi), qora ekran va lag muammolari hamda Loom va StreamYard bilan neytral taqqoslash.
date: 2026-12-13
slug: obs-studio-biznes-uchun
type: article
tags: obs studio, ekran yozish, jonli efir, o‘quv video, bepul dastur
key: obs-studio-biznes-uchun
rubric: video
---

OBS Studio — bu video yozish va jonli efir uchun bepul, ochiq manbali dastur. Rasmiy obsproject.com saytiga ko‘ra, u Windows, macOS va Linux uchun mavjud. Biznesda uni xodimlar uchun ekran yozuvi, mahsulot demosi va YouTube’dagi jonli efir uchun ishlatishadi.

## OBS Studio nima va uni kim ishlab chiqadi

Rasmiy sayt dasturni “video yozish va jonli efir uchun bepul va ochiq manbali dastur” deb ta’riflaydi va uni Lain va hissa qo‘shuvchilar yaratib, qo‘llab-quvvatlashini yozadi. Saytda litsenziya nomi ko‘rsatilmagan, tijorat foydalanish shartlari kerak bo‘lsa, saytdagi huquqiy matnlarni o‘qing.

OBS’ning g‘oyasi: siz sahna (scene) yig‘asiz, unga manbalar (sources) qo‘shasiz: ekran, oyna, veb-kamera, mikrofon, logotip. Keyin yozuvni yoki efirni boshlaysiz. U montaj dasturi emas: kesish va subtitr uchun alohida muharrir kerak.

## OBS Studio yuklab olish: faqat rasmiy sayt

2026-yil dekabr holatiga rasmiy sayt 33.0.3 versiyani (29-oktyabr) ko‘rsatadi. Windows uchun Windows 10 va 11 ko‘rsatilgan, macOS uchun macOS 13.0 va undan yangisi, Intel va Apple Silicon uchun alohida yuklashlar. Linux ham ro‘yxatda bor.

Shuning uchun quyidagi so‘rovlarga javob:

- **obs studio for mac** — ha, macOS 13.0+ uchun rasmiy variant bor.
- **obs studio windows 7** — rasmiy saytda faqat Windows 10 va 11 ko‘rsatilgan; eski tizim uchun dasturni ishonchsiz manbalardan qidirmang.
- **obs studio for android** — rasmiy sayt Android versiyasini ko‘rsatmaydi (Windows, macOS, Linux). “OBS Android” nomli ilovalar rasmiy loyiha emas.
- Kompyuterga yuklab olishni qidirsangiz, reklama va soxta saytlar chiqishi mumkin: manzil qatorida obsproject.com ekanini tekshiring, “crack”, “portable pro” va sirli o‘rnatuvchilarni yuklamang.

Rasmiy sahifada soxta saytlar haqida ogohlantirish yo‘q, shuning uchun ehtiyotkorlik o‘zingizning zimmangizda: o‘rnatishdan oldin faylni antivirus bilan tekshiring.

## OBS Studio’da sahna tuzish: qadamma-qadam

Rasmiy tezkor qo‘llanma bo‘yicha OBS bo‘sh sahna bilan ochiladi. Manbalar pastdagi “Sources” oynasida + tugmasi orqali qo‘shiladi.

1. **Sahna yarating.** Masalan, “Trening” deb nomlang.
2. **Ekranni qo‘shing.** Windows va Linux’da Display Capture yoki Window Capture, macOS’da macOS Screen Capture. Faqat bitta dastur kerak bo‘lsa, oynani yozish xavfsizroq (shaxsiy bildirishnomalar tushmaydi).
3. **Veb-kamera.** Video Capture Device manbasini qo‘shing va burchakka kichraytirib qo‘ying.
4. **Ovoz.** OBS ish stoli ovozi va mikrofonni sukut bo‘yicha oladi. Audio Mixer chiziqlarini kuzating: agar qimirlamasa, Settings > Audio da qurilmani tanlang.
5. **Sozlamalar.** Settings > Output’da yozuv parametrlarini tekshiring. Qaysi qiymat kerakligini bilmasangiz, Auto-Configuration Wizard (Tools menyusi) maqsad va qurilmangizga qarab sozlaydi.
6. **Sinov.** Rasmiy qo‘llanma haqiqiy yozuvdan oldin bir necha daqiqalik sinovni tavsiya qiladi.

## OBS yozuv sozlamalari: jadval va hajm hisobi

Rasmiy qo‘llanmalar barcha qurilmalar uchun yagona raqam bermaydi, faqat bir nechta aniq holatni ko‘rsatadi. Masalan, Intel Mac’da Apple VT H.264 kodlovchisi uchun rasmiy sahifa quyidagi bitreytlarni ko‘rsatadi:

| Ruxsat | FPS | Bitreyt (Kb/s) |
|---|---|---|
| 1280x720 | 30 | 3000 |
| 1280x720 | 60 | 6000 |
| 1920x1080 | 30 | 8000 |
| 1920x1080 | 60 | 16000 |

Boshqa qurilmalar uchun rasmiy sahifa umumiy raqam bermaydi: Auto-Configuration Wizard’dan foydalaning yoki OBS yordam portalini o‘qing. Kodlovchi (encoder) uchun rasmiy yo‘riqnoma: NVIDIA kartalarda NVENC, AMD’da AMF, Intel’da QSV; NVIDIA yoki AMD kartasi bo‘lsa, Intel QSV o‘rniga uning apparat kodlovchisini tanlash tavsiya qilinadi. Apple Silicon’da yozuv H.264, HEVC va Apple ProRes’ga qo‘llab-quvvatlanadi.

Format haqida: OBS’ning “Standard Recording Output Guide” sahifasi MKV’ni tavsiya qiladi, chunki yozuv noto‘g‘ri to‘xtatilsa ham fayl butunligicha buzilmaydi. Tugagach, File > Remux Recordings orqali MP4 qilib olasiz.

**Hajm hisobi** (shartli misol): 1080p/30 da 8000 Kb/s bitreyt taxminan 1 MB/s, ya’ni daqiqasiga ~60 MB. 20 daqiqalik trening video ≈ 1,2 GB (ovozsiz). Ovoz bir oz qo‘shadi. Disk to‘lib ketmasligi uchun 10 ta shunday videoga ≈ 12 GB bo‘sh joy qoldiring.

## OBS Studio bilan 3 amaliy ish

### 1. Xodimlar uchun ekran yozuvi (o‘quv video)

CRM yoki hisobot bilan ishlashni 5 daqiqalik videoda ko‘rsating. Qoida: bitta video, bitta vazifa. Matn ssenariysi: nima qilamiz → qadamlar → natija. Veb-kamerani kichik burchakda qoldiring: yuz ishonch beradi, lekin ekranni to‘smasin. Video xodimlar uchun ichki bo‘lsa, ekranda mijoz ma’lumotlari ko‘rinmasin.

### 2. Veb-kamera bilan mahsulot demosi

Dastur yoki xizmatni sotuvchi uchun: chap tomonda ekran, o‘ng pastda siz. Asosiy 3 narsani ko‘rsating: muammo, yechim, natija. Oxirida ariza havolasini ko‘rsating. Qisqa video uchun montajni [DaVinci Resolve](/blog/davinci-resolve-biznes-uchun/) yoki telefon muharririda qiling.

### 3. YouTube’ga jonli efir

OBS’da Settings > Stream bo‘limida xizmatni tanlaysiz va efir kalitini kiritasiz. Kalitni hech kimga bermang va ekranda ko‘rsatmang. Jonli efirda sotuv usullari: [jonli efir orqali sotuv](/blog/jonli-efir-sotuv/); kanalni yuritish: [YouTube biznes uchun](/blog/youtube-biznes-uchun/). Brauzerda oddiyroq yechim kerak bo‘lsa, [StreamYard](/blog/streamyard-biznes-uchun/) maqolasini ko‘ring.

## OBS’da qora ekran va lag: nima qilish kerak

Ko‘p uchraydigan muammolar va oddiy tekshiruvlar:

| Muammo | Odatiy sabab | Nima qilish |
|---|---|---|
| Qora ekran (Windows) | Ikki videokartali noutbuk, noto‘g‘ri manba | OBS’ni kerakli videokartada ishga tushiring; Display Capture o‘rniga Window Capture yoki Game Capture sinang |
| Qora ekran (macOS) | Ekran yozuviga ruxsat berilmagan | System Settings > Privacy & Security bo‘limida OBS’ga ekran yozuvi ruxsatini bering va dasturni qayta yoqing |
| Lag, kadr tushishi | Katta ruxsat, kuchsiz protsessor | Ruxsatni 1080p’dan 720p’ga tushiring, apparat kodlovchini yoqing, FPS’ni 30 qiling |
| Ovoz yo‘q | Noto‘g‘ri qurilma | Settings > Audio da qurilmani tanlang, Audio Mixer’ni tekshiring |
| Fayl ochilmaydi | MP4 noto‘g‘ri to‘xtagan | MKV’da yozing, keyin Remux qiling |

Bu keng tarqalgan sabablar: aniq holat uchun OBS’ning rasmiy bilimlar bazasidagi (obsproject.com/kb) qo‘llanmalarni o‘qing.

## OBS Studio, StreamYard, Loom va ichki yozuv

Neytral taqqoslash mezonlar bo‘yicha:

| Mezon | OBS Studio | StreamYard | Loom | Dasturning ichki ekran yozuvi |
|---|---|---|---|---|
| Qayerda ishlaydi | Kompyuterga o‘rnatiladi | Brauzer | Brauzer/ilova | Tizim ichida |
| Narx | Bepul (rasmiy sayt) | Rasmiy sahifada tekshiring | Rasmiy sahifada tekshiring | Bepul |
| Sozlash | Murakkabroq, to‘liq nazorat | Oddiy | Juda oddiy | Eng oddiy |
| Qachon tanlanadi | Sahnalar, aniq nazorat | Jonli efir | Tezkor video xabar | Bir martalik yozuv |

Tezkor video xabarlar uchun [Loom AI](/blog/loom-ai-biznes-uchun/) maqolasini ko‘ring.

## Level Marketing tajribasi: o‘quv va demo videoni sotuvga ulash

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis (target, SMM, video, analitika), 30 dan ortiq brend, 50 dan ko‘p loyiha va Meta reklama kabinetlarida $600 000 dan ortiq byudjet. Video ko‘pincha dasturdan emas, ssenariydan boshlanadi.

Reklama videolarimizdan taxminan 3 000 tasini matnga aylantirib, hook rate, hold rate va lid narxini solishtirganmiz; hook va davomiylik qoidalarimiz shu ishdan chiqqan. Ekran yozuvi uchun amaliy xulosa: demo videoda birinchi 3 soniyada natijani ko‘rsating, interfeys sayohatidan boshlamang.

Uzoq o‘quv videoni reklama qilib bo‘lmaydi, lekin undan qisqa parcha olib, savdo uchun ishlatish mumkin. Reklama bilan birga lid formasi kerak: formaga ega bo‘lmagan video faqat ko‘rishlar to‘playdi, ariza keltirmaydi.

Ichki o‘quv video bilan reklama videosi turli vazifa: birinchisi jamoani o‘rgatadi va uzun bo‘lishi mumkin, ikkinchisi birinchi soniyalardayoq e’tiborni ushlashi kerak. Ikkalasini bir faylda aralashtirmang: avval o‘quv videoni to‘liq yozing, keyin undan 20–30 soniyalik savdo parchasini ajratib oling. Reels’ni 48 soat ichida tayyorlaymiz va yangi lidga 30 daqiqa ichida javob beramiz. Jonli efirdan keyin kelgan murojaatlarga ham shu tezlikda javob bering.

B2B savdoda video demolar uchun [TEH keysi](/blog/keys-teh-elektr-asboblar/)ni ko‘ring: elektr asboblari ulgurji savdosi onlayn savdoga chiqqan, Meta reklama kabinetlarimiz bo‘yicha o‘rtacha B2B lid narxi taxminan $1,89. Elektronika do‘konlari uchun bu ko‘rsatkich $0,39.

Videongiz ariza keltirishi uchun bepul audit kerakmi? [Ariza qoldiring](/ariza/).

## Cheklovlar va maxfiylik

OBS kompyuteringizda ishlaydi va yozuvlar sizning diskingizda qoladi. Xavf boshqa joyda: ekranda parol, mijoz telefon raqami, shaxsiy xabarlar ko‘rinib qolishi. Yozishdan oldin bildirishnomalarni o‘chiring (Do Not Disturb) va faqat kerakli oynani yozing. Jonli efirda efir kalitini hech kimga bermang.

Cheklovlar: OBS interfeysi boshlovchiga murakkab ko‘rinishi mumkin; kuchsiz kompyuterda sifatli efir qiyin; montaj imkoniyatlari yo‘q.

## Shartli misol: 15 daqiqalik CRM darsi

Shartli misol (raqamlar illyustratsiya uchun): menejerlarni CRM’ga o‘rgatish uchun 15 daqiqalik video. Sahna: ekran + kichik kamera. 1080p/30. Bitreyt 8000 Kb/s ≈ 60 MB/daqiqa, jami ≈ 0,9 GB. MKV’da yozasiz, so‘ng MP4 qilib Remux. Ichki jamoaga Telegram’ga yuborish uchun hajm katta bo‘lsa, videoni qisqartirish yoki 720p’ga tushirish kerak.

Natija: 10 ta yangi menejer bir xil darsni ko‘radi, rahbar bir xil narsani takrorlamaydi. Agar darsni oyiga 2–3 marta qaytadan tushirish kerak bo‘lsa (interfeys o‘zgarsa), qisqa 3–5 daqiqalik bo‘laklarga bo‘lish qulayroq.

## Savol-javob

### OBS Studio bepulmi?

Ha, rasmiy sayt uni bepul va ochiq manbali deb ataydi. Faqat obsproject.com saytidan yuklab oling.

### OBS Studio Android’da ishlaydimi?

Rasmiy saytda faqat Windows, macOS va Linux ko‘rsatilgan. Android uchun rasmiy versiya yo‘q.

### OBS Studio qaysi formatda yozgani yaxshi?

Rasmiy yozuv qo‘llanmasi MKV’ni tavsiya qiladi, chunki yozuv to‘satdan to‘xtasa ham fayl buzilmaydi; keyin MP4 ga Remux qilasiz.

### OBS Studio’da qora ekran chiqsa nima qilish kerak?

Window Capture yoki Game Capture’ni sinang, noutbukda to‘g‘ri videokartani tanlang, macOS’da ekran yozuviga ruxsat bering.

## Xulosa

OBS Studio — bepul, kuchli, lekin sozlash talab qiladigan vosita. Rasmiy saytdan yuklang, bitta sahna yig‘ing, 3 daqiqalik sinov yozuvi qiling va MKV’da yozing. Videolaringizni sotuvga bog‘lash kerak bo‘lsa, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Jonli efir orqali sotuv: Instagram va TikTok’da live savdo](/blog/jonli-efir-sotuv/)
- [YouTube biznes uchun: kanal, Shorts va uzun videolar](/blog/youtube-biznes-uchun/)
- [DaVinci Resolve nima: bepul va Studio farqi, Reels va subtitr](/blog/davinci-resolve-biznes-uchun/)
