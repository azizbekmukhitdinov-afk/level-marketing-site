---
title: Firecrawl nima va qanday ishlatiladi: saytdan ma’lumot olish
description: Firecrawl nima: sayt sahifalarini AI uchun toza matnga aylantiradigan xizmat. Boshlash tartibi, kredit hisobi, narxlar va kichik biznes uchun misol.
date: 2026-12-26
slug: firecrawl-nima-va-qanday-ishlatiladi
type: article
tags: firecrawl, parsing, ai vositalar
key: firecrawl-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Firecrawl — veb-sahifalarni toza matn yoki tartiblangan ma’lumotga aylantirib, AI-dastur va agentlarga yetkazadigan xizmat. Siz havola yoki so‘rov berasiz, u sahifani o‘qiydi, menyu va ortiqcha kodni olib tashlaydi hamda natijani Markdown yoki JSON ko‘rinishida qaytaradi. Ochiq kodli versiyasi ham, pullik bulut xizmati ham bor.

## Firecrawl nima uchun kerak

Asosiy vazifasi — saytdagi ma’lumotni qo‘lda ko‘chirmasdan olish. [Rasmiy hujjatlarda](https://docs.firecrawl.dev/introduction) u AI-agentlar uchun bilim qatlami sifatida ta’riflanadi: internetda qidiradi, sahifani o‘qiydi va unda harakat bajara oladi. Ulanish yo‘llari: API, tayyor kutubxonalar (SDK), buyruq qatori va MCP server.

| Funksiya | Nima qiladi | Biznes misoli |
|---|---|---|
| Scrape | bitta sahifani o‘qiydi | yetkazib beruvchining narx sahifasi |
| Crawl | havolalar bo‘yicha butun saytni aylanadi | o‘z saytingiz matnlarini yig‘ish |
| Map | sayt havolalari ro‘yxatini chiqaradi | eski sahifalarni topish |
| Search | internetda qidiradi | yangi taklif va tenderlarni kuzatish |

Atamaning o‘zi haqida batafsil: [Parsing nima: ma’lumot yig‘ish usuli, misol va qoidalar](/blog/parsing-nima/).

## Qanday boshlash kerak

Birinchi sinov uchun dasturchi bo‘lish shart emas, lekin doimiy avtomatlashtirish uchun texnik mutaxassis kerak bo‘ladi.

1. firecrawl.dev saytida hisob oching va sinov maydonida (Playground) bitta sahifani tekshiring.
2. Natijani asl sahifa bilan solishtiring: narx, valyuta, sana to‘g‘rimi.
3. API kalitini oling va uni parol kabi saqlang.
4. Kerakli maydonlarni aniq yozing: mahsulot nomi, narx, mavjudligi, sana.
5. Natijani jadvalga tushiradigan oddiy ssenariy tuzing.

## Narxi va kredit hisobi

To‘lov kredit asosida: oddiy sahifani o‘qish 1 kredit turadi. 2026-yil dekabr holatiga [narxlar sahifasida](https://www.firecrawl.dev/pricing) bepul tarif oyiga 1 000 kredit beradi va karta so‘ramaydi. Yillik to‘lovda Hobby oyiga 16 dollar (15 000 kredit), Standard 83 dollar (100 000 kredit), Growth 333 dollar (500 000 kredit). Hisoblar AQSh dollarida chiqariladi.

Qo‘shimcha imkoniyatlar kreditni ko‘proq sarflaydi: [hisob-kitob qoidalariga](https://docs.firecrawl.dev/billing) ko‘ra JSON shaklida ajratib olish har sahifaga yana 4 kredit, qidiruv esa 10 natija uchun 2 kredit oladi.

Shartli misol: Toshkentdagi elektronika do‘koni har kuni 30 ta ochiq narx sahifasini tekshiradi. 30 × 30 = 900 sahifa, ya’ni oddiy o‘qishda 900 kredit — bepul chegaraga sig‘adi. JSON ajratish yoqilsa, 900 × 5 = 4 500 kredit bo‘ladi va pullik tarif kerak.

## Level Marketing tajribasi: ma’lumot yig‘ishdan oldin savol

Level Marketing — Toshkentdagi marketing agentligi: 3 yillik faoliyat, 200 dan ortiq loyiha va 700 000 dollardan ortiq reklama byudjeti. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi nishaga qarab keskin farq qiladi: elektronika va asbob do‘konlarida taxminan 0,39 dollar, mebel va interyerda 4,39 dollar. Bu reklama raqami, sotuv emas.

Shundan amaliy xulosa chiqadi: raqobatchi narxini kuzatish foydali, ammo u qarorga aylansagina. Yig‘ishni boshlashdan oldin uchta savolga javob bering: qaysi ko‘rsatkich o‘zgarsa nima qilasiz, uni kim ko‘radi va qanchalik tez-tez kerak. Javob bo‘lmasa, haftada bir marta qo‘lda tekshirish ham yetadi. Reklama va saytingizdagi taklif qayerda yo‘qotayotganini bilmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

Yana bir maslahat: yig‘ilgan narxni o‘z e’loningizdagi narx bilan bir jadvalda saqlang. Shunda reklama matnini yangilash kerakmi yoki yo‘qmi, bir qarashda ko‘rinadi.

Raqamni ko‘rgan odam uchun keyingi harakatni ham oldindan yozib qo‘ying.

## Cheklovlar va qoidalar

Firecrawl har qanday saytni ochib bera olmaydi va sizga ma’lumotdan foydalanish huquqini bermaydi. Sayt shartlari, mualliflik huquqi va shaxsiy ma’lumotlar himoyasi sizning zimmangizda. Telefon raqamlari va boshqa shaxsiy ma’lumotlarni ruxsatsiz yig‘mang. Parol bilan yopilgan bo‘limlarni chetlab o‘tishga urinmang.

Natijani ham tekshiring: chegirmali narx bilan eski narx almashib qolishi mumkin. Har oy 10 ta qatorni asl sahifa bilan solishtirish odatini kiriting.

## Muqobillar

Vazifa kichik bo‘lsa, soddaroq yo‘llar bor: ochiq API (qarang: [API nima: oddiy misollar bilan biznes uchun tushuntirish](/blog/api-nima/)), neyroset yordamida yozilgan kichik skript ([Parsing uchun neyroset: qoidalar, skript va narx monitoringi](/blog/parsing-uchun-neyroset/)) yoki jadval dasturidagi import funksiyalari. Raqobatchini oyiga bir marta ko‘rish kifoya bo‘lsa, [Raqobatchilar tahlili: 1 kunda nimani bilib olish mumkin](/blog/raqobatchilar-tahlili/) usuli arzonroq.

## Tayyor topshiriq namunasi

Dasturchiga yoki AI-agentga vazifani shunday bering — shartli namuna:

> Quyidagi 10 ta ochiq mahsulot sahifasini har dushanba soat 9:00 da o‘qi. Har biridan nom, narx (so‘mda), mavjudligi va tekshirilgan sanani ol. Narx topilmasa, bo‘sh qoldir va sababini yoz, taxmin qilma. Natijani jadvalga yangi qator qilib qo‘sh. O‘tgan haftaga nisbatan narxi 5 foizdan ko‘p o‘zgargan mahsulotlarni alohida ko‘rsat.

Qabul qilishda uchta narsani so‘rang:

- har bir qatorda manba havolasi bo‘lsin;
- xato bo‘lgan sahifalar ro‘yxati alohida chiqsin;
- oylik kredit sarfi oldindan hisoblab berilsin.

## Qachon ishlatmaslik kerak

Sayt rasmiy API yoki yuklab olinadigan fayl bersa, o‘shani oling: bu barqarorroq. Sahifa tuzilishi tez-tez o‘zgarsa yoki ma’lumot oyiga bir-ikki marta kerak bo‘lsa, avtomatlashtirishga ketgan vaqt o‘zini oqlamaydi. Ruxsat shubhali bo‘lsa, avval sayt egasidan so‘rang.

## Savol-javob

### Firecrawl bepulmi?

Bepul tarif bor: dekabr 2026 holatiga oyiga 1 000 kredit. Kredit tugasa, qo‘shimcha to‘lov yoki pullik tarif kerak bo‘ladi.

### Dasturlashni bilmasam ishlata olamanmi?

Sinov maydonida bitta sahifani tekshira olasiz. Muntazam yig‘ish va jadvalga yozish uchun API bilan ishlaydigan odam kerak.

### O‘zbek tilidagi sahifalarni o‘qiydimi?

Sahifa matnini qaytarish tilga bog‘liq emas, lekin o‘zingizning 5–10 sahifangizda tekshiring: belgilar, narx formati va jadvallar buzilmaganini ko‘ring.

### Natijani AI’ga to‘g‘ridan-to‘g‘ri bersa bo‘ladimi?

Bo‘ladi, matn shuning uchun tozalanadi. Ammo sahifada yashirin ko‘rsatma bo‘lishi mumkin: olingan matnni buyruq emas, ma’lumot deb qabul qiling va muhim xulosani odam tekshirsin. Ichki hujjat yoki mijozlar ro‘yxatini so‘rovga qo‘shmang, faqat ochiq sahifalar bilan ishlang.

### MCP server kerakmi?

Faqat AI-yordamchi xizmatga chatdan o‘zi murojaat qilishini istasangiz. Jadval bo‘yicha har kunlik yig‘ish uchun API va oddiy ssenariy yetadi.

## Xulosa

Firecrawl — sayt ma’lumotini AI va jadval uchun tayyorlaydigan texnik vosita. Avval bepul tarifda bitta aniq vazifani sinang, keyin xarajatni kredit bo‘yicha hisoblang.

## Shu mavzuda yana

- [Parsing nima: ma’lumot yig‘ish usuli, misol va qoidalar](/blog/parsing-nima/)
- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
- [AI bilan raqobatchilar va bozor tahlili: 1 kunlik reja](/blog/ai-bilan-raqobatchilar-tahlili/)
