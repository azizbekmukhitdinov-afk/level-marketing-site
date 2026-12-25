---
title: Dataset nima: turlari, misol va tayyorlash tartibi
description: Dataset nima, o‘qitish, tekshiruv va sinov to‘plami farqi, biznes ma’lumotidan dataset tayyorlash shabloni, sifat mezonlari va maxfiylik qoidalari.
date: 2026-12-25
slug: dataset-nima
type: article
tags: dataset, ma’lumotlar to‘plami, AI o‘qitish, tahlil
key: dataset-nima
rubric: biznes
cohort: biz
---

Dataset (ma’lumotlar to‘plami) — bu tahlil qilish, model o‘qitish yoki sinash uchun bir joyga tartib bilan yig‘ilgan ma’lumotlar. Masalan, mijozlar ro‘yxati, o‘n ming rasm, qo‘ng‘iroq yozuvlari yoki sotuv jadvali. Sifati model yoki hisobot natijasini bevosita belgilaydi.

## Dataset turlari

Ma’lumot shakliga qarab ajratiladi.

| Tur | Misol | Qayerda ishlatiladi |
|---|---|---|
| Jadval (tuzilgan) | Sotuv, lidlar | Hisobot, bashorat |
| Matn | Sharhlar, yozishmalar | Toifalash, chatbot |
| Rasm | Mahsulot fotolari | Tanib olish |
| Audio | Qo‘ng‘iroqlar | Nutqni matnga aylantirish |
| Aralash | Matn va rasm | Katta AI modellar |

## O‘qitish, tekshiruv va sinov to‘plamlari

Model o‘rgatilganda ma’lumot uch qismga bo‘linadi. O‘qitish qismidan model o‘rganadi, tekshiruv qismida sozlamalar tanlanadi, sinov qismida esa yakuniy sifat o‘lchanadi. Sinov qismi o‘qitishda ko‘rinmasligi shart, aks holda natija yolg‘on yaxshi chiqadi.

| Qism | Vazifasi | Taxminiy ulush (shartli) |
|---|---|---|
| O‘qitish | O‘rganish | 70% |
| Tekshiruv | Sozlash | 15% |
| Sinov | Yakuniy baho | 15% |

## Yaxshi dataset belgilari

To‘liqlik, aniqlik, dolzarblik, takrorsizlik va vakillik muhim. Vakillik deganda ma’lumot haqiqiy vaziyatni aks ettirishi tushuniladi: faqat Toshkent mijozlaridan yig‘ilgan to‘plam viloyatlar haqida yaxshi xulosa bermaydi.

## Biznes uchun dataset shabloni

CRM yoki jadvaldan quyidagi ustunlar bilan boshlang.

| Ustun | Format | Nima uchun |
|---|---|---|
| Sana | kun.oy.yil | Mavsum |
| Manba | ro‘yxatdan | Reklama samarasi |
| Mahsulot | ro‘yxatdan | Talab |
| Holat | yangi, sotildi, rad | Natija |
| Rad sababi | ro‘yxatdan | Yaxshilash |
| Summa | so‘m | Tushum |

Har ustunda erkin matn emas, tanlov bo‘lsa, ma’lumot toza qoladi. Bunday tartib uchun [CRM](/blog/crm-tanlash/) qulay.

## Ma’lumotni tozalash tartibi

1. Takroriy yozuvlarni telefon bo‘yicha birlashtiring.
2. Bo‘sh va noto‘g‘ri formatli kataklarni belgilang.
3. Bir xil narsaning turli yozilishini («Toshkent», «Tashkent») birlashtiring.
4. Keraksiz shaxsiy ma’lumotni olib tashlang.
5. O‘zgarishlarni yozib boring va asl faylni saqlang.

Shartli misol: 1 000 qatordan 120 tasi dubl, 80 tasida manba yo‘q bo‘lsa, tahlil 800 qator atrofida ishonchli bo‘ladi va buni hisobotda aytish kerak.

## Dataset sifatini tekshirish: besh savol

Modelga yoki hisobotga berishdan oldin jadvalga qarab javob bering. Har ustun to‘lganmi, bo‘sh kataklar ulushi qancha? Takror yozuv bormi? Sana va summa bir xil formatdami? Ma’lumot qaysi davrni qamraydi va eskirmaganmi? Qaysi mijoz guruhi yetarli emas? Javoblarni raqam bilan yozing: masalan, «manba ustuni 12 foiz bo‘sh». Shunda keyingi oy yaxshilanish bor-yo‘qligini solishtirish mumkin. Tekshiruvni bitta odamga biriktiring, aks holda hamma boshqasi qiladi deb o‘ylaydi va jadval asta-sekin ishonchsiz bo‘lib qoladi.

## Level Marketing tajribasi: reklama rolikari to‘plami

Biz Toshkentda ishlaydigan marketing agentligimiz, 25 dan ortiq mutaxassisimiz bor. O‘zimizning taxminan 3 000 ta reklama rolikimizni matnga ko‘chirib, hook rate, hold rate va lid narxi bilan solishtirganmiz — bu amalda katta dataset: har bir rolik bitta qator, har ko‘rsatkich bitta ustun.

Bundan olgan maslahatimiz: raqamli ko‘rsatkichlarni matn bilan bitta jadvalda saqlang, aks holda keyin ularni bog‘lash qiyin. Har ustun nimani anglatishini bir varaqda yozib qo‘ying. Reklama ma’lumotingizni birga tartiblash uchun [bepul auditga yoziling](/ariza/).

Kichik biznesga ham shu tartib mos keladi: har bir murojaatda manba va natijani yozib boring. Bir necha oydan keyin qaysi reklama sotuvga olib kelganini taxmin bilan emas, o‘z ma’lumotingizdan ko‘rasiz.

Boshlash uchun katta tizim shart emas: bitta jadval, bitta javobgar va haftalik qisqa tekshiruv yetadi. Boshlashdan oldin kutilgan natijani bir gap bilan yozib qo‘yish ham foydali.

## Tayyor datasetlar qayerdan olinadi

Ochiq platformalar va davlat ochiq ma’lumotlari mavjud, ammo har birining litsenziyasini o‘qing: ayrimlari tijorat maqsadida ruxsat bermaydi. O‘z ma’lumotingiz odatda eng foydalisi. Tahlil uchun [ma’lumotlar tahlili uchun sun’iy intellekt](/blog/analitik-uchun-suniy-intellekt/) yoki [Julius AI](/blog/julius-ai-biznes-uchun/) kabi vositalar yordam beradi.

## Maxfiylik va huquq

Shaxsiy ma’lumotni faqat rozilik va aniq maqsad bilan ishlating. Ism, telefon, pasportni tahlilga kerak bo‘lmasa olib tashlang yoki kodlang. Tashqi xizmatga yuklashdan oldin shartlarini tekshiring. Qonun talablari bo‘yicha huquqshunos bilan maslahatlashing.

## Ko‘p uchraydigan xatolar

Sinov ma’lumotini o‘qitishga qo‘shib yuborish, faqat muvaffaqiyatli holatlarni yig‘ish, eski narx va mahsulotlarni aralashtirish, ustun ma’nosini yozib qo‘ymaslik. Har bir xato keyinchalik ishonchli ko‘rinadigan noto‘g‘ri xulosaga olib keladi.

## Belgilash (razmetka): datasetga ma’no berish

Ko‘p vazifada ma’lumotning o‘zi yetmaydi, har qatorga to‘g‘ri javob ham kerak. Masalan, 500 ta mijoz xabarini modelga o‘rgatish uchun har biriga toifa yoziladi. Bu ish belgilash deyiladi.

| Xabar (shartli) | Toifa | Shoshilinchlik |
|---|---|---|
| «Narxi qancha?» | narx | oddiy |
| «Buyurtma kelmadi» | shikoyat | yuqori |
| «Qaysi filialda bor?» | manzil | oddiy |
| «Bo‘lib to‘lash bormi?» | to‘lov | o‘rtacha |

Belgilashdan oldin qisqa qo‘llanma yozing: har toifaga ta’rif va ikkita misol. Ikki xodim bir xil 50 xabarni alohida belgilasin va natijani solishtirsin. 50 tadan 10 tasida farq chiqsa, muammo xodimda emas, toifalar chalkash. Ta’riflarni aniqlashtiring va qayta urinib ko‘ring. Shubhali qatorlarni «aniq emas» deb alohida belgilash ham to‘g‘ri: majburan tanlangan javob modelni adashtiradi.

## Datasetni hujjatlashtirish: bir varaqlik pasport

Bir necha oydan keyin jadvalni ochgan odam uni tushunishi kerak. Quyidagi shablonni nusxalang:

> Nomi: … Maqsadi: … Manbasi: … Davri: … Qatorlar soni: … Ustunlar ma’nosi: … Kim kirishi mumkin: … Oxirgi yangilanish: … Ma’lum kamchiliklar: …

Oxirgi qator eng foydalisi. «Mart oyida manba yozilmagan» yoki «viloyat mijozlari kam» degan bir gap noto‘g‘ri xulosadan asraydi. Faylga sana bilan nom bering va eski versiyani o‘chirmang: hisobot qaysi ma’lumotdan chiqqanini keyin ko‘rsatish kerak bo‘ladi.

## Savol-javob

### Excel fayl dataset bo‘ladimi?

Ha, tartibli jadval ham dataset hisoblanadi.

### Qancha ma’lumot kerak?

Vazifaga bog‘liq; sifat va vakillik miqdordan muhim.

### Sintetik ma’lumot nima?

Kompyuter yaratgan sun’iy yozuvlar; yetishmagan holatlarni to‘ldiradi, lekin haqiqiy sinov o‘rnini bosmaydi.

### Kim javobgar?

Ma’lumotni yig‘gan kompaniya uning himoyasi uchun javob beradi.

## Xulosa

Dataset — AI va tahlilning xomashyosi. Avval ustunlarni tartibga keltiring, takror va xatoni tozalang, keyin modelga murojaat qiling.

## Shu mavzuda yana

- [Ma’lumotlar tahlili uchun sun’iy intellekt: jadval va tekshiruv](/blog/analitik-uchun-suniy-intellekt/)
- [Julius AI nima: Excel va CSV tahlili, narx va xavfsizlik](/blog/julius-ai-biznes-uchun/)
- [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/)
