---
title: OneSignal nima: push-xabar, bepul tarif va do‘kon uchun reja
description: OneSignal nima, bepul tarif limitlari, veb-push qanday ishlaydi va onlayn do‘kon uchun uch stsenariy: tashlab ketilgan savat, omborga qaytish, aksiya. Hisob-kitob bilan.
date: 2026-12-13
slug: onesignal-biznes-uchun
type: article
tags: OneSignal, push-xabar, onlayn do‘kon, email, mijozni qaytarish
key: onesignal-biznes-uchun
rubric: sotuv
---

OneSignal — mijozlarga push-xabar (brauzer va mobil ilova), email, SMS va ilova ichidagi xabar yuboradigan xizmat. Onlayn do‘kon uchun uning asosiy foydasi — saytdan chiqib ketgan odamga ruxsat bilan eslatma yuborish: savatda qolgan tovar, omborga qaytgan mahsulot, aksiya. Bepul tarif bor, lekin O‘zbekistondan to‘lov va xizmat ishlashi alohida tekshiriladi.

## OneSignal nima va kim uchun

OneSignal (onesignal.com) — xabar yuborish platformasi. Dasturchi saytga yoki ilovaga uning kodini (SDK) qo‘shadi, mijoz ruxsat beradi, siz esa panel orqali xabar yuborasiz yoki avtomatik zanjir («journey») sozlaysiz. Rasmiy hujjatlar mobil platformalar uchun SDK’lar ro‘yxatini beradi (jumladan Flutter), shuningdek API ham bor — «onesignal api» deb izlaydiganlar uchun: u dasturchi uchun, egasi uchun emas.

Kim uchun mos:

- saytida kamida bir necha ming tashrif va takroriy xarid bo‘lgan onlayn do‘konlar;
- mobil ilovasi bor kompaniyalar;
- mijozni qaytarish uchun Instagram va Telegram’dan tashqari qo‘shimcha kanal kerak bo‘lganlar.

Do‘konni umumiy rivojlantirish haqida [Onlayn do‘kon marketingi: Instagram, Telegram va reklamadan sotuv](/blog/onlayn-dokon-marketing/) maqolasida yozganmiz.

## OneSignal narxi va bepul tarif (2026-yil dekabr holatiga)

Rasmiy narx sahifasi (onesignal.com/pricing) quyidagilarni ko‘rsatadi:

| Tarif | Narx | Muhim limitlar |
|---|---|---|
| Free | $0/oy | Email — oyiga 10 000 ta yuborish; mobil push va ilova ichidagi xabar — oylik faol foydalanuvchi (MAU) 1 000 gacha cheksiz; veb-push — bir yuborishda 10 000 gacha obunachi; 3 ta faol zanjir, 6 segment, hisobotlar 30 kun |
| Growth | oyiga $19 dan | 5 zanjir, 10 segment, hisobotlar 90 kun; email — 20 000 ta bepul, keyin har 1 000 uchun $1,50; mobil push — MAU uchun $0,012; veb-push — obunachi uchun $0,004 |
| Professional | Individual | Yillik shartnoma, 20 zanjir, 1 yil hisobot |
| Enterprise | Individual | Cheksiz zanjir, SLA |

SMS bo‘yicha rasmiy sahifada bepul hajm va narx ko‘rsatilmagan: u savdo bo‘limi orqali. Bepul tarifda limitdan oshib ketsa nima bo‘lishi ham sahifada yozilmagan — bu savolni ro‘yxatdan o‘tishdan oldin yordam markazidan so‘rang. O‘zbekistondan karta to‘lovi o‘tishi haqida rasmiy va’da yo‘q; to‘lov usulini oldindan tekshiring.

## Veb-push qanday ishlaydi

Veb-push — brauzer orqali keladigan xabar. Rasmiy hujjatga ko‘ra:

1. Sayt HTTPS’da bo‘lishi va OneSignal’ning service worker faylini qo‘shish mumkin bo‘lishi kerak.
2. Mijozga brauzerning o‘z oynasi chiqadi: «Xabarlarga ruxsat berasizmi?». OneSignal avval o‘z so‘rovini (pre-prompt) ko‘rsatishni tavsiya qiladi, qiymatini tushuntirib, brauzer oynasini keyin ochish uchun.
3. Ruxsat sayt bilan faollik bo‘lgandan keyin so‘ralsin, birinchi ochilishdayoq emas.
4. Chrome, Firefox, Edge va Safari (macOS va iOS 16.4 dan boshlab) qo‘llab-quvvatlanadi; inkognito rejimda obuna bo‘lmaydi.
5. iPhone’da veb-push faqat sayt bosh ekranga qo‘shilgandan keyin ishlaydi va saytda manifest.json bo‘lishi shart.

Oxirgi nuqta muhim: iPhone foydalanuvchilarining ko‘pi saytni bosh ekranga qo‘shmaydi, shuning uchun iOS’dagi obunachilar android’dagiga qaraganda ancha kam bo‘ladi. Hisobni shu bilan yuriting.

## AI funksiyalari

Narx sahifasida bepul tarif ro‘yxatida «OneSignal AI & MCP» ko‘rsatilgan, jadvalda «OneSignal AI Agent» va «OneSignal MCP» ham bor, ammo qaysi pullik tarifga nima kirishi sahifada aniq ko‘rinmaydi. Ular qanday vazifa bajarishini hujjatlardan tekshiring. Xabar matnini yozish uchun ChatGPT, Claude yoki Gemini yetarli: ularga mijoz ma’lumotini emas, mahsulot tavsifini bering.

## Onlayn do‘kon uchun uch stsenariy

**1. Tashlab ketilgan savat.** Mijoz tovarni savatga solib, to‘lamay chiqib ketdi. Dasturchi saytdan «savatga qo‘shildi» va «buyurtma berildi» hodisalarini yuborishi kerak; zanjir: savatdan 1 soat o‘tib birinchi eslatma, 24 soatdan keyin ikkinchisi (chegirma bilan emas, tovarning rasmi va «hali sizni kutmoqda» bilan boshlang). Buyurtma berilsa zanjir to‘xtaydi.

Namuna matn: «Savatingizda 2 ta tovar qoldi. Yetkazib berish Toshkent bo‘ylab bepul. Buyurtmani yakunlash →».

**2. Omborga qaytdi.** Mijoz «tovar tugagan» sahifasida «Xabar bering» tugmasini bosadi, tovar qaytganda unga push boradi. Bu eng kam bezovta qiladigan xabar: odam o‘zi so‘ragan.

**3. Aksiya.** Faqat siz haqiqatan chegirma qilganda va faqat tegishli segmentga: masalan, shu toifani ko‘rgan odamlarga. Hammaga bir xil aksiya xabari — obunani bekor qilishning eng tez yo‘li.

Keyingi eslatma uchun mijozni qaytarish tamoyillari: [Retargeting: sotib olmaganlarni qanday qaytarish mumkin](/blog/retargeting-qanday-ishlaydi/). Push — o‘sha retargeting’ning reklamasiz varianti: ruxsat bergan odamga to‘g‘ridan-to‘g‘ri.

## Obuna bekor bo‘lmasligi uchun chastota qoidalari

- Haftasiga 2–3 tadan ko‘p xabar yubormang (aksiyadan tashqari); avtomatik savat xabari hisobga kirmaydi.
- Kechasi yubormang: mijozning mahalliy vaqti 9:00–21:00.
- Har xabar bitta aniq harakatga olib borsin: bitta havola.
- Ruxsat so‘rovini birinchi ochilishda emas, ikkinchi sahifada yoki tovarni ko‘rgandan keyin ko‘rsating.
- Obunachilar 30 kun javob bermasa, ularni «sovuq» segmentga o‘tkazing va kamroq yuboring.

Telegram’dagi rassilka uchun shu mantiq: [Telegram botda rassilka: mijoz bloklamasligi uchun 7 qoida](/blog/telegram-bot-rassilka-qoidalari/).

## Push voronkasi: hisob-kitob (shartli misol)

Shartli misol: oyiga 20 000 tashrifchi, o‘rtacha chek 350 000 so‘m.

| Bosqich | Qiymat | Hisob |
|---|---|---|
| Tashrifchilar | 20 000 | — |
| Ruxsat berganlar | 500 | 2,5 % |
| Yuborilgan push (bir obunachiga oyiga 4 ta) | 2 000 | 500 × 4 |
| Bosganlar | 80 | 4 % |
| Buyurtma | 8 | 10 % bosganlardan |
| Tushum | 2 800 000 so‘m | 8 × 350 000 |
| Obunani bekor qilganlar | 50 | 10 % |

Raqamlar real emas, formulani ko‘rsatish uchun. O‘z do‘koningizda ruxsat darajasi, bosish va buyurtma ulushini 4 hafta o‘lchab, shu jadvalga qo‘ying. Tushum push narxidan ancha past bo‘lsa, kanal sizga yaramaydi; bepul tarif doirasida xarajat nol bo‘lishi mumkin, lekin dasturchi vaqti narxga kiradi.

## Level Marketing tajribasi: push va reklama bitta voronkada

Biz Toshkentdagi marketing agentligimiz, 3 yildan beri bozorda; asoschi 6 yildan beri marketingda. 25+ mutaxassis, 30+ brend va 50+ loyiha. Eng muhim tajriba bu: kanal qancha ko‘p bo‘lsa, manba hisobi shuncha muhim. Har bir kanalga alohida UTM belgisi bering va buyurtmani o‘sha belgi bilan bog‘lang: [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/).

Reklama kabinetlarimiz bo‘yicha o‘rtacha: elektronika va asbob-uskuna do‘konlarida lid narxi taxminan 0,39 dollar, muddatli to‘lov taklif etilsa 0,16–0,47 dollargacha; mebelda esa Direct’ga yozish narxi taxminan 1,2 dollar. Toshkent bo‘yicha auditoriya butun mamlakatdan ko‘pincha qimmatroq (asboblar do‘konida 0,68 va 0,45 dollar). Bundan push uchun xulosa: obunachilarni ham shahar bo‘yicha ajrating va Toshkentga yetkazib berish haqidagi xabarni viloyatga yubormang.

Push — reklamaning o‘rnini bosmaydi, ular birga ishlaydi: reklama yangi odamni saytga olib keladi, push esa ketganini qaytaradi. Ruxsat bergan odam reklamaga ketgan pulning natijasi, shuning uchun uni ruxsat so‘rovini to‘g‘ri joyda ko‘rsatib yo‘qotmang. Organik video orqali elektronika do‘konini rivojlantirish misoli: [iTOPS keysi: 3 oyda 6 million organik ko‘rish](/blog/keys-itops/).

Ariza kelganda 30 daqiqa ichida javob berish — bizning qoidamiz; xuddi shu qoidani push orqali kelgan so‘rovlarga ham qo‘llang. Do‘koningiz uchun bepul audit kerak bo‘lsa, [ariza qoldiring](/ariza/).

## Shaxsiy ma’lumotlar haqida ehtiyot choralari

- Push uchun obunachi identifikatori (token) saqlanadi; OneSignal serverlari chet elda bo‘lishi mumkin. O‘zbekistonda shaxsga doir ma’lumotlarni saqlash va uzatish qoidalarini lex.uz’dan yoki yuristdan tekshiring.
- Teg va xususiyatlarga mijozning telefoni, ismi yoki to‘lov ma’lumotini yozmang: segment uchun toifa va holat yetadi.
- Obunani bekor qilishni osonlashtiring, rozilik haqida saytda yozing.
- SMS yuborsangiz, reklama SMS qoidalari 2026-yilda o‘zgargan: [SMS reklama yangi qoidalari 2026: 1-noyabrdan keyin nima qilish](/blog/sms-reklama-yangi-qoidalar/).

## Ishga tushirishdan oldin tekshiruv ro‘yxati

Dasturchiga topshiriq berishdan oldin shu ro‘yxatdan o‘ting; bu bepul tarifda ham kerak.

- Sayt to‘liq HTTPS’da, service worker fayli bosh sahifadan ochiladimi?
- Ruxsat so‘rovi (pre-prompt) matni tayyormi? Unda foyda aniq yozilgan bo‘lsin: «Tovar omborga qaytganda xabar beramiz».
- Savatga qo‘shish va buyurtma berish hodisalari yuboriladimi, buyurtmadan keyin zanjir to‘xtaydimi?
- Obunachilarni toifa va shahar bo‘yicha ajratish mumkinmi?
- Sinov uchun o‘z telefoningizda va kompyuteringizda obuna bo‘lib, uchala stsenariyni tekshirdingizmi?
- Xabar havolalariga UTM-belgi qo‘yilganmi, shunda buyurtma push’dan kelganini bilasiz?

Ro‘yxatning birinchi to‘rt bandi bajarilmagan bo‘lsa, kampaniyani boshlamang: noto‘g‘ri ketgan birinchi xabar ko‘pchilikni obunadan chiqarib yuboradi va ruxsatni qaytarib bo‘lmaydi.

## OneSignal yoki boshqa vositalar

Mobil ilovada push uchun Google’ning o‘z platformasi ham bor: [Firebase nima: Spark va Blaze narxi, push-xabar va analitika](/blog/firebase-biznes-uchun/). Email uchun maxsus xizmatlar mavjud: [SendPulse nima: bepul tarif, chatbot va narxi (2026)](/blog/sendpulse-biznes-uchun/). Tanlashda uch savol bering: qaysi kanalda mijoz sizga allaqachon ruxsat bergan, dasturchi buni qancha vaqtda ulaydi, qancha obunachi bo‘lsa narx ko‘tariladi.

## Savol-javob

### OneSignal bepulmi?

Bepul tarif bor, lekin limitlari yuqoridagi jadvalda. Joriy shartlar onesignal.com/pricing sahifasida.

### iPhone’da veb-push ishlaydimi?

Ha, iOS 16.4 dan boshlab, lekin faqat sayt bosh ekranga qo‘shilgandan keyin va sayt manifest faylini bergan bo‘lsa.

### OneSignal Telegram o‘rnini bosadimi?

Yo‘q, ular boshqa kanallar. Telegram’da mijoz sizning botingizga o‘zi kirgan bo‘ladi, push esa saytda ruxsat berganlarga boradi.

### OneSignal O‘zbekistonda ishlaydimi?

Rasmiy sahifalarda O‘zbekiston bo‘yicha cheklov ko‘rsatilmagan, lekin to‘lov va ro‘yxatdan o‘tish shartlarini o‘zingiz tekshiring.

## Xulosa

OneSignal — mijozni saytga qaytarish uchun arzon kanal, agar sayt HTTPS’da, dasturchi hodisalarni yuborsa va siz chastotani nazorat qilsangiz. Avval bitta stsenariy (savat) bilan boshlang, 4 hafta o‘lchang. Voronkangizni birga ko‘rib chiqish uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Onlayn do‘kon marketingi: Instagram, Telegram va reklamadan sotuv](/blog/onlayn-dokon-marketing/)
- [Retargeting: sotib olmaganlarni qanday qaytarish mumkin](/blog/retargeting-qanday-ishlaydi/)
- [Email marketing: O‘zbekistonda kimga kerak va qanday boshlash](/blog/email-marketing/)
