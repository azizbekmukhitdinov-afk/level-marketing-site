---
title: Vertex AI nima va qanday ishlatiladi: yangi nomi va narxi
description: Vertex AI nima: Google Cloud platformasi, endi Gemini platform deb ataladi. Kimga kerak, qanday boshlanadi va xarajat qancha.
date: 2026-12-26
slug: vertex-ai-nima-va-qanday-ishlatiladi
type: article
tags: vertex ai, google cloud, gemini, ai agent
key: vertex-ai-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Vertex AI — Google Cloud’ning modellar va AI-agentlarni qurish, ishga tushirish hamda boshqarish platformasi. 2026-yil aprelida Google uni Gemini Enterprise Agent Platform deb qayta nomladi, hozirgi hujjatlarda esa u [Gemini platform deb ataladi](https://docs.cloud.google.com/gemini/platform/name-changes). Demak, «Vertex AI» deb qidirsangiz, bugun yangi nomli hujjat va konsolga tushasiz. U dasturchi jamoasi bor kompaniyalarga mo‘ljallangan.

## Vertex AI nima uchun kerak

U modelni o‘z mahsulotingizga sanoat darajasida ulash uchun kerak: kirish huquqi, jurnal, xarajat nazorati va ko‘p modelni bitta joyda ishlatish. [Google Cloud e’loniga](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform) ko‘ra platforma agentlarni qurish, kengaytirish, boshqarish va optimallashtirishga xizmat qiladi. Gemini modellaridan tashqari boshqa kompaniyalar modellari ham katalogda mavjud. Misollar:

- mijoz savollariga kompaniya hujjatlari asosida javob beruvchi yordamchi;
- hisob-faktura va arizalardan maydonlarni ajratish;
- rasm va video generatsiyasi;
- o‘z ma’lumotingizda model sifatini baholash.

## Qayta nomlanish: nima o‘zgardi

Funksiyalar asosan saqlandi, nomlar yangilandi.

| Eski nom | 2026-yil aprel | Hozir |
|---|---|---|
| Vertex AI Platform | Gemini Enterprise Agent Platform | Gemini platform |
| Vertex AI Studio | Agent Studio | Studio |
| Vertex AI Agent Engine | Agent Runtime | Agent Runtime |

Google bayonotiga ko‘ra Vertex AI xizmatlari va yo‘l xaritasi endi alohida Vertex AI nomi bilan emas, yangi platforma ichida rivojlanadi. Internetdagi eski darsliklar eski menyu nomlarini ko‘rsatishi mumkin.

## Google AI Studio’dan farqi

Ikkisi ham Gemini’ni ishlatadi, lekin maqsad boshqa.

| Mezon | Google AI Studio | Vertex AI (Gemini platform) |
|---|---|---|
| Kim uchun | sinov va prototip | korxona mahsuloti |
| Boshlash | tez, kam sozlash | bulut loyihasi, billing, huquqlar |
| Boshqaruv | oddiy | rol, jurnal, hudud, limit |
| Misol | prompt sinovi | ichki yordamchi ishga tushirish |

G‘oyani sinash uchun avval [Google AI Studio](/blog/google-ai-studio/)dan boshlash qulay.

## Qanday boshlanadi: 6 qadam

1. Google Cloud hisobi va loyiha yarating, billing ulang.
2. Konsolda platforma (Agent Platform) bo‘limini oching va kerakli API’larni yoqing.
3. Xodimlarga faqat zarur rollarni bering.
4. Studio qismida modelni bir nechta real savolda sinang.
5. Budjet va xarajat ogohlantirishini o‘rnating.
6. Dasturchi SDK yoki API orqali ilovaga ulaydi.

[Google Cloud bepul sinov sahifasiga](https://cloud.google.com/free) ko‘ra yangi mijozlarga $300 kredit beriladi; shartlar va muddatni o‘sha sahifada o‘qing. O‘zbekiston kartasi qabul qilinishi haqida rasmiy ma’lumot topmadik.

## Xarajat qanday hisoblanadi

To‘lov foydalanishga qarab: matn modellarida kirish va chiqish tokenlari, rasm va videoda natija birligi, agent ishlatganda esa qo‘shimcha resurslar. Narxlar tez o‘zgaradi, shuning uchun aniq raqamni rasmiy narx sahifasidan oling. Shartli hisob: kuniga 200 savol, har biri uchun o‘rtacha 2 000 token bo‘lsa, kuniga 400 000, oyiga 12 million token. Bu sonni kirish va chiqish narxiga bo‘lib ko‘paytiring. Budjet ogohlantirishisiz boshlamang: kalit sizib chiqsa, hisob tez o‘sadi.

## Level Marketing tajribasi: platformadan oldin o‘lchov

Level Marketing — Toshkentdagi marketing agentligi; 30 dan ortiq brend bizga ishonadi. O‘z CRM tizimimizdagi AI-yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz lidlarni eslatadi. Uni qaysi platformada qurganimizni bu yerda aytmaymiz; muhim saboq vazifada.

Vertex kabi kuchli platformaga o‘tishdan oldin bitta ko‘rsatkichni tanlang: masalan, javobsiz qolgan ariza soni yoki birinchi javob vaqti. Bizda javob muddati 30 daqiqa. Agar oyiga bir necha o‘nta ariza bo‘lsa, ko‘pincha avval jadval va eslatma yetadi; bulut platformasi hajm, xavfsizlik va dasturchi bo‘lganda o‘zini oqlaydi. Jarayoningizni birga tahlil qilish uchun [bepul auditga yoziling](/ariza/).

Shunday tanlov qilgan jamoa sinov natijasini ikki raqamda ko‘radi: nechta savolga to‘g‘ri javob berildi va bitta javob qanchaga tushdi. Ikkalasi ham yozib borilmasa, loyiha «ishlayaptiga o‘xshaydi» bosqichida qolib ketadi va keyingi byudjetni asoslash qiyinlashadi.

## Misol: hujjat asosidagi yordamchi

Shartli misol: Toshkentdagi klinika administratorlari ish tartibi va xizmat ro‘yxati bo‘yicha savol beradi. Jamoa hujjatlarni tozalaydi, agent ularni qidirib javob beradi va manbani ko‘rsatadi. Sinov uchun 30 ta savol yozib, javoblarni solishtiradi. Tibbiy tashxis va bemor ma’lumoti bu sxemaga kirmaydi; shaxsiy ma’lumot bo‘yicha mahalliy talablarni yurist bilan tekshiring.

## Sinov loyihasini qanday o‘tkazish kerak

Birinchi loyiha to‘rt haftadan oshmasin. Birinchi haftada vazifa va 30–50 ta sinov savolini yozing, to‘g‘ri javoblarni mas’ul xodim tasdiqlasin. Ikkinchi haftada Studio’da ikki-uch modelni bir xil savollarda solishtiring: javob to‘g‘rimi, manba ko‘rsatildimi, bitta so‘rov qancha turdi. Uchinchi haftada eng yaxshisini besh-olti xodimga bering va xatolarni jurnalga yozing. To‘rtinchi haftada qaror qabul qiling: davom etamiz, o‘zgartiramiz yoki to‘xtatamiz.

| Mezon | Qabul chegarasi (shartli) |
|---|---|
| To‘g‘ri javob | 30 tadan kamida 27 tasi |
| Javob vaqti | xodim kutib qolmaydigan |
| Bitta javob narxi | byudjet ichida |
| Xavfli javob | 0 ta |

Chegarani sinovdan oldin yozing, keyin emas: aks holda natija istakka moslab talqin qilinadi.

## Huquqlar va ma’lumot

Loyihaga kimlar kirishi, qaysi ma’lumot yuklanishi va jurnallar qancha saqlanishini boshidan hal qiling. Ishdan ketgan xodimning roli o‘chirilsin, kalitlar muntazam almashtirilsin. Shaxsiy ma’lumotli hujjatni sinovga kiritishdan oldin uni yashiring yoki sun’iy namunaga almashtiring.

## Muqobillar

AWS tizimida bo‘lsangiz [Amazon Bedrock](/blog/amazon-bedrock-nima-va-qanday-ishlatiladi/), Microsoft muhitida bo‘lsangiz Microsoft Foundry mantiqan yaqin. Oddiy agent uchun [AI-agent nima](/blog/ai-agent-nima/) maqolasidagi kodsiz yo‘llar ham bor. Bulut tanlovida jamoangiz qaysi ekotizimni bilishi muhim.

## Jamoa uchun qisqa eslatma

Loyiha hujjatida uch narsa doim yangilanib tursin: qaysi model ishlatilayapti, oylik xarajat qancha va mas’ul kim. Model versiyasi almashganda sinov savollarini qayta o‘tkazing.

## Savol-javob

### Vertex AI yopildimi?

Yo‘q, u Gemini platform nomi bilan davom etmoqda.

### Dasturchisiz ishlatsa bo‘ladimi?

Studio qismida sinash mumkin, ammo mahsulotga ulash va xavfsizlik uchun texnik mutaxassis kerak.

### Bepul rejasi bormi?

Yangi Google Cloud mijoziga kredit beriladi, keyin foydalanganingiz uchun to‘laysiz.

### Ma’lumotlarim modelni o‘qitadimi?

Google Cloud’ning ma’lumot boshqaruvi shartlarini o‘qing va shartnomangizdagi sozlamalarni tekshiring.

## Xulosa

Vertex AI endi Gemini platform: kompaniya darajasidagi agent va model loyihalari uchun. Avval kichik sinov va budjet chegarasini qo‘ying. Biznesda qaysi jarayonga AI kerakligini bilmasangiz, [bepul auditdan](/ariza/) boshlang.

## Shu mavzuda yana

- [Google AI Studio: biznes uchun nima va qanday foydalanish](/blog/google-ai-studio/)
- [AWS nima: Free Tier, EC2, S3, Lightsail va hisob nazorati](/blog/aws-biznes-uchun/)
- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
