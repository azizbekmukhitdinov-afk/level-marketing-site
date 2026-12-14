---
title: Thunderbird nima: bepul pochta dasturi, sozlash va zaxira
description: Thunderbird nima, narxi, IMAP va POP farqi, info@kompaniya.uz pochtasini ulash bosqichlari, filtrlar, shablonlar va profilni zaxiralash ro‘yxati.
date: 2026-12-13
slug: thunderbird-biznes-uchun
type: article
tags: thunderbird, pochta dasturi, korporativ pochta, imap, bepul dastur
key: thunderbird-biznes-uchun
rubric: biznes
---

Thunderbird — Mozilla jamoasi (MZLA) chiqaradigan bepul va ochiq kodli pochta dasturi. U Gmail, Yandex, Outlook va o‘z domeningizdagi (info@kompaniya.uz) bir nechta pochta qutisini bitta oynada yig‘adi, kalendar va kontaktlarni ham ko‘rsatadi. Pochta serveri sizda qoladi, Thunderbird esa faqat “ko‘rish va yozish oynasi” vazifasini bajaradi.

## Thunderbird nima va kim chiqaradi

Thunderbird rasmiy saytida (thunderbird.net) o‘zini bepul, ochiq kodli pochta dasturi sifatida tanishtiradi: pochta, kalendar va kontaktlar bitta ilovada, birlashgan kirish qutisi yoki har bir akkaunt alohida, teglar, filtrlar va qo‘shimchalar bor. Sayt dasturni “abadiy bepul” deb ataydi, loyiha esa foydalanuvchilarning xayriyalari hisobiga yashaydi. Sayt shaxsiy ma’lumotlar yig‘ilmasligini va pochta qutisida reklama bo‘lmasligini ham yozadi ([thunderbird.net](https://www.thunderbird.net/en-US/)).

Muhim farq: Gmail yoki Outlook.com — bu pochta **xizmati** (server + oyna). Thunderbird esa faqat **dastur**: xatlar sizning pochta provayderingizda turadi, dastur ularga ulanadi. Shuning uchun Thunderbird’ni o‘rnatish uchun avval pochta qutisi kerak. Gmail bilan Outlook’ni ham shu tarzda ulash mumkin; ular haqida alohida maqolalarimiz bor: [Gmail nima: o‘z domeni pochtasi, 5 kishilik jamoa sozlamasi](/blog/gmail-biznes-uchun/) va [Outlook nima: biznes pochta, kalendar va info@kompaniya.uz](/blog/outlook-biznes-uchun/).

## Thunderbird yuklab olish: qaysi qurilmalarda ishlaydi

Rasmiy yuklab olish sahifasi Windows (64 va 32 bit, MSI varianti ham bor), macOS va Linux uchun versiyalarni beradi; eski Windows 7/8.1 uchun alohida eski versiyalar ham ko‘rsatilgan. Android uchun Thunderbird Mobile Google Play va F-Droid orqali tarqatiladi. Saytning bosh sahifasida iPhone uchun ilova tilga olinmagan, shuning uchun iOS’da ishlaydigan variant uchun rasmiy yangilikni tekshiring.

Dasturni faqat thunderbird.net saytidan yuklang. “Thunderbird skachat” deb qidirganda chiqadigan uchinchi tomon saytlari ko‘pincha qo‘shimcha dastur yoki reklama qo‘shib beradi. Til (shu jumladan “thunderbird perevod” deb qidirilgan rus tili) yuklab olish sahifasidagi til ro‘yxatidan tanlanadi; o‘zbek tili bor-yo‘qligini o‘sha ro‘yxatdan o‘zingiz tekshiring, ro‘yxatda bo‘lmasa interfeys rus yoki ingliz tilida ishlaydi.

## IMAP va POP: farq nima va qaysini tanlash kerak

Pochta dasturini ulaganda ikki so‘z uchraydi. Ularni oddiy tilda tushuntiramiz:

- **IMAP** — xatlar serverda qoladi, dastur ularning “ko‘zgusini” ko‘rsatadi. Telefonda o‘qigan xat kompyuterda ham o‘qilgan bo‘ladi, papkalar hamma qurilmada bir xil.
- **POP** — dastur xatlarni serverdan o‘z kompyuteringizga yuklab oladi (odatda serverdan o‘chiradi). Kompyuter buzilsa, xatlar yo‘qolishi mumkin.

Qoida: xodimlari bir nechta qurilmadan kiradigan har qanday biznes uchun IMAP. POP faqat serveringizda joy juda kam bo‘lganda va yuklab olingan xatlarni alohida zaxiralaganingizda mantiqli.

| Mezon | IMAP | POP |
|---|---|---|
| Xatlar qayerda saqlanadi | Serverda, dastur nusxa ko‘rsatadi | Asosan kompyuterda |
| Telefon + kompyuter | Bir xil holat | Har biri o‘ziniki |
| Kompyuter buzilsa | Xatlar serverda qoladi | Yo‘qolish xavfi |
| Server joyi | Ko‘proq band bo‘ladi | Kam band bo‘ladi |

## info@kompaniya.uz pochtasini Thunderbird’ga ulash: bosqichlar

Quyidagi ketma-ketlik Gmail, Yandex yoki hosting pochtasi uchun bir xil. Parol va port qiymatlarini pochta provayderingizning yordam sahifasidan oling.

1. Thunderbird’ni ochib, yangi akkaunt qo‘shish oynasiga kiring va ismingiz, to‘liq pochta manzilingiz (info@kompaniya.uz) va parolni kiriting.
2. Dastur ko‘p hollarda sozlamalarni o‘zi topadi. Topmasa, “qo‘lda sozlash”ni tanlang: IMAP server nomi, port va shifrlash turi (odatda SSL/TLS) provayder sahifasida yoziladi.
3. Gmail, Microsoft va Yahoo kabi xizmatlarda kirish OAuth2 orqali bo‘ladi: brauzer oynasi ochiladi, siz o‘z akkauntingizga kirasiz va dasturga ruxsat berasiz. Mozilla yordam sahifasi Microsoft 365 uchun IMAP (outlook.office365.com, 993-port, SSL/TLS) va OAuth2 ni tavsiya qiladi; Thunderbird 145 va undan yangi versiyalarda Exchange uchun mahalliy qo‘llab-quvvatlash ham qo‘shilgan ([Mozilla yordami](https://support.mozilla.org/en-US/kb/thunderbird-and-hotmail)).
4. Chiquvchi xatlar (SMTP) uchun ham xuddi shu login ishlatiladi. Test xatni o‘zingizga yuboring va javob bering.
5. Xodimlar uchun alohida akkaunt yarating. Bitta umumiy parolni Telegram guruhga tashlamang: parollarni saqlash haqida [KeePass nima: bepul parol menejeri, KeePassXC va jamoa ishi](/blog/keepass-biznes-uchun/) maqolasida yozilgan.
6. Ikki bosqichli tasdiqlashni yoqing: parolni tiklash xatlari aynan shu pochtaga keladi.

## Filtrlar, teglar va javob shablonlari

Thunderbird’da “Tools → Message Filters” bo‘limida qoidalar tuziladi: “mavzusida *narx* bo‘lgan xat — Savdo papkasiga, teg qizil”. Hafta davomida takrorlanadigan ishni qoidalar bajaradi, siz esa faqat muhim xatlarni ko‘rasiz.

Takrorlanadigan javoblar uchun xatni “shablon sifatida saqlash” mumkin: shablon Templates papkasida turadi, kerak bo‘lganda ochib, mijoz ismini almashtirasiz. Mana namuna, tayyor nusxa:

> Assalomu alaykum, [Ism]! So‘rovingiz uchun rahmat. Narxlar jadvalini ilova qildik. Qaysi miqdor sizga qulay ekanini yozsangiz, bugun hisob-kitob yuboramiz. Hurmat bilan, [Kompaniya], [telefon].

Shablon tezlikni oshiradi, lekin “xat nusxasi” ko‘rinmasligi uchun har safar ikki-uch so‘zni mijozga moslang.

## Thunderbird’da sun’iy intellekt bormi

Rasmiy bosh sahifa dasturdagi AI funksiyalarini sanamaydi; u faqat Thunderbird shaxsiy yozishmalaringiz asosida AI o‘rgatmasligini bildiradi. Shuning uchun “Thunderbird’ning ichida yozib beradigan AI bor” deb va’da bermaymiz. Tashqi AI (ChatGPT, Claude, Gemini) yonida ishlatiladi: xat matnini (mijoz shaxsiy ma’lumotlarisiz) nusxalab, “javob qoralamasini yoz” deysiz, natijani o‘zingiz tahrir qilib yuborasiz. Namuna so‘rov:

> Quyidagi mijoz xatiga o‘zbek tilida 4 jumlalik, xushmuomala javob qoralamasini yoz. Narxni o‘zim qo‘shaman. Xat: [matn, ismsiz va telefonsiz].

Shartnoma summalari, pasport va karta ma’lumotlarini tashqi AI’ga yubormang.

## Level Marketing tajribasi: pochta va mijoz so‘rovi tezligi

Biz Toshkentdagi marketing agentligimiz: 3 yildan beri ishlaymiz, 50 dan ortiq loyiha yuritganmiz va Meta reklama kabinetlarida 600 000 dollardan ortiq byudjetni boshqarganmiz. Pochta dasturi bizning reklama ishimizda bevosita ko‘rinmaydi, lekin u so‘rov tezligiga ta’sir qiladi: reklamadan kelgan mijoz kutishni yoqtirmaydi. Shu sababli bizda qoida: lidga 30 daqiqa ichida javob.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab farq qiladi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| Klinika va tibbiyot | $0,49 |
| B2B va ishlab chiqarish | $1,89 |
| Ko‘chmas mulk | $2,02 |

Bu raqamlar lid-forma reklamasi bo‘yicha o‘rtacha, sotuv emas. Amaliy xulosa: lid $1,5–2 turadigan sohada sizga yozgan har bir so‘rov pul. B2B’da mijoz ko‘pincha avval pochtaga yozadi, shuning uchun saytdagi forma xabari filtr orqali alohida “Yangi so‘rovlar” papkasiga tushsin va teg bilan ajralsin, xodim uni 30 daqiqa ichida ko‘rsin.

Mijozlarga hisobotni biz har oy ofisda yuzma-yuz taqdim etamiz, ya’ni pochta o‘rniga uchrashuv. Shu yondashuv pochtada ham ishlaydi: uzun xat o‘rniga qisqa javob va uchrashuv taklifi. Reklamangiz so‘rov keltirsa-yu, javob kechiksa, byudjet behuda ketadi. Bepul audit uchun [ariza qoldiring](/ariza/): reklama va so‘rovlarga javob zanjirini birga ko‘rib chiqamiz. Lidlar bilan ishlash asoslari: [Lid nima: turlari, lid narxi va 100 ta liddan sotuv hisobi](/blog/lid-nima/).

## Profilni zaxiralash: yo‘qolmasligi uchun 5 qadam

IMAP bilan xatlar serverda qoladi, lekin filtrlar, shablonlar, kalendar va akkaunt sozlamalari **profil papkasida** turadi. Kompyuter almashsa yoki disk buzilsa, ular yo‘qoladi.

1. Thunderbird’da “Help → Troubleshooting Information” bo‘limida profil papkasini oching.
2. Dasturni yoping.
3. Papkani butunlay boshqa diskka yoki bulutga nusxalang.
4. Oyiga bir marta takrorlang (taqvimga yozib qo‘ying).
5. Yangi kompyuterda Thunderbird’ni o‘rnatib, profilni qaytaring va akkauntlarni tekshiring.

POP ishlatilsa, xatlar ham shu papkada bo‘ladi, shuning uchun zaxira bu holda majburiy.

## Thundermail va Thunderbird Pro: nima o‘zgardi

Mozilla’ning rasmiy blogiga ko‘ra, “Thunderbird Pro” nomi Thundermail’ga o‘zgartirilgan: bu Thunderbird’dan chiqadigan pochta xizmati, unga Appointment (uchrashuv vaqtini tanlash havolasi) va Send (fayl yuborish) kiradi. Aprel 2026 yangilanishida jamoa avval Thundermail’ga e’tibor qaratayotgani, Appointment va Send uchun chiqish sanasi ko‘rsatilmagani yozilgan; narx hali yakuniy emas, yangilangan narx uchun tb.pro tekshirilishi aytilgan ([blog.thunderbird.net](https://blog.thunderbird.net/2026/04/thunderbird-pro-april-2026-update/)). Bu xizmatga biznes bog‘lamang: ular chiqmaguncha hozirgi ishlaydigan pochtangiz bilan davom eting va tb.pro’dagi holatni vaqti-vaqti bilan tekshiring.

## Thunderbird, Outlook va Gmail veb: neytral taqqoslash

| Mezon | Thunderbird | Outlook | Gmail (veb) |
|---|---|---|---|
| Narx | Bepul | Bepul versiya bor, kompaniya pochtasi Microsoft 365 bilan | Bepul, o‘z domeni uchun Google Workspace |
| Pochta serveri | Yo‘q, sizning provayderingiz | Microsoft | Google |
| Bir nechta pochta bir oynada | Ha | Ha | Ha, ulash orqali |
| Ochiq kod | Ha | Yo‘q | Yo‘q |
| Jamoa admin paneli | Yo‘q | Microsoft 365 da | Workspace da |

Xulosa: agar sizga xodimlarni qo‘shish va o‘chiradigan admin panel kerak bo‘lsa, [Google Workspace nima: tariflar, 8 xodim narxi va admin](/blog/google-workspace-biznes-uchun/) yoki Microsoft 365 mantiqli. Thunderbird esa admin panelsiz, o‘z provayderingiz pochtasini qulay oynada ishlatishga mos.

## Maxfiylik va xavfsizlik

- Dasturni faqat rasmiy saytdan yuklang va yangilanib turing.
- Kompyuteringizga parol qo‘ying: profil papkasida xatlar va saqlangan kirishlar bo‘ladi.
- Noma’lum jo‘natuvchining ilovasini ochmang, havola manzilini bosishdan oldin tekshiring.
- Xodim ketganda uning akkauntini provayder panelidan yopib, yozishmani rahbarga o‘tkazing.

## Thunderbird kimga kerak

Mos keladi: bir nechta pochta qutisi bor, o‘z provayderingiz pochtasidan qulay oynada foydalanmoqchi, bepul va ochiq kodli dastur kerak, kompyuterda ishlaydigan 1–5 kishilik jamoa. Mos kelmaydi: markaziy admin boshqaruvi, kompaniya darajasidagi qidiruv va majburiy siyosatlar kerak bo‘lsa (u holda Workspace yoki Microsoft 365 qulayroq). Email orqali mijoz bazasi bilan ishlashni rejalasangiz, [Email marketing: O‘zbekistonda kimga kerak va qanday boshlash](/blog/email-marketing/) maqolasidan boshlang.

Xulosa: Thunderbird — pochtani tartibga soladigan arzon (bepul) vosita, lekin u reklama so‘rovlariga tez javob berish tartibini o‘zi yaratmaydi. Reklamangiz so‘rov keltirayotgan bo‘lsa va javob zanjirini tekshirmoqchi bo‘lsangiz, Level Marketing’dan bepul audit so‘rang.

## Savol-javob

### Thunderbird bepulmi?

Ha. Rasmiy sayt dasturni bepul deb ko‘rsatadi va loyiha xayriyalarga tayanadi. Pullik xizmat sifatida faqat Thundermail e’lon qilingan, u dasturdan alohida.

### Thunderbird’ni pochta provayderisiz ishlatsa bo‘ladimi?

Yo‘q. Dastur pochta qutisiga ulanadi, qutini o‘zi bermaydi. Qutini hosting, Gmail, Yandex yoki Microsoft’dan olasiz.

### Thunderbird’da xatlar yo‘qolib qolishi mumkinmi?

IMAP bilan xatlar serverda turadi. POP bilan esa asosan kompyuterda, shuning uchun profil zaxirasi shart.

### Telefonda Thunderbird bormi?

Android uchun Thunderbird Mobile rasmiy sahifada ko‘rsatilgan (Google Play, F-Droid). iPhone uchun rasmiy sayt hozircha ilovani ko‘rsatmaydi.

## Shu mavzuda yana

- [Gmail nima: o‘z domeni pochtasi, 5 kishilik jamoa sozlamasi](/blog/gmail-biznes-uchun/)
- [Outlook nima: biznes pochta, kalendar va info@kompaniya.uz](/blog/outlook-biznes-uchun/)
- [Google Workspace nima: tariflar, 8 xodim narxi va admin](/blog/google-workspace-biznes-uchun/)
