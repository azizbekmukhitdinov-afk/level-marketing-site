---
title: Apify nima: narxi, Actor’lar va scraping qonuniymi (2026)
description: Apify nima va u biznesga nima beradi: 2026-yil dekabr narxlari, Apify Store, MCP, raqobatchilar narxini kuzatish bosqichlari va scraping’ning huquqiy chegaralari.
date: 2026-12-12
slug: apify-biznes-uchun
type: article
tags: Apify, scraping, avtomatlashtirish, raqobatchilar tahlili, ma’lumot yig‘ish
key: apify-biznes-uchun
rubric: biznes
---

Apify — ochiq veb-sahifalardan ma’lumotni avtomatik yig‘ish (scraping) va ishlarni avtomatlashtirish platformasi. Unda tayyor dasturlar — «Actor»lar — bor: siz havolalarni berasiz, u jadval qaytaradi. Bepul tarifda oyiga $5 hisobida foydalanish kiritilgan. Asosiy xavf texnikada emas, qoidalarda: platformalar shartlari va shaxsga doir ma’lumotlar.

## Apify nima va scraping oddiy so‘zlarda

Scraping — odam brauzerda qiladigan ishni (sahifani ochish, narxni ko‘chirish) dastur bir soatda yuzlab sahifa uchun bajarishi. Natija odatda jadval: mahsulot nomi, narx, sana.

Apify’da uchta narsani bilish kifoya:

- **Actor** — bitta vazifa uchun tayyor dastur (masalan, saytdagi narxlarni yig‘ish).
- **Apify Store** — Actor’lar katalogi: o‘zingiz kod yozmasdan tayyorini tanlaysiz.
- **Console** — Actor’ni ishga tushirish, jadvalga qo‘yish va natijani yuklab olish paneli.

Natijani CSV yoki Excel’ga yuklab olasiz, yoki API orqali Google Sheets, n8n, Make’ga uzatasiz.

## Apify narxi (2026-yil dekabr holatiga)

Rasmiy [narx sahifasi](https://apify.com/pricing) bo‘yicha:

| Tarif | Oyiga | Kiritilgan foydalanish | 1 CU narxi |
|---|---|---|---|
| Free | $0 | $5 | $0,20 |
| Starter | $19 (yillikda $17) | $19 | $0,20 |
| Scale | $199 (yillikda $179) | $199 | $0,16 |
| Business | $999 (yillikda $899) | $999 | $0,13 |

CU (compute unit) — Actor’ga ajratilgan xotira va ish vaqti ko‘paytmasi: 1 GB xotira 1 soat ishlasa, bu 1 CU. Bepul tarifda limit tugasa, keyingi oygacha kirish yopiladi; pullik tarifda ortiqcha foydalanish keyingi hisobga qo‘shiladi. Ba’zi Store Actor’lari boshqa — natija yoki hodisa bo‘yicha — narx qo‘yadi, shuning uchun Actor sahifasida narxni alohida o‘qing.

## Apify MCP va AI-agent

Sahifada ko‘rsatilishicha, MCP server barcha tariflarda, jumladan Free’da, mavjud. Bu degani, AI-yordamchi (masalan, Claude yoki ChatGPT’ni MCP orqali ulasangiz) Store’dagi Actor’ni o‘zi ishga tushirib, natijani o‘qiy oladi. Bu qulay, lekin nazoratni yo‘qotmang: qaysi Actor’ga qancha pul sarflanishini limit bilan cheklang, AI’ga maxfiy mijoz ma’lumotini bermang. Qoidalar: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).

## Scraping qonuniymi: 3 ta chegara

Qisqa javob: ochiq ma’lumotni yig‘ish o‘zi taqiqlangan emas, lekin uchta joyda xato qilish oson. Bu huquqiy maslahat emas; loyihangiz uchun yurist bilan maslahatlashing.

1. **Platforma shartlari.** Instagram va Facebook foydalanish shartlari ruxsatsiz avtomatik ma’lumot yig‘ishni cheklaydi — joriy matnni [Instagram foydalanish shartlari](https://help.instagram.com/581066165581870) sahifasida o‘qing. Shuning uchun «Instagram scraper» Actor’lari bilan boshqa odamlarning akkauntini yig‘ish — xavfli yo‘l: akkauntingiz bloklanishi mumkin. Platforma shartlari har saytda har xil — scraping qilmoqchi sayt qoidalarini o‘qing.
2. **Shaxsga doir ma’lumot.** Ism, telefon, manzil — shaxsga doir ma’lumot. O‘zbekistonda uni yig‘ish va qayta ishlash qonun bilan tartibga solingan: [lex.uz’dagi «Shaxsga doir ma’lumotlar to‘g‘risida»gi qonun](https://lex.uz/docs/4396419) (2026-yil dekabr holatiga). Ommaviy joyda turgani rozilik degani emas. Batafsil: [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/).
3. **Mualliflik huquqi.** Narx va fakt — bir narsa, matn, rasm va sharhlarni o‘z saytingizda qayta chop etish — boshqa narsa.

Amaliy qoida: kamroq yig‘ing, shaxsiy ma’lumotni umuman olmang va saytga ortiqcha yuk bermang (kam so‘rov, tun vaqti).

## 3 ta qonuniy va foydali ish

### 1. Raqobatchilar ochiq narxini haftalik kuzatish

Bosqichlar: (1) 10–30 ta raqobatchi mahsulot sahifasi havolasini jadvalga yig‘ing; (2) Store’dan umumiy veb-scraper Actor’ini tanlang; (3) kerakli maydonlarni (nomi, narxi) belgilang; (4) haftasiga bir marta jadval bo‘yicha ishga tushiring; (5) natijani Google Sheets’ga oling va o‘tgan hafta bilan solishtiring. Natijani qanday o‘qish: [Raqobatchilar tahlili: 1 kunda nimani bilib olish mumkin](/blog/raqobatchilar-tahlili/).

### 2. O‘z biznesingizning xarita sharhlarini yig‘ish

Xaritadagi o‘z filialingiz sharhlarini yuklab oling va AI’ga bering. Prompt namunasi: «Mana 120 ta sharh. 5 ta eng ko‘p takrorlanadigan shikoyatni sanab, har biriga bitta aniq tuzatish taklif qil. Shaxsiy ismlarni hisobotga yozma.» Natija: o‘zingiz hal qila oladigan muammolar ro‘yxati.

### 3. O‘z saytingizni SEO bo‘yicha tekshirish

Sayt sahifalarini aylanib chiqadigan Actor sarlavhalar, sahifa kodlari va buzilgan havolalarni jadvalga chiqaradi. Tekshiruv ro‘yxati: [Sayt SEO auditi: kichik biznes uchun bosqichma-bosqich chek-list](/blog/seo-audit-chek-list/).

## Level Marketing tajribasi: avval ko‘rsatkich, keyin yig‘ish

Biz taxminan 3 000 ta o‘z reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxini solishtirganmiz — video uzunligi va birinchi gaplar bo‘yicha qoidalarimiz shundan chiqqan. Bu ish ma’lumot yig‘ishning asosiy saboqini berdi: tartibsiz ma’lumot foyda bermaydi, taqqoslanadigan ko‘rsatkich beradi.

Shuning uchun scraping’dan oldin savolga javob bering: «bu jadval qaysi qarorni o‘zgartiradi?» Raqobatchi narxini yig‘asiz — demak qaror: narx, aksiya yoki taklif.

Biz 3 yildan beri ishlaymiz; 25+ mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma, 2026-yil noyabrgacha) turli sohada keskin farq qiladi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob do‘konlari | $0,39 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Mebel va interyer | $4,39 |

Amaliy xulosalar:

- Lid qimmat soha (mebel, interyer) uchun raqobatchi narxi va aksiyasini bilish reklama byudjetini to‘g‘ri qo‘yishga yordam beradi: noto‘g‘ri narxdagi taklifga har bir lid $4 dan tushadi.
- Do‘kon va ulgurji savdoda kuzatuvni haftalik qiling, kundalik emas: qaror haftada bir marta qabul qilinadi.
- Ulgurji B2B misoli: [TEH keysi: elektr asboblari ulgurjichisi onlayn savdoga chiqdi — $0,51 dan 18 661 ta murojaat](/blog/keys-teh-elektr-asboblar/).

Reklama va ma’lumotni bir qarorga bog‘lamoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Narx hisobi: shartli misol

Shartli misol (haqiqiy narx Actor sahifasida): 300 ta raqobatchi mahsulot sahifasi, haftasiga 1 marta. Oyiga ≈ 1 200 natija. Aytaylik, Actor 1 000 natijaga $2 olsa, oylik xarajat ≈ $2,4 — Free tarifdagi $5 ichida. Xuddi shu ishni qo‘lda qilsangiz, shartli hisobda haftasiga 3 soat, ya’ni oyiga 12 soat ketadi. Qaror: kichik hajm uchun to‘lov deyarli nol, asosiy xarajat — natijani o‘qish va qaror qabul qilish vaqti.

## Actor tanlash chek-listi va tayyor prompt

Store’da bir vazifaga o‘nlab Actor bor. Tanlashdan oldin beshta narsaga qarang:

| Savol | Nimani tekshirish |
|---|---|
| Narx modeli | Actor 1 000 natijaga yoki ishlagan vaqtga qancha oladi |
| Yangilanish | oxirgi yangilanish sanasi — sayt o‘zgarsa, eski Actor buziladi |
| Sharhlar | boshqa foydalanuvchilar nima yozgan |
| Maydonlar | kerakli ustunlar (narx, nom, mavjudligi) chiqadimi |
| Ma’lumot turi | shaxsga doir ma’lumot yig‘adimi — unda o‘tkazib yuboring |

Natijani jadvalga olgach, AI’ga shunday prompt bering: «Mana ikki hafta narxlari jadvali (A ustun — mahsulot, B — o‘tgan hafta, C — shu hafta). Narxi 5% dan ko‘p o‘zgargan mahsulotlarni chiqar va har biriga bitta tavsiya yoz: o‘z narximizni o‘zgartirish, aksiya yoki hech narsa qilmaslik.» Jadvalda faqat narx va mahsulot nomi bo‘lsin, shaxsiy ma’lumot bo‘lmasin.

## Nima qilmaslik kerak

- Telefon raqam va ismlarni yig‘ib, ruxsatsiz SMS yoki qo‘ng‘iroq qilish — spam; qonun va platforma qoidasini buzadi.
- Boshqa odamlar akkauntini ommaviy yig‘ish (Instagram obunachilar ro‘yxati va hokazo).
- Raqobatchi matn va rasmini o‘z saytingizga ko‘chirish.
- Login orqali yopilgan ma’lumotni kirib olish.

## Kimga kerak

- **Kerak:** internet-do‘kon va ulgurji kompaniya (narx kuzatuvi), bir nechta filiali bor biznes (sharhlar), sayti kattaroq kompaniya.
- **Shart emas:** bitta Instagram sahifasi bilan ishlaydigan kichik xizmat — qo‘lda kuzatish yetadi.
- Avtomatlashtirishni boshqa vositalar bilan boshlamoqchi bo‘lsangiz: [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/), [Make AI agents nima: kredit narxi va lid yo‘naltirish](/blog/make-ai-agents-biznes-uchun/).

## Savol-javob

### Apify bepulmi?

Free tarifi bor: oyiga $5 hisobidagi foydalanish. U tugasa, keyingi oygacha kirish yopiladi.

### Apify’da Instagram scraper ishlatish mumkinmi?

Texnik jihatdan Store’da bunday Actor’lar bor, lekin Instagram shartlari ruxsatsiz avtomatik yig‘ishni cheklaydi. O‘z akkauntingiz xavfsizligi uchun bunday yo‘ldan qoching.

### Apify API token nima?

Bu dasturingizga Apify’ni boshqarishga ruxsat beruvchi maxfiy kalit. Uni hech kimga bermang va chatga yozmang.

### Apify’dan O‘zbekistondan to‘lash mumkinmi?

Narx sahifasida O‘zbekiston haqida alohida ma’lumot topilmadi. Avval Free tarifda sinab ko‘ring va to‘lov usulini tekshirib ko‘ring.

## Xulosa

Apify oddiy ishlarni — narxlar, sharhlar, sayt tekshiruvi — arzon avtomatlashtiradi, lekin faqat ochiq va shaxsiy bo‘lmagan ma’lumot uchun. Avval qaror va ko‘rsatkichni belgilang, keyin Free tarifda bitta Actor’ni sinab ko‘ring. Reklama va raqobatchi tahlilini birga ko‘rishni xohlasangiz, Level Marketing’ning bepul auditiga yozing.

## Shu mavzuda yana

- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [Make AI agents nima: kredit narxi va lid yo‘naltirish](/blog/make-ai-agents-biznes-uchun/)
- [Zapier AI nima: agentlar, narx va lid → jadval → xabar zanjiri](/blog/zapier-ai-biznes-uchun/)
