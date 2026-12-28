---
title: Ads Manager’da avtomatik qoidalar: 5 ta xavfsiz qoida
description: Ads Manager’da avtomatik qoidalar: yaratish tartibi, 5 ta tayyor xavfsiz qoida, so‘mdagi hisob, qaror jadvali va qoidalar jurnali namunasi.
date: 2026-12-08
updated: 2026-12-23
slug: ads-manager-avtomatik-qoidalar
type: article
tags: target reklama, meta ads, ads manager, avtomatik qoidalar
key: ads-manager-avtomatik-qoidalar
rubric: target
cohort: quality
---

Ads Manager’da avtomatik qoidalar — reklama ko‘rsatkichlarini siz o‘rningizda tekshiradigan «agar — unda» buyruqlari: shart bajarilsa, Meta e’lonni o‘chiradi yoki xabar yuboradi. Kichik biznesga beshta qoida yetadi: kunlik sarf xabari, sarf chegarasi, arizasiz e’lonni o‘chirish, qimmat ariza va chastota haqida ogohlantirish.

![Avtomatik qoida nimadan iborat](/img/blog/illus/ads-manager-avtomatik-qoidalar-1.jpg 1200x675)

## Avtomatik qoida nimadan iborat

Avtomatik qoida (Automated rule) — «agar shunday bo‘lsa, shuni qil» degan buyruq. U reklama hisobi darajasida saqlanadi va to‘rt qismdan iborat:

- **Kimga tegishli:** kampaniyalar, ad set’lar yoki e’lonlar — hammasi yoki tanlanganlari.
- **Shart:** ko‘rsatkich va chegara. Masalan, «sarf 10 dollardan ko‘p» yoki «chastota 3 dan yuqori». Shart qaysi davr uchun hisoblanishini ham tanlaysiz: bugun, oxirgi 3 kun, oxirgi 7 kun, butun davr.
- **Amal:** o‘chirish, yoqish, faqat xabarnoma yuborish, byudjetni yoki stavkani o‘zgartirish.
- **Jadval:** qoida qachon tekshiriladi — uzluksiz, kuniga bir marta yoki siz belgilagan kun va soatlarda.

Uchta texnik jihatni oldindan bilgan yaxshi. Ular Meta’ning dasturchilar uchun hujjatida yozilgan ([Meta for Developers: Ad Rules](https://developers.facebook.com/docs/marketing-api/ad-rules/overview)):

1. **Shartlar «va» bilan bog‘lanadi.** Qoidada uchta shart bo‘lsa, uchalasi ham bajarilgandagina amal ishlaydi. «Yoki» kerak bo‘lsa, ikkita alohida qoida oching.
2. **Qoida yangi e’lonlarni ham ko‘radi.** «Barcha faol e’lonlar» uchun ochilgan qoida keyin qo‘shilgan e’lonlarni ham avtomatik tekshiradi.
3. **«Bugun» reklama hisobining vaqt mintaqasi bo‘yicha yarim tundan boshlanadi.** Hisob boshqa vaqt mintaqasida ochilgan bo‘lsa, «bugungi sarf» siz kutgan soatda nolga qaytmaydi.

Qoidalar kabinetning «Barcha vositalar» menyusidagi «Avtomatik qoidalar» bo‘limida yoki kampaniyalar jadvali ustidagi «Qoidalar» tugmasida turadi. Tugma nomlari interfeys tiliga qarab farq qilishi mumkin.

## Avtomatik qoida qanday yaratiladi

Kompyuterda ishlash qulayroq: jadval, shartlar va tekshiruv tarixi bir ekranda ko‘rinadi.

1. Ads Manager’ni oching va to‘g‘ri reklama hisobi tanlanganini tekshiring.
2. «Qoidalar» (Rules) tugmasidan yangi qoida yaratishni tanlang. Bitta yoki bir nechta kampaniyaga tegishli qoida uchun avval ularni jadvalda belgilang.
3. Qo‘lda sozlanadigan (custom) qoidani tanlang va unga tushunarli nom bering.
4. Qo‘llanish darajasini belgilang: kampaniya, ad set yoki e’lon.
5. Amalni tanlang: o‘chirish, yoqish, xabarnoma, byudjet yoki stavkani o‘zgartirish.
6. Shartlarni va ular hisoblanadigan davrni kiriting.
7. Tekshiruv jadvali va xabar oluvchilarni belgilab, saqlang.

Saqlashdan oldin interfeys qoidaga hozir nechta obyekt tushishini ko‘rsatsa, unga qarang: o‘nlab e’lon chiqsa, shart juda keng yozilgan. Ochilgan qoidalarni ko‘rish va o‘chirib turish tartibi Meta yordam markazidagi [faol qoidalarni boshqarish](https://www.facebook.com/business/help/455596985737625) sahifasida.

Dasturchilar hujjatida yana bir cheklov bor: bitta qoidadagi barcha ko‘rsatkichlar [bitta davr bo‘yicha hisoblanadi](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-rules/overview/evaluation-spec). «Bugungi sarf» va «7 kunlik ariza narxi»ni bir qoidaga qo‘shib bo‘lmaydi — ikkita qoida oching. O‘sha hujjatga ko‘ra, «oxirgi 7 kun» davrining bugunni o‘z ichiga oladigan va olmaydigan turlari bor, shuning uchun tanlov yonidagi izohni o‘qing.

## Nega «xavfsiz» qoidadan boshlash kerak

Qoida odam emas: u kontekstni bilmaydi. Kecha sayt ishlamagani, menejer ta’tilda ekani yoki aksiya ertaga boshlanishi unga ma’lum emas. Shuning uchun qoidalarni ikki guruhga ajratamiz.

| Guruh | Amal | Xato bo‘lsa nima bo‘ladi |
|---|---|---|
| Xavfsiz | Faqat xabarnoma | Ortiqcha xat keladi, xolos |
| Xavfsiz | Aniq yomon holatda o‘chirish | Bir e’lon bir necha soat to‘xtab turadi |
| Ehtiyot talab qiladi | Byudjetni avtomatik oshirish | Pul nazoratsiz ko‘payadi |
| Ehtiyot talab qiladi | O‘chirilganini avtomatik yoqish | Siz ataylab to‘xtatgan e’lon qayta aylanadi |
| Ehtiyot talab qiladi | Stavkani o‘zgartirish | Ko‘rsatishlar keskin tushishi mumkin |

Kichik byudjetda birinchi oy faqat xavfsiz guruh bilan ishlang. Byudjetni oshirish — odam qabul qiladigan qaror: avval sotuv bo‘limi yuklamasi va ariza sifati tekshiriladi. Bu haqda — [reklama byudjetini oshirishdan oldin](/blog/reklama-byudjetini-oshirishdan-oldin/) maqolasida. Bundan tashqari, byudjetdagi katta o‘zgarish ad set’ni qayta o‘rganishga yuborishi mumkin: [learning bosqichi qayta boshlanishi](/blog/learning-bosqichi-qayta-boshlanishi/) haqida alohida yozganmiz.

## Kichik biznes uchun 5 ta xavfsiz qoida

Quyidagi raqamlar — **shartli misol**: Toshkentdagi mebel do‘koni, kunlik byudjet 20 dollar, maqsadli ariza narxi 3 dollar. O‘z raqamlaringizni qo‘ying. Maqsadli ariza narxini qanday aniqlash — [lid narxi (CPL)](/blog/lid-narxi-cpl-qanday-kamaytirish/) qo‘llanmasida.

### 1. Kunlik sarf haqida xabarnoma

- **Kimga:** barcha faol kampaniyalar.
- **Shart:** bugungi sarf 20 dollardan ko‘p.
- **Amal:** faqat xabarnoma.
- **Jadval:** uzluksiz.

Bu qoida hech narsani o‘zgartirmaydi. U faqat «bugun reja bajarildi» deb xabar beradi. Kunlik byudjet 20 dollar bo‘lsa-yu, xat tushdan oldin kelsa — demak, kimdir byudjetni o‘zgartirgan yoki yangi kampaniya ochgan.

### 2. Sarf chegarasi: kampaniyani to‘xtatish

- **Kimga:** barcha faol kampaniyalar.
- **Shart:** bugungi sarf 30 dollardan ko‘p (rejadan 1,5 baravar).
- **Amal:** kampaniyani o‘chirish va xabarnoma.
- **Jadval:** uzluksiz.

Bu — sug‘urta. U kunlik byudjetga bitta nol ortiqcha yozilgan yoki ikki kishi bir vaqtda kampaniya ochgan kunda ishlaydi. Esda tuting: qoida bir zumda emas, navbatdagi tekshiruvda ishlaydi, shu orada biroz pul sarflanadi. Qat’iy chegara kerak bo‘lsa, to‘lov sozlamalaridagi hisob sarf limitini ham qo‘ying — u qoidalarga bog‘liq emas.

### 3. Arizasiz e’lonni o‘chirish

- **Kimga:** barcha faol e’lonlar.
- **Shart:** butun davr sarfi 9 dollardan ko‘p (maqsadli ariza narxidan 3 baravar) **va** natijalar soni 1 dan kam.
- **Amal:** e’lonni o‘chirish va xabarnoma.
- **Jadval:** kuniga bir marta.

Uch ariza puli sarflanib, bitta ham ariza kelmagan e’lon — aniq yomon holat. Bu yerda qoida odamdan yaxshiroq ishlaydi: u shanba kuni ham uxlamaydi. Chegarani pastroq qo‘ymang: bir ariza narxiga teng sarfdan keyin o‘chirish — [erta o‘chirish xatosi](/blog/reklamani-qachon-ochirish/), e’lon hali o‘zini ko‘rsatib ulgurmagan bo‘ladi.

### 4. Ariza narxi chegarasi haqida xabarnoma

- **Kimga:** barcha faol ad set’lar.
- **Shart:** oxirgi 7 kunda natija narxi 6 dollardan yuqori (maqsaddan 2 baravar) **va** oxirgi 7 kundagi sarf 15 dollardan ko‘p.
- **Amal:** faqat xabarnoma.
- **Jadval:** kuniga bir marta.

Nega o‘chirish emas? Chunki qimmat arizaning sababi har xil: kreativ charchagan, forma buzilgan, mavsum o‘zgargan yoki shunchaki hafta yomon kelgan. Qaror uchun odam kerak. Ikkinchi shart (sarf) esa tasodifdan saqlaydi: ikkita ariza bo‘yicha hisoblangan narx hali hech narsani anglatmaydi.

### 5. Chastota haqida xabarnoma

- **Kimga:** barcha faol ad set’lar.
- **Shart:** oxirgi 7 kunda chastota 3 dan yuqori.
- **Amal:** faqat xabarnoma.
- **Jadval:** kuniga bir marta.

Chastota — bir odam reklamangizni o‘rtacha necha marta ko‘rgani. U ko‘tarilsa, auditoriya torayib qolgan yoki kreativni almashtirish vaqti kelgan. Chegara nishaga bog‘liq; qaysi raqam me’yor ekani — [reklama chastotasi](/blog/reklama-chastotasi/) maqolasida.

![Qoidani ochishdan oldin 4 ta sozlama](/img/blog/illus/ads-manager-avtomatik-qoidalar-2.jpg 1200x675)

## Qoidani ochishdan oldin 4 ta sozlama

**Nom.** «Qoida 1» emas, «Sarf > 30$ — kampaniyani o‘chir». Uch oydan keyin ro‘yxatda o‘nta qoida bo‘ladi va nomisiz ularni hech kim tushunmaydi.

**Obunachilar.** Xabarnoma faqat qoidani ochgan odamga emas, kabinetga mas’ul ikkinchi kishiga ham borsin. Targetolog ta’tilda bo‘lsa, xatni kimdir o‘qishi kerak.

**Davr.** «Bugun» — sarf chegaralari uchun. Ariza narxi va chastota uchun kamida 7 kun oling: bir kunlik raqam juda tebranadi.

**Jadval.** Uzluksiz tekshiruv faqat sarf chegarasi kabi shoshilinch qoidalarga kerak. U soniyama-soniya ishlamaydi: [jadvalli qoidalar hujjatida](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-rules/guides/scheduled-based-rules) bu tartib taxminan har yarim soatda tekshirish deb ta’riflangan. Qolganlariga kuniga bir marta yetarli — aks holda bir xil xabarnoma kun bo‘yi kelaveradi va siz ularni o‘qimay qo‘yasiz.

## Level Marketing tajribasi: chegara qayerdan olinadi

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha va Meta reklama kabinetlarida $700 000 dan ortiq byudjet. Shu tajribadan bitta xulosa: qoidadagi chegara internetdan ko‘chirilmaydi, u nisha va hududga qarab chiqadi.

Lead-forma reklamalari bo‘yicha kabinetlarimizdagi o‘rtacha ariza narxi (2026-yil noyabrgacha):

| Nisha | O‘rtacha lid narxi | Qoida uchun xulosa |
|---|---|---|
| Ta’lim | $1,59 | Toshkentda $1,27, hududlarda $2,13 — bitta chegara ikkalasiga to‘g‘ri kelmaydi |
| Klinika va tibbiyot | $0,49 | Xizmat turiga qarab $0,15 dan $3 gacha |
| B2B va ishlab chiqarish | $1,89 | Hududlarda $1,33, Toshkentda $2,18 |
| Mebel va interer | $4,39 | Interer dizayni eng qimmati, tayyor mebel ancha arzon |

Bu raqamlar reklama arizasiga tegishli, sotuvga emas. Shuning uchun maslahatimiz: avval o‘z kabinetingizdagi oxirgi oylar narxini ko‘ring, keyin maqsadni sotuv bo‘limi bilan kelishing va qoidani shundan hisoblang. Turli xizmatlar bitta kampaniyada bo‘lsa, ularga umumiy chegara qo‘ymang — qimmat, lekin foydali yo‘nalish o‘chib qoladi.

Chegarani belgilashda hududni ham hisobga oling. Kabinetlarimizda ko‘p nishalarda faqat Toshkentga sozlangan auditoriya butun respublikaga qaraganda qimmatroq chiqadi, tibbiyot esa istisno. Shuning uchun Toshkent va viloyatlar alohida ad set bo‘lsa, ularga alohida chegarali qoida qo‘ying. Aks holda bitta umumiy raqam Toshkent ad set’ini bekorga «qimmat» deb belgilaydi, hududdagisida esa haqiqiy muammoni kech ko‘rsatadi.

Ikkinchi tomoni: qoida arizaga kim qo‘ng‘iroq qilganini bilmaydi. Biz lidga 30 daqiqa ichida javob berishga intilamiz, CRM’imizdagi AI yordamchi esa qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi. Kabinetingiz va chegaralaringizni birga ko‘rib chiqish uchun [bepul audit uchun ariza](/ariza/) qoldiring.

## So‘mdagi hisob: sarf chegarasi qancha pulni saqlaydi

**Shartli misol.** Kurs — 2026-yil 23-dekabr holatiga Markaziy bank kursi, [1 $ = 12 058 so‘m](https://cbu.uz/uz/arkhiv-kursov-valyut/json/USD/). Rejadagi kunlik byudjet 20 dollar (241 160 so‘m), chegara 30 dollar (361 740 so‘m). Juma kechqurun kimdir byudjetga 20 o‘rniga 200 dollar yozib qo‘ydi.

| Holat | Bir kunda taxminiy sarf | So‘mda |
|---|---|---|
| Qoida yo‘q, xato dushanbada topiladi (3 kun) | $600 gacha | 7 234 800 |
| Chegara qoidasi bor, birinchi kuni to‘xtaydi | taxminan $30–35 | 361 740 – 422 030 |

Farq — taxminan 6,8 million so‘m. Ortiqcha 5 dollar ikki tekshiruv orasida sarflanib ulgurishi mumkin bo‘lgan summa uchun olingan zaxira; haqiqiy sarf kun davomida notekis bo‘ladi.

Boshqa chegaralar so‘mda: maqsadli ariza $3 — 36 174 so‘m, arizasiz e’lon chegarasi $9 — 108 522 so‘m, qimmat ariza signali $6 — 72 348 so‘m. Kabinet dollarda bo‘lsa, qoidaga dollar yoziladi; so‘mdagi ustun egasiga hisobotni tushunarli qiladi.

## Qaror jadvali: o‘chirish kerakmi yoki faqat xabar

| Vaziyat | Qoida amali | Keyingi qadam |
|---|---|---|
| Kunlik sarf rejadan 1,5 baravar oshdi | O‘chirish + xabar | Byudjet maydonini tekshirish |
| Sarf 3 ariza puliga teng, ariza yo‘q | O‘chirish + xabar | Kreativ va formani ko‘rish |
| 7 kunlik ariza narxi maqsaddan 2 baravar qimmat | Xabar | Odam sifatni va sababni tekshiradi |
| Chastota 3 dan oshdi | Xabar | Yangi kreativ tayyorlash |
| Ariza narxi juda arzon | Xabar, byudjet o‘zgarmaydi | Sotuv bo‘limidan sifatni so‘rash |
| Ariza keladi, lekin hech kim javob bermayapti | Qoida yordam bermaydi | CRM va mas’ul xodim |

## Tekshiruv jadvali va qoidalar jurnali

Qoida ochildi degani ish tugadi degani emas. Qoidalar eskiradi: byudjet o‘zgardi, chegara esa eski raqamda qoldi.

| Qachon | Nima tekshiriladi |
|---|---|
| Har hafta, reklama tahlili kuni | Qaysi qoida ishladi, to‘g‘ri ishladimi; o‘chirilgan e’lonlar ro‘yxati |
| Byudjet yoki maqsadli narx o‘zgarganda | Barcha chegaralarni qayta hisoblash |
| Har oy | Ishlatilmayotgan va bir martalik qoidalarni o‘chirish |
| Aksiya yoki bayram oldidan | Sarf chegarasi aksiya byudjetiga xalaqit bermaydimi |

Bir martalik, sanaga bog‘liq qoidalar (masalan, bayram e’lonlarini o‘chirish) — alohida mavzu, ular [bayram reklamasini vaqtida o‘chirish](/blog/bayram-reklamasini-ochirish/) maqolasida.

Jurnal — oddiy jadval, Google Sheets yetadi:

| Qoida nomi | Ochilgan sana | Shart | Amal | Mas’ul | Oxirgi marta ishlagan |
|---|---|---|---|---|---|
| Sarf > 30$ — kampaniyani o‘chir | 08.12 | Bugungi sarf > 30$ | O‘chirish + xabar | Targetolog | — |
| Arizasiz e’lon — o‘chir | 08.12 | Sarf > 9$ va natija < 1 | O‘chirish + xabar | Targetolog | 12.12, 2 ta e’lon |

Jurnal nimaga kerak? Kabinetda bir necha kishi ishlasa, «e’lonimni kim o‘chirdi?» degan savolga javob shu yerda. Yangi targetolog ham kabinetda qanday avtomatika borligini birinchi kuni ko‘radi.

![Ko‘p uchraydigan xatolar](/img/blog/illus/ads-manager-avtomatik-qoidalar-3.jpg 1200x675)

## Ko‘p uchraydigan xatolar

- **Bitta shartli o‘chirish qoidasi.** «Natija narxi 6 dollardan yuqori bo‘lsa — o‘chir» qoidasi bitta qimmat ariza kelgan yangi e’lonni ham o‘chiradi. Har doim sarf yoki ko‘rsatishlar bo‘yicha ikkinchi shart qo‘shing.
- **Yoqadigan va o‘chiradigan qoidalar birga.** Biri o‘chiradi, ikkinchisi yoqadi — e’lon kun bo‘yi yonib-o‘chib turadi.
- **Xabarnomalar juda ko‘p.** Kuniga o‘nta xat — hech bir xat o‘qilmaydi degani. Faqat harakat talab qiladigan holatlarga xabarnoma qo‘ying.
- **Qoidaga ishonib, kabinetni ochmaslik.** Qoida rad etilgan e’lonni, buzilgan formani va javobsiz qolgan arizani ko‘rmaydi. Byudjet umuman sarflanmayotgan bo‘lsa ham u jim turadi — bu holat uchun [reklama byudjeti sarflanmayapti](/blog/reklama-byudjeti-sarflanmayapti/) ro‘yxati bor.
- **Chegaralarni yangilamaslik.** Byudjet 20 dan 50 dollarga oshdi, qoida esa 30 dollarda kampaniyani o‘chirib qo‘yadi.

## Savol-javob

### Avtomatik qoidalar pullikmi?

Yo‘q. Bu Ads Manager’ning o‘z vositasi, alohida to‘lov ham, qo‘shimcha dastur ham kerak emas.

### Kuniga 5–10 dollar byudjetda qoida kerakmi?

Ha, lekin ikkitasi yetadi: sarf chegarasi (2-qoida) va arizasiz e’lonni o‘chirish (3-qoida). Kichik byudjetda ma’lumot sekin yig‘iladi, shuning uchun ariza narxi bo‘yicha qoidalarga 7 emas, 14 kunlik davr qo‘ying.

### Qoida e’lonni o‘chirsa, uni qayta yoqish mumkinmi?

Ha, qo‘lda — oddiy o‘chirilgan e’lon kabi. Lekin avval nega o‘chganini ko‘ring: qoida tarixida qaysi shart ishlagani yoziladi. Sababni tuzatmasdan yoqsangiz, ertaga u yana o‘chadi.

### Qoida bilan Advantage+ va avtomatik byudjet bir-biriga xalaqit bermaydimi?

Xabarnoma qoidalari — yo‘q. O‘chiradigan qoidalar esa ehtiyot talab qiladi: kampaniya byudjeti ad set’lar orasida avtomatik taqsimlansa, bitta ad set’ni o‘chirish pulni qolganlariga o‘tkazadi. Bunday kampaniyada qoidani e’lon yoki kampaniya darajasida qo‘ying.

## Xulosa

Ads Manager’da avtomatik qoidalar — targetologning o‘rnini bosadigan narsa emas, balki qo‘riqchi. Beshta qoidadan boshlang: ikkitasi sarfni kuzatadi, bittasi arizasiz e’lonni o‘chiradi, ikkitasi ariza narxi va chastota haqida xabar beradi. Byudjetni oshirish va e’lonni qayta yoqishni odamga qoldiring. Har hafta qoidalar nima qilganini ko‘ring va jurnalga yozing. Yangi kabinetda birinchi navbatda sarf chegarasi va xabarnoma qoidalarini ochishni maslahat beramiz, chegaralarni esa kelishilgan maqsadli ariza narxidan hisoblang.

## Shu mavzuda yana

- [Reklamani qachon o‘chirish kerak: kampaniya uchun 6 qaror qoidasi](/blog/reklamani-qachon-ochirish/)
- [Bayram reklamasini vaqtida o‘chirish: sana, qoida, chek-list](/blog/bayram-reklamasini-ochirish/)
- [Reklama chastotasi: bir odamga necha marta ko‘rsatish kerak](/blog/reklama-chastotasi/)
