---
title: Microsoft Clarity nima: bepul heatmap va sessiya yozuvlari
description: Microsoft Clarity nima, bepulmi, Tilda va WordPress’ga qanday o‘rnatiladi va 10 ta sessiya yozuvidan reklama lidlari nega yo‘qolayotganini qanday topish mumkin.
date: 2026-12-12
slug: microsoft-clarity-biznes-uchun
type: article
tags: microsoft clarity, heatmap, sessiya yozuvi, konversiya, landing sahifa
key: microsoft-clarity-biznes-uchun
rubric: target
---

Microsoft Clarity — Microsoft’ning saytdagi foydalanuvchi xatti-harakatini tahlil qiladigan xizmati: sahifa bo‘yicha issiqlik xaritasi (heatmap) va tashrifchi ekranining yozuvini (session recording) ko‘rsatadi. Rasmiy sahifada u “Free forever”, trafikka cheklov yo‘q deb yozilgan. Targetolog uchun foydasi aniq: reklama olib kelgan odam landingda aynan qayerda ketayotganini ko‘rasiz.

## Microsoft Clarity nima va bepulmi

Microsoft Clarity — clarity.microsoft.com saytidagi bepul xizmat. Rasmiy FAQ’da narx modeli bunday ta’riflanadi: xizmat doimiy bepul, trafik limiti yo‘q va pullik versiyaga o‘tishga majburlanmaysiz; saytlar soni ham cheklanmagan, ma’lumotlar sampling’siz (barcha trafik yoziladi) ko‘rsatiladi (2026-yil dekabr holatiga).

Asosiy imkoniyatlar: heatmaplar (bosish xaritasi, skroll xaritasi, hudud xaritasi), sessiya yozuvlari, filtr va segmentlar, GA4 bilan integratsiya, Copilot (AI-yordamchi). Clarity ochiq manba kodli skript orqali ishlaydi va hujjatlari learn.microsoft.com/clarity sahifasida.

## Microsoft Clarity login va ro‘yxatdan o‘tish

Microsoft Clarity login uchun clarity.microsoft.com saytida hisob bilan kirasiz (qaysi hisoblar qabul qilinishini kirish sahifasida ko‘rasiz); keyin loyiha (project) yaratib, saytingiz manzilini kiritasiz. Loyihaning ID (Microsoft Clarity id) shu yerda beriladi: bu qisqa kod, uni saytga o‘rnatiladigan skriptda ko‘rasiz. Aynan ID kerakli saytga bog‘lanishini ta’minlaydi.

## Clarity sayt tezligiga ta’sir qiladimi

Rasmiy FAQ’da Clarity sayt ishlashiga to‘sqinlik qilmaydi deyiladi. Baribir o‘rnatganingizdan keyin tezlikni tekshirib ko‘ring: [sayt tezligi](/blog/sayt-tezligi/) maqolasidagi metrikalar bilan o‘rnatishdan oldin va keyin taqqoslang. Har qanday qo‘shimcha skript sahifani biroz og‘irlashtiradi.

## O‘rnatish: Tilda, WordPress va GTM

Umumiy ish tartibi: loyiha yarating → Clarity’ning kuzatuv kodini oling → saytning `<head>` qismiga joylashtiring → o‘rnatilganini tekshiring (Verify).

| Platforma | Qanday qo‘yiladi |
|---|---|
| WordPress | Rasmiy integratsiya mavjud (Clarity hujjatlarida WordPress bo‘limi) |
| Google Tag Manager | Hujjatlarda GTM qo‘llab-quvvatlanishi ko‘rsatilgan: yangi HTML-teg yarating |
| Tilda | Rasmiy ro‘yxatda ko‘rmadik; kodni sayt sozlamalaridagi “HTML-kod qo‘shish” (HEAD) bo‘limiga qo‘ying va Tilda yordam markazida joriy nomini tekshiring |
| Shopify, Wix, Squarespace | Rasmiy integratsiya bor |

O‘rnatganingizdan keyin saytni oching va bir-ikki daqiqadan so‘ng Clarity panelida “jonli” sessiya ko‘rinishini kuting. Yozuvlar paydo bo‘lishi uchun bir muncha vaqt ketadi.

## Heatmap va yozuv: nimani qaysi biri ko‘rsatadi

| Vosita | Nimaga javob beradi |
|---|---|
| Bosish xaritasi (click map) | Odamlar nimani bosadi — tugma, rasm yoki matn |
| Skroll xaritasi | Sahifaning qaysi qismigacha o‘qiyapti, forma ko‘rinayaptimi |
| Sessiya yozuvi | Aynan bir odam nima qildi, qayerda to‘xtadi |
| Dashboard ko‘rsatkichlari | Mavjud bo‘lmagan havolalarni bosish, sahifani tepa-pastga qidirib aylantirish, JavaScript xatolari |

Dashboard’dagi “dead clicks” (hech narsa bo‘lmaydigan bosish) va “rage clicks” (asabiy ketma-ket bosish) kabi belgilar yozuvlarni saralashga yordam beradi: avval ana shu belgili sessiyalarni oching.

## 10 ta yozuvni qanday o‘qish: landingdan lid ketishini topish

Quyidagi raqamlar shartli misol.

Holat: reklama landingga kuniga 100 kishi olib keladi, ariza qoldirgan — 2 kishi (konversiya 2%). Sababni topish uchun 10 ta yozuvni ko‘ramiz: faqat mobil, faqat reklamadan kelganlar.

1. Clarity’da filtr qo‘ying: qurilma — mobil, manba — reklama (UTM bo‘yicha).
2. Sessiyalarni “dead click” belgisi bilan va davomiyligi 10–60 soniya bo‘yicha saralang.
3. Har bir yozuvga bir xil jadval yuriting:

| № | Qayergacha skroll | Forma ko‘rindimi | Qayerda ketdi | Belgi |
|---|---|---|---|---|
| 1 | 30% | yo‘q | birinchi ekranda | narx topilmadi |
| 2 | 100% | ha | telefon maydoni | maydon 3 marta bosildi |
| 3 | 100% | ha | “Yuborish” tugmasi | dead click |
| … | | | | |

Shartli natija: 10 yozuvdan 4 tasi telefon maydonida qotib qolgan (raqam formati qabul qilinmayapti), 3 tasi birinchi ekrandan narxni topolmay ketgan, 3 tasi normal. Bu — gipoteza, hali isbot emas: 10 yozuv tasodifiy tanlanma.

Tuzatish: telefon maydonini “+998” maskasiz qabul qiladigan qiling va narxni birinchi ekranga olib chiqing. Shartli natija: konversiya 2% dan 3,5% ga. 100 tashrifchida bu 2 emas, 3,5 ta lid, ya’ni reklama puli o‘sha-o‘sha, lid 75% ko‘p. Natijani sizning landingingiz tasdiqlaydi yoki rad etadi; tuzatgandan keyin konversiyani [konversiya nima](/blog/konversiya-nima/) formulasi bilan qayta hisoblang.

## Level Marketing tajribasi: lid narxi tushmasa, landingni tekshiring

Level Marketing — Toshkentdagi 3 yoshli marketing agentligi: 25+ mutaxassis (target, SMM, video, analitika), 200 dan ortiq loyiha, Meta kabinetlarida $700 000 dan ortiq byudjet. Quyidagi raqamlar reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamasi), sotuv emas.

| Soha | O‘rtacha CPL |
|---|---|
| Ta’lim | $1,59 |
| Elektronika va asbob-uskuna do‘konlari | $0,39 |
| B2B va ishlab chiqarish | $1,89 |
| Mebel va interer | $4,39 |

Targetolog uchun qoida shunday: sohalar orasida o‘rtacha lid narxi $0,39 dan $4,39 gacha farq qiladi, shuning uchun “CPL qimmat” degan fikr reklamaning o‘ziga emas, ko‘pincha bosilgandan keyingi yo‘lga tegishli. Kabinetlarimizda bepul birinchi qadam (sinov darsi, master-klass) lidni bir necha barobar arzonlashtiradi, demak sahifada birinchi ekranda aynan shu taklif ko‘rinishi kerak. B2B’da esa forma o‘rniga qo‘ng‘iroq tugmasi ko‘pincha yaxshiroq ishlaydi: Clarity’da shu tugmaga bosishlarni kuzating.

Ikkinchi qoida: o‘zgartirishni bittadan kiriting. Bir vaqtda matn, rasm va formani almashtirsangiz, qaysi biri ishlaganini bilmaysiz. Uchinchisi: yozuvlardan topilgan muammoni ro‘yxatga yozing va har hafta yangi 10 ta yozuv bilan tekshiring. Bizda 30 daqiqa ichida lidga javob berish standarti bor: forma ishlasa-yu, javob kechiksa, yozuvlar buni ko‘rsatmaydi, shuning uchun uni alohida kuzating.

Landingingizni birgalikda ko‘rib chiqamiz: [bepul audit](/ariza/) uchun ariza qoldiring. Landing bo‘yicha qo‘shimcha: [landing sahifa](/blog/landing-sahifa/).

## Birinchi hafta: qaysi sahifadan boshlash

Hamma sahifani bir vaqtda o‘rganmang. Tartib shunday: (1) reklama olib keladigan asosiy landing; (2) forma yoki to‘lov sahifasi; (3) narx sahifasi. Har biri uchun bitta savol qo‘ying: “odam bu yerda nima qilmoqchi bo‘ldi va nima xalaqit berdi?”. Birinchi 3–4 kun faqat ma’lumot yig‘ing, o‘zgartirish kiritmang: bir necha yuz sessiyasiz heatmap tasodifiy dog‘larni ko‘rsatadi. Keyin 10 ta yozuvni ko‘ring, 2–3 ta gipoteza yozing va bittasini sinab ko‘ring.

Heatmap uchun mobil va kompyuterni alohida ko‘ring: odatda ular mutlaqo boshqacha. Reklamadan kelgan trafik ko‘pincha telefondan bo‘ladi (o‘z statistikangizni tekshiring), shuning uchun mobil filtrdan boshlang.

## Copilot va AI xulosalar

Clarity hujjatlarida “Copilot in Clarity” bo‘limi bor: chat, sessiya xulosalari (Session Insights), guruhlangan sessiyalar xulosalari va heatmap xulosalari. Ular yozuvlarni qo‘lda ko‘rishni qisqartiradi, lekin natijani o‘zingiz bir-ikki yozuvda tekshiring: AI xulosasi gipoteza beradi, hukm emas. Hujjatlarning “yangi” bo‘limida Clarity MCP Server ham ko‘rsatilgan; u dasturchilar uchun, oddiy sozlash uchun kerak emas.

## GA4 bilan ulash

Clarity hujjatlarida Google Analytics integratsiyasi (GA4) bor: ulangandan keyin Clarity’da alohida “Google Analytics” dashboard paydo bo‘ladi. Bu GA4’dagi segmentni yozuvlarga bog‘lashga yordam beradi. GA4’da voronka tuzish uchun [GA4 voronka tadqiqoti](/blog/ga4-voronka-hisoboti/) maqolasiga qarang. Metrika foydalanuvchilari uchun [Yandex Metrika sozlash](/blog/yandex-metrika-sozlash/) maqolasi bor.

## Maxfiylik: nimani yashirish va nima haqida ogohlantirish

Clarity ekran yozuvlarida matnni maskalash rejimlarini beradi: Strict (hammasi yashiriladi), Balanced (sezgir ma’lumot yashiriladi; raqam va email sezgir hisoblanadi; odatiy rejim) va Relaxed (kiritish maydonlaridan tashqari yashirilmaydi). Kiritish maydonlari (input) hamma rejimda maskalanadi. Mijoz telefoni, ismi va to‘lov ma’lumoti yoziladigan sahifalarda Strict’ni tanlang va kerakli bloklarni qo‘lda maskalang.

Ma’lumotlar sizga 30 kungacha ko‘rinadi (rasmiy FAQ’da shunday), alohida foydalanuvchi ma’lumotini o‘chirish uchun butun loyihani o‘chirish kerak. Saytda maxfiylik siyosatida yozuvlar yuritilishini ko‘rsating: Clarity hujjatlarida bunday matn namunasi bor (Sample wording for Site and Privacy policy disclosure). Yevropa Ittifoqi, Buyuk Britaniya va Shveytsariyadagi tashrifchilar uchun rozilik majburiy; O‘zbekiston tashrifchilari uchun mahalliy talablarni [mijozlar bazasi va shaxsga doir ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasidan va yuristingizdan aniqlang.

## Clarity, Yandex Metrika Vebvizor va Hotjar

| Mezon | Clarity | Yandex Metrika Vebvizor | Hotjar |
|---|---|---|---|
| Narx | doimiy bepul (rasmiy FAQ) | Metrikaning bir qismi; joriy shartlarni tekshiring | rasmiy sahifada tekshiring |
| Trafik limiti | yo‘q (rasmiy) | tekshiring | tekshiring |
| Heatmap + yozuv | ikkalasi ham | yozuv va xaritalar | tekshiring |
| AI | Copilot | tekshiring | tekshiring |
| Ma’lumot saqlash | 30 kungacha | tekshiring | tekshiring |

Qaysi birini tanlash kerak? Agar sayt allaqachon Yandex Metrika’da bo‘lsa, Vebvizor qulay; Clarity’ni unga qo‘shimcha sifatida bepul qo‘yish mumkin: ikki xil yozuv bir-birini tekshiradi. Har ikkala vosita ham sahifani biroz og‘irlashtiradi.

## Savol-javob

### Microsoft Clarity nima?

Bepul vosita: sayt tashrifchilarining heatmap va ekran yozuvlarini ko‘rsatadi.

### Microsoft Clarity bepulmi va limit bormi?

Rasmiy FAQ’ga ko‘ra doimiy bepul, trafik limiti yo‘q.

### Microsoft Clarity va Google Analytics farqi nima?

Google Analytics sonlarni ko‘rsatadi (qancha kishi, qaysi manba), Clarity esa odamlar sahifada nima qilganini ko‘rsatadi. Ular birga ishlaydi va GA4 ulanishi mavjud.

### Yozuvlarda mijoz telefoni ko‘rinadimi?

Kiritish maydonlari hamma rejimda maskalanadi, lekin sezgir sahifalarda Strict rejimni yoqing.

## Xulosa

Clarity — landingdan nega lid ketayotganini ko‘rishning eng arzon yo‘li: 10 yozuv va bir jadval ko‘pincha “reklama yomon” degan taxminni aniq muammoga aylantiradi. O‘rnating, maskani sozlang, maxfiylik siyosatiga yozing va har hafta yangi yozuvlarni ko‘ring. Landingni reklama bilan birga tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga ariza qoldiring.

## Shu mavzuda yana

- [Yandex Metrika sozlash: hisoblagich, maqsadlar va Vebvizor](/blog/yandex-metrika-sozlash/)
- [GA4 voronka tadqiqoti: qadamlar, kesimlar va tushib qolish joyi](/blog/ga4-voronka-hisoboti/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
