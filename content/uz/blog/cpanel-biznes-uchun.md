---
title: cPanel nima: hosting paneli, kirish va 8 ta kerakli bo‘lim
description: cPanel nima, unga qanday kirish (2083-port), egasiga qaysi bo‘limlar kerak: pochta, SSL, zaxira, PHP. info@ pochta va zaxira nusxa qadamlari, 2FA, Plesk bilan jadval.
date: 2026-12-13
slug: cpanel-biznes-uchun
type: article
tags: cPanel, hosting, domen pochtasi, zaxira nusxa, sayt xavfsizligi
key: cpanel-biznes-uchun
rubric: biznes
---

cPanel — veb-hosting boshqaruv paneli: hosting kompaniyasi sizga bergan sayt, pochta, fayl va ma’lumotlar bazasini brauzerda boshqaradigan dastur. Uni siz emas, hosting kompaniyasi litsenziyalaydi; sizga faqat kirish ma’lumotlari beriladi. Egasi uchun eng muhimi: kim parolni biladi, zaxira nusxa bormi va info@ pochta ishlayaptimi.

## cPanel nima va kim yaratgan

cPanel — veb-sayt va server boshqaruvi uchun dastur; rasmiy cpanel.net saytida u hosting provayderlar, agentliklar va biznes uchun mo‘ljallangan deb tavsiflangan. Dastur WebPros International L.L.C. oilasiga kiradi (cPanel, WHM — shu kompaniyaning tovar belgilari).

Oddiy misol: hosting — sizning saytingiz «turadigan» server, cPanel — shu serverdagi sizning shaxsiy hisobingizning boshqaruv oynasi. Rasmiy sahifada cPanel o‘zi veb-hosting xizmati ko‘rsatmasligi, hosting kompaniyalar cPanel hisoblarini WHM orqali yaratishi aytilgan ([cpanel.net/pricing](https://www.cpanel.net/pricing/)).

Domen va hosting farqi hali tushunarsiz bo‘lsa: [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/).

## cPanel litsenziyasini kim sotib oladi

Rasmiy narx sahifasiga ko‘ra, cPanel litsenziyasi serverga bog‘langan: tarif serverda nechta cPanel hisobi bo‘lishiga qarab farq qiladi. 2026-yil dekabr holatiga sahifada (QQSsiz, oylik) quyidagilar ko‘rsatilgan:

| Tarif | Hisoblar soni | Oylik narx | Kimga mo‘ljallangan (sahifada) |
|---|---|---|---|
| Solo | 1 | 29,99 $ | bitta serverni boshqaradigan frilanser va kichik agentlik |
| Admin | 5 gacha | 35,99 $ | ilova ishlab chiquvchilar |
| Pro | 30 gacha | 53,99 $ | yirik agentlik va o‘sayotgan hosting biznes |
| Premier | 100 gacha | 69,99 $ | data-markaz va yirik hosting |

Sahifada yana shu aytilgan: Solo, Admin va Pro bulut yoki VPS serverlarda, Premier esa jismoniy serverlarda ham ishlaydi; litsenziya narxi 2026-yil 16-dekabrdan yangi buyurtma va uzaytirishlar uchun o‘zgaradi. Bu summalar sayt egasining hisobi emas: oddiy hostingda siz cPanel uchun alohida pul to‘lamaysiz, u hosting tarifi ichida. Hostingingizda cPanel bor-yo‘qligini va uning uchun nima to‘lanishini hosting kompaniyasidan so‘rang.

Rasmiy sahifada AI haqida ham yozilgan: o‘rnatilgan AI yordamchi va MCP orqali AI agentlarni serverga ulash imkoniyati tilga olingan. Bu serverni boshqaradiganlarga tegishli; egasi sifatida siz uchun asosiy narsa — kim kirish huquqiga ega ekani.

## cPanel login: qanday kiriladi (cpanel login)

cPanel ga kirish manzili rasmiy hujjatda quyidagicha: `https://sizning-domeningiz:2083` yoki server IP manzili va 2083-port. Webmail uchun — 2096-port ([docs.cpanel.net](https://docs.cpanel.net/knowledge-base/accounts/how-to-log-in-to-your-server-or-account/)). Ko‘p hosterlar `domen.uz/cpanel` ko‘rinishidagi qisqa manzilni ham sozlaydi, lekin bu rasmiy hujjatda tasdiqlanmagan, shuning uchun aniq manzilni hosterning xat-xabaridan oling.

Kirish ma’lumotlari (foydalanuvchi nomi, parol, manzil) odatda hosting ochilganda elektron pochtaga yuboriladi. «cpanel ahost» kabi so‘rovlar o‘z hosterining paneliga kirishni bildiradi: har bir hosterning o‘z manzili va qo‘llab-quvvatlashi bor, shuning uchun ularning rasmiy ko‘rsatmasiga qarang.

Muhim: parolni chatga yoki jamoa guruhiga tashlamang. Bu haqda pastda — «Xavfsizlik» bo‘limida.

## Egasi uchun cPanel’da 8 ta kerakli joy

Panel o‘nlab bo‘limdan iborat, lekin tadbirkorga kerakli sakkiztasi. Bo‘lim nomlari versiya va hosterga qarab biroz farq qilishi mumkin.

| № | Nima | Nima uchun egasiga kerak |
|---|---|---|
| 1 | Email Accounts (domen pochtasi) | info@sizningdomen.uz kabi ishonchli pochta |
| 2 | SSL/TLS | Saytdagi «qulf» belgisi, https |
| 3 | File Manager | Sayt fayllari, xato bo‘lsa tezda ko‘rish |
| 4 | Backup / zaxira nusxa | Dasturchi o‘zgartirishdan oldin nusxa |
| 5 | Databases (MySQL) | Sayt ma’lumotlari; o‘chirib yubormang |
| 6 | Domains / Subdomains | blog.sizningdomen.uz kabi pastki domenlar |
| 7 | Redirects | Eski sahifadan yangisiga yo‘naltirish |
| 8 | PHP versiyasi (MultiPHP Manager) | Eski PHP saytni sekinlashtirishi yoki buzishi mumkin |

Egasi odatda ularni o‘zi o‘zgartirmaydi, lekin qayerda nima borligini bilishi dasturchi yoki hoster bilan gaplashishni osonlashtiradi. Saytni umuman qanday yaratish haqida: [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/).

## Qadamlar: info@ pochta yaratish (cpanel webmail)

Kerak: domen pochtasi, masalan info@sizningdomen.uz. Bu odam ismli Gmail’dan ko‘ra mijozga ishonchli ko‘rinadi.

1. cPanel’ga kiring (2083-port yoki hoster bergan manzil).
2. «Email Accounts» bo‘limini oching.
3. «Create» tugmasini bosing, manzilni kiriting (info), kuchli parol qo‘ying yoki generator ishlating.
4. Pochta qutisi hajmini belgilang (hosting tarifiga qarab).
5. Pochtani o‘qish uchun «Check Email» tugmasi (cpanel webmail) yoki yozuvdan so‘ng 2096-port orqali kiring ([docs.cpanel.net](https://docs.cpanel.net/knowledge-base/accounts/how-to-log-in-to-your-server-or-account/)).
6. Pochtani Gmail yoki telefonga ulashni xohlasangiz, hoster bergan IMAP va SMTP sozlamalaridan foydalaning; Gmail bilan umumiy tartib: [Gmail nima: o‘z domeni pochtasi, 5 kishilik jamoa sozlamasi](/blog/gmail-biznes-uchun/).

Domen manzilini tanlash qoidalari: [Domen tanlash: .uz yoki .com, nom va egalik qoidalari](/blog/domen-tanlash/).

## Qadamlar: dasturchi saytni o‘zgartirishdan oldin zaxira nusxa

Dasturchi yoki frilanser saytga tegishidan oldin zaxira nusxa oling. Aks holda xato bo‘lsa, qaytish yo‘li bo‘lmaydi.

1. cPanel’da «Backup» yoki «Backup Wizard» bo‘limini oching (nomi versiyaga qarab farq qiladi).
2. To‘liq nusxa (Full Backup) yoki faqat fayllar va ma’lumotlar bazasi nusxasini tanlang. Hoster to‘liq nusxani cheklagan bo‘lishi mumkin; fayllar va bazani alohida yuklab olish mumkin.
3. Nusxani kompyuteringizga yuklab oling va sana bilan nomlang: `sayt-2026-12-13.zip`.
4. Nusxani saytning o‘zida emas, alohida joyda saqlang (bulutli papka yoki boshqa kompyuter).
5. Dasturchiga ish tugagach nima o‘zgargani haqida qisqa hisobot so‘rang.
6. Bir marta nusxadan tiklashni hoster yordami bilan sinab ko‘ring: aks holda nusxaning ishlashiga ishonch yo‘q.

Bu tartib ham o‘zingizning saytingiz bo‘lsa, ham mijozniki bo‘lsa bir xil. Saytning tezligi va hosting bog‘liqligi: [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/).

## Level Marketing tajribasi: sayt kirishi va reklama

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi, 200 dan ortiq loyihada reklama yuritgan. Reklama ko‘pincha mijozning saytiga yoki ariza sahifasiga olib boradi, shuning uchun hosting va panel nazorati aynan egasida bo‘lishi kerak: reklama byudjeti sarflanayotganda sayt ochilmasa yoki forma ishlamasa, har soat pul yo‘qotiladi.

Amaliy tavsiya: cPanel kirish ma’lumotini fayl ichida emas, parol menejerida saqlang va faqat shu ishni bajarayotgan odamga alohida kirish bering (hoster imkon bersa, alohida foydalanuvchi). Ish tugagach kirishni yoping. Bu eng arzon xavfsizlik chorasi: u 25 kishilik jamoada ham, bitta egali kichik biznesda ham ishlaydi.

Ariza kelganda unga 30 daqiqa ichida javob berish bizning standartimiz. Agar arizalar info@ pochtaga tushsa, pochta ishlayotganini tekshirib turing: ishlamayotgan pochta — yo‘qotilgan lid. Forma ishlashini reklamadan oldin test ariza bilan sinab ko‘ring.

Ishimiz 6 qadamdan iborat: brif va A nuqta, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot va B nuqta. Brif bosqichida «sayt va hosting kimda» degan savolni aniqlashtirish foydali: domen ro‘yxatdan o‘tgan hisob, hosting hisobi, pochta — hammasi egasining nomida bo‘lishi kerak. Hisobotni oyiga bir marta mijoz ofisida shaxsan taqdim etamiz.

| Savol | Javob egasida bo‘lishi kerak |
|---|---|
| Domen kimning nomiga? | Egasining |
| Hosting hisobi kimda? | Egasida (yoki yozma kelishuv) |
| cPanel paroli qayerda? | Parol menejerida |
| Oxirgi zaxira nusxa qachon? | Sana bilan fayl |

Sayt, hosting va reklama bog‘lanishini tekshirtirmoqchimisiz? [Bepul audit uchun ariza qoldiring](/ariza/).

## cPanel xavfsizligi: 2FA va parol

Rasmiy hujjatga ko‘ra cPanel’da ikki bosqichli autentifikatsiya (2FA) bor: vaqtga bog‘liq bir martalik kodni telefon ilovasi beradi. Avval hosting kompaniyasi WHM’da 2FA’ni yoqishi kerak, keyin foydalanuvchi cPanel’ning xavfsizlik bo‘limida uni o‘zi sozlaydi ([docs.cpanel.net](https://docs.cpanel.net/cpanel/security/two-factor-authentication-for-cpanel/)). Hosteringizdan 2FA yoqilganini so‘rang.

Qoidalar ro‘yxati:

- parolni faqat parol menejerida saqlang;
- har bir ishchi uchun alohida kirish, umumiy parol emas;
- parolni chatga yubormang, yuborgan bo‘lsangiz, almashtiring;
- ishdan ketgan odamning kirishini o‘sha kuni yoping;
- sayt va hosting hisobi egasi sifatida o‘z nomingizda bo‘lsin.

## cPanel, Plesk, ISPmanager va hosterning o‘z paneli: neytral jadval

Jadvalda baho yo‘q: faqat tekshiriladigan savollar. Plesk va ISPmanager — boshqa boshqaruv panellari; ularning shartlarini rasmiy saytlaridan o‘qing.

| Savol | cPanel | Plesk | ISPmanager | Hosterning o‘z paneli |
|---|---|---|---|---|
| Kim beradi | Hosting kompaniyasi | Hosting kompaniyasi | Hosting kompaniyasi | Hosting kompaniyasi |
| Litsenziya | Serverga bog‘liq, hoster to‘laydi (cpanel.net) | Rasmiy saytda tekshiring | Rasmiy saytda tekshiring | Hoster shartida |
| Kirish manzili | Odatda :2083 | Hosterdan so‘rang | Hosterdan so‘rang | Hosterdan so‘rang |
| Zaxira nusxa | Backup bo‘limi | Hosterdan so‘rang | Hosterdan so‘rang | Hosterdan so‘rang |

Sayt DNS va himoyasini boshqarish uchun [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/) maqolasiga qarang; WordPress saytlar uchun [WordPress AI nima](/blog/wordpress-ai-biznes-uchun/) ham foydali.

## Savol-javob

### cPanel nima?

Hosting hisobi uchun boshqaruv paneli: pochta, fayllar, SSL, zaxira nusxa va ma’lumotlar bazasi bir oynada. Uni hosting kompaniyasi beradi.

### cPanel’ga qanday kiraman?

Odatda `https://domeningiz:2083` manzili orqali; aniq manzil va parolni hosterning xatidan oling.

### cPanel’ni o‘zim sotib olishim kerakmi?

Odatda yo‘q: litsenziya serverga bog‘liq va uni hosting kompaniyasi to‘laydi. Narx hosting tarifingiz ichida; aniqlashtirish uchun hosterdan so‘rang.

### Zaxira nusxani qanchalik tez-tez olish kerak?

Dasturchi sayt ustida ishlashdan oldin va sayt ma’lumotlari yangilanadigan bo‘lsa muntazam. Aniq jadvalni sayt turiga qarab dasturchi bilan kelishing.

## Xulosa

cPanel egasi uchun murakkab dastur emas: asosiy ish — info@ pochta, SSL, zaxira nusxa va parol nazorati. Saytingiz va hostingingiz reklama bilan to‘g‘ri ishlashini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/)
- [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/)
- [Gmail nima: o‘z domeni pochtasi, 5 kishilik jamoa sozlamasi](/blog/gmail-biznes-uchun/)
