---
title: Microsoft Copilot Excel: tarif, til va 3 ta biznes vazifa
description: Microsoft Copilot Excel’da qaysi tarifda ishlaydi, o‘zbekcha so‘rovlar qanday, savdo tahlili va formulalar namunasi hamda xatolarni tekshirish ro‘yxati.
date: 2026-12-11
slug: excel-copilot-biznes-uchun
type: article
tags: Copilot, Excel, Microsoft 365, AI, biznes tahlili
key: excel-copilot-biznes-uchun
rubric: biznes
---

Microsoft Copilot Excel — bu Excel ichiga o‘rnatilgan AI yordamchi: jadvalingizga qarab savolga javob beradi, formula yozadi, diagramma chizadi. 2026-yil dekabr holatiga Microsoft ma’lumotiga ko‘ra u Microsoft 365 Personal yoki Family (AI credits bilan), Microsoft 365 Premium yoki tijorat Copilot obunasida ishlaydi. Alohida dastur yuklab olinmaydi.

## Microsoft Copilot Excel qaysi tarifda ishlaydi

Copilot — alohida “Excel dasturi” emas, mavjud Excel ichidagi tugma. Microsoft’ning rasmiy [Copilot in Excel savol-javob sahifasi](https://support.microsoft.com/en-us/excel/frequently-asked-questions-about-copilot-in-excel)da quyidagi obunalar sanalgan:

| Obuna | Copilot Excel’da |
|---|---|
| Microsoft 365 Personal / Family + AI credits | ishlaydi |
| Microsoft 365 Premium | ishlaydi, model almashtirgich ham bor |
| Tijorat Microsoft 365 Copilot | ishlaydi, model almashtirgich ham bor |
| Copilot Chat’ga mos Microsoft 365 / Office 365 biznes tarifi | Microsoft sahifasiga ko‘ra mumkin, tashkilot sozlamasiga bog‘liq |

Narxlar mamlakat va valyutaga qarab o‘zgaradi, shuning uchun raqam yozmaymiz: joriy narxni microsoft.com’dagi o‘z hududingiz sahifasida ko‘ring. Muhim ogohlantirish: O‘zbekistondan Microsoft 365 sotib olish va to‘lash imkoniyati aniq emas. Bu masalada Microsoft sahifasidan va to‘lov usulingizdan o‘zingiz tekshiring, “albatta ishlaydi” deb va’da bermaymiz.

Platformalar bo‘yicha: Windows va Mac’dagi Excel hamda veb-versiyada tahrirlash, reja va chat rejimlari bor; iPhone va Android’da asosan chat rejimi. Copilot formulalarni o‘zgartirishi uchun Excel’da hisoblash parametri “Automatic” bo‘lishi kerak.

## Microsoft Copilot Excel online va bepul yuklab olish haqida

Savol ko‘p beriladi: “microsoft copilot for excel download” yoki “free download”. Haqiqat oddiy: yuklab olinadigan alohida fayl yo‘q. Copilot Excel’ning veb-versiyasida (Excel Online) ham, kompyuter dastur ichida ham lentadagi tugma sifatida paydo bo‘ladi, agar obunangiz uni o‘z ichiga olsa.

Shuning uchun internetdagi “Copilot Excel bepul yuklab olish” deb va’da qiladigan fayllardan ehtiyot bo‘ling: bu odatda zararli dastur yoki qalbaki o‘rnatuvchi. Rasmiy yo‘l — Microsoft hisobi va obuna.

Fayl talablari: zamonaviy format (.xlsx, .xlsm, .xlsb). “Strict Open XML” formati qo‘llab-quvvatlanmaydi. Ilgari Copilot faqat OneDrive yoki SharePoint’dagi, AutoSave yoqilgan fayllar bilan ishlardi; yangi versiyalarda bu o‘zgargan bo‘lishi mumkin, shuning uchun o‘zingizda sinab ko‘ring.

## Microsoft Copilot Excel AI o‘zbek tilida ishlaydimi

Microsoft aytadi: Copilot ko‘p tilni tushunadi, lekin asosan ingliz manbalarida o‘rgatilgan, shu bois inglizcha bo‘lmagan so‘rov va ma’lumotlarda sifat pastroq bo‘lishi mumkin. O‘zbek tili Microsoft’ning rasmiy qo‘llab-quvvatlanadigan tillar ro‘yxatida bor-yo‘qligini o‘sha ro‘yxatdan tekshiring; biz bu haqda aniq gap aytmaymiz.

Amaliy yo‘l: so‘rovni ruscha yoki inglizcha yozing, ustun nomlarini esa lotin harflarida, qisqa va aniq qoldiring (“Sana”, “Menejer”, “Summa”). Natijani doim o‘zingiz tekshirasiz.

## Birinchi shart: ma’lumot jadval ko‘rinishida bo‘lsin

Copilot sahifadagi tartibsiz katakchalarni emas, aniq tuzilmani yaxshi o‘qiydi. Qoida:

- birinchi qatorda sarlavhalar, har ustun bitta turdagi qiymat;
- birlashtirilgan (merge) kataklar va bo‘sh qator-ustunlar yo‘q;
- Excel’da Ctrl+T bilan ma’lumotni “Table” qilib oling;
- sanalar sana formatida, summalar son formatida (matn emas).

Microsoft sahifasida jadval talabi alohida yozilmagan, lekin amalda ma’lumot qancha toza bo‘lsa, javob shuncha to‘g‘ri chiqadi. Buni o‘z faylingizda sinab ko‘ring.

## 1-vazifa: savdo tahlili (shartli misol)

Egasi uchun eng foydali ish: “bu oy nima bo‘ldi” degan savolga 2 daqiqada javob olish. Faraz qiling, jadvalda 600 ta sotuv bor: Sana, Menejer, Mahsulot, Summa.

So‘rov namunasi:

> Bu jadvalda menejerlar bo‘yicha oylik umumiy summani, o‘rtacha chekni va oldingi oyga nisbatan o‘zgarishni ko‘rsat. Eng yomon 3 ta mahsulotni alohida ayt.

Shartli misol natijasi: Menejer A — 148 mln so‘m (o‘tgan oy 120 mln), Menejer B — 96 mln (110 mln). Copilot ikki narsani beradi: sarlavhali jadval va 2–3 gap xulosa. Siz esa baribir bir tekshiruv qilasiz: umumiy summani oddiy `=SUM()` bilan solishtiring. Agar farq bo‘lsa, Copilot qatorlarning bir qismini o‘tkazib yuborgan.

Qo‘shimcha savollar: “Qaysi kunlarda sotuv keskin tushgan?”, “Takroriy qatorlar bormi?”. Ko‘proq tayyor so‘rovlar uchun [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) maqolamizga qarang, bu yerda ularni takrorlamaymiz.

## 2-vazifa: tavsif bo‘yicha formula yozish

Buxgalter yoki sotuv bo‘limi rahbari uchun qulay. VLOOKUP yoki IF ichma-ich yozish o‘rniga gapirasiz:

> E ustunida summa, B ustunida menejer. Menejer “Aziza” bo‘lgan va summa 5 mln so‘mdan katta bo‘lgan qatorlar yig‘indisini topadigan formula yoz va tushuntir.

Copilot odatda `=SUMIFS(E:E; B:B; "Aziza"; E:E; ">5000000")` ko‘rinishidagi formulani beradi va uni yangi ustunga qo‘yishni taklif qiladi. Diqqat: ba’zi kompyuterlarda formulada argumentlar ajratgichi vergul emas, nuqtali vergul bo‘ladi (hududiy sozlamaga qarab). Formulani qo‘ygach, 2–3 qatorda qo‘lda tekshiring.

Nega bu qimmatli? Formulani tushuntirib berishi uchun. Xodim unutgan eski jadvalni ochasiz, “bu formula nima qiladi” deb so‘raysiz. Faqat javobni so‘zma-so‘z ishonmay, bitta test qatori bilan solishtiring.

## 3-vazifa: diagramma va tez vizualizatsiya

> Oylar bo‘yicha savdo summasini ustunli diagramma qilib ber, eng yuqori oyni ajrat.

Copilot diagramma yoki Pivot jadval qo‘shadi. Taqdimot uchun tayyor ko‘rinish chiqmasligi mumkin: o‘qlar nomi, rang, tartibni o‘zingiz to‘g‘rilaysiz. Diagramma ostidagi sana oralig‘i to‘liqmi, tekshiring: Copilot ba’zan oxirgi qatorlarni olmay qoladi.

## Level Marketing tajribasi: raqamlar bilan ishlaganda AI’ga qanday qarash kerak

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida boshqarilgan 700 000 dollardan ko‘p byudjet. Reklama hisobotini har oy mijoz ofisida shaxsan taqdim etamiz, shuning uchun jadvaldagi har bir raqam uchun javob berishga odatlanganmiz.

Shundan olgan qoidamiz: AI jadvalni tez o‘qiydi, lekin ma’no berish odamning ishi. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi nishaga qarab keskin farq qiladi (bu reklama raqamlari, sotuv emas):

| Nisha | O‘rtacha lid narxi |
|---|---|
| Klinika va tibbiyot | $0,49 |
| Elektronika va asbob-uskuna do‘konlari | $0,39 |
| Ta’lim | $1,59 |
| Mebel va interer | $4,39 |

Agar siz Copilot’ga “o‘rtacha lid narxi” hisoblatsangiz va u barcha nishalarni bitta o‘rtachaga aralashtirib yuborsa, natija ma’nosiz bo‘ladi. Shu sabab yuqoridagi raqamlar nisha bo‘yicha berilgan, Toshkent va viloyatlarni esa alohida ko‘ramiz (masalan, ta’lim: Toshkentda $1,27, viloyatlarda $2,13). AI’ga ham shuni so‘rang: “guruhlab ko‘rsat”.

Ikkinchi qoida: xulosa chiqarish va qaror qabul qilishni AI’ga topshirmang, faqat hisoblash va tuzatish uchun ishlating. O‘z CRM’imizda ham AI yordamchi bor: u sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi, lekin qaror baribir jamoada. Jadvallaringiz va reklama hisobotingizni birga ko‘rib chiqishni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Agent mode va model almashtirgich

“Microsoft Copilot Excel agent mode” — keng qidiriladigan so‘z. Microsoft’ning Excel sahifasida bunday nomdagi rejim bo‘yicha aniq tavsif topa olmadik; sahifada tahrirlash (Edit), reja (Plan) va chat rejimlari ko‘rsatilgan. “Agent” rejimining mavjudligi va nomi hisobingizga qarab o‘zgarishi mumkin, shuning uchun Excel’dagi Copilot panelini o‘zingiz ochib ko‘ring. Model almashtirgich faqat tijorat Copilot yoki Microsoft 365 Premium’da bor, korxona hisoblarida Claude modelidan foydalanish uchun administrator Anthropic’ni subprotsessor sifatida yoqishi kerak.

## Copilot bilan Excel’da 7 ta xato (tekshiruv ro‘yxati)

| Xato | Qanday tekshirish |
|---|---|
| Matn ko‘rinishidagi sonlar | Ustun formatini “Number” qiling, qayta so‘rang |
| Birlashtirilgan kataklar | Ularni ajrating, sarlavhani bitta qatorga keltiring |
| Qatorlarning bir qismi hisobga olinmagan | Umumiy summani `=SUM()` bilan solishtiring |
| Noto‘g‘ri sana oralig‘i | Diagramma ostidagi birinchi va oxirgi sanani ko‘ring |
| Maxfiy ma’lumot | Mijoz telefon va maoshlarni jadvaldan olib tashlang yoki tarif shartlarini o‘qing |
| Formula bir ustunda to‘g‘ri, boshqasida xato | 3 ta tasodifiy qatorni qo‘lda hisoblang |
| Copilot “taxmin” qilgan | “Faqat jadvaldagi ma’lumotdan foydalan, taxmin qilma” deb yozing |

Maxfiylik haqida: tijorat Copilot’da ma’lumot tashkilot himoyasida qoladi, deb yozilgan, lekin shaxsiy obunadagi shartlar boshqa bo‘lishi mumkin. Mijozlar ro‘yxati va maoshlarni kiritishdan oldin tarif shartlarini o‘qing. Umumiy qoidalar uchun [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/) maqolasini ko‘ring.

## Copilot bepulmi va Reddit’dagi “ishlamayapti” shikoyatlari

Bepul Excel’da Copilot tugmasi ko‘rinsa ham, funksiya to‘liq ishlashi uchun yuqoridagi obunalardan biri kerak. Reddit va forumlardagi “Copilot Excel’da ishlamayapti” shikoyatlarining aksariyati uch sababga bog‘liq: obuna mos kelmaydi, fayl eski formatda, hisoblash qo‘lda rejimda. Microsoft sahifalari ham o‘zgarib turadi: eski maqolalar “Copilot Pro” kabi nomlarni eslatadi, hozir esa tariflar qayta tuzilgan. Doim eng yangi rasmiy sahifaga qarang.

## Kimga kerak, kimga kerak emas

- **Kerak:** Microsoft 365 allaqachon to‘langan, jadvallar katta, xodimlar formula bilmaydi.
- **Kerak emas:** faqat Google Sheets ishlatasiz (u yerda boshqa vositalar bor); ma’lumotlar maxfiy va tarif shartlari aniq emas; Excel’da kuniga 10 daqiqa ishlaysiz.
- **Alternativa:** ChatGPT yoki Claude’ga jadvalni (maxfiy qismlarsiz) yuklab, xuddi shu so‘rovlarni berish; taqqoslash uchun [AI vositalari taqqoslash](/blog/ai-vositalari-taqqoslash/) maqolasini ko‘ring. Barcha Microsoft Copilot imkoniyatlari: [Microsoft Copilot biznes uchun: Word, Excel, Outlook va Teams](/blog/copilot-dan-foydalanish/).

## Savol-javob

### Copilot Excel’da bepulmi?

To‘liq ishlashi uchun Microsoft 365 Personal/Family (AI credits bilan), Premium yoki tijorat Copilot obunasi kerak. Joriy shartlarni Microsoft sahifasida tekshiring.

### Copilot o‘zbekcha so‘rovni tushunadimi?

Microsoft ko‘p tilni qo‘llab-quvvatlashini aytadi, lekin asosan inglizcha o‘rgatilgan. O‘zbekchada sinab ko‘ring; ishonchsiz bo‘lsa, so‘rovni ruscha yoki inglizcha yozing.

### Excel faylim kompyuterda bo‘lsa ishlaydimi?

Yangi versiyalarda saqlash joyi talabi o‘zgargan bo‘lishi mumkin. Avvalgi qoida bo‘yicha OneDrive/SharePoint’dagi fayl kerak edi; o‘z hisobingizda sinab ko‘ring.

### Copilot’ga kassa hisobotini bersam xavfsizmi?

Tarifingizdagi ma’lumot siyosatini o‘qing. Shaxsiy ma’lumotlarni (telefon, passport, maosh) jadvaldan olib tashlab bering.

## Xulosa

Copilot Excel’ni almashtirmaydi, lekin “formula qanday yoziladi” va “bu oy nima bo‘ldi” kabi ishlarni tezlashtiradi. Tartib: toza jadval, aniq so‘rov, natijani `SUM` bilan tekshirish. Reklama va sotuv raqamlaringizni birga tahlil qilishni xohlasangiz, Level Marketing bepul auditini so‘rang.

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Microsoft Copilot biznes uchun: Word, Excel, Outlook va Teams](/blog/copilot-dan-foydalanish/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
