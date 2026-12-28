---
title: OBS Studio nima: ekranni yozish va jonli efir, sozlamalar
description: OBS Studio nima va uni qayerdan xavfsiz yuklash: sahna yig‘ish qadamlari, yozuv sozlamalari jadvali, video hajmi hisobi, dars ssenariysi va qora ekran yechimi.
date: 2026-12-13
updated: 2026-12-23
slug: obs-studio-biznes-uchun
type: article
tags: obs studio, ekran yozish, jonli efir, o‘quv video, bepul dastur
key: obs-studio-biznes-uchun
rubric: video
cohort: quality
---

OBS Studio — bu kompyuter ekrani, kamera va mikrofonni video qilib yozadigan hamda jonli efirga uzatadigan bepul, ochiq manbali dastur. U Windows, macOS va Linux’da ishlaydi va faqat [obsproject.com](https://obsproject.com/download) rasmiy sahifasidan yuklanadi. Biznesda xodimlar uchun dars, mahsulot demosi va YouTube efirida kerak bo‘ladi.

## OBS Studio nima va qachon kerak bo‘ladi

Rasmiy sayt dasturni video yozish va jonli efir uchun bepul, ochiq manbali vosita deb ta’riflaydi. Loyihani Lain boshlagan va hissa qo‘shuvchilar jamoasi rivojlantiradi.

Ishlash mantig‘i oddiy: siz **sahna** (scene) yaratasiz va unga **manbalar** (sources) qo‘shasiz: ekran, bitta oyna, veb-kamera, mikrofon, logotip, matn. Keyin yozuvni yoki efirni boshlaysiz. OBS montaj dasturi emas: kesish va subtitr uchun alohida muharrir kerak bo‘ladi.

Qaysi vazifaga OBS mos, qaysinisiga ortiqcha ekanini quyidagi qaror jadvali ko‘rsatadi:

| Vazifa | OBS kerakmi | Sahnada nima bo‘ladi | Natija |
|---|---|---|---|
| Xodimga CRM darsi | Ha | Oyna + mikrofon + kichik kamera | MKV yozuv, keyin MP4 |
| Mahsulot yoki dastur demosi | Ha | Ekran + kamera + logotip | 3–5 daqiqalik video |
| YouTube’da vebinar | Ha | Slayd + kamera | Jonli efir va yozuv |
| Zoom’da sahnali taqdimot | Ha, virtual kamera bilan | Tayyor sahna | Suhbatda ko‘rinadi |
| Mijozga bir daqiqalik javob | Yo‘q | — | Telefon yoki tizim yozuvi yetadi |
| Telefonda Reels olish | Yo‘q | — | Telefon kamerasi |

## OBS Studio yuklab olish: faqat rasmiy sayt

2026-yil dekabr holatiga rasmiy sahifa 33.0.3 versiyani (29-oktyabr) ko‘rsatadi. Windows uchun Windows 10 va 11, macOS uchun 13.0 va undan yangisi yozilgan, Intel va Apple Silicon’ga alohida o‘rnatuvchi bor. Ubuntu va Flatpak yo‘riqnomasi ham shu sahifada.

O‘rnatish tartibi:

1. **Sahifani oching.** Manzil qatorida obsproject.com/download ekanini tekshiring.
2. **Tizimni tanlang.** Windows, Mac yoki Linux. Mac’da protsessoringizga mos tugmani bosing: Intel yoki Apple Silicon.
3. **O‘rnating.** Yuklangan faylni oching va ko‘rsatmalarni bajaring.
4. **Birinchi ishga tushirish.** Auto-Configuration Wizard ochiladi: faqat yozasizmi yoki efir ham qilasizmi, shuni tanlang.

Ko‘p so‘raladigan holatlar:

- **obs studio for mac**: ha, macOS uchun rasmiy variant bor.
- **obs studio windows 7**: yuklash sahifasida faqat Windows 10 va 11 ko‘rsatilgan. Eski tizim uchun noma’lum saytlardan “maxsus versiya” qidirmang.
- **obs studio for android**: rasmiy sahifada Android yo‘q. Shu nomdagi telefon ilovalari bu loyihaning mahsuloti emas.
- “crack”, “pro kalit” yoki pullik faollashtirish taklifi — soxta: dasturning o‘zi bepul.

## OBS Studio’da sahna tuzish: qadamma-qadam

Rasmiy [tezkor qo‘llanmaga](https://obsproject.com/kb/quick-start-guide) ko‘ra, dastur bo‘sh sahna bilan ochiladi, manbalar pastdagi Sources oynasidagi + tugmasi orqali qo‘shiladi. Tugma nomlari interfeys tiliga qarab boshqacha ko‘rinishi mumkin.

1. **Sahna yarating.** Unga vazifa nomini bering, masalan “CRM darsi”.
2. **Ekranni qo‘shing.** Windows va Linux’da Display Capture yoki Window Capture, macOS’da macOS Screen Capture. Bitta dastur yetarli bo‘lsa, oynani yozing: shaxsiy xabarlar kadrga tushmaydi.
3. **Kamerani qo‘shing.** Video Capture Device manbasini qo‘shib, o‘ng pastki burchakka kichraytiring.
4. **Ovozni tekshiring.** OBS sukut bo‘yicha kompyuter ovozi va mikrofonni oladi. Audio Mixer chiziqlari qimirlamasa, Settings → Audio bo‘limida qurilmani tanlang.
5. **Yozuv joyini belgilang.** Settings → Output bo‘limida papka, format va sifatni tekshiring.
6. **Sinov qiling.** Haqiqiy darsdan oldin bir necha daqiqa yozib, ovoz va matn o‘qilishini eshitib-ko‘ring.

Mac’da qo‘shimcha qadam bor. Rasmiy [ruxsatlar qo‘llanmasiga](https://obsproject.com/kb/macos-permissions-guide) ko‘ra, OBS Studio menyusidagi Review App Permissions orqali ekran yozuvi, kamera va mikrofonga ruxsat beriladi.

## OBS yozuv sozlamalari: jadval va hajm hisobi

Barcha kompyuterlar uchun yagona to‘g‘ri raqam yo‘q: protsessor, videokarta, ruxsat va sahna murakkabligi natijani o‘zgartiradi. Boshlang‘ich nuqta sifatida ustani (Tools → Auto-Configuration Wizard) ishga tushiring.

Rasmiy [apparat kodlovchi sahifasi](https://obsproject.com/kb/hardware-encoding) Intel Mac’da yozuv uchun quyidagi bitreytlarni misol qiladi:

| Ruxsat | FPS | Bitreyt (Kb/s) | Bir daqiqa hajmi, taxminan |
|---|---|---|---|
| 1280x720 | 30 | 3000 | 23 MB |
| 1280x720 | 60 | 6000 | 45 MB |
| 1920x1080 | 30 | 8000 | 60 MB |
| 1920x1080 | 60 | 16000 | 120 MB |

Oxirgi ustun hisob bilan topilgan: bitreyt ÷ 8 × 60 soniya, ovozsiz. Masalan, 1080p/30 da 20 daqiqalik dars taxminan 1,2 GB bo‘ladi. O‘nta shunday dars uchun kamida 12 GB bo‘sh joy qoldiring.

Kodlovchi tanlashda rasmiy sahifa protsessorni bo‘shatadigan apparat kodlovchini tavsiya qiladi: NVIDIA’da NVENC, AMD’da AMF, Intel’da QSV, Mac’da Apple VideoToolbox. Ekran darsida 60 FPS odatda kerak emas: 30 FPS faylni ikki baravar yengillashtiradi.

Format bo‘yicha [yozuv qo‘llanmasi](https://obsproject.com/kb/standard-recording-output-guide) MKV’ni tavsiya qiladi: yozuv kutilmaganda to‘xtasa ham butun fayl buzilmaydi. Tugagach, File → Remux Recordings orqali MP4 oling yoki sozlamada avtomatik remux’ni yoqing.

## Tayyor dars ssenariysi: nusxa olib ishlating

Uskunadan ko‘ra ssenariy muhimroq. Quyidagi shablon 5 daqiqalik ichki dars uchun:

- **0:00–0:15.** “Bu videodan keyin siz [vazifa]ni mustaqil bajarasiz.” Tayyor natijani ekranda ko‘rsating.
- **0:15–0:45.** Qachon kerak bo‘ladi va kim javobgar.
- **0:45–3:45.** 3–5 qadam. Har qadamda bitta bosish, bitta izoh.
- **3:45–4:30.** Eng ko‘p uchraydigan bitta xato va uni tuzatish.
- **4:30–5:00.** Xodim hozir bajaradigan mashq va savol beriladigan joy.

Fayl nomini qidiriladigan qilib qo‘ying: “CRM — yangi lid kiritish — 2026-12”. Interfeys o‘zgarsa, butun kursni emas, bitta qisqa videoni qayta yozasiz.

## Hisob: yozib olingan dars qancha vaqt tejaydi

Shartli misol, raqamlar illyustratsiya uchun. Rahbar yoki katta menejerning oylik ish haqi 8 800 000 so‘m, oyiga 176 ish soati: bir soati 50 000 so‘m.

| Holat | Ustozning vaqti | Qiymati |
|---|---|---|
| Har bir yangi xodimga og‘zaki 2 soat, yiliga 10 kishi | 20 soat | 1 000 000 so‘m |
| Bir marta dars yozish: ssenariy 2 soat, yozuv va qayta ko‘rish 1 soat | 3 soat | 150 000 so‘m |
| Darsdan keyin har kishiga 20 daqiqa savol-javob | 3 soat 20 daqiqa | taxminan 167 000 so‘m |

Farq yiliga taxminan 683 000 so‘m, bu bitta mavzu uchun. Mavzu beshta bo‘lsa, hisob boshqacha ko‘rinadi. Lekin bitta xodim olsangiz va jarayon har oy o‘zgarsa, video yozish o‘zini oqlamasligi mumkin.

## Level Marketing tajribasi: o‘quv va demo videoni sotuvga ulash

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis (target, SMM, video, analitika) va 200 dan ko‘p loyiha. Meta reklama kabinetlarida $700 000 dan ortiq byudjet boshqarganmiz.

O‘z reklama videolarimizdan taxminan 3 000 tasini matnga aylantirib, hook rate, hold rate va lid narxini solishtirganmiz; hook va davomiylik qoidalarimiz shu ishdan chiqqan. Ekran yozuvidan reklama parchasi tayyorlayotganlarga maslahatimiz: natijani birinchi soniyalarda ko‘rsating, menyu bo‘ylab sayohatdan boshlamang.

Ichki dars va reklama videosi ikki xil vazifani bajaradi. Birinchisi jamoani o‘rgatadi va shoshilmaydi, ikkinchisi begona odamni to‘xtatishi kerak. Avval to‘liq darsni yozing, keyin undan 20–30 soniyalik alohida parcha ajrating va boshiga yangi gap yozing. Ekranda mijoz ismi yoki raqami qolmaganini tekshirmasdan reklamaga qo‘ymang.

Video qayergadir olib borishi ham kerak. Lid formasi yoki sahifa bo‘lmasa, ko‘rishlar bor, ariza yo‘q. Arizaga tez javob bering: bizda yangi lidga 30 daqiqa ichida javob qaytariladi, Reels esa 48 soatda tayyorlanadi. Efirdan keyin yozganlarni ham xuddi shunday navbatsiz qabul qiling.

B2B’da demo video qanday muhitda ishlashini [TEH keysi](/blog/keys-teh-elektr-asboblar/) misolida ko‘ring. Reklama kabinetlarimiz bo‘yicha B2B lid-formasidagi bitta lid o‘rtacha $1,89 turadi; bu sotuv narxi emas, faqat reklama raqami.

Videongiz ariza keltirishi uchun nimani o‘zgartirishni bilmoqchimisiz? [Bepul auditga ariza qoldiring](/ariza/).

## OBS virtual kamerasi: Zoom va Meet’da sahnani ko‘rsatish

Yozmasdan, sahnani videoqo‘ng‘iroqda ko‘rsatish ham mumkin. Rasmiy [virtual kamera qo‘llanmasiga](https://obsproject.com/kb/virtual-camera-guide) ko‘ra, Controls panelidagi Start Virtual Camera tugmasi OBS tasvirini veb-kamera sifatida beradi. Keyin [Zoom](/blog/zoom-biznes-uchun/) yoki boshqa dasturning kamera ro‘yxatidan OBS’ni tanlaysiz.

Bu slayd, mahsulot kadri va yuzingizni bitta oynada ko‘rsatishda qulay. Mac’da tizim birinchi marta kengaytmani bloklashi mumkin; System Settings’da ruxsat berib, OBS’ni qayta oching.

## OBS’da qora ekran va lag: nima qilish kerak

| Muammo | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Qora ekran (Windows) | Ikki videokartali noutbuk yoki mos kelmagan manba | Window Capture’ni sinang; Windows grafik sozlamalarida OBS’ga boshqa videokartani bering |
| Qora ekran (macOS) | Ekran yozuviga ruxsat yo‘q | Review App Permissions orqali ruxsat bering, dasturni qayta oching |
| “Encoding overloaded” yozuvi | Videokarta yoki protsessor band | Ortiqcha dasturlarni yoping, chiqish ruxsatini kamaytiring, sahnani soddalashtiring |
| Windows’da kadr tushishi | GPU resursi yetmayapti | OBS’ni administrator sifatida ishga tushiring |
| Ovoz yozilmagan | Noto‘g‘ri mikrofon | Settings → Audio, so‘ng Audio Mixer’ni tekshiring |
| Fayl ochilmaydi | MP4 yozuvi uzilib qolgan | Keyingi safar MKV’da yozib, remux qiling |

Administrator rejimi va yuklamani kamaytirish bo‘yicha batafsil ro‘yxat rasmiy [unumdorlik qo‘llanmasida](https://obsproject.com/kb/encoding-performance-troubleshooting) berilgan.

## Ko‘p qilinadigan xatolar

- **Sinovsiz yozish.** 40 daqiqadan keyin mikrofon o‘chiq ekanini bilish eng qimmat xato.
- **Butun ekranni yozish.** Telegram bildirishnomasi, parol menejeri yoki mijoz bazasi kadrda qoladi.
- **Mayda shrift.** Telefonda ko‘riladigan dars uchun brauzerni kattalashtirib yozing.
- **Bir soatlik bitta video.** Kerakli joyni hech kim topmaydi: mavzuga bo‘ling.
- **Efir kalitini ko‘rsatib qo‘yish.** Kalit kimda bo‘lsa, kanalingizda efir qila oladi.

## OBS Studio, StreamYard, Loom va tizim yozuvi

| Mezon | OBS Studio | StreamYard | Loom | Tizimning ekran yozuvi |
|---|---|---|---|---|
| Qayerda ishlaydi | O‘rnatiladigan dastur | Brauzer | Brauzer kengaytmasi va ilova | Operatsion tizim ichida |
| Kuchli tomoni | Sahna va sifat ustidan nazorat | Mehmonli efir | Tez video xabar | Darhol yozish |
| O‘rganish | Biroz vaqt oladi | Oson | Juda oson | Eng oson |

Boshqa vositalarning narxi o‘zgarib turadi, rasmiy sahifasidan tekshiring. Batafsil: [StreamYard](/blog/streamyard-biznes-uchun/) va [Loom AI](/blog/loom-ai-biznes-uchun/). Yozilgan videoni kesish va subtitr qo‘yish uchun [DaVinci Resolve](/blog/davinci-resolve-biznes-uchun/) mos keladi.

## Cheklovlar va maxfiylik

Yozuv kompyuteringiz diskida saqlanadi, shuning uchun zaxira nusxa o‘zingizdan. Kuchsiz noutbukda yuqori sifatli efir qiyin. Montaj, subtitr va bulutga avtomatik yuklash kabi vazifalarni OBS o‘z zimmasiga olmaydi.

Yozishdan oldin “Bezovta qilmang” rejimini yoqing, keraksiz oynalarni yoping. Suhbat yoki mijoz ma’lumoti yoziladigan bo‘lsa, ishtirokchilarni ogohlantiring va roziligini oling.

## Savol-javob

### OBS Studio bepulmi?

Ha. Rasmiy sayt uni bepul va ochiq manbali deb ataydi, obuna yoki faollashtirish kaliti yo‘q.

### OBS Studio Android’da ishlaydimi?

Rasmiy yuklash sahifasida faqat Windows, macOS va Linux bor. Telefon ekranini yozish uchun telefonning o‘z funksiyasidan foydalaning.

### OBS Studio qaysi formatda yozgani yaxshi?

MKV’da. Yozuv uzilsa ham fayl saqlanadi, keyin File → Remux Recordings bilan MP4 olasiz.

### Efirni YouTube’ga qanday chiqaraman?

Settings → Stream bo‘limida xizmatni tanlab, kanalingizdagi efir kalitini kiritasiz. Kanalni yuritish haqida: [YouTube biznes uchun](/blog/youtube-biznes-uchun/).

## Xulosa

OBS Studio pul so‘ramaydi, lekin yarim soat sozlash va bitta sinov yozuvini talab qiladi. Bitta vazifani tanlang, bitta sahna yig‘ing, yuqoridagi ssenariy bilan 5 daqiqalik dars yozing. Videolarni reklama va sotuvga ulash kerak bo‘lsa, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Jonli efir orqali sotuv: Instagram va TikTok’da live savdo](/blog/jonli-efir-sotuv/)
- [YouTube biznes uchun: kanal, Shorts va uzun videolar](/blog/youtube-biznes-uchun/)
- [DaVinci Resolve nima: bepul va Studio farqi, Reels va subtitr](/blog/davinci-resolve-biznes-uchun/)
