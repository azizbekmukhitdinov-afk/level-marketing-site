---
title: Notepad++ nima: bepul muharrir, yuklab olish va lidlar jadvali
description: Notepad++ — Windows uchun bepul matn muharriri: Mac va online versiyasi bormi, faqat rasmiy saytdan yuklash va CSV lidlarni 5 daqiqada tozalash qadamlari.
date: 2026-12-13
slug: notepad-plus-plus-biznes-uchun
type: article
tags: Notepad++, matn muharriri, CSV, lidlar, Windows
key: notepad-plus-plus-biznes-uchun
rubric: biznes
---

Notepad++ — Windows uchun bepul matn va kod muharriri (notepad-plus-plus.org), standart Notepad’ning kuchliroq o‘rnini bosadi. Rasmiy saytda Mac yoki online versiyasi ko‘rsatilmagan. Dasturchi bo‘lmagan egasi uchun u lidlar ro‘yxati (CSV)ni tozalash, ko‘p qatorda almashtirish va kodlash xatosini tuzatish uchun kerak.

## Notepad++ nima va kim yaratgan

Notepad++ — GNU GPL litsenziyali bepul muharrir, u Scintilla tahrirlash komponentiga asoslangan. Rasmiy sahifada u “source code editor va Notepad o‘rnini bosuvchi” deb tavsiflangan, ishlash muhiti esa MS Windows. 2026-yil dekabr holatiga saytda joriy versiya sifatida 8.9.9.1 ko‘rsatilgan.

U matn bilan ishlaydi, jadval dasturi emas: rasm, shrift va formatlash yo‘q, shuning uchun ortiqcha “axlat” qo‘shmaydi. Aynan shu sababli CSV, ro‘yxat, sayt manzillari va log fayllari bilan ishlashda qulay.

## Notepad++ yuklab olish: faqat rasmiy saytdan

Notepad++ yuklab olish uchun yagona ishonchli manba — notepad-plus-plus.org. Boshqa saytlardagi “Notepad++ skachat” o‘rnatuvchilari soxta bo‘lishi mumkin, chunki mashhur bepul dasturlar zararli fayllarni yoyuvchilar uchun odatiy niqob.

Rasmiy saytda e’lon qilingan holat ham bor: 2026-yil 2-fevralda muallif hisobot e’lon qildi, unga ko‘ra 2025-yil iyundan dekabrgacha dasturning avvalgi hosting provayderidagi server buzilgan va tanlangan foydalanuvchilarning yangilanish trafigi zararli manifestlarga yo‘naltirilgan. Muallifning yozishicha, kamchilik dastur kodida emas, hosting infratuzilmasida bo‘lgan. Yangilash dasturi 2025-yil 1-dekabrda buzilgan serverdan ko‘chirilgan, 8.8.9 versiyasida yangilanishni sertifikat va imzo bilan tekshirish qo‘shilgan. Muallif so‘nggi versiyani rasmiy saytdan o‘zingiz qo‘lda yuklab o‘rnatishni tavsiya qiladi. Tafsilot va sanalar: notepad-plus-plus.org/news sahifasidagi “Notepad++ Hijacked by State-Sponsored Hackers” va “Important Clarification: Notepad++ Security Incident” maqolalari.

Amaliy xulosa: o‘rnatishdan oldin saytdagi eng so‘nggi versiyani yuklang va eskirgan nusxani yangilab qo‘ying. Korxona IT bo‘limi uchun muallif yangilash dasturisiz MSI o‘rnatishni (NOUPDATER=1 bayrog‘i) ko‘rsatgan.

## Notepad++ Mac va online: halol javob

“Notepad++ mac” va “notepad++ online” deb qidirganlarga javob: rasmiy saytda macOS yoki brauzer versiyasi haqida ma’lumot yo‘q. “Online” deb chiqadigan saytlar rasmiy mahsulot emas; ularga lidlar, narx ro‘yxati yoki mijoz telefonlarini yuklamang.

Xavfsiz muqobillar: Mac’da tizimning o‘z muharriri (TextEdit oddiy matn rejimida) yoki bepul VS Code, brauzerda esa vscode.dev. Ular haqida: [VS Code nima: bepul muharrir, vscode.dev va Copilot narxi](/blog/vs-code-biznes-uchun/). Faqat jadval bilan ishlasangiz, [LibreOffice nima: bepul ofis paketi, cheklovlar va tekshiruv](/blog/libreoffice-biznes-uchun/) yoki Google Sheets mos.

## Notepad++ rus tilida va o‘zbekcha

Notepad++ interfeysi ko‘p tilda; til Settings → Preferences → General bo‘limida tanlanadi. Rus tilidagi interfeysni ham shu yerdan qo‘yish mumkin. O‘zbek lotin va kirill matnlarini ochish uchun faylning kodlashi muhim, bu haqida pastda yozilgan.

## Notepad++ AI: bormi

Rasmiy sahifadagi tavsifda Notepad++ ichida sun’iy intellekt funksiyalari ko‘rsatilmagan. Uni jadval emas, matn qurolidek ko‘ring. Murakkab ish kerak bo‘lsa (masalan, ro‘yxatni toifalash), tashqi yordamchi (ChatGPT, Claude yoki Gemini) bilan ishlang, lekin telefon raqamlari kabi shaxsiy ma’lumotni tashqi xizmatga yuklamang: avval ismlar va raqamlarni olib tashlang yoki o‘zgartiring.

## Dasturchi bo‘lmagan uchun 4 ta amaliy ish

1. **Lidlar CSV’ini tozalash.** Reklama kabinetidan yoki CRM’dan chiqarilgan fayldagi bo‘sh joylar, qavslar va chiziqlar.
2. **100 qatorda almashtirish.** Bir xil so‘zni yoki formatni bir amalda tuzatish.
3. **Ikki narx-navoni solishtirish.** Eski va yangi ro‘yxat orasidagi farq.
4. **Eksport kodlashini tuzatish.** “Krakozyabra” bo‘lib ochilgan fayl.

Quyida har biri bo‘yicha qadamlar.

## Qadamma-qadam: lidlar CSV’ini 5 daqiqada tozalash

Shartli misol: faylda telefon raqamlari “+998 90 123-45-67”, “(90) 1234567” va “90 123 45 67” ko‘rinishida yozilgan.

1. Faylni **File → Open** orqali oching. Asl nusxani saqlab qo‘yib, ishni nusxada bajaring.
2. **Ctrl+H** (Replace) oching, **Search Mode** da **Regular expression** ni tanlang.
3. “Find what” maydoniga `[^0-9,;]` yozing, “Replace with” bo‘sh qolsin: bu belgi raqamlar va ajratuvchilardan boshqa hamma narsani olib tashlaydi. Diqqat: ismlar ustuni ham zarar ko‘rmasligi uchun avval faqat telefon qatorlarini belgilab, “In selection” bilan ishlang yoki ustunni alohida faylga ko‘chiring.
4. **Edit → Line Operations → Remove Duplicate Lines** orqali bir xil qatorlarni olib tashlang. Dublikatlar CRM’da qanday muammo tug‘dirishi: [CRM’da dubllar: bitta mijoz ikki marta ariza qoldirsa](/blog/crmda-dubllar/).
5. Bo‘sh qatorlarni olib tashlang: **Edit → Line Operations → Remove Empty Lines**.
6. Faylni UTF-8 bilan saqlang (pastdagi bo‘limga qarang).

Ko‘p qatorli vazifalar uchun Replace oynasida “Extended” rejim ham bor: `\t` tabulyatsiyani, `\r\n` qator oxirini bildiradi.

## Kodlash tuzatish: nega fayl “krakozyabra” bo‘lib ochiladi

Excel’dan oddiy “CSV” saqlanganda, Windows’ning mintaqaviy sozlamasiga qarab fayl eski kodlashda (masalan, Windows-1251) yoki nuqtali vergul bilan chiqishi mumkin. Boshqa dasturda ochilganda harflar buziladi. Notepad++’da **Encoding** menyusidan faylning asl kodlashini tanlang (matn to‘g‘ri chiqquncha), so‘ng **Convert to UTF-8** ni bosing va saqlang. Excel’da esa saqlash vaqtida “CSV UTF-8” variantini tanlash ko‘p muammoni oldindan yo‘qotadi.

## Shartli misol: 300 ta lid va 12 daqiqa

Shartli misol (haqiqiy hisob emas): kabinetdan 300 ta ariza yuklandi. Qo‘lda tuzatish 300 qator × 20 soniya ≈ 100 daqiqa. Notepad++’da regex bilan bitta almashtirish va dublikatlarni olib tashlash taxminan 10–12 daqiqa. Tejalgan ~90 daqiqa soatiga 40 000 so‘m deb hisoblasangiz, 60 000 so‘m. Lidning o‘zi qimmatroq: bitta yo‘qotilgan ariza ko‘p narsaga tushadi, tozalangan ro‘yxat esa qo‘ng‘iroq qiluvchiga raqamni xatosiz beradi.

## Level Marketing tajribasi: ro‘yxat tozalash lidga javob tezligini saqlaydi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri 200 dan ortiq loyihada ishlaymiz va 30 dan ortiq brend bilan hamkorlikdamiz. Reklama arizasiga 30 daqiqa ichida javob berish bizning qoidamiz. Aynan shu tez javob telefon raqami yoki ismi buzilgan qatorda uziladi: noto‘g‘ri yozilgan raqamga qo‘ng‘iroq qilib bo‘lmaydi.

Bundan chiqadigan qoida: arizalar fayli kelgan zahoti uni tekshiring, kechiktirmang. Quyidagi jadval minimal tekshiruv ro‘yxati:

| Tekshiruv | Qanday | Natija |
|---|---|---|
| Telefon formati | Faqat raqamlar, 998 bilan | Qo‘ng‘iroq qilsa bo‘ladi |
| Dublikatlar | Remove Duplicate Lines | Mijozga ikki marta qo‘ng‘iroq yo‘q |
| Kodlash | UTF-8 | Ismlar buzilmaydi |
| Asl nusxa | Alohida papkada | Xato bo‘lsa qaytarish mumkin |

Bizning CRM’imizda AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi, lekin bu tizim toza kiritilgan raqamga tayanadi. O‘z jarayoningizda bir xil qoidani qo‘llang: avval tozalang, keyin qo‘ng‘iroq qiluvchiga yuboring. Lidlar haqida batafsil: [Lid nima: turlari, lid narxi va 100 ta liddan sotuv hisobi](/blog/lid-nima/).

Yana bir amaliy qoida: qo‘ng‘iroq qiluvchiga ro‘yxatni “xomligicha” bermang, avval ustunlarni belgilab qo‘ying: ism, telefon, ariza vaqti, qaysi reklamadan kelgani. Ariza vaqti va manbasi bo‘lmasa, kim birinchi navbatda qo‘ng‘iroq qilinishi kerakligini aniqlab bo‘lmaydi, javob tezligini esa faqat vaqt bilan o‘lchash mumkin. Fayl tayyor bo‘lgach, uni jamoaga uzating va kim qaysi qatorni olganini belgilang, shunda bir mijozga ikki kishi qo‘ng‘iroq qilmaydi.

Reklama kabinetlarida lid narxi nishaga qarab farq qiladi, lekin har qanday nishada yo‘qotilgan ariza uchun to‘langan pul qaytmaydi. Shuning uchun tozalash 10 daqiqalik ish bo‘lsa-da, uni “keyinroq”ga qoldirmang.

Arizalaringiz qanday ishlayotganini ko‘rishni xohlasangiz, bepul audit uchun [ariza qoldiring](/ariza/).

## Ikki narx-navoni solishtirish

Compare plagini kerak: **Plugins → Plugins Admin** orqali o‘rnatiladi. Ikki faylni ochib, plaginni ishga tushirsangiz, farqlar bo‘yalib ko‘rinadi. Plaginni faqat Plugins Admin ichidagi ro‘yxatdan o‘rnating, tashqi saytlardan emas. Narxlar sezilarli o‘zgargan bo‘lsa, jadvalda ham tekshiring: [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/).

## Foydali qisqa buyruqlar

Bu ro‘yxatni qog‘ozga ko‘chirib qo‘yish mumkin:

- **Ctrl+H** — almashtirish oynasi; **Ctrl+F** — qidirish.
- **Alt + sichqoncha bilan tanlash** — ustun bo‘yicha tanlash: faqat bitta ustunni o‘chirish yoki nusxalash mumkin.
- **Edit → Line Operations → Sort Lines Lexicographically Ascending** — qatorlarni alifbo tartibida saralash, dublikatlar yonma-yon turadi.
- **Ctrl+Z** — hamma o‘zgarishni qaytaradi, shuning uchun regex’ni avval kichik namunada sinab ko‘ring.
- **View → Show Symbol → Show All Characters** — ko‘rinmas bo‘shliq, tabulyatsiya va qator oxiri belgilarini ko‘rsatadi: “nega raqam ko‘rinishi to‘g‘ri-yu, qo‘ng‘iroq o‘tmaydi” savoliga javob ko‘pincha shu yerda.

Regular expression birinchi qarashda murakkab ko‘rinadi, lekin ish uchun 3 ta belgi yetadi: `[^0-9]` “raqam bo‘lmagan hamma narsa”, `^\s+` “qator boshidagi bo‘shliqlar”, `\s+$` “qator oxiridagi bo‘shliqlar”. Har safar avval nusxada sinab ko‘ring.

## Notepad++, VS Code va jadval dasturi: qaysi biri qachon

| Mezon | Notepad++ | VS Code | Excel / Sheets |
|---|---|---|---|
| Platforma | Faqat Windows | Windows, macOS, Linux | Turli |
| Asosiy ish | Matn, CSV, log | Matn va kod | Jadval va formula |
| Narx | Bepul | Bepul | Dastur tarifiga bog‘liq |
| Qachon | Tezkor tozalash | Mac yoki brauzer kerak | Hisob-kitob |

Formulalar va pivot kerak bo‘lsa, [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) maqolasiga qarang.

## Cheklovlar va ma’lumot xavfsizligi

- Faqat Windows: boshqa tizimda ishlamaydi.
- Mijoz raqamlari — shaxsiy ma’lumot: ro‘yxatni tarqatmang va tashqi “online” xizmatlarga yuklamang. Shaxsiy ma’lumotlar qoidalarini lex.uz’da yoki yuristingizdan tekshiring.
- Katta fayl (yuzlab megabayt) sekin ochiladi: katta jadvalni jadval dasturida yoki bo‘lib ishlang.
- Yangilashni faqat rasmiy saytdan qo‘lda amalga oshirishni odat qiling.

## Savol-javob

### Notepad++ bepulmi?

Ha, rasmiy sahifada u GNU GPL ostida bepul dastur deb ko‘rsatilgan.

### Notepad++ Mac uchun bormi?

Rasmiy saytda yo‘q. Mac uchun muqobil sifatida VS Code yoki tizimdagi TextEdit mos.

### Notepad++ online variantini ishlatsa bo‘ladimi?

Rasmiy online versiya ko‘rsatilmagan; “online” saytlarga maxfiy ma’lumot yuklamang.

### Notepad++’ni qayerdan yuklab olish xavfsiz?

Faqat notepad-plus-plus.org rasmiy saytidan.

## Xulosa: kimga kerak

Notepad++ Windows’da lidlar, narx ro‘yxatlari va eksport fayllarini tez tozalashi kerak bo‘lgan egasi yoki menejer uchun. Mac yoki brauzerda ishlasangiz, VS Code’ni ko‘ring. Arizalar tezligi va sifatini birga tekshirish uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [VS Code nima: bepul muharrir, vscode.dev va Copilot narxi](/blog/vs-code-biznes-uchun/)
- [CRM’da dubllar: bitta mijoz ikki marta ariza qoldirsa](/blog/crmda-dubllar/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
