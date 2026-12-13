---
title: ShareX nima: ekran rasmi va video yozish, yuklash xavfsizligi
description: ShareX nima, rasmiy saytdan qanday yuklab olinadi, ekran rasmi va GIF yozish, avtomatik yuklash xavfi (2026-yil dekabr). Xato hisoboti va yo‘riqnoma namunasi.
date: 2026-12-13
slug: sharex-biznes-uchun
type: article
tags: ShareX, skrinshot, ekranni yozish, Windows, yo‘riqnoma
key: sharex-biznes-uchun
rubric: biznes
---

ShareX — Windows uchun bepul va ochiq kodli skrinshot hamda ekran yozish dasturi. Ekran rasmini oladi, ustiga strelka va raqamlar chizadi, GIF yoki video yozadi va natijani tanlangan joyga yuklaydi. Rasmiy sayti getsharex.com. Muhim ogohlantirish: yuklash manzillarini sozlamasdan mijoz ma’lumotlari bor ekranni olmang.

## ShareX nima va uni kim chiqargan

ShareX — ShareX Team jamoasi 2007-yildan beri ishlab kelayotgan dastur. Rasmiy sahifada u «bepul va ochiq kodli skrinshot vositasi» deb tasvirlangan; reklama yo‘q, hisob ochish shart emas, dastur yengil. Platforma: faqat Windows. Saytda macOS va Linux uchun alohida «artifacts» sahifasi bor, lekin asosiy dastur Windows uchun mo‘ljallangan.

Sayt yozishicha, dastur 34 milliondan ortiq marta yuklab olingan va 18 yildan ortiq rivojlantirilgan. Interfeys tillari ro‘yxatida rus tili bor; o‘zbek tili ro‘yxatda ko‘rinmadi. Yangi interfeys bilan birga «ShareX Classic» deb ataladigan eski ko‘rinish ham taklif qilinadi: o‘zgarish sizga to‘g‘ri kelmasa, eski ko‘rinishga qaytish mumkin.

## ShareX yuklab olish: rasmiy sayt va versiya

Dasturni faqat getsharex.com/downloads sahifasidan yoki saytdagi Microsoft Store va Steam havolalaridan oling. Variantlar: Setup (o‘rnatuvchi), Portable (o‘rnatmasdan), Dev build (sinov versiyasi), Microsoft Store va Steam. «ShareX rus tilida yuklab olish» deb qidirsangiz, qo‘shimcha reklama o‘rnatuvchi qo‘shilgan nusxa chiqishi mumkin: ish kompyuteriga faqat rasmiy manbadan o‘rnating. Kod ochiq, GitHub’da ko‘rish mumkin (ShareX github).

Rasmiy o‘zgarishlar sahifasida (2026-yil dekabr holatiga) eng oxirgi versiya 22.5.0, sanasi 2026-yil 26-noyabr. Unda matnni tanish (OCR) yangilangan: Windows OCR o‘rniga PaddleOCR ishlatiladi, u 100 dan ortiq tilni qo‘llab-quvvatlashi aytilgan va qurilmaning o‘zida ishlaydi. O‘zbek tilini aniq qo‘llab-quvvatlashi haqida sahifada yozilmagan: o‘zingiz sinab ko‘ring.

## ShareX imkoniyatlari: nima qila oladi

Rasmiy sahifadan:

| Guruh | Nima bor |
|---|---|
| Suratga olish usullari | butun ekran, faol oyna, tanlangan maydon, aylantiriladigan sahifa (scrolling), monitor |
| Ekran yozish | video va GIF |
| Belgilash | to‘rtburchak, strelka, matn, raqamli qadam (Step), xiralashtirish (Blur), piksellash, ko‘rsatkich |
| Yuklashdan keyingi amallar | buferga nusxa, faylga saqlash, rasm tahrirlagichda ochish, QR kod |
| Yuklash | rasm, fayl, matn, URL; havolani qisqartirish |
| Qo‘shimcha asboblar | chizg‘ich, rang tanlagich, OCR, rasm o‘lchamini o‘zgartirish, GIF kesish |

Sun’iy intellekt haqida: ShareX’da generativ AI yo‘q. Yagona «aqlli» asbob — matnni tanish (OCR), yuqorida aytilgan, qurilmaning o‘zida ishlaydi. Matn yozish, xato tavsifini tartiblash yoki yo‘riqnoma tuzish uchun tashqi yordamchi (ChatGPT, Claude, Gemini) alohida ishlatiladi, lekin unga mijoz ma’lumoti bor ekranni yubormang. Batafsil: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Ogohlantirish: yuklash manzillari va maxfiy ekranlar

ShareX maxfiylik siyosati (getsharex.com/privacy-policy) bo‘yicha dastur o‘zi hech qanday ma’lumot yig‘maydi. Fayllarni foydalanuvchi tanlab sozlagan uchinchi tomon xizmatlariga yuboradi. Dastur yangilanishni tekshirish uchun GitHub API’dan foydalanadi. Ya’ni xavf dasturda emas, sizning sozlamangizda: «yuklash manzili» sifatida qaysi xizmat tanlangan bo‘lsa, ekran rasmi o‘sha yerga ketadi.

Biznes uchun qoidalar:

1. Birinchi ishga tushirishda Destinations (manzillar) sozlamasini oching va qaerga yuklanayotganini ko‘ring. Aniq bilmasangiz, yuklashni o‘chiring.
2. After capture tasks (suratga olishdan keyingi amallar) ro‘yxatida «Upload image to host» belgisini olib tashlang. Faqat buferga nusxa va faylga saqlash qoldiring.
3. Yuklash zarur bo‘lsa, kompaniyaning o‘z xotirasini tanlang. Rasmiy saytda Amazon S3, Google Cloud Storage va Cloudflare R2 uchun alohida qo‘llanmalar bor.
4. «Show Before upload window» (yuklashdan oldin oyna) imkoniyatini yoqing: bu har yuklashdan oldin so‘raydi.
5. Mijoz ismi, telefon raqami, to‘lov summalari yoki parol ko‘ringan ekranni olishdan oldin Blur yoki Pixelate bilan yashiring.

Ommaviy havola — ochiq havola. Uni biladigan har kim rasmni ko‘ra oladi, shu sabab chat yoki bug-trekerga rasm faylini o‘zingiz yuklaysiz, ommaviy havolani tarqatmaysiz. Xuddi shu xavf haqida [Lightshot nima: prnt.sc havolalari ochiq](/blog/lightshot-biznes-uchun/) maqolasida yozilgan.

## 3 ta biznes ishi: ShareX bilan nima qilish mumkin

### 1. Dasturchiga xato hisoboti

Dasturchi «ishlamayapti» so‘zidan hech narsa tushunmaydi. Hisobot shabloni:

1. Xato chiqqan ekranni Region capture bilan oling, xato matni va manzil qatori ko‘rinib tursin.
2. Strelka bilan joyini belgilang, raqamli Step bilan 1–2–3 tartibini qo‘ying.
3. Murakkab holat bo‘lsa, GIF yozing: 10–15 soniyada bosilgan tugmalar ko‘rinadi.
4. Xabarga qo‘shing: nima qildingiz, nima kutdingiz, nima bo‘ldi, qaysi brauzer va sana.

Texnik topshiriq yozish haqida [Texnik topshiriq uchun neyroset](/blog/texnik-topshiriq-uchun-neyroset/) maqolasini ko‘ring.

### 2. Xodimga yo‘riqnoma

Yangi xodimga CRM yoki kassa dasturidagi harakatni tushuntirish uchun har qadam ekran rasmi bilan yoziladi. Har rasmga raqamli Step qo‘ying va ostiga bitta jumla yozing. Yo‘riqnoma yig‘ilgach, uni ish papkasida saqlang. Qanday yozish va yangilab turish haqida [Biznes reglamentlari](/blog/biznes-reglamentlari/) maqolasida bor. Video bilan tushuntirish kerak bo‘lsa, [OBS Studio](/blog/obs-studio-biznes-uchun/) yoki [Loom AI](/blog/loom-ai-biznes-uchun/) ham mavjud.

### 3. Raqamlar belgilangan hisobot rasmi

Reklama yoki sotuv jadvalidan rasm olib, muhim raqamni ramka yoki strelka bilan belgilab, rahbarga yuborish: o‘n daqiqalik ish. Qoida: rasmga bitta xulosa qo‘shing («CPL oshdi: 3-hafta»), to‘liq jadvalni emas, kerakli qatorni ko‘rsating. Maxfiy ustunlarni (mijoz telefoni, narx) Blur bilan yoping.

## Level Marketing tajribasi: hisobot va ekran rasmi

Hisobotni biz har oy mijozning ofisida shaxsan taqdim etamiz. Siz ham xuddi shunday qiling: hisobotdagi har bir raqamga bitta jumla va bitta strelka bering. Ekran rasmi shu uchun kerak: raqam yoniga «nima o‘zgardi» deb yozilgan belgi qo‘yilsa, suhbat raqamni izohlashdan «keyin nima qilamiz» savoliga o‘tadi.

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis va 30 dan ortiq brend bilan. Meta reklama kabinetlarida $600 000 dan ortiq byudjetni boshqarganmiz; bu reklama ko‘rsatkichi, sotuv emas. Ekran rasmi bilan ishlaydigan xodim uchun uchta qoida:

| Qoida | Qanday amal qilasiz |
|---|---|
| Maxfiylik | mijoz telefoni va summalarni rasmdan Blur bilan yoping |
| Aniqlik | har rasmda bitta xulosa va bitta belgi |
| Manzil | rasm faqat kompaniya xotirasiga yoki ish chatiga tushsin |

Bizning o‘z CRM’imizda AI yordamchi bor: u savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlar haqida eslatadi. Sizga shundan olinadigan saboq: lid ma’lumotlari bitta tizimda tursin, tasodifiy bepul xizmatda emas. Mijoz ekranini yuklash o‘rniga kerakli maydonni CRM yoki ichki papkaga ko‘chiring.

Yana bir amaliy qoida: lidga 30 daqiqa ichida javob bering. Xodimlar uchun yozilgan qisqa yo‘riqnoma (ekran rasmi bilan, 5 qadamdan oshmasin) shu qoidani bajarishni osonlashtiradi: yangi xodim qaysi tugmani bosishni va birinchi xabarda nimani yozishni ko‘radi. Mutaxassislarning bonusi mijoz shartnomani yangilashiga bog‘liq, shuning uchun hisobot va yo‘riqnomalar tushunarli bo‘lishi ular uchun ham muhim, sizga ham shunday bo‘lsin.

Reklama hisobotingiz yoki lidlar bilan ishlashingizni ko‘rib chiqishimizni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## ShareX va Lightshot, Windows asboblari: neytral taqqoslash

| Mezon | ShareX | Lightshot | Windows’ning o‘zidagi asbob |
|---|---|---|---|
| Narx | bepul, ochiq kod | bepul | tizimga kiritilgan |
| Video va GIF yozish | bor | qidirib ko‘ring | video yozish imkoniyati sozlanadi |
| Belgilash asboblari | ko‘p (Step, Blur, Spotlight) | oddiy | oddiy |
| Avtomatik yuklash | sozlanadi, siz tanlaysiz | bulutga yuklash bor | yo‘q |
| Qiyinlik | o‘rtacha | oson | oson |

Qoida: kuniga bir-ikki skrinshot olsangiz, Windows’ning o‘zidagi asbob yetadi. Ko‘p belgilash, GIF va seriyali ish kerak bo‘lsa, ShareX. [Lightshot](/blog/lightshot-biznes-uchun/) ommaviy havolalari bo‘yicha alohida ehtiyot talab qiladi. Brauzerda ishlash uchun [Google Chrome biznes uchun](/blog/google-chrome-biznes-uchun/) ham foydali bo‘lishi mumkin.

## Xato hisoboti shabloni: to‘ldirilgan misol

Shartli misol. Onlayn do‘kon egasi dasturchiga yozadi. Yomon xabar: «Savat ishlamayapti». Yaxshi xabar quyidagi jadvalga o‘xshaydi.

| Maydon | To‘ldirilgan misol |
|---|---|
| Sana va vaqt | 13-dekabr, 14:20 |
| Qurilma va brauzer | Windows, Chrome |
| Sahifa | /savat/ |
| Qadamlar | 1) mahsulot qo‘shildi 2) «Buyurtma berish» bosildi 3) sahifa oq qoldi |
| Kutilgan natija | buyurtma shakli ochiladi |
| Haqiqiy natija | oq ekran, GIF ilova qilingan |
| Rasm | 1 ta ekran rasmi, xato matni strelka bilan belgilangan |

Bunday hisobot bilan dasturchi savol bermasdan ishga kirishadi. Shablonni Word yoki Google Docs’da saqlang va har safar nusxa oling. ShareX tasvirni buferga nusxalash yoki faylga saqlash bilan chat oynasiga tezda qo‘yishga yordam beradi, lekin yuborishdan oldin rasmda boshqa mijoz ma’lumoti qolmaganini tekshiring.

## Cheklovlar

- Faqat Windows; Mac’da asosiy dastur ishlamaydi.
- Sozlamalar ko‘p, birinchi marta 20–30 daqiqa sarflang.
- Avtomatik yuklash sozlamasini noto‘g‘ri qoldirsangiz, ma’lumot begona xizmatga ketishi mumkin.
- OCR natijasini, ayniqsa o‘zbek matnini, har doim tekshiring.
- Jamoada bir xil sozlamani qoidaga aylantiring: kim, qayerga yuklaydi.

## Savol-javob

### ShareX nima?

ShareX — Windows uchun bepul va ochiq kodli dastur: ekran rasmi oladi, belgilaydi, GIF va video yozadi hamda natijani tanlangan joyga yuboradi.

### ShareX’ni qayerdan yuklab olish xavfsiz?

Faqat getsharex.com sahifasidan yoki u ko‘rsatgan Microsoft Store va Steam’dan. Boshqa saytlardagi «bepul» nusxalar reklama yoki zararli dastur qo‘shishi mumkin.

### ShareX rasmni avtomatik internetga yuklaydimi?

Rasmiy maxfiylik siyosatiga ko‘ra dastur fayllarni faqat siz tanlagan va sozlagan uchinchi tomon xizmatiga yuboradi. Yuklash sozlamasini tekshirib, kerak bo‘lmasa o‘chirib qo‘ying.

### ShareX Mac yoki telefonda ishlaydimi?

Asosiy ShareX Windows uchun. Sayt macOS va Linux uchun alohida sahifa keltiradi, lekin Mac egalari uchun odatdagi tizim vositasi yoki boshqa dastur qulayroq.

## Xulosa: kimga ShareX kerak

ShareX: Windows’da ko‘p ekran rasmi olib, hisobot, yo‘riqnoma va xato tavsifi tayyorlaydigan menejer, SMM mutaxassisi va yordamchilar uchun. Asosiy qoida bitta: yuklash manzilini o‘zingiz tanlang va maxfiy ekranni yashiring. Hisobotlaringiz va lid bilan ishlash tizimingizni ko‘rib chiqish uchun Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Lightshot nima: prnt.sc havolalari ochiq va xavfsiz ish tartibi](/blog/lightshot-biznes-uchun/)
- [OBS Studio nima: ekranni yozish va jonli efir, sozlamalar](/blog/obs-studio-biznes-uchun/)
- [Biznes reglamentlari: qanday yozish va jonli saqlash](/blog/biznes-reglamentlari/)
