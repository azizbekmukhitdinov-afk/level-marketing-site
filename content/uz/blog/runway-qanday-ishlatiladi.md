---
title: Runway qanday ishlatiladi: video yasash qadamlari va prompt
description: Runway qanday ishlatiladi: fotodan va matndan video yasash, Gen-4.5 sozlamalari, tayyor prompt shabloni, so‘mda hisoblangan xarajat va ko‘p uchraydigan xatolar.
date: 2026-12-24
slug: runway-qanday-ishlatiladi
type: article
tags: Runway, AI video, Gen-4.5, prompt, reklama videosi
key: runway-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Runway qanday ishlatiladi: [app.runwayml.com](https://app.runwayml.com/) saytida ro‘yxatdan o‘ting, video bo‘limida modelni (masalan, Gen-4.5) tanlang, rasm yuklang yoki matn yozing, harakatni ingliz tilida tasvirlang, davomiylikni 2–10 soniya qilib qo‘ying va Generate tugmasini bosing. Har soniya kredit sarflaydi.

Bu mustaqil qo‘llanma, Runway’ning sahifasi emas. Tugma va menyular tez o‘zgaradi, ekraningiz biroz boshqacha bo‘lishi mumkin. Quyida birinchi klipdan reklamaga yaraydigan natijagacha yo‘l, ko‘chirib olinadigan prompt shabloni va so‘mda hisob bor. Ma’lumot 2026-yil dekabr holatiga.

## Boshlashdan oldin: uchta narsa

Runway bulutda ishlaydi, kuchli kompyuter shart emas. Kerak bo‘ladigani:

- **Akkaunt.** Bepul rejada 125 ta bir martalik kredit bor: [Runway bepul rejasi](/blog/runway-bepul/) maqolasida cheklovlar sanab o‘tilgan.
- **Bitta yaxshi foto.** Mahsulot, xona yoki taom: yorug‘, tiniq, fon sodda. AI rasmdagi xatoni videoda kattalashtiradi.
- **Bitta aniq harakat.** «Kamera sekin yaqinlashadi» yaxshi vazifa, «chiroyli reklama qil» esa vazifa emas.

Telefonda ishlamoqchi bo‘lsangiz, rasmiy ilova haqida [Runway yuklab olish](/blog/runway-yuklab-olish/) sahifasini o‘qing. Murakkab ishni kompyuterda qilish qulayroq: variantlarni yonma-yon solishtirasiz.

## Runway video yasash: fotodan klipgacha 7 qadam

1. [app.runwayml.com](https://app.runwayml.com/) ga kiring yoki akkaunt yarating.
2. Video yaratish rejimini oching va model tanlagichdan **Gen-4.5** ni tanlang. [Rasmiy yordam](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5) bo‘yicha u matndan ham, rasmdan ham video yaratadi. Bepul rejada ba’zi modellar yopiq bo‘lishi mumkin: model yonida tarifni oshirish taklifi chiqsa, boshqasini tanlang.
3. Fotoni so‘rov maydoniga sudrab tashlang. Shu rasm videoning birinchi kadri bo‘ladi.
4. Promptni yozing: rasmda bor narsani qayta tasvirlamang, **nima harakat qilishini** yozing.
5. Davomiylikni tanlang. Birinchi sinov uchun 5 soniya yetadi.
6. Kadr nisbatini tekshiring. Odatda u yuklangan rasmga moslashadi, Reels uchun esa oldindan 9:16 qilib kesilgan foto qo‘ying.
7. **Generate** tugmasini bosing, natijani to‘liq ekranda va ovozsiz ko‘ring, yaxshisini yuklab oling.

Natija yoqmasa, hammasini birdan o‘zgartirmang. Bitta narsani almashtiring: harakat, kamera yoki rasm. Shunda nima ishlaganini bilasiz.

## Matndan video: rasm bo‘lmasa

Foto yo‘q bo‘lsa, matndan video yarating. Bu holda prompt ko‘proq ishni bajaradi: kim yoki nima, qayerda, qanday yorug‘likda, kamera qanday harakat qiladi. Runway’ning [prompt bo‘yicha rasmiy qo‘llanmasi](https://academy.runway.com/prompt-guide) shunday tuzilmani tavsiya qiladi:

`[Kamera] shot of [obyekt] [harakat] in [muhit]. [Qo‘shimcha tafsilot]`

Sizning mahsulotingizni AI matndan «o‘ylab topadi», haqiqiy ko‘rinishini bilmaydi. Shuning uchun aniq mahsulot reklamasi uchun rasmdan video deyarli har doim to‘g‘riroq. Matndan video atmosfera kadrlari uchun yaxshi: ko‘cha, choy bug‘i, yorug‘lik o‘yini.

## Qaysi usulni tanlash: qaror jadvali

| Vazifa | Usul | Nega |
|---|---|---|
| Aniq mahsulot, qadoq, logotip | rasmdan video | shakl va rang saqlanadi |
| Fon, kayfiyat, o‘tish kadri | matndan video | rasm izlashga hojat yo‘q |
| Narx, telefon raqami, matn | montaj dasturida qo‘shing | AI yozuvni buzishi mumkin |
| Odam gapiradigan taklif | haqiqiy suratga olish | ishonch jonli yuzdan keladi |
| Bir necha variantni tez sinash | arzon Turbo modeli | kredit kam ketadi |

Aralash usul eng yaxshi ishlaydi: mahsulot va odam haqiqiy video, ular orasidagi 2–3 soniyalik kesma AI. Fotodan jonlantirish bo‘yicha alohida usullar [fotodan video](/blog/fotodan-video-neyroset/) maqolasida.

## Runway prompt: ko‘chirib olinadigan shablon

Rasmdan video uchun rasmiy tuzilma: `The camera [harakat] as the subject [harakat]. [Qo‘shimcha]`. Qoidalar ham shu qo‘llanmadan: nima **bo‘lishini** ijobiy yozing («nima bo‘lmasin» emas), aniq ko‘rinadigan harakatlarni ayting, zid buyruqlar bermang, oddiydan boshlang.

Shablonni to‘ldiring:

```
The camera [slowly pushes in / orbits left / tilts up] as [subject] [steam rises / liquid pours / fabric moves gently]. Soft [morning / evening] light. Continuous, seamless shot.
```

Toshkentdagi uch xil biznes uchun **shartli misol**:

| Biznes | Rasm | Prompt |
|---|---|---|
| Qahvaxona | stoldagi kofe | `The camera slowly pushes in as steam rises from the cup. Warm morning light.` |
| Kiyim do‘koni | ilgichdagi ko‘ylak | `The camera tilts up as the fabric moves gently in a light breeze.` |
| Mebel saloni | divan turgan xona | `The camera slowly orbits right around the sofa. Soft daylight from the window.` |

O‘zbekcha yoki ruscha yozish ham mumkin bo‘lishi mumkin, lekin rasmiy misollar inglizcha, shuning uchun qisqa inglizcha gaplar bilan boshlang. Ko‘proq shablon [video uchun promptlar](/blog/video-uchun-promptlar/) sahifasida.

### Kamera kutilmaganda ko‘p harakat qilsa

Rasmiy qo‘llanmada ikki yechim berilgan: promptga `The locked-off camera remains perfectly still` qo‘shing yoki klipni montajda barqarorlashtiring. Ortiqcha kesmalar chiqsa, davomiylikni uzaytiring yoki `Continuous, seamless shot` deb yozing.

## To‘liq misol: 20 soniyalik reklama 4 ta klipdan

**Shartli misol.** Toshkentdagi atir do‘koni Reels uchun 20 soniyalik rolik qilmoqchi. Bitta AI klip bunga yetmaydi (maksimum 10 soniya), shuning uchun rolik 4 ta 5 soniyalik kadrdan yig‘iladi.

| Kadr | Manba | Mazmun |
|---|---|---|
| 1 | Runway | flakonga yaqinlashish, yorug‘lik o‘ynaydi |
| 2 | telefon | sotuvchi atirni sepib ko‘rsatadi |
| 3 | Runway | qutidan flakon chiqadi |
| 4 | montaj | narx, manzil va «Buyurtma berish» tugmasi |

Ovoz va matnni montajda qo‘shasiz: ovoz uchun [AI ovoz va dublyaj](/blog/ai-ovoz-reklamada/) maqolasini o‘qing, montaj dasturi sifatida [CapCut](/blog/capcut-yuklab-olish/) kabi vosita yetadi.

## Runway narxi: bitta rolik so‘mda qancha turadi

[Narxlar sahifasi](https://runway.com/pricing) bo‘yicha Standard oyiga $15 (yillik to‘lovda oyiga $12) va 625 kredit. Gen-4.5 soniyasiga 12 kredit, 625 kredit taxminan 52 soniya Gen-4.5 yoki 104 soniya Gen-4 Turbo degani. Markaziy bankning [24.12.2026 kursi](https://cbu.uz/uz/arkhiv-kursov-valyut/) bo‘yicha $1 = 12 065 so‘m, ya’ni $15 ≈ 181 000 so‘m.

| Narsa | Kredit | So‘mda (taxminan) |
|---|---|---|
| 5 soniya Gen-4.5 | 60 | 17 400 |
| 5 soniya Turbo | 30 | 8 700 |
| 1 kredit | 1 | 290 |

Yuqoridagi atir rolikida Runway faqat 2 ta kadr yaratadi. Har kadrga 3 ta Turbo qoralama va 1 ta Gen-4.5 yakuniy klip rejalasak: (3 × 30 + 60) × 2 = **300 kredit**, ya’ni taxminan 87 000 so‘m. Bitta oylik Standard’da shunday rolikdan ikkitasi chiqadi (600 kredit). Urinishlar ko‘paysa, hisob oshadi: shuning uchun avval qoralama arzon modelda. Soliq va bank konvertatsiyasi summani o‘zgartirishi mumkin, to‘lovdan oldin sahifani qayta oching. Tariflar tahlili [Runway AI nima](/blog/runway-ai-biznes-uchun/) maqolasida.

## Level Marketing tajribasi: AI kadr rolikning qayeriga qo‘yiladi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis bor. O‘zimizning 3 000 ga yaqin reklama videomizni matnga o‘girib, birinchi soniyalarda ushlab qolish, oxirigacha ko‘rish va ariza narxini solishtirganmiz. Shu ishdan chiqqan amaliy yondashuv: Runway’ni ochishdan oldin rolikning birinchi gapini yozing.

Maslahatimiz bunday. Birinchi soniyada xaridor o‘z muammosini yoki natijani ko‘rsin, chiroyli AI kadr esa keyin kelsin. Sun’iy klipni o‘tish yoki fon sifatida ishlating, mahsulot, narx va odamning gapini haqiqiy videoda qoldiring. Har klipni ovozsiz ko‘ring: kadr nima haqida ekani tushunarsiz bo‘lsa, uni almashtiring.

Reels’ni 48 soatda tayyorlashga mo‘ljallaymiz, shuning uchun generatsiyaga cheksiz vaqt sarflamang: kadrga uchta urinish, keyin telefonda suratga oling. Rolik reklamaga chiqqach, arizalarga tez javob bering: biz 30 daqiqa ichida javob berishni qoida qilganmiz, aks holda yaxshi video ham pul yo‘qotadi.

Video arizaga aylanishi uchun tekshiring:

| Savol | Yaxshi belgi |
|---|---|
| Birinchi 2 soniyada nima ko‘rinadi? | xaridor taniydigan vaziyat |
| Taklif aniqmi? | narx yoki keyingi qadam aytilgan |
| AI kadr nimani qo‘shadi? | kayfiyat yoki o‘tish, va’da emas |

Videongiz va reklama jarayoningizni birga ko‘rib chiqaylik: [bepul auditga ariza qoldiring](/ariza/). Organik video qanday natija berganini [iTOPS keysida](/blog/keys-itops/) ko‘rishingiz mumkin.

## Reklamaga qo‘yishdan oldin 6 ta tekshiruv

Yuklab olingan klipni e’lon qilishdan oldin telefonda oching va ro‘yxatni o‘ting:

- mahsulot shakli, rangi va qopqog‘i haqiqiysi bilan bir xil;
- kadrda o‘ylab topilgan yozuv, logotip yoki ortiqcha buyum yo‘q;
- odam bo‘lsa, barmoqlar va yuz tabiiy harakatlanadi;
- oxirgi soniyada tasvir «erib» ketmaydi (bo‘lsa, oxirini kesib tashlang);
- 9:16 formatda muhim joy tugmalar va taglavha ostida qolmaydi;
- klip mahsulotda yo‘q xususiyatni va’da qilmaydi.

Ro‘yxatdagi birorta band o‘tmasa, klipni reklamaga qo‘ymang: xaridor kelib boshqa narsani ko‘rsa, sharh va ishonch zarar ko‘radi. Yaxshi chiqqan variantni nomlab saqlang, masalan `atir-kadr1-gen45-v3`. Yoniga promptni yozib qo‘ysangiz, keyingi oy xuddi shu natijani takrorlash osonlashadi va jamoadagi boshqa xodim ham ishni davom ettira oladi.

## Ko‘p uchraydigan xatolar

| Xato | Nega yomon | To‘g‘ri yo‘l |
|---|---|---|
| Rasmni prompt’da qayta tasvirlash | harakat aniqlashmaydi | faqat harakat va kamera |
| «Qilma» deb yozish | model teskarisini qilishi mumkin | nima bo‘lishini yozing |
| Bitta klipga 5 ta harakat | kadr chalkashadi | bitta klip — bitta harakat |
| Past sifatli foto | nuqsonlar kuchayadi | yorug‘ va katta rasm |
| Birdan 10 soniya Gen-4.5 | 120 kredit bir urinishda | avval 5 soniyalik qoralama |
| Yozuvli qadoqni yaqin plan qilish | harflar buziladi | matnni montajda qo‘ying |

## Cheklovlar va xavfsizlik

Runway [foydalanish shartlari](https://runway.com/terms-of-use)ga ko‘ra yuklangan fayllar va natijalar modellarni o‘qitishda ishlatilishi mumkin. Shuning uchun mijoz yuzi, pasport, shartnoma yoki hali e’lon qilinmagan mahsulotni yuklamang. Tijoriy foydalanish bo‘yicha [rasmiy izoh](https://help.runwayml.com/hc/en-us/articles/18927776141715-Usage-rights) bor, katta kampaniyadan oldin uni o‘zingiz o‘qing. Qoidalar haqida: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

AI videoda odam harakati, qo‘llar va yozuvlar ko‘p buziladi. Reklamaga qo‘yishdan oldin kadrma-kadr ko‘ring. Bepul rejada suv belgisi bor, pullik Standard’da yo‘q. O‘zbekistonda to‘lov kartasi qabul qilinishi bo‘yicha rasmiy tasdiq topmadik: obuna olishdan oldin bepul kreditlar bilan sinab ko‘ring.

## Savol-javob

### Runway bepul ishlatsa bo‘ladimi?

Sinash uchun ha: 125 bir martalik kredit. Har oy yangilanmaydi, klipda suv belgisi qoladi.

### Runway’da video necha soniya bo‘ladi?

Gen-4.5’da 2 dan 10 soniyagacha. Uzunroq rolik uchun bir nechta klipni montajda ulang.

### Runway fotoni jonlantiradimi?

Ha, rasmdan video rejimida foto birinchi kadr bo‘ladi va siz harakatni yozasiz.

### Runway o‘zbek tilida bormi?

Ilova interfeysi inglizcha. So‘rovni ham inglizcha qisqa gaplar bilan yozish ishonchliroq.

## Xulosa

Avval bitta yaxshi foto, bitta harakat va 5 soniyalik qoralama bilan boshlang. Ishlaydigan promptni jadvalga yozib boring: keyingi rolik arzonroq va tezroq chiqadi. Videongiz nega ariza bermayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Runway bepul: 125 kredit nimaga yetadi va cheklovlar](/blog/runway-bepul/)
- [AI bilan reklama videosi yasash: vositalar va chegaralar](/blog/ai-bilan-reklama-videosi/)
- [AI avatar video: raqamli boshlovchi biznes uchun qachon foydali](/blog/ai-avatar-video/)
