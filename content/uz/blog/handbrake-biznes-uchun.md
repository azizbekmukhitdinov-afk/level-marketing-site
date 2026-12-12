---
title: HandBrake nima: videoni siqish sozlamalari va 3 ish usuli
description: HandBrake nima, rasmiy yuklab olish, RF sifat qiymatlari, MOV’ni MP4’ga o‘tkazish va saytga video siqishning hisobli misoli. 2026-yil dekabr holati.
date: 2026-12-13
slug: handbrake-biznes-uchun
type: article
tags: handbrake, video siqish, mp4, sayt videosi, montaj
key: handbrake-biznes-uchun
rubric: video
---

HandBrake — bu videoni bir formatdan boshqasiga o‘tkazadigan va hajmini kichraytiradigan bepul, ochiq kodli dastur (video transkoder). U Windows, Mac va Linux’da ishlaydi, rasmiy sayti handbrake.fr. Telefonda olingan 2 GB’lik video faylini saytga, Telegram’ga yoki mijozga yuborish uchun 40–100 MB’lik MP4 faylga aylantirish kerak bo‘lsa, aynan shu ish uchun mos.

## HandBrake nima va kim yaratgan

HandBrake’ning rasmiy sahifasida u ko‘ngillilar yaratgan ochiq kodli vosita sifatida tavsiflangan: deyarli har qanday formatdagi videoni zamonaviy, keng qo‘llab-quvvatlanadigan kodeklarga o‘tkazadi. 2026-yil dekabr holatiga rasmiy saytda 1.11.2 versiyasi ko‘rsatilgan, platformalar — Windows, Mac, Linux ([handbrake.fr](https://handbrake.fr/)).

Muhim farq: HandBrake montaj dasturi emas. Unda taymline, subtitr yoki musiqa qo‘yish yo‘q. U tayyor videoni olib, "o‘ramini" almashtiradi va siqadi. Montajni CapCut yoki boshqa muharrirda qilasiz, keyin eksport qilingan faylni kerak bo‘lsa HandBrake’dan o‘tkazasiz. Muharrirlar haqida: [CapCut AI nima: biznes uchun subtitr va video imkoniyatlari](/blog/capcut-ai-biznes-uchun/) va [DaVinci Resolve nima: bepul va Studio farqi, Reels va subtitr](/blog/davinci-resolve-biznes-uchun/).

HandBrake’da AI funksiyalari yo‘q: rasmiy sahifada sun’iy intellekt vositalari ko‘rsatilmagan. Tavsif, subtitr yoki ssenariy kerak bo‘lsa, ChatGPT, Claude yoki Gemini kabi tashqi vositalardan alohida foydalaniladi.

## HandBrake’ni qayerdan yuklab olish xavfsiz

Faqat rasmiy saytdan. HandBrake hujjatlarida handbrake.fr "yagona rasmiy yuklab olish manbai" deb yozilgan, ya’ni boshqa saytlardan olingan o‘rnatuvchilar rasmiy emas ([download and install](https://handbrake.fr/docs/en/latest/get-handbrake/download-and-install.html)). Dastur bepul, shuning uchun to‘lov so‘raydigan sahifa — signal.

Qisqa tartib:

1. handbrake.fr’ni oching va o‘z tizimingiz (Windows, Mac) uchun yuklab oling.
2. Sahifada e’lon qilingan nazorat yig‘indisi (SHA256) bilan faylni solishtiring: Mac’da `shasum -a 256`, Windows’da `certutil -hashfile fayl SHA256`.
3. Windows’da dastur Microsoft .NET Desktop Runtime talab qiladi; rasmiy hujjat to‘g‘ri versiyaga havola beradi.
4. Mac’da disk obrazini ochib, dasturni Applications papkasiga tortasiz.

"HandBrake online" deb qidirsangiz, brauzerda ishlaydigan boshqa saytlar chiqadi; ular HandBrake’ga tegishli emas. Mijoz videosini noma’lum onlayn siqish saytiga yuklashdan oldin, fayl o‘sha serverga ketishini hisobga oling.

## HandBrake sozlamalari: preset, RF, o‘lcham va fps

Dastur oynasida o‘zgartirishga arziydigan faqat to‘rtta narsa bor.

**Preset.** Chap tomondagi tayyor sozlamalar ro‘yxati. Ko‘pchilik hollarda "Fast 1080p30" yetarli. Sayt fon videosi uchun "Fast 720p30"ni olish mumkin.

**RF (Constant Quality).** Bu "sifat sirg‘anchig‘i". Qoida teskari: RF raqami kichik bo‘lsa sifat yuqori va fayl katta. HandBrake hujjatlari x264 va x265 uchun taxminan quyidagicha yo‘l qo‘yadi ([quality guide](https://handbrake.fr/docs/en/latest/workflow/adjust-quality.html)):

| Video o‘lchami | Tavsiya etilgan RF |
|---|---|
| 480p | 18–22 |
| 720p | 19–23 |
| 1080p | 20–24 |
| 4K (2160p) | 22–28 |

Amaliy qoida: 1080p uchun RF 22 bilan boshlang, 20 soniyalik namunani siqing, ekranda ko‘rib, kerak bo‘lsa 24 ga ko‘taring.

**O‘lcham (Dimensions).** Saytda 1080p’dan katta video kamdan-kam kerak. 4K’ni 1080p’ga tushirish hajmni bir necha barobar kamaytiradi.

**Kadr tezligi (fps).** "Same as source" (manba bilan bir xil) qoldiring. 30 fps’li videoni 60 ga "oshirish" sifatni yaxshilamaydi, faqat hajmni oshiradi.

## Hisobli misol: 4K telefon videosini sayt uchun siqish

Quyidagi raqamlar shartli misol, sizning faylingizda boshqacha chiqadi.

Faraz qilaylik, telefonda 4K, 30 fps, 90 soniyalik video yozildi va fayl 700 MB chiqdi. Saytning bosh sahifasida fon sifatida ishlatmoqchisiz.

| Variant | Parametrlar | Taxminiy hajm |
|---|---|---|
| Asl fayl | 4K, 30 fps | 700 MB |
| Telegram/mijoz uchun | 1080p, RF 24 | ~60 MB |
| Sayt fon videosi | 720p, RF 26, ovozsiz | ~12 MB |

Hisob usuli: fayl hajmi ≈ bitreyt × davomiylik / 8. Agar siqilgan videoning o‘rtacha bitreyti 5 Mbit/s bo‘lsa, 90 soniya = 5 × 90 / 8 ≈ 56 MB. Bitreyt 1 Mbit/s bo‘lsa ≈ 11 MB. Shuning uchun sayt fon videosi uchun ovozni o‘chirib, 720p va yuqori RF tanlash hajmni 50 martagacha kamaytiradi.

Nega bu muhim: og‘ir bosh sahifa reklamadan kelgan mijozni yo‘qotadi. Batafsil: [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/).

## 3 vazifa: HandBrake biznesda qayerda kerak

**1. Sayt fon videosini siqish.** Oching: Open Source → videoni tanlang → Preset "Fast 720p30" → Audio yorlig‘ida trekni olib tashlang → Summary’da format MP4 → Browse bilan nom bering → Start Encode. Fon videoni 5–15 soniya va 10 MB atrofida saqlash maqsadga muvofiq.

**2. MOV’ni MP4’ga o‘tkazish.** iPhone yoki kameradan kelgan MOV ba’zi saytlar, CRM va eski kompyuterlarda ochilmaydi. Format MP4, kodek H.264 (x264) tanlansa, deyarli hamma joyda ochiladi. Video qayta kodlanadi, shuning uchun sifat bir oz o‘zgaradi, RF 20–22 qo‘ying.

**3. Ko‘p fayl navbati (batch).** Bir nechta videoni qo‘shib, "Add to Queue" tugmasi bilan navbatga tizing, so‘ng "Start Queue". Kechasi kompyuter 20 ta mijoz videolarini siqib qo‘yadi. Preset bir xil bo‘lsa, natija bir xil bo‘ladi.

## Instagram va YouTube’ga yuklashdan oldin siqish kerakmi

Odatda yo‘q. Platformalar yuklangan videoni baribir o‘z formatlariga qayta kodlaydi. Siz oldindan qattiq siqsangiz, ikki marta siqilgan, xira video chiqadi. YouTube yordam sahifasi tavsiya etilgan yuklash sozlamalarini beradi: MP4, H.264, moov atom boshida, 1080p SDR uchun 24–30 fps’da taxminan 8 Mbit/s, 48–60 fps’da 12 Mbit/s ([YouTube: recommended upload encoding settings](https://support.google.com/youtube/answer/1722171)). Instagram Reels uchun joriy talablarni Instagram yordam markazida tekshiring, chunki ular o‘zgarib turadi.

Qoida: platformaga yuklanadigan fayl "yaxshi sifatli, lekin haddan tashqari katta emas" bo‘lsin (1080 × 1920, H.264, MP4). HandBrake esa asosan platformadan tashqari yuboriladigan fayllar uchun: sayt, Telegram, pochta, mijozga tasdiq. Reels g‘oyalari uchun [Instagram Reels shablonlari: trend shablon yoki o‘zingizniki](/blog/instagram-reels-shablonlari/).

## HandBrake, CapCut eksporti va onlayn siqish saytlari: farqi

| Mezon | HandBrake | Muharrir eksporti (masalan, CapCut) | Onlayn siqish saytlari |
|---|---|---|---|
| Narx | Bepul, ochiq kod | Dasturga qarab | Ko‘pincha bepul, cheklov bilan |
| Fayl qayerga ketadi | Kompyuterda qoladi | Kompyuter/telefonda | Begona serverga yuklanadi |
| Sozlash aniqligi | RF, o‘lcham, fps, navbat | Oddiy variantlar | Odatda bitta slayder |
| Montaj | Yo‘q | Bor | Yo‘q |
| Katta fayl | Muammo emas | Dasturga bog‘liq | Hajm limiti bor |

Mijozning tasdiqlanmagan reklama videoi yoki hujjatli videosi bo‘lsa, kompyuterda ishlaydigan variant maxfiylik nuqtai nazaridan qulayroq.

## Level Marketing tajribasi: video hajmi va natija

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi. Jamoamizda 25 dan ortiq mutaxassis (targetolog, SMM, video, analitika) bor, Meta reklama kabinetlarida 600 000 dollardan ortiq byudjetni boshqarganmiz.

Video bilan ishlashda ikkita raqam bizga doim kerak. Birinchisi: o‘zimizning taxminan 3 000 ta reklama videomizni transkripsiya qilib, hook rate, hold rate va lid narxini solishtirdik. Shundan videoning birinchi soniyalari va uzunligi haqidagi qoidalarimiz chiqdi. Xulosa amaliy: siqish sifatni emas, hajmni boshqarish uchun, videoning ta’sirini esa boshlanishi va mazmuni belgilaydi. Chiroyli, lekin 8 soniyada hech narsa demaydigan video HandBrake’dan keyin ham sotmaydi.

Ikkinchisi: Reels’ni 48 soat ichida tayyorlaymiz, lidga 30 daqiqa ichida javob beramiz. Sayt va reklama sahifasi sekin yuklansa, bu tezlik ma’nosiz qoladi: reklamadan kelgan odam video yuklanishini kutmay, yopib ketadi. Shuning uchun sahifadagi video hajmini siqib, sinab ko‘rish tavsiya etiladi.

Meta reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi nishaga qarab farq qiladi:

| Nisha | O‘rtacha lid narxi (CPL) |
|---|---|
| Elektronika va asboblar do‘konlari | $0,39 |
| Klinikalar va tibbiyot | $0,49 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |

Bu reklama raqamlari, sotuv emas. Videoli kontent bilan ishlaganimizga misol: [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/). Videongiz sifati va saytingiz tezligini bepul audit bilan ko‘rib chiqamiz: [bepul audit uchun ariza](/ariza/).

## HandBrake’da ko‘p uchraydigan xatolar

- **Hammasini bir xil RF’da siqish.** 4K uchun 22–28, 480p uchun 18–22 oralig‘i tavsiya etilgan, ya’ni bitta raqam hamma o‘lchamga to‘g‘ri kelmaydi.
- **Siqilgan faylni yana siqish.** Har safar sifat pasayadi. Asl faylni saqlang, har safar undan boshlang.
- **Ovozni tekshirmaslik.** Audio yorlig‘ida treklar to‘g‘ri tanlanganini ko‘ring, aks holda video ovozsiz chiqishi mumkin.
- **Telefonda "Variable framerate" muammosi.** Telefon videosida kadr tezligi o‘zgaruvchan bo‘lsa, ovoz va tasvir siljishi mumkin; HandBrake’da "Constant framerate" va manba fps’ini tanlash buni oldini oladi.
- **Rasmiy bo‘lmagan sayt.** Yuklashdan oldin manzil handbrake.fr ekanini tekshiring.

## Siqishdan keyingi tekshiruv ro‘yxati

Faylni mijozga yuborishdan yoki saytga qo‘yishdan oldin beshta narsani tekshiring:

- Video telefon va kompyuterda ochiladi, ovoz va tasvir mos keladi.
- Kadrdagi matn va logotip o‘qiladi, qorong‘i sahnalarda tasvir "bulg‘anib" ketmagan.
- Hajm kanalga mos: sayt uchun o‘nlab megabayt ham ko‘p, Telegram va pochta uchun biriktirma limitini tekshiring.
- Asl fayl alohida saqlangan va nomlangan, tuzatishda tayyor faylni qayta siqmaslik uchun.
- Fayl nomi tushunarli: mijoz, sana, versiya (masalan, `mijoz_reels_2026-12-13_v2.mp4`).

Bu besh daqiqalik tekshiruv "ochilmayapti" va "ovoz yo‘qoldi" degan yozishmalarni tejaydi.

## Savol-javob

### HandBrake bepulmi?

Ha, rasmiy sahifada u bepul va ochiq kodli dastur sifatida ko‘rsatilgan. Qo‘shimcha litsenziya shartlari uchun loyihaning GitHub sahifasiga qarang.

### HandBrake’da MOV’ni MP4’ga qanday o‘tkazaman?

Faylni oching, Summary yorlig‘ida Format: MP4 tanlang, Video yorlig‘ida kodek H.264 (x264), RF 20–22 qo‘ying, nom bering va Start Encode bosing.

### HandBrake Mac uchun bormi?

Ha. Mac uchun disk obrazi handbrake.fr’da, o‘rnatish uchun dasturni Applications papkasiga tortish kifoya. Mac tizim talablari rasmiy "System requirements" sahifasida.

### Instagram’ga yuklashdan oldin siqish kerakmi?

Odatda kerak emas, platforma o‘zi qayta kodlaydi. Faqat fayl juda katta bo‘lsa, 1080 × 1920 MP4’ga tushiring va joriy talablarni Instagram yordam markazidan tekshiring.

## Xulosa

HandBrake — oddiy, bepul va kompyuteringizda ishlaydigan vosita: sayt, Telegram va mijozga yuborish uchun videoni 10–60 MB’ga tushiradi. Platformaga yuklanadigan videolarni ortiqcha siqmang, videoning kuchi esa hajmda emas, birinchi soniyalarda. Reklama videolari va sayt tezligini birga ko‘rib chiqmoqchi bo‘lsangiz, Level Marketing bepul auditga tayyor.

## Shu mavzuda yana

- [CapCut AI nima: biznes uchun subtitr va video imkoniyatlari](/blog/capcut-ai-biznes-uchun/)
- [DaVinci Resolve nima: bepul va Studio farqi, Reels va subtitr](/blog/davinci-resolve-biznes-uchun/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
