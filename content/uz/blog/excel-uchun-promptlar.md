---
title: Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi
description: Excel va Google Sheets uchun 22 ta tayyor prompt: XLOOKUP, SUMIFS, tozalash, pivot, reklama hisoboti (CPL, CPA), maosh va KPI jadvali, Apps Script va xatoni topish.
date: 2026-12-11
slug: excel-uchun-promptlar
type: article
tags: excel uchun promptlar, google sheets, formula, sun’iy intellekt, hisobot
key: excel-uchun-promptlar
rubric: biznes
---

Excel uchun promptlar — bu chat-yordamchiga (ChatGPT, Gemini, Claude va boshqalar) beriladigan tayyor topshiriqlar: jadval tuzilmasini tasvirlaysiz, kerakli natijani aytasiz, u esa formula, tozalash qadamlari yoki hisobot shablonini yozib beradi. Asosiy qoida: AI formulani yozadi, to‘g‘riligini siz 3–5 qatorda qo‘lda tekshirasiz.

## Excel uchun sun’iy intellekt: jadvalni AI’ga qanday tushuntirish kerak

Excel uchun sun’iy intellekt jadvalni ko‘rmaydi, agar siz uni tavsiflamasangiz. Shuning uchun har bir promptda to‘rt narsa bo‘lsin: **dastur** (Excel yoki Google Sheets), **ustunlar** (harf va nom), **namuna qator** va **kutilgan natija**. Mijozning haqiqiy ismi va telefonini yozmang, o‘rniga uydirma namuna qo‘ying.

| Prompt qismi | Nimani yozasiz | Misol |
|---|---|---|
| Dastur | Excel yoki Sheets, versiya | Google Sheets |
| Ustunlar | Harf, nom, turi | A — sana, B — menejer, C — summa (so‘m) |
| Namuna | 2–3 uydirma qator | 05.12.2026; Ali; 1 200 000 |
| Natija | Nima chiqishi kerak | F2 katakda Ali’ning dekabrdagi jami summasi |
| Format | Faqat formula yoki qadamlar | Formula va 1 jumlali izoh |

Prompt yozishning umumiy qoidalari: [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/). Excel’da AI’ning tarif va imkoniyatlari haqida: [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/), Microsoft’ning o‘z yordamchisi haqida: [Microsoft Copilot Excel](/blog/excel-copilot-biznes-uchun/).

## Promptlardan oldin: nimani jadvalga qo‘ymaslik kerak

Chatga jadval yuborishdan oldin shaxsiy ma’lumotni olib tashlang: familiya, telefon, karta raqami, pasport, maosh ro‘yxati. Formula so‘ralganda sizga 3 ta uydirma qator yetadi. Agar butun jadvalni tahlil qildirmoqchi bo‘lsangiz, ismlarni «Mijoz 1, Mijoz 2» bilan almashtiring. Tarif va sozlamalar: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Formulalar uchun promptlar (VLOOKUP, XLOOKUP, SUMIFS)

Qavsdagi so‘zlarni o‘zingiznikiga almashtiring. Har bir prompt oxirida inson nimani tekshirishi yozilgan.

- **1. Qidirish formulasi.** *«Google Sheets’da A ustunida mahsulot kodi, B ustunida narx bor ([namuna qator]). Boshqa varaqdagi kod bo‘yicha narxni olib keladigan XLOOKUP formulasini yoz. Kod topilmasa «yo‘q» chiqsin.»* Tekshiring: 2–3 kodni qo‘lda toping. XLOOKUP Excel’ning yangi versiyalarida va Sheets’da ishlaydi ([Microsoft](https://support.microsoft.com/en-us/office/xlookup-function-b7fd680e-6d10-43e6-84f9-88eae8bf5929), [Google](https://support.google.com/docs/answer/12405947)); eski Excel’da VLOOKUP so‘rang.
- **2. VLOOKUP’dan XLOOKUP’ga.** *«Mana mening formulam: [formula]. Uni XLOOKUP’ga aylantir va farqini 2 jumlada tushuntir.»* Tekshiring: natija avvalgisi bilan bir xilmi.
- **3. Shartli yig‘indi.** *«C ustuni — summa, B — menejer, A — sana. [Menejer ismi]ning [oy] oyidagi jami summasini beradigan SUMIFS formulasini yoz. Sana oralig‘ini alohida kataklarga qo‘y.»* Tekshiring: 3–4 qatorni qo‘lda qo‘shib ko‘ring.
- **4. Bir nechta shart.** *«[Mahsulot turi] va [filial] bo‘yicha sotuv sonini COUNTIFS bilan hisobla. Ustunlar: [tavsif].»*
- **5. Foiz va o‘sish.** *«Joriy oy (B2) va o‘tgan oy (C2) tushumi bo‘yicha o‘sish foizini hisoblaydigan formula yoz. O‘tgan oy 0 bo‘lsa, xato o‘rniga bo‘sh katak chiqsin.»*

## Ma’lumotni tozalash uchun promptlar

Bu eng ko‘p vaqt tejaydigan guruh: formulani siz ham yozasiz, lekin 500 qatorni tozalash AI bilan 10 daqiqa.

- **6. Ortiqcha bo‘shliq va katta-kichik harf.** *«A ustunida ismlar bor, ba’zilarida ortiqcha bo‘shliq va harflar aralash. Ularni TRIM va PROPER bilan tozalaydigan formula yoz. Natija B ustuniga tushsin.»*
- **7. Telefon raqamini bir xil formatga keltirish.** *«A ustunida telefonlar turlicha yozilgan: 90 123 45 67, +998901234567, 8-90-123-45-67. Hammasini +998XXXXXXXXX ko‘rinishiga keltiradigan formula yoz. Namuna uydirma raqamlar bilan.»* Tekshiring: 10 ta qatorni ko‘z bilan ko‘ring, noto‘g‘ri uzunlikdagilarni alohida belgilang.
- **8. Takrorlarni topish.** *«[Ustun] bo‘yicha takrorlangan qatorlarni belgilaydigan formula yoki shartli formatlash qoidasini yoz. Birinchisi qolsin, qolganlari belgilansin.»* Tekshiring: o‘chirishdan oldin nusxa varaq yarating.
- **9. Matnni ustunlarga bo‘lish.** *«A ustunida «Ali Valiyev, Toshkent, 3 ta mahsulot» kabi matn bor. Uni ism, shahar, son ustunlariga ajratadigan formula yoz.»*

## Pivot jadval va tahlil uchun promptlar

- **10. Pivotni tushuntirish.** *«Mening jadvalimda ustunlar: [ro‘yxat]. Qaysi savolga javob olish uchun pivot jadvalda qatorga, ustunga va qiymatga nimani qo‘yish kerak? Savol: [masalan, qaysi menejer qaysi oyda ko‘p sotgan]. Qadam-baqadam ko‘rsat, Excel’ning qaysi tugmalarini bosish kerakligini yoz.»*
- **11. Natijani o‘qish.** *«Mana pivot natijasi: [uydirma yoki raqamlar, ismsiz]. 3 ta xulosa va 2 ta shubhali joyni yoz. Sabab to‘qima, faqat raqamga tayan.»* Tekshiring: xulosani asl jadval bilan solishtiring.

## Level Marketing tajribasi: jadvaldagi raqam nimani anglatadi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet boshqarilgan. Ish jarayonimizning ikkinchi qadami — strategiya, ya’ni «reja va fakt», oylik hisobotni esa mijozning ofisida shaxsan taqdim etamiz.

Shu tajribadan uchta maslahat. Birinchi: jadvalga raqam emas, **savol** bilan kiring. Reklama kabinetlarimiz bo‘yicha o‘rtacha ariza narxi ta’limda taxminan 1,59 dollar, elektronika va asbob-uskuna do‘konlarida 0,39 dollar, mebel va interyerda 4,39 dollar. Bir xil formula uchala sohada ishlaydi, ammo «yaxshi» ariza narxi har sohada boshqa, shuning uchun hisobotga soha benchmark’ini alohida ustun qilib qo‘ying. Bu — reklama raqamlari, sotuv emas.

Ikkinchi: o‘z reklama videolarimizdan taxminan 3 000 tasini matnga aylantirib, hook rate, hold rate va ariza narxini solishtirganmiz. Shunga o‘xshash jadval tuzsangiz, formulani AI yozishi mumkin, lekin qaysi ustun nimani o‘lchashini o‘zingiz hal qiling. Uchinchi: bizning CRM’imizda AI yordamchi bor — u sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘irog‘i yo‘q lidlar haqida eslatadi. Maslahat ham shu: AI hisoblash va tekshiruvni tezlashtirsin, qarorni esa odamga qoldiring. Yana bir narsa: hisobot uchrashuvidan oldin «fakt» ustunini kamida uch qatorda qo‘lda tekshirib chiqing, chunki formuladagi xato aynan dastlabki ma’lumot bilan solishtirganda ko‘rinadi.

| Soha | Reklama bo‘yicha o‘rtacha ariza narxi |
|---|---|
| Elektronika va asbob-uskuna do‘konlari | $0,39 |
| Ta’lim | $1,59 |
| Mebel va interyer | $4,39 |

Hisobotingiz qaysi raqamni ko‘rsatmayotganini bilmoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/). Reklama hisobotini AI bilan o‘qish: [AI bilan reklama hisoboti tahlili](/blog/ai-bilan-reklama-hisoboti-tahlili/).

## Reklama hisoboti uchun promptlar: CPL va CPA

CPL — bir ariza narxi, CPA — bir harakat (masalan, sotuv) narxi. Ular qanday hisoblanishi: [CPA nima](/blog/cpa-nima/) va [lid narxi (CPL)](/blog/lid-narxi-cpl-qanday-kamaytirish/).

- **12. CPL ustuni.** *«Reklama jadvalida B — sarf (so‘m), C — arizalar soni, D — kampaniya nomi. E ustuniga CPL formulasini yoz: arizalar 0 bo‘lsa «—» chiqsin.»*
- **13. CPA va sotuvga o‘tish.** *«Arizalar (C), sotuvlar (D) va sarf (B) bor. Arizadan sotuvga o‘tish foizi va bir sotuv narxi (CPA) uchun formulalarni yoz.»*
- **14. Haftalik hisobot varag‘i.** *«Reklama hisoboti uchun Google Sheets tuzilmasi taklif qil: varaq nomlari, ustunlar, qaysi katakda yig‘indi. Sarf, ko‘rishlar, bosishlar, arizalar, CPL, o‘tgan haftaga nisbatan o‘zgarish.»*
- **15. Rejaga nisbatan.** *«Reja (F) va haqiqiy natija (G) bor. Bajarilish foizi ustuni va 90 % dan past bo‘lsa qizil rang beradigan shartli formatlash qoidasini yoz.»*
- **16. Anomaliya qidirish.** *«Mana 4 haftalik CPL raqamlari: [raqamlar]. Eng keskin o‘zgargan kampaniyani toping va tekshirish uchun 3 ta savol yozing. Sabab to‘qimang.»*

## Maosh va KPI jadvali uchun promptlar

KPI formulasi va misollar: [KPI hisoblash](/blog/kpi-hisoblash/). Maosh jadvaliga haqiqiy ismlarni AI’ga bermang, «Xodim 1, Xodim 2» yozing.

- **17. Oklad + bonus.** *«Oklad (B), reja (C), haqiqiy sotuv (D). Bonus: reja bajarilishi 100 % dan yuqori bo‘lsa jami sotuvning 3 %, 80–100 % bo‘lsa 1,5 %, past bo‘lsa 0. Bonus va jami maosh formulasini yoz.»* Tekshiring: 3 ta xodim bilan qo‘lda hisoblang. Foizlarni siz belgilaysiz, AI emas.
- **18. KPI ballari.** *«5 ta ko‘rsatkich, har birining vazni [%]. Har biri uchun reja va fakt ustuni bor. Yakuniy KPI ballini (0–100) hisoblaydigan formula va jadval tuzilmasi taklif qil.»*

## Makro va Apps Script qoralamalari

- **19. Google Sheets uchun skript.** *«Google Apps Script’da har dushanba soat 9:00 da ‘Hisobot’ varag‘idagi oxirgi 7 kunlik yig‘indini [email manzil]ga yuboradigan skript yoz. Har qatorga izoh qo‘y.»* Rasmiy qo‘llanma: [Apps Script](https://developers.google.com/apps-script). Tekshiring: avval o‘z nusxangizda, bo‘sh jadvalda sinab ko‘ring.
- **20. Excel makrosi.** *«Excel VBA makrosini yoz: ‘Sotuv’ varag‘idagi sanasi o‘tgan qatorlarni sariq rangga bo‘yasin.»* Tekshiring: makrolarni faqat nusxada ishlating, internetdan kelgan fayldagi makroga ishonmang.

## Xatolarni topish uchun promptlar

- **21. Xato xabarini tushuntirish.** *«Formula: [formula]. Katakda #N/A (yoki #VALUE!, #REF!) chiqyapti. 3 ta ehtimoliy sababni va har birini qanday tekshirishni yoz. Mening ustunlarim: [tavsif].»*
- **22. Formulani audit qilish.** *«Mana jadvalning asosiy formulalari: [formulalar]. Mantiqiy xato, diapazon siljishi va qo‘lda kiritilgan raqamni qidir. Topilgan har bir joyni katak manzili bilan yoz.»*

## Vazifa, vosita va inson nimani tekshiradi

| Vazifa | Vosita turi | Inson nimani tekshiradi |
|---|---|---|
| Formula yozish | Chat-yordamchi | 3–5 qatorni qo‘lda hisoblash |
| Ma’lumotni tozalash | Chat-yordamchi | Nusxa varaqda 10 qatorni ko‘rish |
| Pivot tushuntirish | Chat-yordamchi | Natijani asl jadval bilan solishtirish |
| Reklama hisoboti | Chat + jadval | CPL manbasi va davri |
| Maosh va KPI | Chat-yordamchi | Foiz, shart va yakuniy summa |
| Skript va makro | Chat-yordamchi | Faqat nusxada sinash |

## Amaliy misol: reklama hisoboti 40 daqiqadan 12 daqiqaga

Shartli misol, haqiqiy natija emas. Tadbirkor haftada bir marta Meta’dan chiqarilgan reklama jadvalini 5 ta kampaniya bo‘yicha yig‘adi: sarf 4 800 000 so‘m, 120 ta ariza, 18 ta sotuv.

Qo‘lda: ustunlar, CPL, CPA va o‘tgan hafta bilan solishtirish taxminan 40 daqiqa. Promptlar bilan (12–16): bir marta tuzilma yaratiladi (30 daqiqa), keyin har hafta eksport yopishtiriladi, formulalar tayyor, siz faqat raqamni tekshirasiz — 12 daqiqa. 

Hisob: CPL = 4 800 000 ÷ 120 = **40 000 so‘m**. O‘tish foizi = 18 ÷ 120 = **15 %**. CPA = 4 800 000 ÷ 18 = **266 667 so‘m**. Bu raqamlarni AI bergan javob bilan bir marta hisoblagichda solishtiring: bitta noto‘g‘ri ustun hamma qarorni buzadi. Yiliga 48 hafta × 28 daqiqa = taxminan 22 soat tejash.

## AI’ga nimani topshirmaslik kerak

- Mijoz va xodimlarning shaxsiy ma’lumoti: ism, telefon, karta, maosh.
- Yakuniy narx va chegirma foizi: formulani AI yozadi, foizni siz belgilaysiz.
- Soliq va buxgalteriya hisobi: raqamni faqat buxgalter tasdiqlaydi.
- Tekshirilmagan makro: faylni buzishi yoki ma’lumotni o‘chirishi mumkin.

AI formulani ishonch bilan noto‘g‘ri yozishi mumkin: sababi [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) maqolasida.

## 5 kunlik boshlash rejasi

| Kun | Nima qilamiz |
|---|---|
| 1 | 3 ta uydirma qator bilan 1–5-promptlarni sinang |
| 2 | Eng ko‘p ishlatiladigan jadvalni tozalang (6–9) |
| 3 | Pivot savolini yozing va natijani tekshiring (10–11) |
| 4 | Reklama yoki sotuv hisobotining shablonini tuzing (12–16) |
| 5 | Formulalar auditini o‘tkazing (22) va tekshiruv ro‘yxatini yozing |

## Savol-javob

### Excel uchun qaysi neyroset yaxshi?

Bitta eng yaxshisi yo‘q: formula va tushuntirish uchun har qanday zamonaviy chat-yordamchi yetadi. Tanlashda tarif, til va ma’lumot maxfiyligiga qarang: [ChatGPT yoki Gemini](/blog/chatgpt-yoki-gemini/). Natijani baribir qo‘lda tekshirasiz.

### Sheets ichida AI funksiyasi bormi?

Google Sheets yordam markazida Gemini’ning jadval ichidagi imkoniyatlari tarifga bog‘liq deyilgan. Hozirgi shartni rasmiy sahifadan tekshiring. Ular matn ustunlari uchun qulay, hisob-kitob uchun esa oddiy formula ishonchliroq.

### AI butun jadvalimni tahlil qila oladimi?

Katta jadvalni chatga to‘liq yuklash xavfli va aniqligi past. Yaxshisi: jadvalni qisqartiring, shaxsiy ma’lumotni olib tashlang va savol bering. Hisoblashni formulaga topshiring.

### Formula noto‘g‘ri chiqsa nima qilaman?

Xato xabarini, formulani va 2–3 namuna qatorni chatga yozing (21-prompt). Agar yana noto‘g‘ri bo‘lsa, formulani qadamlarga bo‘ldiring: oraliq natijani alohida katakda ko‘ring.

## Xulosa

Excel uchun eng foydali prompt — jadvalni to‘g‘ri tasvirlagan prompt: dastur, ustunlar, namuna qator, kutilgan natija. AI yozadi, siz 3–5 qatorni qo‘lda tekshirasiz va shaxsiy ma’lumotni chatga yubormaysiz. Reklama hisoboti, KPI va maosh jadvalida vaqt tejash eng sezilarli. Hisobotingizdagi raqamlar nima demoqchi ekanini birga ko‘rishni xohlasangiz, Level Marketing’ning bepul auditiga ariza qoldiring.

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Microsoft Copilot Excel: tarif, til va 3 ta biznes vazifa](/blog/excel-copilot-biznes-uchun/)
- [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/)
