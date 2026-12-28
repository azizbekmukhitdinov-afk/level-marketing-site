---
title: CPI nima: formula, so‘mda maksimal CPI va keyingi metrikalar
description: CPI nima: ilova o‘rnatilishi narxi formulasi, so‘mda maksimal CPI hisobi, haftalik hisobot shabloni va o‘rnatishdan keyin qaysi raqamlarni ko‘rish kerak.
date: 2026-11-30
updated: 2026-12-23
cohort: quality
slug: cpi-nima
type: article
tags: CPI, mobil ilova, reklama ko‘rsatkichlari, target
key: cpi-nima
rubric: target
---

**CPI (cost per install)** — bu reklama orqali mobil ilovaning bitta o‘rnatilishi qanchaga tushganini ko‘rsatadigan ko‘rsatkich: **CPI = reklama sarfi ÷ reklamadan kelgan o‘rnatishlar**. Masalan, 3 000 dollar sarflab 3 000 o‘rnatish olsangiz, CPI 1 dollar. Yetkazib berish, taksi, bank, onlayn ta’lim va do‘kon ilovalari uchun CPI asosiy reklama raqamlaridan biri. Lekin o‘rnatish — bu hali mijoz emas: ilovani yuklab olgan odamlarning bir qismi uni bir marta ham ochmaydi. Quyida CPI’ni qanday hisoblash, unga nima ta’sir qilishi va o‘rnatishdan keyin qaysi raqamlar haqiqiy natijani ko‘rsatishini ko‘rib chiqamiz.

## Formula va o‘rnatish qanday sanaladi

**CPI = ilova reklamasiga sarf ÷ reklamadan kelgan o‘rnatishlar**

CPI — bu [CPA](/blog/cpa-nima/)ning xususiy holati: maqsadli harakat sifatida o‘rnatish olingan. Muammo shundaki, «o‘rnatish» turli tizimlarda turlicha sanaladi:

- **Reklama platformasi** o‘z reklamasidan keyin bo‘lgan o‘rnatishni sanaydi. Masalan, Google yordam markazi bo‘yicha, [ilova kampaniyalari](https://support.google.com/google-ads/answer/12575501) uchun yuklab olish konversiyasi reklama bilan o‘zaro ta’sirdan keyingi o‘rnatishlarni kuzatadi, Android ilovalari uchun esa u Google Play orqali avtomatik yaratilishi mumkin.
- **Ilova do‘konlari** (Google Play Console, App Store Connect) barcha yuklab olishlarni ko‘rsatadi — reklamadan va reklamasiz.
- **Ilova ichidagi analitika** (Firebase/GA4 yoki mobil atributsiya servislari) odatda birinchi ochilishni sanaydi.

Bu uch raqam hech qachon mos kelmaydi. Kelishuv kerak: CPI qaysi manba bo‘yicha hisoblanadi va hisobotda shu manba yozib qo‘yiladi.

iOS’da qo‘shimcha cheklov bor: Apple qoidalariga ko‘ra, ilova foydalanuvchini boshqa kompaniyalar ilovalari va saytlari bo‘ylab kuzatishi uchun [App Tracking Transparency orqali ruxsat](https://developer.apple.com/app-store/user-privacy-and-data-use/) olishi shart. Ruxsat bermaganlar bo‘yicha reklama tizimlari ma’lumotni cheklangan holda ko‘radi, shuning uchun iOS CPI’si Android’dagidan kamroq aniq bo‘ladi.

## CPI’ga nima ta’sir qiladi

CPI’ni zanjir sifatida ko‘rish foydali:

**CPI = CPM ÷ (1000 × CTR × do‘kon sahifasi konversiyasi)**

Ya’ni o‘rnatish narxi uchta bo‘g‘indan iborat: ko‘rsatish narxi ([CPM](/blog/cpm-nima/)), reklamaning bosilishi ([CTR](/blog/ctr-nima/)) va ilova do‘konidagi sahifada «O‘rnatish» bosilishi.

| Bo‘g‘in | Nimaga bog‘liq | Qanday yaxshilanadi |
|---|---|---|
| CPM | auditoriya, operatsion tizim, mavsum, raqobat | auditoriyani kengaytirish, mavsumni hisobga olish |
| CTR | kreativ, birinchi soniyalar, taklif aniqligi | ilovaning foydasini 3 soniyada ko‘rsatish, real ekranlar |
| Do‘kon sahifasi konversiyasi | ikonka, skrinshotlar, reyting, sharhlar, ilova hajmi | skrinshotlarni reklama va’dasi bilan moslash, sharhlarga javob berish |

Ko‘p hollarda eng arzon yaxshilanish — do‘kon sahifasi. Reklama «5 daqiqada yetkazib beramiz» desa-yu, skrinshotlarda faqat menyu va ro‘yxatdan o‘tish ekrani bo‘lsa, odam o‘rnatmasdan chiqib ketadi va pul bosishga ketgan bo‘ladi.

Apple reklama natijasini foydalanuvchini kuzatmasdan sanash uchun [AdAttributionKit](https://developer.apple.com/documentation/adattributionkit) kabi vositalarni beradi: tizim umumlashtirilgan «postback» yuboradi, har bir odamni ko‘rsatmaydi. iOS hisobotida shuni hisobga oling.

## Nega o‘rnatish ≠ foydalanuvchi

Ilova biznesi o‘rnatishdan emas, ilovada qilinadigan harakatlardan pul topadi: buyurtma, to‘lov, obuna. Shuning uchun CPI’dan keyin quyidagi zanjirni kuzating:

| Metrika | Formula | Nimani ko‘rsatadi |
|---|---|---|
| Ro‘yxatdan o‘tish ulushi | ro‘yxatdan o‘tganlar ÷ o‘rnatishlar | ilova birinchi ekranda odamni yo‘qotmayaptimi |
| 1, 7, 30-kun retensiyasi | N-kuni qaytganlar ÷ o‘rnatganlar | ilova kerak bo‘lib qoldimi |
| Ro‘yxatdan o‘tgan foydalanuvchi narxi | sarf ÷ ro‘yxatdan o‘tganlar | haqiqiy foydalanuvchi narxi |
| Birinchi buyurtma narxi | sarf ÷ birinchi buyurtma qilganlar | reklamaning biznes uchun narxi |
| Foydalanuvchi qiymati (LTV) | foydalanuvchidan umumiy foyda | qancha CPI to‘lash mumkin |

Oxirgi qatorga alohida e’tibor bering: ruxsat etilgan CPI ham, boshqa har qanday jalb qilish narxi kabi, [takroriy sotuv va LTV](/blog/takroriy-sotuv-ltv/) va [unit-ekonomika](/blog/unit-ekonomika/)dan chiqariladi.

## Ishlangan misol

**Shartli misol.** Toshkentdagi oziq-ovqat yetkazib berish ilovasi ikki manbada reklama qilinmoqda. Har biriga 3 000 dollar sarflandi.

| Ko‘rsatkich | A manba | B manba |
|---|---|---|
| O‘rnatishlar | 3 000 | 5 000 |
| CPI | 1,00 $ | 0,60 $ |
| Ro‘yxatdan o‘tganlar | 1 500 (50%) | 1 500 (30%) |
| Birinchi buyurtma | 225 (ro‘yxatdan o‘tganlarning 15%) | 75 (5%) |
| Birinchi buyurtma narxi | 13,3 $ | 40,0 $ |

Faqat CPI’ga qarasangiz, B manba 40% arzonroq ko‘rinadi va byudjetni unga o‘tkazish istagi paydo bo‘ladi. Lekin birinchi buyurtma narxi bo‘yicha A manba uch baravar samaraliroq. Agar birinchi buyurtmadan qoladigan foyda va keyingi buyurtmalar hisobga olinib, bitta mijozga 20 dollargacha sarflash mumkin bo‘lsa, B manba zarar keltiradi. A manbaning CPI’si 1,5 dollarga ko‘tarilsa ham, birinchi buyurtma narxi 20 dollar atrofida bo‘lib, limitda qoladi.

## Level Marketing tajribasi: arzon raqam hali natija emas

Level Marketing Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassisimiz bor va 200 dan ortiq loyiha qilganmiz, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet boshqarganmiz. Ilova o‘rnatilishi bo‘yicha o‘z o‘rtacha raqamimiz yo‘q, shuning uchun uni bu yerda o‘ylab topmaymiz. Quyidagilar lid formali reklamaga tegishli, lekin mantiq ilovaga ham mos keladi.

Kabinetlarimizda Toshkent bo‘yicha auditoriya ko‘p nishalarda butun mamlakatga qaraganda qimmat chiqadi. Masalan, ta’lim sohasida o‘rtacha lid Toshkentda 1,27 dollar, viloyatlarda 2,13 dollar, ya’ni bu yerda teskari manzara; kurslar uchun esa butun mamlakat 0,55, faqat Toshkent 1,58 dollar. Xulosa: geografiyani taxmin qilmang, alohida guruhlarda sinab ko‘ring. Ilova faqat ayrim shaharlarda ishlasa, o‘sha shahardagi o‘rnatishlar narxini alohida hisoblang, mamlakat bo‘yicha arzon CPI sizga foyda bermaydi.

Ikkinchi amaliy qoida: hisobot uchta narxdan iborat bo‘lsin: o‘rnatish, ro‘yxatdan o‘tish, birinchi buyurtma. Qaysi manba arzon o‘rnatish bersa ham, qarorni uchinchi ustunga qarab qabul qilishni maslahat beramiz. Bu B2C’dagi lid va sotuv farqiga o‘xshaydi.

Uchinchi qoida reklama kreativi haqida. O‘zimizning 3 000 ga yaqin reklama videomizni tahlil qilib, hook va video uzunligi qoidalarimizni chiqarganmiz. Ilova reklamasida ham avval birinchi soniyalarda haqiqiy ekran va aniq foydani ko‘rsating, keyin bezak qo‘shing. Arizalarga biz 30 daqiqada javob beramiz; ilovada ham ro‘yxatdan o‘tgan, lekin buyurtma bermagan foydalanuvchiga tez eslatma yuborish imkoni bo‘lsa, undan foydalaning.

Kampaniyangiz yoki uning o‘rniga sayt va botdagi voronkani birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Qancha CPI to‘lash mumkin: so‘mda hisob

Maksimal CPI mijozdan keladigan foydadan orqaga hisoblanadi. **Shartli misol** (sizning raqamlaringiz boshqacha bo‘ladi):

| Qadam | Hisob | Natija |
|---|---|---|
| Bitta buyurtmadan qoladigan marja | chek va xarajatlardan | 90 000 so‘m |
| Mijoz umri davomidagi buyurtmalar | 6 ta | 540 000 so‘m marja |
| Mijoz uchun to‘lash mumkin bo‘lgan qism | marjaning uchdan biri | 180 000 so‘m |
| O‘rnatganlardan birinchi buyurtma ulushi | 7,5% | |
| Maksimal CPI | 180 000 × 0,075 | **13 500 so‘m** |

13 500 so‘m 2026-yil 23-dekabrdagi [Markaziy bank kursi](https://cbu.uz/uz/arkhiv-kursov-valyut/) (1 dollar = 12 058,04 so‘m) bilan taxminan 1,12 dollar. Ulush 7,5% dan 5% ga tushsa, maksimal CPI 9 000 so‘mga tushadi. Demak, ilovaning birinchi ekrani yaxshilansa, siz o‘rnatish uchun ko‘proq to‘lay olasiz. Uchdan bir nisbati qoida emas, boshlang‘ich tanlov: naqd pulingiz tez qaytishi kerak bo‘lsa, kichikroq oling.

### Nusxa oladigan haftalik hisobot shabloni

| Manba | Sarf, so‘m | O‘rnatish | CPI | Ro‘yxat | Birinchi buyurtma | Buyurtma narxi | 7-kun retensiyasi |
|---|---|---|---|---|---|---|---|
| Meta | | | = sarf ÷ o‘rnatish | | | = sarf ÷ buyurtma | |
| Google | | | | | | | |
| Organik | 0 | | — | | | — | |

Ustunlar har hafta bir xil manbadan olinsin, aks holda haftalarni solishtirib bo‘lmaydi.

## Amalda qanday o‘lchash

- **Reklama kabinetlari.** Meta’da ilovani reklama qilish uchun [ilova reklamasi maqsadi](https://www.facebook.com/business/help/1438417719786914) mavjud; Google’da ilova kampaniyalari [o‘rnatish yoki ilova ichidagi harakatlarga](https://support.google.com/google-ads/answer/6247380) optimallashtirilishi mumkin. Kabinetdagi CPI — platformaning o‘z hisobi.
- **Ilova do‘konlari.** Google Play Console va App Store Connect — umumiy yuklab olishlar va do‘kon sahifasi konversiyasi.
- **Ilova analitikasi.** Firebase/GA4 yoki mobil atributsiya servisi — ro‘yxatdan o‘tish, retensiya, buyurtmalar manba kesimida.
- **Google Sheets.** Haftalik jadval: manba, sarf, o‘rnatish, ro‘yxatdan o‘tish, birinchi buyurtma, 7-kun retensiyasi va uch narx ustuni.

Tizimga nimani optimallashtirishni ham siz tanlaysiz. Agar hajm yetarli bo‘lsa, o‘rnatish emas, ro‘yxatdan o‘tish yoki birinchi buyurtma kabi ilova ichidagi harakatga optimallashtirish kamroq «bo‘sh» o‘rnatish beradi.

## Reklama va organik o‘rnatishlar

Kabinet o‘ziga bog‘lagan har bir o‘rnatish ham reklama tufayli bo‘lmagan bo‘lishi mumkin. Odam ilovani do‘stidan eshitgan, keyin tasodifan reklamani ko‘rib, uni bosib o‘rnatgan — kabinet buni o‘z natijasi deb hisoblaydi. Shuning uchun reklama CPI’si haqiqiy qo‘shimcha o‘rnatish narxidan arzonroq ko‘rinadi.

Oddiy tekshiruv: do‘kondagi umumiy kunlik yuklab olishlarni reklamadan oldingi va reklama davridagi haftalar bilan solishtiring. Shartli misol: reklamasiz kuniga 200 ta yuklab olish bo‘lgan, reklama bilan 450 ta bo‘ldi, kabinet esa 350 ta o‘rnatishni o‘ziga yozdi. Haqiqiy qo‘shimcha o‘sish — 250 ta, demak kunlik sarf 350 dollar bo‘lsa, haqiqiy CPI 1 dollar emas, 1,4 dollar. Byudjetni oshirish haqida qarorni shu «qo‘shimcha» CPI bo‘yicha qabul qilish xavfsizroq.

## Ishga tushirishdan oldingi tekshiruv

1. Ilovada birinchi ochilish, ro‘yxatdan o‘tish va buyurtma hodisalari yuboriladimi? Telefonda sinab ko‘ring.
2. CPI qaysi manbadan olinishini yozib qo‘ying: kabinet, do‘kon yoki ilova analitikasi.
3. Maksimal CPI va to‘xtatish chegarasini oldindan hisoblang.
4. Do‘kon sahifasidagi skrinshotlar reklama va’dasi bilan mos keladimi?
5. Android va iOS uchun alohida guruh yoki alohida hisobot bormi?
6. Google ilova kampaniyalarida o‘rganish davrida ko‘p o‘zgartirish qilmang: rasmiy [yordam maqolasi](https://support.google.com/google-ads/answer/6247380) 100 ta konversiyaga yetguncha ayrim sozlamalarni o‘zgartirmaslikni tavsiya qiladi.

## Qaror qoidalari

| Vaziyat | Nima qilish |
|---|---|
| CPI yuqori, CTR past | kreativni yangilash: ilova foydasini birinchi soniyalarda ko‘rsatish |
| CTR yaxshi, lekin o‘rnatish kam | do‘kon sahifasini tuzatish: skrinshotlar, tavsif, reyting |
| CPI past, ro‘yxatdan o‘tish past | auditoriya va va’dani tekshirish, ilovaning birinchi ekranini soddalashtirish |
| Ro‘yxatdan o‘tish yaxshi, 7-kun retensiyasi past | muammo mahsulotda: onboarding, birinchi buyurtma uchun taklif |
| Bir manbada CPI arzon, buyurtma narxi qimmat | byudjetni buyurtma narxi bo‘yicha taqsimlash |

## Ko‘p uchraydigan xatolar

- **Faqat CPI bo‘yicha manbalarni solishtirish.** Arzon o‘rnatish ko‘pincha sifatsiz trafik yoki tasodifiy bosishlar degani.
- **Do‘kon va kabinet raqamlarini aralashtirish.** Bir hisobotda turli manbalar sanagan o‘rnatishlar CPI’ni noto‘g‘ri qiladi.
- **Ilova kerakligini tekshirmaslik.** Kichik biznes uchun ko‘pincha alohida ilova emas, [Telegram Mini App](/blog/telegram-mini-app/) yoki yaxshi sayt yetarli — o‘rnatish to‘sig‘i umuman yo‘q.
- **iOS va Android’ni bitta CPI’da ko‘rish.** Auditoriya, narx va o‘lchash aniqligi turlicha — alohida kuzating.
- **Retensiyani kutmasdan qaror qilish.** 7-kun retensiyasini ko‘rish uchun kampaniyadan keyin kamida bir hafta kerak.

## Savol-javob

### CPI va CPA o‘rtasida qanday farq bor?

CPI — bu CPA’ning bir turi, unda harakat sifatida o‘rnatish olinadi. CPA esa har qanday harakat uchun bo‘lishi mumkin: ro‘yxatdan o‘tish, buyurtma, to‘lov. Ilovalar uchun ikkalasini birga kuzatish kerak.

### Qanday CPI yaxshi hisoblanadi?

Universal norma yo‘q: kategoriya, mamlakat, operatsion tizim va kreativga qarab farq juda katta. Yaxshi CPI — bu birinchi buyurtma narxi va LTV bo‘yicha o‘zini oqlaydigan CPI. Boshqa ilovalarning raqamlarini emas, o‘z voronkangizni hisoblang.

### Ilova kampaniyasini o‘rnatishga yoki buyurtmaga optimallashtirish kerakmi?

Boshida, ilova ichidagi harakatlar kam bo‘lsa, o‘rnatishga optimallashtirish tizimga tezroq ma’lumot beradi. Ilova ichidagi harakatlar soni barqaror bo‘lgach, ro‘yxatdan o‘tish yoki buyurtmaga o‘tish sifatliroq foydalanuvchi beradi, garchi CPI qimmatlashsa ham.

### Retensiya qancha bo‘lishi kerak?

Bu kategoriyaga bog‘liq: yetkazib berish ilovasi va bank ilovasi turli tezlikda qaytiladi. Eng foydali usul — o‘z ilovangiz uchun oyma-oy 1, 7 va 30-kun retensiyasini yozib borish va har bir manbani shu bazaga solishtirish.

## Xulosa

CPI ilova reklamasining kirish eshigi xolos. Uni do‘kon sahifasi konversiyasi, ro‘yxatdan o‘tish, retensiya va birinchi buyurtma narxi bilan birga kuzating, byudjetni esa o‘rnatish narxi emas, buyurtma narxi bo‘yicha taqsimlang. Ilovangiz yoki uning o‘rniga sayt va bot uchun reklama voronkasini tekshirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [CPA nima: harakat narxi, formula va maqsadli CPA hisobi](/blog/cpa-nima/)
- [Takroriy sotuv va LTV: mavjud mijozlardan ko‘proq daromad](/blog/takroriy-sotuv-ltv/)
- [Mijozlar ketishi (churn): formula, erta signallar va qaytarish](/blog/mijozlar-ketishi-churn/)
