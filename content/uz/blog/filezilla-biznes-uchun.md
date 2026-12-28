---
title: FileZilla nima: FTP, SFTP va saytga fayl yuklash qadamlari
description: FileZilla — bepul FTP/SFTP mijoz. Rasmiy saytdan yuklash, Site Manager, FTP va SFTP farqi, banner almashtirish va frilanser uchun alohida hisob ochish tartibi.
date: 2026-12-13
slug: filezilla-biznes-uchun
type: article
tags: filezilla, ftp, sftp, hosting, sayt xavfsizligi
key: filezilla-biznes-uchun
rubric: biznes
---

FileZilla — kompyuteringiz bilan hosting serveri o‘rtasida fayl almashtiradigan bepul va ochiq kodli dastur (FTP/SFTP mijoz). Tadbirkorga u saytdagi rasmni almashtirish, zaxira nusxani saqlash yoki dasturchiga fayl berish uchun kerak. Quyida uni qayerdan yuklash, protokollar farqi, qadamma-qadam yo‘riqnoma va xavfsizlik qoidalari bor.

## FileZilla nima va nima uchun kerak

Hosting — sayt fayllari turadigan kompyuter. Panelsiz fayllarni ko‘chirish uchun odatda FTP yoki SFTP orqali ulanadigan dastur ishlatiladi. FileZilla shunday dasturlardan biri: chap oynada sizning kompyuteringiz, o‘ng oynada server, fayllar sichqoncha bilan ko‘chiriladi.

Uchta nom aralashtiriladi, ularni ajrating:

| Nom | Nima | Kimga kerak |
|---|---|---|
| FileZilla Client | fayl yuboruvchi dastur, bepul | saytga fayl yuklaydigan har kim |
| FileZilla Server | fayl qabul qiladigan server dasturi | o‘z serveri bor texnik xodim |
| FileZilla Pro | pulli versiya: FTP, SFTP’dan tashqari bulut xotiralar | ko‘p xizmat bilan ishlaydiganlar |

Rasmiy mahsulot sahifasida Pro uchun Amazon S3, Google Drive, OneDrive, Dropbox, WebDAV va boshqa bulut protokollari sanalgan ([filezillapro.com](https://filezillapro.com/filezilla-pro/)). Narxlarni filezilla-project.org va filezillapro.com sahifalarida tekshiring: ular o‘zgarib turadi, bu maqolada summa keltirilmaydi. Ko‘pchilik kichik biznes uchun bepul mijoz yetarli.

## FileZilla skachat qilish: faqat rasmiy saytdan

FileZilla Client ni faqat loyihaning rasmiy sayti — filezilla-project.org — dan yuklab oling. Boshqa saytlar o‘rnatuvchini o‘z «yuklovchisi» bilan o‘rab, qo‘shimcha dasturlar taklif qilishi mumkin. Shuning uchun:

1. Qidiruvda «filezilla skachat» deb izlaganda reklamali natijalar tepada chiqadi — manzil qatorini tekshiring.
2. O‘rnatish davomida kutilmagan qo‘shimcha taklif chiqsa, rad eting yoki o‘rnatishni to‘xtating.
3. Mac, Windows va Linux uchun versiyalar bor; kompyuteringizga mosini tanlang.

Rasmiy saytda o‘rnatuvchi haqida nima yozilganini o‘zingiz ko‘ring va tushunmagan oynada «Next» ni bosavermang. Xuddi shu qoida «filezilla server skachat» va «filezilla client skachat» so‘rovlariga ham tegishli.

## FTP, SFTP va FTPS: farqi nimada

Uchalasi ham fayl ko‘chiradi, farq xavfsizlikda.

| Protokol | Shifrlash | Odatiy port | Tavsiya |
|---|---|---|---|
| FTP | yo‘q: parol ochiq ketadi | 21 | faqat boshqa imkon bo‘lmasa |
| FTPS | bor (SSL/TLS) | 21 yoki 990 | hosting qo‘llasa, yaxshi |
| SFTP | bor (SSH orqali) | 22 | birinchi tanlov |

Oddiy tilda: oddiy FTP — ochiq otkritka, SFTP va FTPS — yopiq konvert. Hosting sizga qaysi biri borligini bildiradi (odatda hisob yaratilgan xatda yoki panelda yozilgan). SFTP bo‘lsa, uni tanlang. Hosting va domen asoslari uchun: [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/).

## Site Manager: bir marta sozlang

FileZilla’da «Site Manager» (Fayl → Site Manager) saytlar ro‘yxatini saqlaydi. Yangi sayt qo‘shganda quyidagilar kiritiladi:

- **Host:** hosting bergan manzil (masalan, ftp.sizningsayt.uz yoki server IP’si);
- **Protocol:** SFTP yoki «FTP bilan TLS»;
- **Port:** odatda bo‘sh qoldiriladi yoki 22/21;
- **Logon Type:** «Normal» va foydalanuvchi nomi bilan parol.

Ma’lumotlarni hosting sizga bergan xatdan oling; panelda esa FTP hisoblari bo‘limi bor (cPanel bo‘lsa — [cPanel nima: egasi uchun hosting boshqaruv paneli](/blog/cpanel-biznes-uchun/)).

## Qadam-baqadam: saytdagi bannerni almashtirish

1. Site Manager orqali ulaning. Ulangach o‘ng oynada server papkalari chiqadi.
2. Sayt papkasini toping: ko‘pincha `public_html` yoki `www`.
3. Rasm papkasiga kiring (masalan, `images` yoki `wp-content/uploads`).
4. Eski banner nomini eslab qoling, avval uni kompyuteringizga tortib saqlang (bu zaxira).
5. Yangi rasmni o‘sha nom bilan chap oynadan o‘ng oynaga tortib tashlang va «ustiga yozish»ni tasdiqlang.
6. Saytni brauzerda Ctrl+F5 bilan yangilab tekshiring.

Shartli misol: eski banner 2,4 MB, yangisi 300 KB’ga siqildi. Mobil internet 5 Mbit/s bo‘lsa, 2,4 MB ≈ 4 soniya, 300 KB ≈ 0,5 soniya yuklanadi: bosh sahifa sezilarli tezlashadi. Tezlik haqida: [Sayt tezligi: sekin sahifa reklama lidlarini qanday yo‘qotadi](/blog/sayt-tezligi/).

## Qadam-baqadam: sayt zaxira nusxasini saqlash

Dasturchi sayt ustida ishlashidan oldin butun papkani olib qo‘ying.

1. Ulaning va sayt asosiy papkasini tanlang.
2. Chap oynada yangi bo‘sh papka oching: `zaxira_2026-12-13`.
3. Server papkasini sichqoncha bilan chapga tortib tashlang.
4. Pastdagi «Muvaffaqiyatli» va «Xatolik» yorliqlarini kuzating: xatolik chiqsa, shu fayllarni qayta yuboring.
5. Ma’lumotlar bazasi (WordPress’da) FTP bilan ko‘chmaydi: uni hosting panelidan eksport qiling.

Shartli misol: sayt 1,2 GB ≈ 9 830 Mbit. Tezlik 40 Mbit/s bo‘lsa, ko‘chirish taxminan 4 daqiqa, 5 Mbit/s bo‘lsa taxminan 33 daqiqa oladi. Zaxirani shoshilmasdan, ish boshlanishidan oldin oling.

## Level Marketing tajribasi: sayt topshirishda tartib

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 30+ brend bizga ishonadi va 200+ loyiha olib borganmiz. Saytga fayl yuklash texnik ish, lekin biznes natijasi uning ortida: reklama kelgan odam shu sahifaga tushadi.

Faktlarimizdan tadbirkor uchun amaliy qoidalar:

- **Jarayon 6 qadamdan iborat:** brif va A nuqta → strategiya (reja va fakt) → kontent → ishga tushirish → optimallashtirish → hisobot va B nuqta. Saytga ham shuni qo‘llang: frilanserga «bannerni almashtir» demang, avval natija nima bo‘lishini yozing (masalan, ariza tugmasi birinchi ekranda).
- **Tez javob.** Biz arizaga 30 daqiqa ichida javob beramiz. Agar saytdagi ariza formasi buzilsa, javob berish ham to‘xtaydi, shuning uchun har fayl almashtirgandan keyin formani o‘zingiz yuborib ko‘ring.
- **Reels 48 soatda.** Videoni tez tayyorlaymiz, shuning uchun sayt va reklama kreativi o‘rtasida mos kelmaslik bo‘lmasin: banner matni reklama bilan bir xil bo‘lsin.

| Nima o‘zgardi | Darhol tekshirish |
|---|---|
| Banner | telefonda yuklanish va matn o‘qilishi |
| Ariza formasi | sinov arizasi keldimi |
| Telefon raqami | bosganda qo‘ng‘iroq qilinadimi |

Mutaxassislarimizning bonusi mijoz shartnomani uzaytirishiga bog‘liq; siz ham saytdagi har bir o‘zgarishni natijaga bog‘lang, chunki buzilgan sayt lidlarni yo‘qotadi. Tadbirkor uchun xulosa: fayl almashtirish ishini «kimdir qilib qo‘yadi» deb qoldirmang. Kim almashtirdi, qachon, nimadan keyin sinab ko‘rildi — shu uch savolga javob bo‘lsin. Frilanser bilan ishlashda esa [Biznes uchun sayt yasash: konstruktor, AI yoki dasturchi](/blog/sayt-yasash/) maqolasidagi tanlov mezonlari ham yordam beradi.

Saytingiz reklamadagi lidlarni yo‘qotayotganini bilmoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/). Ochiq keysimiz: [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/).

## Xavfsizlik: parol, SFTP va frilanser hisobi

Saytga fayl yuklash huquqi — saytni buzish huquqi. Shuning uchun:

- **SFTP ishlating.** Oddiy FTP parolni ochiq yuboradi, ayniqsa umumiy Wi-Fi’da xavfli.
- **Saqlangan parollar.** FileZilla parollarni o‘z fayllarida saqlashi mumkin. Kompyuteringizga boshqa odam kirsa, saytga ham kiradi. Umumiy kompyuterda parolni saqlamang va ish tugagach ulanishni yoping. Parollarni boshqarish: [KeePass nima: bepul parol menejeri, KeePassXC va jamoa ishi](/blog/keepass-biznes-uchun/).
- **Frilanser uchun alohida hisob.** Asosiy hosting parolini bermang. Panelda alohida FTP hisobi oching, imkon bo‘lsa faqat kerakli papkaga ruxsat bering. Ish tugagach hisobni o‘chiring va parolni almashtiring.
- **Ish jurnali.** Kim, qachon, nima almashtirgani yozib qo‘yilsin.
- **Zaxira ishdan oldin.** Har ish boshlanishidan oldin nusxa oling.

Umumiy akkaunt xavfsizligi: [Biznes akkaunt xavfsizligi: Instagram va Telegram himoyasi](/blog/biznes-akkaunt-xavfsizligi/). Sayt oldidan DNS va himoya qatlami haqida: [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/).

## FileZilla bilan tadbirkor uchun uch amaliy holat

### 1. Sayt zaxira nusxasini saqlash

Yangi dasturchi bilan ishlashdan oldin butun papkani kompyuteringizga yoki alohida diskka yuklab oling. Nusxa bo‘lsa, buzilishdan keyin tiklash mumkin.

### 2. Banner, rasm yoki PDF almashtirish

Aksiya tugadi — eski bannerni yangisiga almashtirish kerak. Panel orqali ham mumkin, lekin FTP’da fayl nomini saqlab ustiga yozish tezroq.

### 3. Dasturchi yoki dizaynerga fayl berish

Katta fayllar (video, maket) uchun frilanserga bulut havolasi yetarli. Sayt fayllari uchun esa alohida SFTP hisobi: tekin, nazorat ostida va keyin yopiladi.

## FileZilla va boshqa dasturlar

| Mezon | FileZilla Client | Hosting paneli (File Manager) | Bulut (Drive va h.k.) |
|---|---|---|---|
| Narx | bepul | hosting ichida | tarifga bog‘liq |
| Katta ommaviy ko‘chirish | qulay | sekin, brauzer orqali | brauzer yoki ilova |
| Serverga to‘g‘ridan-to‘g‘ri | ha | ha | yo‘q |
| O‘rnatish kerakmi | ha | yo‘q | yo‘q |

Kam fayl uchun panel yetarli; ko‘p yoki katta fayl uchun FileZilla qulay.

## FileZilla’da eng ko‘p uchraydigan xatolar

| Xato | Oqibati | Qanday oldini olish |
|---|---|---|
| Fayl noto‘g‘ri papkaga yuklandi | sayt yangilanmaydi | `public_html` ichidagi to‘g‘ri yo‘lni tekshiring |
| Eski faylni nusxasiz ustiga yozish | qaytarib bo‘lmaydi | avval kompyuterga tortib oling |
| Oddiy FTP orqali ulanish | parol ushlab olinishi mumkin | SFTP yoki FTPS tanlang |
| Brauzer keshi | yangi banner ko‘rinmaydi | Ctrl+F5 bilan yangilang |
| Fayl nomi bosh/kichik harfda farq qiladi | rasm chiqmaydi | server Linux’da `Logo.png` va `logo.png` ikki xil fayl |
| Hosting parolini frilanserga berish | cheksiz kirish | alohida hisob oching va keyin o‘chiring |

Eng yomoni — sezilmaydigan xato: yuklash uzilib, yarim yuklangan fayl saytda qolgan holat. FileZilla oynasining pastki qismidagi «Xatolik» yorlig‘ini ish tugagach albatta ko‘ring.

## Frilanserga topshiriqdan oldin nima so‘rash kerak

Dasturchi yoki dizayner sayt fayllari bilan ishlasa, quyidagilarni yozma kelishib oling: qaysi papkalar o‘zgaradi, qaysi muddatda, ish tugagach hisob o‘chiriladimi, zaxira kimda qoladi. Texnik topshiriqni yozishda yordam: [Texnik topshiriq uchun neyroset: AI intervyu va TZ namunasi](/blog/texnik-topshiriq-uchun-neyroset/). Sayt narxi va ish hajmi uchun: [Sayt narxi O‘zbekistonda: landing, korporativ sayt va do‘kon](/blog/sayt-narxi/).

## Savol-javob

### FileZilla bepulmi?

FileZilla Client bepul va ochiq kodli. Pro versiya pulli; narxni rasmiy saytda tekshiring.

### FileZilla Server nima?

Bu mijoz emas, qabul qiluvchi: kompyuteringizda FTP/SFTP server ko‘taradi. Oddiy tadbirkorga kerak emas, texnik xodim sozlaydi.

### FTP va SFTP’dan qaysi birini tanlash kerak?

Iloji bo‘lsa SFTP. Hosting FTPS bersa, u ham yaxshi. Oddiy FTP — oxirgi chora.

### Frilanser ishi tugagach nima qilish kerak?

Alohida FTP hisobini o‘chiring, asosiy hosting parolini almashtiring va saytni tekshiring.

## Xulosa

FileZilla — oddiy, bepul va hamma hosting bilan ishlaydigan vosita. Uni faqat rasmiy saytdan oling, SFTP ishlating, frilanserga alohida hisob bering va ish tugagach uni o‘chiring. Saytingiz reklama lidlarini qanday qabul qilayotganini tekshirish uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Domen nima, hosting nima: farqi, narxi va chek-list](/blog/domen-va-hosting-nima/)
- [Cloudflare nima: sayt uchun DNS, SSL va himoya, sozlash](/blog/cloudflare-biznes-uchun/)
- [KeePass nima: bepul parol menejeri, KeePassXC va jamoa ishi](/blog/keepass-biznes-uchun/)
