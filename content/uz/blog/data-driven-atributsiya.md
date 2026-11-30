---
title: Data-driven atributsiya: Google Ads va GA4’da qanday ishlaydi
description: Data-driven atributsiya nima: Google Ads va GA4 konversiyani reklamalar orasida qanday bo‘ladi, qancha ma’lumot kerak va kichik akkauntda qanday cheklovlar bor.
date: 2026-11-30
slug: data-driven-atributsiya
type: article
tags: atributsiya, google ads, google analytics 4, reklama hisoboti, target reklama
key: data-driven-atributsiya
rubric: target
---

Data-driven atributsiya — bu konversiyani mijoz yo‘lidagi reklama aloqalari orasida qat’iy qoida bilan emas, akkauntning o‘z ma’lumotlari asosida taqsimlaydigan model. Oxirgi bosish modeli butun ariza yoki sotuvni oxirgi bosilgan reklamaga yozadi; data-driven esa har bir bosish natijaga qancha hissa qo‘shganini hisoblashga urinadi. Bu maqolada model qanday ishlashini, Google Ads va GA4’da nima qolganini, qancha konversiya kerakligini va kichik biznes akkauntida undan qanday foydalanishni ko‘rib chiqamiz.

## Data-driven atributsiya qanday ishlaydi

Odam bugun YouTube’da klinika videosini ko‘radi va bosadi, ertaga Google’da «stomatologiya Chilonzor» deb qidiradi, uch kundan keyin esa klinika nomini yozib, brend reklamasi orqali ariza qoldiradi. Oxirgi bosish modeli bu arizani to‘liq brend qidiruviga beradi. Natijada YouTube va umumiy qidiruv «foydasiz» ko‘rinadi, garchi mijozni aynan ular boshlab kelgan bo‘lsa ham.

Data-driven model boshqacha savol beradi: **konversiya qilgan va qilmagan odamlarning yo‘llari nimasi bilan farq qiladi?** Google yordam markazi bo‘yicha model aynan shu ikki guruh yo‘llarini solishtiradi va har bir reklama aloqasining konversiya ehtimoliga ta’sirini baholaydi ([Google Ads yordami](https://support.google.com/google-ads/answer/6394265)). GA4 tavsifida esa model reklamani ko‘rgan foydalanuvchilarni o‘xshash, lekin bu aloqa bo‘lmagan foydalanuvchilar bilan taqqoslashi aytiladi ([GA4 yordami](https://support.google.com/analytics/answer/10596866)).

Soddalashtirib aytganda, agar YouTube bosishi bor yo‘llar konversiyaga bosishsiz yo‘llardan sezilarli ko‘proq olib kelsa, YouTube’ga kreditning katta qismi beriladi. Agar brend qidiruvi har qanday holatda ham oxirida paydo bo‘lsa-yu, natijaga deyarli ta’sir qilmasa, uning ulushi kamayadi.

## Google Ads va GA4’da qaysi modellar qoldi

2023-yilda Google qoidaga asoslangan modellarning ko‘pini olib tashladi. Hozirgi holat:

| Joy | Mavjud modellar | Muhim nuance |
|---|---|---|
| Google Ads | Data-driven, oxirgi bosish | First click, linear, time decay, position-based endi qo‘llab-quvvatlanmaydi ([manba](https://support.google.com/google-ads/answer/6259715)) |
| GA4 | Data-driven, paid and organic last click, Google paid channels last click | Qolgan modellar 2023-yil noyabridan mavjud emas ([manba](https://support.google.com/analytics/answer/10596866)) |

Google Ads’da data-driven ko‘pchilik konversiya amallari uchun standart model hisoblanadi va qidiruv (Shopping bilan), YouTube, Display va Demand Gen’dagi bosish va video aloqalarini hisobga oladi. GA4’da esa model barcha kanallardagi bosishlarni ko‘radi, lekin to‘g‘ridan-to‘g‘ri kirishlar (direct) kredit olmaydi — agar butun yo‘l faqat direct’dan iborat bo‘lmasa.

Barcha modellar haqida umumiy tushuncha va Meta’dagi atributsiya oynasi bilan farqi uchun [Meta’dagi atributsiya oynasi haqidagi maqolani](/blog/meta-atributsiya-oynasi/) o‘qing: Meta o‘z qoidalari bilan hisoblaydi va Google modeli uni ko‘rmaydi.

## Qancha ma’lumot kerak

Google’ning hozirgi qoidasi: barcha konversiya amallari data-driven uchun mos, hajmidan qat’i nazar. Lekin yordam markazida tavsiya bor — 30 kun ichida qo‘llab-quvvatlanadigan tarmoqlarda kamida **200 konversiya va 2 000 reklama aloqasi**. Ma’lumot kamroq bo‘lsa, model baribir ishlaydi, faqat kreditni aniqroq emas, umumiyroq naqshlar bo‘yicha taqsimlaydi.

O‘zbekistondagi oddiy xizmat biznesi uchun bu muhim. Oyiga 40–80 ta ariza oladigan klinika, o‘quv markazi yoki mebel ustaxonasi tavsiyadagi chegaradan ancha past. Demak, ularning akkauntida data-driven «aqlli taqsimot» emas, balki ko‘proq umumiy statistik taxmin bo‘ladi.

## Shartli misol: klinika va uch kampaniya

Shartli misol. Stomatologiya klinikasi Google Ads’da uch kampaniya yuritadi: YouTube video, umumiy qidiruv («implant narxi» kabi so‘rovlar) va brend qidiruvi. Oyiga 100 ta onlayn ariza, reklama byudjeti 30 mln so‘m.

| Kampaniya | Xarajat, mln so‘m | Oxirgi bosish bo‘yicha arizalar | Data-driven bo‘yicha arizalar | Ariza narxi (oxirgi bosish) | Ariza narxi (data-driven) |
|---|---|---|---|---|---|
| YouTube video | 10 | 8 | 22 | 1,25 mln | 455 ming |
| Umumiy qidiruv | 14 | 32 | 43 | 437 ming | 326 ming |
| Brend qidiruvi | 6 | 60 | 35 | 100 ming | 171 ming |
| Jami | 30 | 100 | 100 | 300 ming | 300 ming |

Jami arizalar soni o‘zgarmadi — faqat ular kampaniyalar orasida boshqacha bo‘lindi. Oxirgi bosish bo‘yicha qaralsa, YouTube’ni o‘chirish kerakdek tuyuladi. Data-driven bo‘yicha esa YouTube ariza narxi umumiy o‘rtachadan biroz qimmatroq, lekin yo‘lning boshida ishlaydi. Brend qidiruvi esa avval ko‘ringanidek «arzon yulduz» emas.

Bu yerda bitta muhim xulosa bor: data-driven ham **korrelyatsiyaga** asoslanadi. U YouTube’ni ko‘rgan odamlar ko‘proq ariza qoldirishini ko‘radi, lekin ular baribir kelarmidi — bunga to‘liq javob bera olmaydi. Bu savolga holdout yoki geo test javob beradi, bu haqda [inkrementallik va lift test maqolasida](/blog/inkrementallik-lift-test/) yozganmiz.

## Kichik akkaunt uchun cheklovlar

- **Kam konversiya.** 200 dan ancha past hajmda kredit taqsimoti hafta sayin «sakrashi» mumkin. Bir oylik o‘zgarishga qarab byudjetni keskin ko‘chirmang.
- **Faqat Google aloqalari (Google Ads’da).** Instagram reklamasi, Telegram kanal posti yoki ko‘chadagi banner Google Ads modeliga kirmaydi. Agar mijozni Instagram boshlab kelgan bo‘lsa, kredit baribir Google kampaniyalari orasida bo‘linadi.
- **Ko‘rishlar, bosishsiz ta’sir.** GA4 bosishlar bilan ishlaydi; Meta reklamasini faqat ko‘rib, keyin brendni qidirgan odamning yo‘lida bu reklama ko‘rinmaydi.
- **Onlayn konversiya ≠ sotuv.** Agar sizning konversiyangiz «forma yuborildi» bo‘lsa, model ariza sonini taqsimlaydi, pul emas. Sotuvni CRM’dan import qilmasangiz, model sifatsiz arizalarni ham bir xil qadrlaydi. Arizalar CRM’ga qanday tushishi haqida — [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/).
- **Rozilik va qurilmalar.** Odam telefonda bosib, kompyuterda ariza qoldirsa, bu ikki aloqa har doim ham bitta yo‘lga bog‘lanmaydi.

## Amalda qanday sozlash va tekshirish

- **1.** Google Ads’da Maqsadlar → Konversiyalar → Xulosa bo‘limiga kiring va har bir asosiy konversiya amalining atributsiya modelini ko‘ring. Kerak bo‘lsa, menyudan «Data-driven»ni tanlang.
- **2.** GA4’da Admin → Atributsiya sozlamalarida hisobot modeli va konversiya oynasini tekshiring. Sozlamani o‘zgartirish uchun mulk darajasida kamida Marketer roli kerak. Umumiy sozlash uchun [Google Analytics 4 qo‘llanmasiga](/blog/google-analytics-4/) qarang.
- **3.** Model almashtirilgan sanani yozib qo‘ying. Hisobotdagi kampaniya natijalari o‘zgaradi va keyin bu «reklama yomonlashdi» deb noto‘g‘ri tushunilishi mumkin.
- **4.** Har bir manbani UTM bilan belgilang, shunda GA4 kanal yo‘llarini to‘g‘ri yig‘adi. Batafsil — [UTM-belgilar](/blog/utm-belgilar/).
- **5.** Oyiga bir marta model taqqoslash hisobotida oxirgi bosish va data-driven natijalarini yonma-yon ko‘ring: qaysi kampaniyalar eng ko‘p «qo‘shimcha kredit» oladi va qaysilari yo‘qotadi.

## Qaror qoidalari

| Oyiga konversiyalar (30 kun) | Data-driven’ga qanday qarash | Nima qilish kerak |
|---|---|---|
| 50 dan kam | Taqsimot shovqinli | Data-driven qolsin, lekin qarorlarni CRM’dagi sotuvlar va umumiy ariza narxi bo‘yicha qiling |
| 50–200 | Yo‘nalish ko‘rsatadi | Kampaniyalar orasidagi trendni 2–3 oy kuzating, byudjetni 15–20% qadamlar bilan ko‘chiring |
| 200+ va 2 000+ aloqa | Tavsiyaga mos | Smart bidding va byudjet qarorlarida data-driven natijalariga tayanish mumkin |
| Har qanday hajm, katta xarajat | Model ≠ sabab | Muhim kanallar uchun holdout yoki geo test qiling |

## Keng tarqalgan xatolar

- **Modelni o‘zgartirib, «reklama yaxshilandi» deyish.** Jami konversiya soni bir xil; faqat taqsimot o‘zgardi.
- **Google Ads va Meta raqamlarini qo‘shish.** Har bir platforma o‘z modeli bilan hisoblaydi, bitta sotuv ikkala kabinetda ham ko‘rinishi mumkin. Umumiy samaradorlikni CRM va kassa bo‘yicha tekshiring, masalan [ROAS](/blog/roas-nima/)ni haqiqiy tushum bo‘yicha.
- **Mikro-konversiyalarni asosiy qilish.** Agar «telefon raqamini bosish» va «ariza» bir xil og‘irlikda bo‘lsa, model va strategiya arzon harakatlarga moslashadi.
- **Brend qidiruvini o‘chirib qo‘yish.** Data-driven uning ulushini kamaytirsa ham, bu «kerak emas» degani emas. Bu savolni faqat test hal qiladi.

## Savol-javob

### Data-driven atributsiya pullikmi?

Yo‘q, Google Ads va GA4’da u standart funksiya. Alohida xarajat yo‘q, lekin foydasi to‘plangan ma’lumot hajmiga bog‘liq.

### Oyiga 30 ta ariza bo‘lsa, oxirgi bosishga qaytish kerakmi?

Shart emas. Kam hajmda ikkala model ham noaniq. Muhimi — qarorni bitta model raqamlari bilan emas, CRM’dagi sotuvlar, umumiy ariza narxi va vaqt bo‘yicha trend bilan qabul qilish.

### Data-driven Instagram reklamasini hisobga oladimi?

Google Ads modelida — yo‘q, u faqat Google tarmoqlaridagi aloqalarni ko‘radi. GA4’da Instagram’dan saytga bosish bilan kelgan tashrif yo‘lga kiradi, agar havola UTM bilan belgilangan bo‘lsa. Faqat ko‘rilgan reklama esa ko‘rinmaydi.

### Model qancha vaqtda «o‘rganadi»?

Aniq muddat ma’lumot hajmiga bog‘liq. Amaliy qoida: model o‘zgargandan keyin kamida bir to‘liq konversiya sikli (sizning nishangizda ariza qoldirishdan oldingi o‘ylanish muddati) o‘tmaguncha xulosa qilmang.

## Xulosa

Data-driven atributsiya oxirgi bosishdan adolatliroq, ayniqsa yo‘lning boshida ishlaydigan video va umumiy qidiruv uchun. Lekin u faqat Google ko‘rgan bosishlar bilan ishlaydi, kam ma’lumotda noaniq va sabab-oqibatni isbotlamaydi. Shuning uchun uni yo‘nalish ko‘rsatkichi sifatida ishlating, qarorni esa CRM’dagi sotuv va testlar bilan tasdiqlang. Akkauntingizda atributsiya va konversiyalar to‘g‘ri sozlanganini tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling — qayerda raqamlar yolg‘on gapirayotganini birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Inkrementallik va lift test: sotuv reklamasiz ham bo‘larmidi?](/blog/inkrementallik-lift-test/)
- [Atributsiya oynasi Meta’da: hisobotdagi natijani qanday o‘qish](/blog/meta-atributsiya-oynasi/)
- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
