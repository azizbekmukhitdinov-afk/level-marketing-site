---
title: Ariza yozish uchun neyroset: namuna, promptlar va tekshiruv
description: Ariza yozish uchun neyroset qanday yordam beradi: ariza tuzilmasi, ta’til, ishdan bo‘shash va maktab uchun namunalar, 7 prompt va HR shablon misoli.
date: 2026-12-13
slug: ariza-yozish-uchun-neyroset
type: article
tags: ariza namunasi, neyroset, ariza yozish, HR shablon, prompt
key: ariza-yozish-uchun-neyroset
rubric: biznes
---

Ariza yozish uchun neyroset — ariza matnining qoralamasini tez tuzib beradigan AI yordamchi: u kimga, kimdan, nima so‘ralayotgani va sanani to‘g‘ri tartibga soladi, uslubni rasmiy qiladi. Lekin ariza rasmiy hujjat: tashkilotning o‘z shabloni bo‘lsa, shu ishlatiladi, qonuniy masalalarda esa yakuniy matnni odam, kerak bo‘lsa yurist tekshiradi.

## Ariza nima va uning majburiy qismlari

Ariza — odamning tashkilot yoki rahbarga yozma murojaati: biror narsani berishni, ruxsat berishni yoki qabul qilishni so‘rash. Ko‘p tashkilotda uning tuzilmasi bir xil.

| Qism | Nima yoziladi | Misol |
|---|---|---|
| Qabul qiluvchi | Lavozim, tashkilot, FIO (yuqori o‘ng burchak) | «Direktor ___ ga» |
| Kimdan | Lavozim yoki holat, FIO, kerak bo‘lsa aloqa | «Savdo bo‘limi menejeri ___ dan» |
| Sarlavha | «Ariza» | Ariza |
| Asosiy matn | Nima so‘ralayotgani va sana yoki muddat | «Meni 2027-yil 11-yanvardan 24-yanvargacha ta’tilga chiqarishingizni so‘rayman» |
| Asos (agar kerak) | Nega: hujjat, holat | «Oilaviy sharoit tufayli» |
| Ilova | Qo‘shimcha hujjat ro‘yxati | «Ilova: ma’lumotnoma» |
| Sana va imzo | Yozilgan kun, imzo | 13.12.2026, imzo |

Eng ko‘p uchraydigan xato — «nima so‘ralayotgani»ni aniq yozmaslik. «Ta’til bermoqchiman» emas, «ta’tilga chiqarishni so‘rayman, 11.01–24.01».

## Ariza turlari: qaysi biriga neyroset yordam beradi

Quyidagi turlar eng ko‘p qidiriladi. Muddat, to‘lov va tartib qoidalari mehnat qonunchiligida belgilangan; aniq raqam va muddatni [lex.uz](https://lex.uz) dagi joriy matndan yoki kadrlar bo‘limidan oling, maqolada ular keltirilmagan.

| Ariza turi | Asosiy so‘rov | Nimaga e’tibor berish |
|---|---|---|
| Ta’tilga chiqish | Aniq sana oralig‘i | Rahbar bilan kelishuv, ta’til grafigi |
| Ishdan bo‘shash | Ishdan bo‘shatishni so‘rash, oxirgi ish kuni | Muddat va tartib qonun bo‘yicha: [Xodimni ishdan bo‘shatish: qonuniy tartib va to‘g‘ri suhbat](/blog/xodimni-ishdan-boshatish/) |
| Ish haqi saqlanmaydigan ta’til | Qisqa muddatga ruxsat | Kompaniya qoidasi |
| Maktabga (o‘quvchi uchun) | Darsda qatnashmaslik sababi, ko‘chirish, ma’lumotnoma | Maktabning o‘z talabi |
| Davlat organiga | Ma’lumot yoki xizmat so‘rash | Tashkilotning o‘z shakli yoki portal |
| Ichki ariza (moddiy yordam, texnika) | Kompaniyaning ichki tartibi | Rahbar imzosi, asos |

Maktab, bog‘cha, bank, soliq yoki boshqa davlat tashkilotiga ariza yozayotgan bo‘lsangiz, avval o‘sha tashkilotning o‘z shablonini so‘rang. Davlat xizmatlarining ko‘pini [my.gov.uz — Yagona interaktiv davlat xizmatlari portali](https://my.gov.uz) orqali olish mumkin; u yerda ariza maydonlari portalning o‘zida tayyor bo‘ladi va matnni qo‘lda yozish shart emas.

## Nima uchun rasmiy shablon neyroset matnidan ustun

Neyroset «chiroyli» ariza yozadi, lekin tashkilot uni qabul qilishi uchun boshqa narsa muhim: o‘z shakli, kerakli rekvizitlar va ilovalar.

- **Tashkilotning shabloni bor** — uni ishlating, neyroset matni qo‘shimcha qiladi, almashtirmaydi.
- **Neyroset qonun va tartibni to‘qib qo‘yishi mumkin.** «Moddasi…» deb yozilgan havolani o‘zingiz hujjatda tekshirmaguningizcha ishonmang ([AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/)).
- **Shaxsiy ma’lumot.** Pasport raqami, shaxsiy identifikatsiya raqami (JShShIR), manzil kabi ma’lumotlarni chatga kiritmang: qoralamani «___» bilan oling va o‘zingiz to‘ldiring ([AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)).
- **Uslub.** Ariza uchun uzun matn kerak emas: 3–5 gap yetadi.

## Neyroset bilan ariza yozish: 7 qadam va tayyor promptlar

1. **Kimga yozayotganingizni aniqlang:** tashkilot, lavozim va u shablon qabul qiladimi.
2. **So‘rovni bitta gap bilan yozing:** nima va qaysi sana.
3. **Faqat zarur faktlarni bering:** sabab, muddat, ilova.
4. **Promptda shaxsiy ma’lumot o‘rniga «___» qoldiring.**
5. **Qoralama so‘rang** (kerak bo‘lsa, 2 variant).
6. **Matnni tashkilot shabloniga moslang** va faktlarni tekshiring.
7. **Chop eting yoki yuboring**, imzo va sanani o‘zingiz qo‘ying.

Promptlar (qavs ichidagini almashtiring):

- **Ta’til:** «Sen kadrlar bo‘limi mutaxassisisan. Rasmiy uslubda qisqa ariza tuz: (lavozim) xodim direktorga ta’tilga chiqarishni so‘raydi, sana oralig‘i: (…). Ism, familiya va imzo o‘rnini ‘___’ qoldir. 5 gapdan oshmasin. Qonun moddasini keltirma.»
- **Ishdan bo‘shash:** «Ishdan bo‘shash arizasining qisqa va muloyim qoralamasini yoz. Oxirgi ish kuni: (…). Sababni umumiy yoz. Qonun moddasi va muddat haqida hech narsa yozma: men ularni kadrlar bo‘limida tekshiraman.»
- **Maktabga:** «O‘quvchining ota-onasi nomidan maktab direktoriga ariza yoz: bola (sana) kuni kasallik sababli darsga kelmadi. Ismlar o‘rniga ‘___’ qoldir. 4 gapdan oshmasin.»
- **Davlat organiga:** «Quyidagi holat bo‘yicha tashkilotga murojaat matnini yoz. Holat: (…). Nima so‘ralayotganini aniq ayt. Qonun moddalarini o‘zing qo‘shma, kerak joyni ‘[havola kerak]’ deb belgila.»
- **Soddalashtirish:** «Quyidagi arizani qisqartir va rasmiy uslubni saqla: har gap bitta fikr. Faktni o‘zgartirma. Matn: (…)»
- **Tekshiruv:** «Arizada qaysi majburiy qismlar yetishmayapti (qabul qiluvchi, kimdan, so‘rov, sana, imzo)? Ro‘yxat qil, matnni o‘zgartirma.»
- **Ikki tilda:** «Shu arizani rus tiliga ham rasmiy uslubda tarjima qil. Raqam va sanani o‘zgartirma.» Tarjimadan keyin matnni ikki tilni biluvchi odam tekshirsin ([AI bilan tarjima: biznes matnlarini o‘zbek, rus, ingliz tiliga](/blog/ai-bilan-tarjima/)).

Prompt tuzilishi haqida umumiy qoidalar [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/) maqolasida.

## Ariza namunasi: ta’tilga chiqish

Quyidagi shablon — namuna, ismlar va sanalar o‘rniga o‘zingiznikini qo‘ying.

- **Yuqori o‘ng burchak:** Direktor ___ ga; Savdo bo‘limi menejeri ___ dan
- **Sarlavha:** Ariza
- **Matn:** Meni 2027-yil ___ dan ___ gacha (___ kalendar kun) yillik mehnat ta’tiliga chiqarishingizni so‘rayman.
- **Pastda:** 13.12.2026, imzo ___

Bu yerda ta’til kunlari soni va tartibi kompaniya qoidasi va qonunga bog‘liq: kadrlar bo‘limidan so‘rang.

## Level Marketing tajribasi: HR shablonlari jamoa kattalashganda kerak bo‘ladi

Yozma qoidalar kichik jamoada ham kerak, katta jamoada esa shart: Level Marketing’da 25+ mutaxassis (target, SMM, video, analitika) ishlaydi, shuning uchun bir xil so‘rovning bir xil shaklda kelishi vaqtni tejaydi. Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 30+ brend va 200+ loyiha bilan.

Amaliyotdan ikki fakt va ulardan kelib chiqadigan qoida:

- **Mutaxassislar bonusi mijoz shartnomani yangilashiga bog‘liq.** Sizga maslahat: kelishuvlarni yozma mustahkamlang. Ariza va so‘rovlar «hamma og‘zaki aytadi» emas, bitta shaklda, sana va imzo bilan bo‘lsin. Natijani aniq ko‘rsatadigan KPI tizimlari haqida [Xodimlar uchun KPI: administrator, SMM va ombor uchun tizim](/blog/xodimlar-kpi-tizimi/) maqolasida.
- **Oylik hisobot mijoz ofisida shaxsan taqdim etiladi.** Sizga maslahat: kompaniyangizda qat’iy muhim kunlar bo‘lsa, ta’til arizalarini oldindan so‘rang va shablonga «ishni kim o‘z zimmasiga oladi» qatorini qo‘shing.

Bundan tashqari, o‘z CRM’imizdagi AI yordamchi qo‘ng‘iroq sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi: ya’ni odamlar yo‘q bo‘lganda ham jarayon to‘xtamasligi uchun tizim kerak. Ta’til va ishdan bo‘shash arizalarida bunga mos holat — vazifalarni topshirish.

| Ariza turi | Shablonga qo‘shiladigan qator |
|---|---|
| Ta’til | «Vazifalarni kim bajaradi» |
| Ishdan bo‘shash | «Topshiriladigan ishlar va hujjatlar» |
| Moddiy yordam | «Asos va ilova» |

Xodimlar bilan hujjatlarni va jarayonlarni tartibga solish bo‘yicha yordam kerak bo‘lsa, [bepul auditga ariza qoldiring](/ariza/).

## Misol: HR uchun 3 ta shablon va vaqt hisobi (shartli misol)

Aytaylik, 20 xodimli kompaniyada oyiga o‘rtacha 6 ta ariza keladi (ta’til, ishdan bo‘shash, moddiy yordam). Raqamlar shartli misol.

| Ko‘rsatkich | Shablonsiz | Shablon bilan |
|---|---|---|
| Bitta arizani tuzatish/to‘ldirish | 12 daqiqa (yetishmagan qismlarni qayta so‘rash) | 3 daqiqa |
| Oyiga 6 ariza | 72 daqiqa | 18 daqiqa |
| Yiliga | 14,4 soat | 3,6 soat |
| Xato (sana, imzo yo‘q) | tez-tez | kamroq |

Hisob: 6 × 12 = 72 daqiqa oyiga, 72 × 12 = 864 daqiqa ≈ 14,4 soat yiliga; shablon bilan 6 × 3 = 18 daqiqa, 18 × 12 = 216 daqiqa ≈ 3,6 soat. Farq yiliga taxminan 10,8 soat. Shablonni neyroset yordamida bir marta tayyorlash uchun 1–2 soat ketadi, undan keyin kadrlar bo‘limi yoki yurist uni bir marta tekshiradi.

## Jadval: qadam, vosita turi va inson nimani tekshiradi

| Qadam | Vosita turi | Inson nimani tekshiradi |
|---|---|---|
| Kimga va nima so‘ralayotgani | Inson | Tashkilotning o‘z shabloni bormi |
| Qoralama | Chat-yordamchi | Faktlar, sana, ism, so‘rovning aniqligi |
| Soddalashtirish | Chat-yordamchi | Ma’no o‘zgarmaganmi |
| Tarjima | Chat-yordamchi | Ikki tilni biluvchi odam |
| Qonuniy tomon | Inson (kadrlar, yurist) | Muddat, to‘lov, tartib hujjatdagi matn bo‘yicha |
| Imzo va yuborish | Inson | Sana, imzo, ilovalar |

## Neyroset arizada nimada xato qiladi

- **Qonun moddasini to‘qiydi** yoki eskirgan qoidani keltiradi.
- **Keraksiz tafsilot qo‘shadi:** uzun kirish, «Hurmatli…» takrorlari.
- **Shaxsiy ma’lumotni so‘raydi** yoki sizdan uni chatga yozishni kutadi. Bermang.
- **Tilda adashadi.** Kirill va lotin aralashishi, qo‘shimchalar va apostrof xatolari uchraydi; chop etishdan oldin o‘zbekcha matnni o‘zingiz o‘qing.
- **Qonuniy oqibatni baholay olmaydi.** Ishdan bo‘shash, nizo yoki sudga oid arizada yurist kerak ([AI’ga nima topshirilmaydi: biznesdagi 7 ta qimmat xato](/blog/ai-ga-topshirmaslik-kerak/)).

## Qachon yurist yoki kadrlar mutaxassisi kerak

- ishdan bo‘shash yoki shartnomani bekor qilish bo‘yicha nizo bo‘lsa;
- ariza sudga, prokuraturaga yoki nazorat organiga boradigan bo‘lsa;
- ariza bilan kompensatsiya yoki mulkiy da’vo so‘ralayotgan bo‘lsa;
- tashkilot rasmiy rad javobi bergan bo‘lsa.

Shartnoma va muddatlar haqida umumiy tushuncha uchun [Mehnat shartnomasi: majburiy shartlar, muddat va FHX farqi](/blog/mehnat-shartnomasi/) maqolasi, lekin qaror qabul qilishda hujjatning o‘zi va mutaxassis maslahati belgilovchi.

## Savol-javob

### Ariza yozishda neyroset yordam beradimi?

Ha, qoralama va soddalashtirish uchun. Lekin kimga yozish, sana, ism va qonuniy shartlarni o‘zingiz tekshirasiz; tashkilotning rasmiy shabloni bo‘lsa, shuni ishlating.

### Ariza namunasini qayerdan olish kerak?

Birinchi navbatda o‘sha tashkilotdan (kadrlar bo‘limi, maktab kanselyariyasi). Davlat xizmatlari uchun [my.gov.uz](https://my.gov.uz) portalida tayyor shakllar bor. Neyroset yoki internet namunasi — faqat qoralama.

### Neyroset yozgan arizani imzolasa bo‘ladimi?

Imzolash mumkin, lekin avval o‘qing va faktlarni tekshiring: imzo bilan siz matn uchun javob berasiz. Qonun moddasi yoki muddat yozilgan bo‘lsa, uni rasmiy matn bilan solishtiring.

### Pasport ma’lumotlarini neyrosetga yozish xavfsizmi?

Tavsiya qilinmaydi. Qoralamani «___» bilan oling, shaxsiy ma’lumotni qo‘lda yozing yoki shablonga o‘zingiz qo‘ying.

## Xulosa

Ariza yozish uchun neyroset vaqtni tejaydi, ammo tashkilotning o‘z shabloni va rasmiy talablar ustun. Qisqa so‘rov yozing, shaxsiy ma’lumotsiz qoralama oling, faktlarni tekshiring va muhim yoki nizoli holatlarda kadrlar mutaxassisi yoki yuristga ko‘rsating. Kompaniyangizda HR shablonlari va jarayonlarini tartibga solmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [HR uchun promptlar: 22 ta tayyor prompt va tekshiruv](/blog/hr-uchun-promptlar/)
- [HR uchun sun’iy intellekt: 6 vazifa va 8 ta tayyor prompt](/blog/hr-uchun-suniy-intellekt/)
- [Mehnat shartnomasi: majburiy shartlar, muddat va FHX farqi](/blog/mehnat-shartnomasi/)
