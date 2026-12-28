---
title: Ma’lumotlar tahlili uchun sun’iy intellekt: jadval va tekshiruv
description: Kichik kompaniyada sun’iy intellekt bilan ma’lumot tahlili: jadvalni tozalash, pivot savollar, grafik, AI hisobini tekshirish usullari va maxfiylik. Raqamli misol.
date: 2026-12-11
slug: analitik-uchun-suniy-intellekt
type: article
tags: ma’lumotlar tahlili, analitik, sun’iy intellekt, excel, pivot
key: analitik-uchun-suniy-intellekt
rubric: biznes
---

Ma’lumotlar tahlili uchun sun’iy intellekt jadvalni tozalashga, oddiy so‘z bilan berilgan savolni pivotga aylantirishga va grafik chizishga yordam beradi. Lekin hisob-kitobda xato qiladi: jami yig‘indi va o‘rtacha qiymatni har doim o‘zingiz tekshiring. Jadvalda mijoz ma’lumoti bo‘lsa, avval uni yashiring.

## Analitik uchun AI nima qila oladi va nima qila olmaydi

Kichik kompaniyada analitik ko‘pincha alohida lavozim emas: marketolog, sotuv rahbari yoki egasining o‘zi. AI shu odamga «ikkinchi juft qo‘l» vazifasini bajaradi.

| Vazifa | AI qanchalik yordam beradi | Inson nimani tekshiradi |
|---|---|---|
| Jadvalni tozalash (takror, bo‘sh katak, turli yozilgan nomlar) | Juda yaxshi | Hech narsa o‘chib ketmaganini (qatorlar soni) |
| Savolni pivotga aylantirish | Yaxshi | Filtr va davr to‘g‘riligini |
| Formula yozish | Yaxshi | Bir-ikki qatorda qo‘lda sinab ko‘rish |
| Grafik tanlash va chizish | O‘rtacha | O‘qlar, birlik, boshlang‘ich nuqta |
| Sabab topish («nega tushdi») | Faqat gipoteza | Sabab shu ekanini boshqa ma’lumot bilan |
| Aniq hisob (jami, o‘rtacha, foiz) | Xato qilishi mumkin | Har doim qayta hisoblash |

Eng muhim farq: AI matn modeli, kalkulyator emas. Kod ishlatadigan rejimda (jadval yuklab, ichida hisoblaydigan) aniqligi yaxshi, oddiy matn javobida esa «o‘ylab topilgan» raqam chiqishi mumkin.

## Ma’lumotlar tahlili uchun AI: Excel/Sheets yoki chatga yuklash

Ikki yo‘l bor va ularning xavfi turlicha.

| Yo‘l | Qulayligi | Xavfi | Qachon tanlaymiz |
|---|---|---|---|
| Excel / Google Sheets ichidagi AI | Ma’lumot o‘z joyida, formula ko‘rinib turadi | Tarif va til cheklovlari | Doimiy hisobot, jamoa bilan ishlash |
| Chatga jadval yuklash | Tez, grafik va tahlil bir joyda | Ma’lumot tashqi xizmatga ketadi | Bir martalik tahlil, tozalangan jadval |
| Chatga faqat sarlavha va 5 qator namuna berish, formulani olish | Eng xavfsiz | Formulani o‘zingiz qo‘yasiz | Maxfiy ma’lumot bo‘lsa |

Excel ichidagi yordamchi haqida [Microsoft Copilot Excel: tarif, til va 3 ta biznes vazifa](/blog/excel-copilot-biznes-uchun/), formula va pivotga oid amaliy usullar haqida [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) maqolasida yozganmiz. Chat orqali Excel va CSV tahlili uchun maxsus xizmat: [Julius AI nima: Excel va CSV tahlili, narx va xavfsizlik](/blog/julius-ai-biznes-uchun/).

## Jadvalni AI bilan tozalash: tayyor prompt

Tozalash — AI eng ishonchli ishlaydigan joy. Lekin bitta qoida: asl faylni saqlab qo‘ying va AI’dan o‘zgarishlar ro‘yxatini so‘rang.

**Prompt 1 — tozalash**

> Quyida jadvalning sarlavhasi va 10 ta qatori. Ustunlar: [ro‘yxat]. Muammolar: sana turli formatda, telefon raqami har xil yozilgan, shahar nomi ba’zan «Toshkent», ba’zan «Tashkent». Menga ber: 1) har ustun uchun tozalash qoidasi, 2) Excel/Google Sheets formulasi, 3) o‘zgartirilgan qatorlar sonini sanash usuli. Ma’lumotni o‘zing o‘ylab to‘ldirma.

Tekshiruv: tozalashdan oldin va keyin qatorlar soni bir xilmi? Telefon ustunida bo‘sh kataklar nechta? Ikkala raqam yonma-yon yozib qo‘yiladi.

## Pivot savollarni oddiy so‘z bilan berish

Pivot — jadvalni ustun va qator bo‘yicha yig‘ib beradigan jadval. Foydalanuvchi uchun qiyin joy — pivot sozlash. AI bilan savolni oddiy gap bilan berasiz.

**Prompt 2 — savol**

> Jadval: reklama xarajati va lidlar kanallar bo‘yicha (ustunlar: kanal, xarajat so‘mda, lid, bitim). Savol: har kanal bo‘yicha bitta lid va bitta bitim narxi qancha? Natijani jadvalda ber va hisob formulasini yoz.

«Formulasini yoz» degan qism muhim: AI formula bersa, siz uni o‘zingiz qo‘yib ko‘rasiz va natijani solishtirasiz.

## AI hisobini tekshirish: shartli misol bilan

Shartli misol. Uch kanal bo‘yicha oylik reklama:

| Kanal | Xarajat (so‘m) | Lid | Bitim | Lid narxi | Bitim narxi |
|---|---|---|---|---|---|
| Instagram | 6 000 000 | 120 | 12 | 50 000 | 500 000 |
| Telegram | 3 000 000 | 40 | 2 | 75 000 | 1 500 000 |
| Google | 4 500 000 | 90 | 9 | 50 000 | 500 000 |
| Jami | 13 500 000 | 250 | 23 | 54 000 | taxminan 587 000 |

Odatiy AI xatosi: «o‘rtacha lid narxi» so‘ralganda uchta lid narxini qo‘shib 3 ga bo‘ladi: (50 000 + 75 000 + 50 000) / 3 = 58 333 so‘m. To‘g‘risi — jami xarajatni jami lidga bo‘lish: 13 500 000 / 250 = 54 000 so‘m. Farq 4 333 so‘m, ya’ni taxminan 8%. Katta byudjetda bu pulga aylanadi.

Tekshiruvning to‘rt qoidasi:

1. **Yig‘indini qo‘lda toping.** Xarajat ustunini o‘zingiz qo‘shing va AI’ning «jami» bilan solishtiring.
2. **O‘rtachani o‘rtacha bilan emas, nisbat bilan hisoblang.** Jami / jami.
3. **Teskari tekshiruv.** 54 000 × 250 = 13 500 000: raqam yopilyaptimi?
4. **Bir qatorni qo‘lda hisoblang.** Instagram: 6 000 000 / 120 = 50 000.

Bundan keyin sabab savoli: nega Telegram qimmat? AI «auditoriya mos emas» deb yozishi mumkin; bu gipoteza, fakt emas. Uni haqiqiy qo‘ng‘iroq va sotuv ma’lumoti bilan tekshirasiz. Bu zanjir haqida: [Uchdan-uchgacha analitika: reklamadan to‘lovgacha zanjir](/blog/uchdan-uchgacha-analitika/).

## Level Marketing tajribasi: o‘rtacha raqamda nima yashirin

Level Marketing — Toshkentdagi marketing agentligi: 3 yillik tajriba, 25 dan ortiq mutaxassis (target, SMM, video, analitika), 200 dan ortiq loyiha va Meta kabinetlarida boshqarilgan 700 000 dollardan ortiq reklama byudjeti. Tahlil bizning kundalik ishimiz, shuning uchun bir narsani bilamiz: bitta «o‘rtacha» ortida ko‘pincha bir-biriga o‘xshamaydigan sohalar yotadi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lid-forma reklamasi, 2026-yil noyabrgacha), jami xarajatni jami lidga bo‘lib hisoblangan:

| Soha | Xarajat | Lid | O‘rtacha lid narxi |
|---|---|---|---|
| Ta’lim | ≈ $146 000 | ≈ 92 000 | $1,59 |
| Klinikalar va tibbiyot | ≈ $65 000 | ≈ 132 000 | $0,49 |
| Elektronika va asboblar do‘konlari | ≈ $12 000 | ≈ 30 000 | $0,39 |
| Mebel va interyer | ≈ $20 000 | ≈ 4 600 | $4,39 |

Bu raqamlar reklama natijasi, sotuv emas. Ulardan amaliy qoidalar:

- Sohalarni aralashtirib o‘rtacha chiqarmang. Mebel bilan elektronikani birga hisoblasangiz, hech biriga mos kelmaydigan son chiqadi.
- Hududni ajrating. Kabinetlarimizda Toshkent bo‘yicha auditoriya ko‘p sohada butun mamlakatdan qimmat: kurslarda $1,58 va $0,55, asboblar do‘konida $0,68 va $0,45. Tibbiyot — istisno.
- Lid narxiga emas, keyingi bosqichga qarang. Shuning uchun CRM kerak: u yerdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi.

O‘z reklama videolarimizdan taxminan 3 000 tasini transkripsiya qilib, hook rate, hold rate va lid narxini solishtirganmiz. Bu ishda ham aynan shu qoida: AI matnni ajratadi va hisoblashga yordam beradi, xulosani esa raqamni qo‘lda tekshirgan inson chiqaradi. Elektronika sohasidagi ishimiz bilan tanishing: [iComfort keysi: texnika do‘koni uchun Instagram va target](/blog/keys-icomfort/). O‘z jadvallaringiz bo‘yicha qayerda xato o‘rtacha yashiringanini ko‘rishni istasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## AI’ga qanday ma’lumot bermaslik kerak

Jadval oddiy ko‘rinadi, ammo ichida telefon, ism, to‘lov summasi, xodim maoshi bo‘lishi mumkin. Qoidalar:

- Ism va telefon ustunini o‘chirib yoki kod bilan almashtirib yuklang (mijoz №001).
- Shartnoma, passport va karta ma’lumotlarini hech qachon yuklamang.
- Yuklashdan oldin tarifning ma’lumotdan o‘qitish shartini ko‘ring. Batafsil: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).
- Kompaniyada yozma qoida bo‘lsin: [Kompaniyada AI siyosati: bir sahifalik shablon va qoidalar](/blog/kompaniya-ai-siyosati/).

## Bepul variantlar va ularning chegarasi

Ko‘pgina chat-yordamchilar va jadval xizmatlarida bepul tarif bor. Odatdagi cheklovlar: kuniga yuklanadigan fayl soni, fayl hajmi, murakkab hisob rejimiga kirish. Aniq limitlar tez o‘zgaradi, shuning uchun rasmiy sahifadan ko‘ring. Amaliy yo‘l: bepul tarifda tozalangan, 5 000 qatordan kam jadval bilan sinang. Katta jadvalda xato ehtimoli ham oshadi.

## 2 haftalik boshlash rejasi

1. **1–3-kun.** Bitta jadval tanlang (masalan, lidlar). Asl nusxani saqlab, Prompt 1 bilan tozalang; qatorlar soni mosligini tekshiring.
2. **4–7-kun.** Uch savolni oddiy so‘z bilan bering: lid narxi, bitim narxi, kanal bo‘yicha taqqoslash. Har javobni to‘rt qoida bilan tekshiring.
3. **8–10-kun.** Bitta grafik yasang va o‘qlarni tekshiring.
4. **11–14-kun.** Haftalik hisobot shablonini tuzing: [Tadbirkor dashbordi: butun biznes uchun 15 ko‘rsatkich](/blog/tadbirkor-dashbordi/) maqolasidagi ko‘rsatkichlardan 5–6 tasini oling.

## Savol-javob

### AI Excel’da tahlil qila oladimi?

Ha, tozalash, formula va pivot sozlashda yordam beradi. Aniq hisobni esa qo‘lda tekshiring.

### Ma’lumotlar tahlili uchun bepul AI bormi?

Ko‘p xizmatda bepul tarif bor, lekin fayl hajmi va kunlik limit cheklangan. Shartlarni rasmiy sahifadan o‘qing.

### AI analitikni almashtiradimi?

Yo‘q. U jadval va grafik ishini tezlashtiradi, lekin savolni qo‘yish, sababni topish va qaror qabul qilish insonda.

### Biznes analitik uchun nimani avval o‘rganish kerak?

Pivot, nisbat bilan o‘rtacha hisoblash va CRM’dagi bosqichlarni. AI shundan keyin kuchli yordamchi bo‘ladi.

## Xulosa

Sun’iy intellekt tahlilda vaqtni tejaydi: tozalash, pivot, grafik. Ammo uning hisobiga ishonish mumkin emas: jami va o‘rtachani har doim o‘zingiz tekshiring, maxfiy ma’lumotni yashiring. Jadvallaringiz va hisobotlaringizni birga ko‘rib chiqishni xohlasangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Julius AI nima: Excel va CSV tahlili, narx va xavfsizlik](/blog/julius-ai-biznes-uchun/)
- [Marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/)
