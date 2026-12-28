---
title: LibreOffice nima: bepul ofis paketi, cheklovlar va tekshiruv
description: LibreOffice biznes uchun: Writer, Calc, Impress nima qiladi, .docx va .xlsx bilan nima buziladi, 8 ish o‘rni hisobi va 5 fayllik sinov ro‘yxati, 2026-yil dekabr.
date: 2026-12-13
slug: libreoffice-biznes-uchun
type: article
tags: LibreOffice, ofis paketi, Writer, Calc, bepul dastur
key: libreoffice-biznes-uchun
rubric: biznes
---

LibreOffice — The Document Foundation tashkilotining bepul ofis paketi: Writer matn uchun, Calc jadval uchun, Impress taqdimot uchun, yana Draw, Base va Math bor. Rasmiy saytda litsenziya to‘lovi ko‘rsatilmagan, dastur kodi Mozilla Public License 2.0 ostida. Kichik kompaniya unda ishlashi mumkin, faqat avval fayllarni sinab ko‘rish kerak.

## LibreOffice nima va uni kim yaratadi

LibreOffice’ni notijorat tashkilot The Document Foundation ishlab chiqadi. Rasmiy "Discover LibreOffice" sahifasi ([libreoffice.org/discover/libreoffice](https://www.libreoffice.org/discover/libreoffice/)) oltita dasturni sanaydi: Writer (matn muharriri), Calc (jadvallar), Impress (taqdimotlar), Draw (sxema va chizmalar), Base (ma’lumotlar bazasi) va Math (formulalar). Manba kodi Mozilla Public License v2.0 ostida e’lon qilingan.

Sahifada paket "no forced AI" (majburiy sun’iy intellektsiz) deb tasvirlangan va bepul taqdim etiladi. Biznes uchun bu ikki narsani anglatadi: har bir xodim uchun obuna hisoblash kerak emas va hujjatlaringiz o‘zingiz qo‘shmaguningizcha hech qaysi AI xizmatiga ketmaydi.

Halollik uchun bitta cheklov: The Document Foundation texnik yordam ko‘rsatmaydi. "LibreOffice in business" sahifasida yordam pochta ro‘yxatlari va Ask LibreOffice orqali ekani, katta tashkilotlarga esa hamkor kompaniyalarning LibreOffice Enterprise versiyalari tavsiya qilinishi yozilgan. 5–15 kishilik jamoa uchun bu odatda shuni anglatadi: kompaniyada o‘rnatish va shablonlar uchun bitta mas’ul odam bo‘lsin.

## LibreOffice yuklab olish: qaysi versiya va qayerdan

LibreOffice yuklab olishni faqat rasmiy sahifadan boshlang ([libreoffice.org/download](https://www.libreoffice.org/download/download-libreoffice/)). Messenjer yoki fayl saytlaridagi nusxalar orqali "bepul" o‘rnatuvchi bilan birga keraksiz dasturlar ham tushishi mumkin.

2026-yil dekabr holatiga sahifada barqaror versiya 26.8.3 va sinov versiyasi 27.2.0.0 alpha1 ko‘rsatilgan. Platformalar:

- Windows: x86-64 va ARM64 (.msi)
- macOS: Apple Silicon va Intel (.dmg)
- Linux: x86-64 va ARM64 (rpm va deb paketlari)

Alfa emas, barqaror versiyani o‘rnating. Ruscha yordam paketi rasmiy yuklab olish katalogida bor. O‘zbekcha yordam paketi o‘sha katalogda ko‘rinmaydi, shuning uchun xodimlarga o‘zbekcha interfeys va’da qilishdan oldin dasturning o‘zida (Tools, Options, Language Settings) o‘z yig‘ma versiyangizda nima borligini tekshiring. Hujjatlarni o‘zbek tilida yozish baribir mumkin: Writer siz terayotgan har qanday matnni qabul qiladi.

## LibreOffice Writer, Calc va Draw: qaysi biri nimani almashtiradi

LibreOffice Writer Word o‘rnini bosadi: xatlar, shartnomalar, narx takliflari, yo‘riqnomalar. Uslublar, mundarija, kolontitullar va o‘zgarishlarni kuzatish ichiga o‘rnatilgan, "PDF sifatida eksport" File menyusida turadi.

LibreOffice Calc Excel o‘rniga: narx ro‘yxati, lidlar jadvali, byudjet. SUMIFS, VLOOKUP kabi formulalar va pivot jadvallar (Data menyusida Pivot Table) bor, lekin funksiyalar to‘plami Excel bilan aynan bir xil emas.

LibreOffice Impress — PowerPoint o‘rnida. LibreOffice Draw sxemalar, rejalar va PDF tuzatish uchun: u PDF’ni tahrirlanadigan chizma sifatida ochadi. Narx ro‘yxatidagi xatoni tuzatishga qulay, lekin uzun matnli PDF’larda ishonchsiz.

## .docx, .xlsx va LibreOffice: nima buziladi

Qoida: oddiy fayllar saqlanadi, murakkablarini sinash kerak. Quyidagi ro‘yxat umumiy amaliyotdagi xavflar ro‘yxati, rasmiy kafolat emas, shuning uchun o‘z fayllaringizda sinab ko‘ring.

| Fayl xususiyati | LibreOffice’da ochilganda xavf | Nima qilish kerak |
|---|---|---|
| Oddiy matn, jadval, rasm | Past | Odatdagidek oching va saqlang |
| Kompyuterda o‘rnatilmagan shriftlar | O‘rta: maket siljiydi, sahifa soni o‘zgaradi | Bir xil shriftlarni o‘rnating |
| Excel makroslari (VBA) | Yuqori: ishlamasligi mumkin | Qayta yozing yoki bitta Excel o‘rnini saqlang |
| Murakkab pivot jadvallar, Power Query | O‘rta va yuqori | Haqiqiy fayl bilan sinang |
| O‘zgarishlarni kuzatish va izohlar | Past va o‘rta | Umumiy shartnomada tekshiring |
| Kontent elementli shakllar | O‘rta | Shaklni Writer’da qayta yig‘ing |

Qaror qoidasi: asosiy fayllaringizning o‘ndan biridan ko‘pi sinovdan o‘tmasa, o‘sha fayllar bilan ishlaydigan odamlarga pullik litsenziyani qoldiring, qolganlarni ko‘chiring.

## O‘zbekistondagi biznes uchun uchta amaliy foydalanish

### 1. Hamma joyda bir xil ko‘rinadigan narx ro‘yxati va tijorat taklifi

Shablonni Writer’da bir marta yig‘ing: logotip, rekvizitlar, tovarlar jadvali va uslublar to‘plami (Sarlavha, Bo‘lim, Matn). Uni shablon (.ott) sifatida saqlang. Menejerlar File, New, Templates orqali ochadi va mijozga PDF yuboradi. PDF kompyuterlar o‘rtasidagi maket farqlarining ko‘pini olib tashlaydi.

### 2. Calc’da lidlar jadvali

Oddiy tuzilma: sana, ism, telefon, manba, status, keyingi qo‘ng‘iroq sanasi, izoh. Status uchun ochiladigan ro‘yxat (Data, Validity) va keyingi qo‘ng‘iroq sanasi yo‘q lidlarni bo‘yaydigan shartli format qo‘shing. Status ma’nolari uchun [lid nima](/blog/lid-nima/) maqolasiga qarang.

### 3. Oylik hisobot PDF ko‘rinishida

Raqamlar uchun Calc varag‘i, xulosa uchun Impress’da uchta slayd, ikkalasini PDF’ga eksport qilib yuboring. Oluvchiga LibreOffice umuman kerak emas.

## Level Marketing tajribasi: mijoz haqiqatan ochadigan fayllar

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 25 dan ortiq mutaxassis va 200 dan ortiq loyiha bilan. Oylik hisobotimiz mijoz ofisida shaxsan taqdim etiladi. Siz ham mijozga boradigan fayllar istalgan kompyuterda ochilishi va toza chop etilishiga ishonch hosil qiling.

Buni o‘z fayllaringiz uchun qoidaga aylantiring: kompaniyadan chiqadigan hamma narsa (narx taklifi, hisobot, shartnoma loyihasi) PDF bo‘lib ketsin. Tahrirlanadigan fayllarni (.docx, .xlsx, .odt, .ods) jamoa ichida saqlang. Shunda "jo‘natuvchi qaysi dasturda yozgan" degan savol mijoz uchun ahamiyatini yo‘qotadi.

Ikkinchi qoida — biz ishlaydigan 6 bosqichli jarayondan (brif, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot): reja va fakt raqamlarini bitta jadvalga qo‘ying, shunda egasi farqni bir qarashda ko‘radi. Calc’da bu uch ustun: reja, fakt, formula bilan farq.

Uchinchisi — lidga tez javob bering. Biz lidga 30 daqiqa ichida javob beramiz, o‘z CRM’imizda esa qo‘ng‘iroqsiz qolgan lidlar haqida jamoaga eslatadigan AI yordamchi bor. Bepul jadval buni "keyingi qo‘ng‘iroq sanasi" ustuni va ajratib ko‘rsatish qoidasi bilan taqlid qila oladi, bu hech narsa turmaydi.

Savdodagi lidlar jadvali va hisobot shabloni zaif joy bo‘lsa, bizga yozing. Bepul audit so‘rovi [/ariza/](/ariza/) sahifasida. Ulgurji biznes uchun elektr asboblari ulgurjichisi lid oqimini qanday qurganini ko‘ring: [TEH keysi: elektr asboblari ulgurjichisi onlayn savdoga chiqdi — $0,51 dan 18 661 ta murojaat](/blog/keys-teh-elektr-asboblar/).

## AI va LibreOffice: nima tasdiqlangan

Rasmiy sayt "no forced AI" deb yozadi va ichki AI yordamchini tasvirlamaydi. Undan tashqari narsalarni, masalan uchinchi tomon qo‘shimchalarini, matningizni kim olishini tekshirib ishlatish kerak.

Amaliy yo‘l — paket yonidagi tashqi yordamchi (ChatGPT, Claude, Gemini). Jadval diapazonini shaxsiy ma’lumotlarsiz chatga nusxalang, formula so‘rang, qaytarib qo‘ying. Calc uchun ishlaydigan prompt:

> "A ustunda sanalar, B ustunda manba (Instagram, Telegram, qo‘ng‘iroq), C ustunda status. Joriy oy uchun har bir manba bo‘yicha statusi ‘sotildi’ bo‘lgan lidlarni sanaydigan Calc formulasini yoz. Har bir funksiyani tushuntir."

Telefon raqamlari, pasport ma’lumotlari va nomi aytilgan mijozlarning shartnoma summalarini hech qachon qo‘ymang. Qoidalar [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/) maqolasida. Jadval promptlari uchun [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) ham bor.

## LibreOffice, Microsoft 365 va Google Docs taqqoslash

"Qaysi yaxshi" deb emas, mezonlar bo‘yicha solishtiring. Narxlar o‘zgaradi, shuning uchun bu yerda faqat tuzilma berilgan.

| Mezon | LibreOffice | Microsoft 365 | Google Docs |
|---|---|---|---|
| Litsenziya | Bepul, MPL 2.0 manba kodi | Pullik obuna | Shaxsiy akkaunt bepul; Workspace’da pullik |
| Oflayn ishlash | Ha, o‘rnatilgan dastur | Ha (desktop ilovalar) | Cheklangan, sozlash kerak |
| Real vaqtda birgalikda tahrir | Ichki bulut yo‘q | Ha | Ha |
| Rasmiy yordam | Jamoa; korxona uchun hamkorlar | Ishlab chiqaruvchi | Ishlab chiqaruvchi |
| Ma’lumotlar joyi | Sizning kompyuteringiz | Ishlab chiqaruvchi buluti | Ishlab chiqaruvchi buluti |
| Ichki AI | Tasvirlanmagan | Copilot (alohida tarif) | Gemini (tarifga bog‘liq) |

Pullik variantlar haqida batafsil: [Microsoft 365 nima: biznes tariflari, bepul veb va Copilot](/blog/microsoft-365-biznes-uchun/) va [Google Docs nima: taklif shabloni, PDF, ulashish xatolari](/blog/google-docs-biznes-uchun/).

## Xarajat misoli: 8 ish o‘rni (shartli misol)

Shartli misol: sakkiz ofis xodimi, obuna narxi oyiga bir kishiga 12 dollar. Bu yiliga 8 × 12 × 12 = 1 152 dollar. Olti kishini LibreOffice’ga o‘tkazsak, ikkita pullik o‘rin qoladi: 2 × 12 × 12 = 288 dollar. Tejash yiliga 864 dollar. Raqamlar formulani ko‘rsatish uchun o‘ylab topilgan; haqiqiy joriy narxni ishlab chiqaruvchining sahifasidan oling.

Yashirin xarajatni ham ayiring: ko‘chish egasining bir kunini olsa va har bir xodim maket tuzatishga bir marta 30 daqiqa sarflasa, bu soatlarni o‘z soatbay narxingizda hisoblang.

## Sinov ro‘yxati: qaror oldidan 5 ta fayl

- Eng muhim beshta faylni oling: shartnoma, narx ro‘yxati, asosiy hisobot, lidlar jadvali, bitta taqdimot.
- Har birini LibreOffice’da oching, so‘ng .docx yoki .xlsx qilib saqlang va eski dasturda qayta oching.
- Sahifalar sonini, shriftlarni, formulalarni va rasmlarni solishtiring.
- O‘zgarganini uch ustunli jadvalga yozing: fayl, muammo, yechim.
- Qaror qiling: hammani ko‘chirish, jamoaning bir qismini ko‘chirish yoki qolish.

## Kimga mos

LibreOffice asosan xat, jadval va narx ro‘yxati yozadigan, VBA makroslariga bog‘liq bo‘lmagan va dasturni o‘rnatib yangilay oladigan bitta odami bor kompaniyaga mos. Kun bo‘yi bitta faylni real vaqtda birga tahrir qiladigan jamoaga mos emas: unga bulutli paket yaxshiroq.

## Savol-javob

### LibreOffice biznes uchun bepulmi?

Rasmiy sahifalarda litsenziya to‘lovi va alohida biznes tarifi ko‘rsatilmagan, manba kodi Mozilla Public License 2.0 ostida. O‘z huquqiy holatingiz uchun litsenziya matnini o‘qing, hamkorlik shartnomasi bo‘lsa yuristga ko‘rsating.

### LibreOffice yuklab olish xavfsizmi?

Ha, agar libreoffice.org’dan olingan bo‘lsa. Messenjerdagi va fayl saytlaridagi o‘rnatuvchilardan saqlaning.

### LibreOffice .docx va .xlsx ochadimi?

Ikkalasini ochadi va saqlaydi. Murakkab maket va makroslar yuqoridagi jadvaldagidek sinovni talab qiladi.

### LibreOffice’da o‘zbek tili bormi?

Yozilgan paytda rasmiy yuklab olish katalogida o‘zbekcha yordam paketi ko‘rinmaydi, ruscha bor. O‘z versiyangizdagi til sozlamalarini tekshiring.

## Xulosa

Bepul degani ishsiz degani emas: tejash besh fayllik sinovdan va o‘rnatish uchun aniq mas’uldan keyin keladi. Savdo fayllaringiz va hisobotingizga ikkinchi nigoh kerak bo‘lsa, Level Marketing’dan bepul auditni so‘rang.

## Shu mavzuda yana

- [Microsoft 365 nima: biznes tariflari, bepul veb va Copilot](/blog/microsoft-365-biznes-uchun/)
- [Google Docs nima: taklif shabloni, PDF, ulashish xatolari](/blog/google-docs-biznes-uchun/)
- [Word hujjat uchun neyroset: 8 prompt va tekshiruv ro‘yxati](/blog/word-hujjat-uchun-neyroset/)
