---
title: Google Fonts nima: litsenziya, o‘zbek harflari va shrift juftligi
description: Google Fonts nima, tijoriy foydalanish mumkinmi, Inter, Roboto va Poppins o‘zbek harflarini ko‘rsatadimi: tekshirilgan jadval, 2 shrift juftligi va test matni.
date: 2026-12-13
slug: google-fonts-biznes-uchun
type: article
tags: google fonts, shrift, brend, o‘zbek harflari, shrift juftligi
key: google-fonts-biznes-uchun
rubric: brend
---

Google Fonts — Google’ning ochiq shriftlar kutubxonasi: shriftlarni bepul yuklab olish yoki saytga ulash mumkin, tijoriy loyihada ham. Asosiy savol «bepulmi» emas, «o‘zbek harflarini ko‘rsatadimi»: 2026-yil dekabrida API’dan yuklab olingan fayllarni tekshirdik, natija quyidagi jadvalda. Brend uchun odatda ikkita shrift yetadi: sarlavha va matn.

## Google Fonts bepulmi va tijoriy foydalanish mumkinmi

Ha. Google Fonts’ning [rasmiy savol-javob sahifasi](https://fonts.google.com/faq)ga ko‘ra, shriftlardan tijoriy loyihalarda, shu jumladan sotiladigan mahsulotlarda foydalanish mumkin. Ko‘pchilik shriftlar SIL Open Font License ostida, ba’zilari Apache yoki Ubuntu Font License ostida tarqatiladi, shuning uchun aniq shartlar har bir shriftning o‘z litsenziyasida yozilgan.

Amaliy qoida: shriftni brendga qo‘yishdan oldin uning sahifasida litsenziya turini ko‘ring va shriftning o‘zini alohida mahsulot qilib sotmang. Logotip uchun shrift ishlatilsa, matnni konturga o‘tkazib, fayllarni [logotip fayllari](/blog/logotip-fayllari/) ro‘yxatiga muvofiq saqlang.

## Google Fonts o‘zbek harflarini ko‘rsatadimi: tekshirilgan jadval

Shriftning «Cyrillic» yoki «Latin» belgisi hammasini hal qilmaydi. O‘zbek lotin yozuvida o‘ va g‘ uchun apostrof belgilari kerak, kirillda esa o‘zbekka xos qo‘shimcha harflar (U+040E, U+049A, U+0492, U+04B2 kodli harflar va ularning kichiklari). Biz Google Fonts API’dan olingan shrift fayllarini 2026-yil 13-dekabrda belgilar bo‘yicha tekshirdik (belgilar kodlari: ʻ U+02BB, ʼ U+02BC, ‘ U+2018, ’ U+2019 va kirill harflari U+040E, U+049A, U+0492, U+04B2).

| Shrift | ‘ ’ (U+2018/2019) | ʻ U+02BB | ʼ U+02BC | Kirillning o‘zbekka xos harflari |
|---|---|---|---|---|
| Inter | bor | bor | bor | bor |
| Montserrat | bor | bor | bor | bor |
| Source Sans 3 | bor | bor | bor | bor |
| Golos Text | bor | yo‘q | bor | bor |
| Roboto | bor | yo‘q | bor | bor |
| Open Sans | bor | yo‘q | bor | bor |
| Manrope | bor | yo‘q | yo‘q | U+049A, U+0492, U+04B2 yo‘q; U+040E bor |
| Playfair Display | bor | bor | bor | U+04B2 yo‘q |
| Poppins | bor | yo‘q | bor | kirill umuman yo‘q |

Xulosa: matnda odatdagi ‘ va ’ belgilaridan foydalansangiz (bu saytdagi kabi), ro‘yxatdagi deyarli hamma shrift ishlaydi. Agar ʻ va ʼ (alohida modifikator harflar) kerak bo‘lsa, Roboto, Golos Text va Manrope’da brauzer shu belgini boshqa shriftdan oladi va u biroz boshqacha ko‘rinadi. Shriftlar yangilanib turadi, shuning uchun o‘zingiz ham tekshiring: pastdagi test matni shu uchun.

## Google Fonts Poppins: kirill kerak bo‘lsa ishlatmang

Poppins chiroyli, lekin Google Fonts’da u faqat Latin, Latin Extended va Devanagari to‘plamlarini beradi, kirill yo‘q. Saytingiz yoki taqdimotingiz rus tilida ham bo‘lsa, ruscha matn boshqa shriftda chiqadi va juftlik buziladi. Ikki tilli brend uchun shrift avval kirillni tekshiring.

## O‘zbek harflari uchun test matni

Shriftni tanlashdan oldin uni Google Fonts’dagi «Type something» maydoniga yozib ko‘ring:

`O‘zbekiston, g‘isht, to‘y, ma’lumot, 1 234 567 so‘m, 15% chegirma ʻ ʼ`

Kirill matni uchun saytimizning ruscha versiyasidagi test qatorini nusxalang yoki shu kodlardagi harflarni yozing: U+040E, U+045E, U+049A, U+049B, U+0492, U+0493, U+04B2, U+04B3. Tekshiring: apostrof sarlavhadagi kabi chiziqda turibdimi, raqamlar tekis yoki «tushib ketayotganmi» va bu kirill harflari boshqa shriftga o‘tib ketmayaptimi.

Kirill uchun qo‘shimcha muhim fakt: Google API shriftni qismlarga (subset) bo‘lib beradi. U+040E va U+045E «cyrillic» qismida, U+049A, U+0492 va U+04B2 esa «cyrillic-ext» qismida (U+0460–052F). Brauzer kerakli qismni o‘zi tanlaydi, ammo shriftni qo‘lda ulasangiz ikkala qismni ham oling.

## 2 shriftdan brend juftligini qanday tanlash kerak

Qoida: bitta sarlavha shrifti, bitta matn shrifti; yoki bitta shrift, ikki vazn. Uchinchi shrift deyarli hech qachon kerak bo‘lmaydi.

| Juftlik | Sarlavha / matn | Qachon mos | Eslatma |
|---|---|---|---|
| Montserrat + Inter | geometrik / neytral | klinika, ta’lim, xizmat | ikkalasi ham o‘zbek harflarining hammasiga ega |
| Inter + Inter | 700 / 400 | savdo, B2B, sayt-vizitka | eng ixcham: bitta oila |
| Golos Text + Golos Text | 600 / 400 | ruscha kontent ko‘p bo‘lsa | ʻ U+02BB yo‘q |
| Lora + Source Sans 3 | serif / sans | qimmat segment, maslahat | seriflar katta ekranda yaxshi ko‘rinadi |
| Manrope + Inter | yumshoq / neytral | texnologiya, ilova | Manrope’da ʻ ʼ va kirillning U+049A, U+0492, U+04B2 harflari yo‘q |

Tanlash tartibi: (1) matn shriftini avval tanlang, chunki u eng ko‘p ko‘rinadi; (2) sarlavhani unga qarama-qarshi, lekin bir oiladan emas shriftdan qo‘ying; (3) ikkala shriftning vazn va o‘lcham jadvalini yozib qo‘ying (masalan: H1 700 / 40 px, matn 400 / 17 px); (4) test matnini ikkalasida tekshiring. Boshqa variantlar uchun [brend shriftlari](/blog/brend-shriftlari/) va [shrift uchun neyroset](/blog/shrift-uchun-neyroset/) maqolalariga qarang.

### Shartli misol: Toshkentdagi klinika uchun tanlov

Klinika saytida uzbekcha va ruscha sahifa, Instagram’da o‘zbekcha Reels bor. Tanlov: sarlavhalar uchun Montserrat 700, matn uchun Inter 400. Ikkalasida ham o‘zbek lotin va kirill harflari to‘liq, shuning uchun test matni hammasidan o‘tdi. Sarlavha 40 px, matn 17 px, qator oralig‘i 1,5. Bu qaror bir sahifada yozib qo‘yiladi va reklama kreativi, sayt va taqdimotda takrorlanadi.

## Google Fonts’ni saytga qanday ulash: CSS va yuklab olish

Eng oddiy usul: API orqali ulash. Masalan, Inter 400 va 700 uchun manzil: `https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap`. `display=swap` shrift yuklanguncha matn tizim shriftida ko‘rinishi uchun kerak. CSS’da keyin `font-family: 'Inter', sans-serif;` yozasiz: oxirgi `sans-serif` zaxira variant.

Variable (o‘zgaruvchan) shrift uchun vaznlar oralig‘i ko‘rsatiladi: `family=Inter:wght@400..700`. Biz o‘lchaganda Inter 400 va 700 so‘ralganda API bitta o‘zgaruvchan fayl beradi, shuning uchun uchinchi vazn (masalan 600) qo‘shimcha hajm talab qilmaydi.

Yuklab olish usuli: shrift sahifasida yuklab olish tugmasini bosing (tugma nomi vaqti-vaqti bilan o‘zgaradi), ZIP ichida shrift fayllari va litsenziya turadi. Bu Word, PowerPoint, Photoshop yoki Figma uchun kerak: shriftni kompyuterga o‘rnatasiz. Saytga ulash uchun esa fayllarni o‘z serveringizga qo‘yish (self-hosting) ham mumkin: Google FAQ buni ruxsat etilgan deb ko‘rsatadi, lekin kamchiliklarini ham eslatadi, masalan barcha brauzerlarga mosligini o‘zingiz ta’minlaysiz.

## Google Fonts API yoki o‘z serveringizda: tezlik va maxfiylik

Google’ning maxfiylik bo‘limiga ko‘ra, Fonts API autentifikatsiyasiz ishlaydi va cookie qo‘ymaydi hamda yozmaydi, ammo so‘rov Google serverlariga ketgani uchun IP manzil va sarlavhalar (masalan user agent) ularga ko‘rinadi ([Google Fonts maxfiylik FAQ](https://developers.google.com/fonts/faq/privacy)). O‘z serveringizdan berish sayt bilan bitta domenda ishlaydi va tashqi ulanishni kamaytiradi, lekin keshlash va yangilashni o‘zingiz hal qilasiz.

Tavsiya: kichik sayt uchun API yetarli. Tezlik va maxfiylik muhim bo‘lsa, kerakli vaznlarni yuklab, woff2 formatda o‘zingizning serverga qo‘ying. Umuman sayt tezligi haqida: [sayt tezligi](/blog/sayt-tezligi/).

## Misol: shrift juftligi sahifaga nechta kilobayt qo‘shadi

2026-yil 13-dekabrda Chrome so‘roviga API bergan woff2 fayllarini o‘lchadik (Latin qismi, 400 vazn, taxminan):

| Shrift | Latin | Kirill | Kirill-ext |
|---|---|---|---|
| Inter 400 | 23,1 KB | 7,5 KB | 10,0 KB |
| Montserrat 400 | 18,3 KB | 10,7 KB | 11,7 KB |
| Roboto 400 | 21,4 KB | 11,8 KB | 17,0 KB |
| Golos Text 400 | 11,7 KB | 6,8 KB | 5,0 KB |

Shartli hisob: Montserrat 700 (18,4 KB) + Inter 400 (23,1 KB) = taxminan 41,5 KB faqat lotin sahifasida; ruscha matn qo‘shilsa, yana taxminan 18 KB. Taqqoslash uchun to‘rt oila × uch vazn ulangan sayt 12 ta fayl bo‘ladi, bu ko‘pincha 200 KB dan oshadi (shartli taxmin). Fayllar versiyalar bilan o‘zgaradi, shuning uchun raqamlar yo‘nalish ko‘rsatadi, kafolat emas.

## Level Marketing tajribasi: shrift reklama videosi va hujjatlarda

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis (target, SMM, video, analitika) va 30 dan ortiq brend ishonadi. O‘zimizning taxminan 3 000 ta reklama videosini yozib chiqib, hook rate, hold rate va lid narxini solishtirganmiz; shu tajribadan hook va video uzunligi qoidalarimiz chiqqan. Bundan amaliy xulosa: videoning birinchi soniyalaridagi yozuv telefon ekranida o‘qilishi kerak, aks holda tomosha chizig‘i boshidayoq uziladi.

Shu sababli reklama va Reels uchun shrift qoidasi oddiy:

- Videodagi yozuv uchun qalin vazn (600 va undan yuqori), yupqa 300 vaznni kichik matnda ishlatmang.
- Bir xil ikki shrift hamma joyda: sayt, reklama kreativi, taqdimot, hisobot. Reels 48 soatda chiqarilganda shrift tanlashga vaqt qolmaydi: bir marta qaror qiling va shablonga qo‘ying.
- Brendning shrift ro‘yxatida o‘zbek lotin va rus kirillining test natijasi yozib qo‘yilgan bo‘lsin.

Oddiy sinov: reklama kreativini telefon ekranida, qo‘lingiz uzunligida ushlab ko‘ring. Sarlavha o‘qilmasa, muammo odatda shriftning o‘zida emas, vazn va kontrastda. Loyihalar soni 200 dan ortiq, boshqarilgan reklama byudjeti $700 000 dan ortiq bo‘lgan agentlik sifatida amaliy qoidani aytamiz: ko‘rinish tarqoq bo‘lsa, brendni eslab qolish qiyinlashadi, bir xil shriftlar esa oddiy kreativni ham tanish qiladi.

| Qayerda | Tekshiruv |
|---|---|
| Sayt | o‘zbek harflari, subset, `font-display` |
| Reklama video | qalin vazn, telefon o‘lchamida o‘qilishi |
| Taqdimot, hisobot | shrift kompyuterga o‘rnatilgan yoki PDF’ga o‘ralgan |
| Instagram muqovalari | bir xil juftlik, kontrast |

Loyihada shrift va vizual tizim bo‘yicha fikr kerak bo‘lsa, [bepul audit uchun ariza qoldiring](/ariza/): hozirgi kreativlaringizni ko‘rib, nimani birlashtirish mumkinligini aytamiz.

## Google Fonts bilan 6 ta tipik xato

- Uch-to‘rt xil oila: sayt og‘irlashadi, brend esa «yig‘ma» ko‘rinadi.
- Ishlatilmaydigan vaznlarni ulash: har biri qo‘shimcha fayl.
- Test qilmasdan tanlash: o‘ va g‘ belgilari boshqa shriftga o‘tib ketadi.
- Faqat saytga ulab, Word va PowerPoint uchun o‘rnatmaslik: hujjatlar boshqa shriftda ochiladi. Shriftni [PowerPoint taqdimotida](/blog/powerpoint-biznes-uchun/) ham tekshiring.
- Zaxira shrift yozmaslik (`sans-serif`).
- Litsenziyani tekshirmaslik: Google Fonts ichida ham har bir shriftning o‘z shartlari bor.

## Savol-javob

### Google Fonts shriftlari bepulmi va tijoriy loyihaga mi?

Ha, rasmiy FAQ’ga ko‘ra tijoriy foydalanish mumkin; shartlar har bir shriftning litsenziyasida (ko‘pincha SIL Open Font License) yozilgan.

### Google Fonts’dan shriftni qanday yuklab olish mumkin?

Shrift sahifasida yuklab olish tugmasini bosing: ZIP ichida shrift fayllari va litsenziya bo‘ladi. Keyin ularni kompyuterga o‘rnating yoki saytga qo‘ying.

### Inter va Roboto o‘zbek harflarini ko‘rsatadimi?

Tekshiruvimizda Inter hamma belgilarni ko‘rsatdi; Roboto ‘ ’ va ʼ ni ko‘rsatdi, ʻ (U+02BB) yo‘q. Shriftlar yangilanadi, shuning uchun test matnini o‘zingiz tekshiring.

### Kirill uchun qaysi shriftlarni olish kerak?

Inter, Montserrat, Source Sans 3 va Golos Text kirill qismiga ega. Poppins’da kirill yo‘q.

## Xulosa

Google Fonts bepul va tijoriy ishga yaraydi, lekin o‘zbek harflari kafolatlanmagan: har bir shriftni test matni bilan tekshirish kerak. Ikki shrift tanlang, vaznlarni cheklang va hamma joyda bir xil ishlating. Brendingiz vizual tizimini tekshirtirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Brend shriftlari: o‘zbek lotin va kirill uchun to‘g‘ri tanlov](/blog/brend-shriftlari/)
- [Shrift uchun neyroset: topish, juftlash va o‘zbek harflari](/blog/shrift-uchun-neyroset/)
- [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/)
