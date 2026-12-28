---
title: Jitsi Meet nima: bepul video qo‘ng‘iroq, o‘z serveri va maxfiylik
description: Jitsi Meet nima, hisobsiz kirish, o‘z serveriga o‘rnatish, yozib olish va maxfiylik qoidalari, Zoom va Meet bilan jadval hamda uchrashuv ro‘yxati (2026-dekabr).
date: 2026-12-13
slug: jitsi-meet-biznes-uchun
type: article
tags: Jitsi Meet, video aloqa, onlayn uchrashuv, ochiq kodli dastur, maxfiylik
key: jitsi-meet-biznes-uchun
rubric: biznes
---

Jitsi Meet — bepul va ochiq kodli (open source) video uchrashuv xizmati: mijoz havolani bosadi va hisob ochmasdan uchrashuvga kiradi. Rasmiy jitsi.org sahifasida u "to‘liq shifrlangan, 100% ochiq kod" deb ta’riflanadi. Xizmatni o‘zingizning serveringizga o‘rnatish ham mumkin, shunda qo‘ng‘iroqlar kompaniya serverida qoladi.

## Jitsi nima va kim yaratgan (jitsi nima, jitsi meet bu)

Jitsi — video aloqa loyihalari to‘plami, Jitsi Meet esa uning brauzer va ilova ko‘rinishidagi uchrashuv qismi. Rasmiy sahifada "Jitsi — 8x8, Inc. savdo belgisi" deb yozilgan, 8x8 esa Jitsi’ni yaratgan jamoadan pullik JaaS (Jitsi as a Service) xizmatini ham taklif qiladi. Ya’ni bitta nom ostida uchta narsa bor:

- ochiq kodli dastur (uni bepul yuklab, o‘z serveringizda ishlatish mumkin);
- meet.jit.si — jamoat serveri, odamlar havola yaratib darhol uchrashadi;
- JaaS — 8x8 ning pullik, boshqariladigan versiyasi (narxi uchun 8x8 rasmiy sahifasini ko‘ring).

Rasmiy sahifada sanab o‘tilgan imkoniyatlar: ekranni ulashish, maxsus havola (URL) orqali taklif, chat, Etherpad orqali birgalikda hujjat tahrirlash, HD audio va standart shifrlash. Sun’iy intellekt funksiyalari rasmiy jitsi.org sahifasida ko‘rsatilmagan; quyida AI’ni uchrashuvdan keyin tashqi vosita bilan qanday ishlatish aytilgan.

## Jitsi Meet online: ro‘yxatdan o‘tmasdan kirish (jitsi meet online)

Jitsi Meet online ishlatish uchun brauzerda meet.jit.si’ni oching, uchrashuv nomini yozing va "Start meeting" tugmasini bosing. Rasmiy sahifada hisob kerak emasligi aytilgan. Mijozga faqat havola yuborasiz.

Bitta xavfsizlik nuqtasi muhim. Jitsi’ning o‘z xavfsizlik sahifasiga ko‘ra, uchrashuv nomi kirish kaliti vazifasini bajaradi: nomni bilgan odam kirishga urinishi mumkin. Shuning uchun "uchrashuv", "demo" kabi oddiy nom qo‘ymang, tasodifiy nom yozing (masalan, 12 ta belgi), parol qo‘ying va uchrashuvni kutish zali bilan boshqaring. Parol oxirgi qatnashchi chiqqach qayta o‘rnatiladi, shuning uchun har uchrashuvga yangidan qo‘yiladi.

meet.jit.si jamoat serverining qatnashchi soni va vaqt limitlari rasmiy jitsi.org sahifasida yozilmagan; ular xizmat shartlari (Terms) sahifasida bo‘lishi mumkin. Muhim mijoz bilan uchrashuvdan oldin shartlarni o‘qing va 3–4 kishi bilan sinov qo‘ng‘irog‘i qiling.

## Jitsi Meet yuklab olish va o‘rnatish

Kompyuter uchun brauzer yetarli. Mobil ilova va ish stoli (Electron) mijozi uchun faqat jitsi.org rasmiy sahifasidagi havolalarni yoki App Store va Google Play’ni ishlating. Telegram’da tarqatilayotgan "pullik versiya bepul" fayllarini yuklamang: dastur bepul bo‘lgani uchun "buzilgan" versiyaga hech qanday ehtiyoj yo‘q.

Ilovada interfeys tilini rasmiy dastur sozlamalarida tekshiring: rasmiy sahifa o‘zbek tilini kafolatlamaydi. Rus tili esa ko‘pchilik mijoz uchun tushunarli bo‘ladi, ammo bu ham ilovada ko‘rib chiqiladi.

## O‘z serverida Jitsi: qo‘ng‘iroqlar kompaniyada qoladi

Jitsi’ning asosiy o‘ziga xosligi shu: o‘z serveringizga o‘rnatsangiz, uchrashuv trafigi uchinchi tomon xizmatidan o‘tmaydi. Rasmiy qo‘llanmaga (jitsi.github.io/handbook) ko‘ra, o‘rnatish uchun quyidagilar kerak:

| Talab | Rasmiy qo‘llanmadagi qiymat |
|---|---|
| Operatsion tizim | Debian 12 yoki yangiroq, Ubuntu 24.04 yoki yangiroq |
| Domen | masalan, meet.sizningdomen.uz, serverning ochiq IP manziliga A yozuvi |
| Portlar | 80/TCP va 443/TCP (veb va sertifikat), 10000/UDP (audio va video), 5349/TCP (UDP bloklansa zaxira) |
| Sertifikat | Let’s Encrypt tavsiya etiladi; o‘z-o‘zidan imzolangan sertifikat mobil ilovalarda ishlamaydi |
| Yozib olish | alohida komponent (Jibri); tez o‘rnatish qo‘llanmasida yozilmagan |

Bu ishni IT-mutaxassis qiladi, egasi esa uchta savolni beradi: server kimning hisobida turadi, zaxira nusxa bormi, yangilanishlarni kim kuzatadi. 8x8 o‘zi o‘rnatgan (self-hosted) Jitsi uchun tijorat qo‘llab-quvvatlash ko‘rsatmasligini ularning ma’lumotlari bildiradi, shuning uchun nosozlikda javobgar o‘zingizning mutaxassis bo‘ladi.

Shaxsiy ma’lumotlar qayerda saqlanishi qonun masalasi: O‘zbekiston qonunchiligidagi talablarni lex.uz’da yoki yurist bilan tekshiring, bu yerda yuridik maslahat berilmaydi.

## Yozib olish va maxfiylik (jitsi meet recording)

Yozib olish jamoat serverida ham, o‘z serveringizda ham boshqacha ishlaydi, shuning uchun uni uchrashuvdan oldin sinab ko‘ring. O‘z serveringizda yozuv uchun alohida Jibri komponenti kerak; 8x8’ning JaaS xizmatida yozib olish rasmiy 8x8 ma’lumotlariga ko‘ra qo‘shimcha pullik imkoniyat.

Maxfiylik qoidalari (qonuniy maslahat emas, ish tartibi):

1. Yozishdan oldin qatnashchilarga ogohlantiring va rozilik so‘rang. Ovoz va yuz — shaxsiy ma’lumot.
2. Yozuvni umumiy papkaga emas, faqat kerakli odamlarga ochiq papkaga saqlang.
3. Saqlash muddatini belgilang (masalan, 90 kun), keyin o‘chiring.
4. Shifrlash chegarasi: Jitsi sahifasiga ko‘ra, E2EE faqat Chromium 83+ brauzerlarida va faqat audio, video, ekran ulashishni qamraydi; chat va so‘rovnomalar qamralmaydi.

## Uchta ish stsenariysi

### 1. Mijozga taklif taqdimoti

Tayyorgarlik: taqdimotni oldindan yuklab qo‘ying, "ekranni ulashish" tugmasini sinang, mijozga havola va parolni bir xabarda yuboring. Uchrashuvdan keyin darrov yozma xulosa yuboring: kelishilgan narsalar, muddat va keyingi qadam.

### 2. Masofadagi xodimlar bilan yig‘ilish

Qisqa kunlik yig‘ilishlar uchun bitta doimiy xona nomi (tasodifiy, parolli) ishlaydi. Qoidasi: kun tartibi uchrashuvdan oldin chatda, 15 daqiqa, yakunda har bir vazifaga mas’ul odam va muddat.

### 3. Onlayn konsultatsiya

Shifokor, yurist, trener uchun: har mijozga alohida xona nomi, kutish zali, yozuv faqat mijoz roziligi bilan. Sog‘liq va moliyaviy ma’lumotlar bo‘lsa, jamoat serveri o‘rniga o‘z serverini ko‘rib chiqing.

## Uchrashuvdan keyin AI: nusxa ko‘chirish uchun so‘rov

Jitsi o‘zi AI xulosa yozmaydi (rasmiy sahifada bunday funksiya ko‘rsatilmagan). Yozuv yoki qaydlaringiz bo‘lsa, ChatGPT, Claude yoki Gemini’dan foydalanish mumkin:

> Quyida uchrashuv qaydlari. Qisqa xulosa yoz: 1) qaror qilingan narsalar, 2) vazifalar jadvali (vazifa, mas’ul, muddat), 3) ochiq savollar. Qaydda yo‘q narsani qo‘shma.

Ehtiyot: mijozning shaxsiy va tijorat ma’lumotini tashqi AI’ga yuborishdan oldin rozilik oling yoki ismlarni olib tashlang.

## Level Marketing tajribasi: onlayn uchrashuv va mijoz bilan aloqa tartibi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi, 25 dan ortiq mutaxassis va 30 dan ortiq brend bilan. 200 dan ortiq loyiha doirasida reklama byudjetlarida 700 000 dollardan ortiq mablag‘ni boshqarganmiz.

Video uchrashuv vositasi tanlashda bizning tajribamizdagi bitta raqam foydali: lidga 30 daqiqa ichida javob berish qoidasi. Mijoz so‘rov qoldirgach birinchi javob tezligi muloqotning yo‘nalishini belgilaydi, shuning uchun uchrashuv havolasi tayyor turishi kerak: taklif yuborilgach mijoz bir bosishda kira olsin. Havola, parol va vaqt bitta xabarda bo‘lsin.

Ikkinchi qoidamiz hisobotga tegishli: biz oylik hisobotni mijozning ofisida shaxsan taqdim etamiz. Agar mijozingiz boshqa shaharda yoki mamlakatda bo‘lsa, bunday uchrashuvni onlayn o‘tkazing va tuzilishini saqlang: avval raqamlar, keyin xulosa, oxirida keyingi oy rejasi. Uchrashuvdan oldin ekranni ulashishni sinang.

Ishimiz 6 bosqichdan iborat: brif va A nuqta, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta. Har bosqich oxirida qisqa onlayn yoki oflayn uchrashuv foydali. Uchrashuv vositasi kam ahamiyatli, undagi kun tartibi esa muhim.

| Qoida | Nima qilish |
|---|---|
| Lidga javob | 30 daqiqa ichida, uchrashuv havolasi bilan |
| Hisobot | oyiga bir marta, raqamlar va xulosa |
| Uchrashuv oxiri | vazifa, mas’ul va muddat yozma |

Biznesingizda mijozlar bilan aloqa tartibini birgalikda ko‘rib chiqish uchun [bepul audit uchun so‘rov qoldiring](/ariza/).

## Jitsi Meet, Zoom va Google Meet: neytral taqqoslash

Quyida rasmiy sahifalarda tekshiriladigan mezonlar. Narxlar va limitlar o‘zgaradi: qaror qilishdan oldin o‘zingiz tekshiring.

| Mezon | Jitsi Meet | Zoom | Google Meet |
|---|---|---|---|
| Kirish uchun hisob | jitsi.org: shart emas | hisob bilan uchrashuv yaratiladi, qatnashchi havola bilan kiradi | Google hisobi bilan yaratiladi |
| Ochiq kod | ha | yo‘q | yo‘q |
| O‘z serveri | mumkin | yo‘q | yo‘q |
| Rasmiy AI yordamchi | rasmiy sahifada ko‘rsatilmagan | bor, [Zoom AI Companion](/blog/zoom-ai-companion-biznes-uchun/) | tarifga bog‘liq, [Google Meet](/blog/google-meet-biznes-uchun/) |
| Qo‘llab-quvvatlash | jamiyat; tijorat uchun 8x8 JaaS | tijorat | tijorat |

Batafsil: [Zoom nima: bepul 40 daqiqa, tariflar va xavfsizlik sozlamalari](/blog/zoom-biznes-uchun/) va [Microsoft Teams nima: bepul tarif, narxi va ish chatlari qoidasi](/blog/microsoft-teams-biznes-uchun/).

## Shartli misol: uchrashuv uchun 10 daqiqalik tekshiruv

Agentlik oyiga 5 ta mijoz taqdimoti o‘tkazadi, har biri 45 daqiqa (shartli misol). Har uchrashuvga 10 daqiqa texnik tekshiruv qo‘shilsa, oyiga 50 daqiqa ketadi, bu 5 ta uchrashuvning har birida "eshitilmayapti" deb 5–10 daqiqa yo‘qotishdan arzon. Tekshiruv ro‘yxati:

1. Brauzer yangilangan, Chromium asosida.
2. Mikrofon va kamera tanlangan.
3. Taqdimot fayli ochiq.
4. Xona nomi tasodifiy, parol bor.
5. Zaxira kanal: mijozning Telegram’i.

## Savol-javob

### Jitsi Meet bepulmi?

Rasmiy sahifada u bepul va ochiq kodli deb yozilgan. O‘z serveringizda ishlatsangiz, server xarajati va mutaxassis vaqti alohida hisoblanadi. 8x8’ning JaaS xizmati esa pullik.

### Jitsi Meet’da hisob kerakmi?

Rasmiy sahifaga ko‘ra, hisobsiz ishlatsa bo‘ladi: havolani ochish yetarli.

### Jitsi O‘zbekistonda ishlaydimi?

Rasmiy sahifalarda O‘zbekiston bo‘yicha alohida cheklov yoki kafolat ko‘rsatilmagan. Muhim uchrashuvdan oldin o‘z internetingizda sinab ko‘ring, zaxira kanal tayyorlang.

### Jitsi suhbatlarni yozib oladimi?

Rasmiy jitsi.org sahifasida yozib olish haqida gap yo‘q. O‘z serveringizda yozuv uchun Jibri komponenti kerak, JaaS’da u pullik qo‘shimcha. Yozishdan oldin rozilik oling.

## Xulosa

Jitsi Meet hisobsiz kirish va o‘z serverida nazorat kerak bo‘lganda ma’qul: mijoz taqdimoti, ichki yig‘ilish, konsultatsiya uchun. Katta jamoa va qo‘llab-quvvatlash kerak bo‘lsa, tijorat xizmatlarini ham ko‘rib chiqing. Mijozlar bilan aloqa tartibini tekshirish uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Zoom nima: bepul 40 daqiqa, tariflar va xavfsizlik sozlamalari](/blog/zoom-biznes-uchun/)
- [Google Meet nima: bepul limit, narx va protokol shabloni](/blog/google-meet-biznes-uchun/)
- [Video podkast biznes uchun: ekspertlik va kontent zavodi](/blog/video-podkast-biznes/)
