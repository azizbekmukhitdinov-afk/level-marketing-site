---
title: Hisobot uchun sun’iy intellekt: haftalik hisobot shabloni
description: Hisobot uchun sun’iy intellekt: jadvaldan egasi uchun haftalik hisobot, tayyor shablon, 6 ta prompt, raqamli misol va tekshiruv qoidasi. 2 haftalik reja.
date: 2026-12-11
slug: hisobot-uchun-suniy-intellekt
type: article
tags: hisobot, sun’iy intellekt, haftalik hisobot, prompt, biznes
key: hisobot-uchun-suniy-intellekt
rubric: biznes
---

Hisobot uchun sun’iy intellekt — bu jadvaldagi tayyor raqamlarni o‘qiladigan matnga aylantiradigan chat-assistent. U «bu hafta nima o‘zgardi va nega» degan savolga qisqa izoh yozadi, xulosa va keyingi qadamlarni taklif qiladi. Lekin raqamlarni hisoblash va tekshirish jadvalning ishi: AI arifmetikada xato qiladi.

## Hisobotda AI nima qila oladi

AI hisobotning ikki qismida kuchli: matn va izoh. Raqamlar esa manbadan kelishi shart. Vazifalar bo‘yicha taqsimot:

| Vazifa | Asbob turi | Odam nimani tekshiradi |
|---|---|---|
| Jadvaldan haftalik matn yozish | Chat-assistent | Matndagi har bir raqam jadvalga mos keladimi |
| O‘zgarish sababini taxmin qilish | Chat-assistent | Sabab haqiqatan bormi yoki taxmin |
| Formula va pivot tuzish | Jadval ichidagi AI yoki chat | Natija qo‘lda hisoblangan 2–3 qatorga to‘g‘ri keladimi |
| Diagramma tanlash va izohlash | Jadval yoki Looker Studio | O‘q va sanalar to‘g‘rimi |
| Qo‘ng‘iroq yozuvidan sotuv xulosasi | Transkripsiya + chat | Gap va ism-sharif to‘g‘ri yozilganmi |
| Mijozga yuboriladigan matn | Chat-assistent | Va’dalar, narxlar, ohang |

Excel va Google Sheets’da AI bilan ishlash tafsilotlari [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) maqolasida.

## Asosiy qoida: raqamni jadval hisoblaydi, AI esa sharhlaydi

Katta til modellari matn bashorat qiladi, kalkulyator emas. Uzun ustunni qo‘shishda yoki foizni hisoblashda ular ishonch bilan noto‘g‘ri javob berishi mumkin. Shuning uchun tartib shunday:

1. Barcha ko‘rsatkichlarni (xarajat, lid, sotuv, o‘rtacha chek, konversiya) jadvalda formula bilan hisoblang.
2. AI’ga faqat tayyor natijalarni bering.
3. Promptga «yangi raqam hisoblama, faqat berilganlardan foydalan» deb yozing.
4. Tayyor matndagi har bir raqamni jadvaldagi yacheyka bilan solishtiring.

Raqamlar mantiqiy tekshiruvdan o‘tishi uchun [Marketing hisobotidagi 12 xato: raqamlar qanday aldaydi](/blog/hisobot-xatolari/) ro‘yxatiga ham qarang.

## Haftalik hisobot shabloni (egasi uchun)

Egasi hisobotni 2 daqiqada o‘qishi kerak. Tuzilma:

- **1 jumla xulosa:** hafta yaxshi o‘tdimi, eng muhim o‘zgarish.
- **Asosiy raqamlar jadvali:** xarajat, lid, lid narxi, sotuv, daromad, oldingi hafta bilan farq.
- **Nima o‘zgardi va nega:** 2–3 punkt, har birida sabab yoki «sabab noma’lum».
- **Muammo:** eng katta bitta xavf.
- **Keyingi hafta:** 3 ta aniq qadam, kim va qachongacha.

Kerakli ko‘rsatkichlar ro‘yxati uchun [Tadbirkor dashbordi: butun biznes uchun 15 ko‘rsatkich](/blog/tadbirkor-dashbordi/) va [Sotuv bo‘limi hisobotlari: kunlik, haftalik va oylik shablonlar](/blog/sotuv-hisobotlari/) maqolalari bor.

## Misol: jadvaldan hisobotgacha (shartli misol)

Shartli misol: onlayn do‘kon, ikki haftalik raqamlar.

| Ko‘rsatkich | O‘tgan hafta | Bu hafta | O‘zgarish |
|---|---|---|---|
| Reklama xarajati | 5 500 000 so‘m | 6 000 000 so‘m | +9,1% |
| Lidlar | 100 | 120 | +20% |
| Lid narxi | 55 000 so‘m | 50 000 so‘m | −9,1% |
| Sotuvlar | 11 | 14 | +27,3% |
| Lid → sotuv | 11,0% | 11,7% | +0,7 punkt |
| O‘rtacha chek | 4 000 000 so‘m | 4 000 000 so‘m | 0 |
| Daromad | 44 mln so‘m | 56 mln so‘m | +27,3% |

Bu raqamlarni jadval o‘zi hisoblaydi (lid narxi = xarajat / lid; konversiya = sotuv / lid). Keyin AI’ga prompt beriladi:

«Sen biznes tahlilchisan. Quyidagi jadval — egasi uchun haftalik hisobot manbai. 5 qatorli hisobot yoz: 1 jumla xulosa, 2 ta eng muhim o‘zgarish, 1 xavf, keyingi hafta uchun 3 qadam. Yangi raqam hisoblama, faqat jadvaldagilardan foydalan. Sabab jadvalda ko‘rinmasa, “sabab noma’lum, tekshirish kerak” deb yoz. Jadval: [jadval]»

Yaxshi javob xulosa sifatida «xarajat 9,1% oshdi, lekin lid narxi 9,1% pasaydi, lidlar 20% ko‘paydi va sotuv 11 tadan 14 taga chiqdi» deb yozadi. Sizning tekshiruvingiz: 120 × 11,7% ≈ 14 mos keladimi, xarajat hajmi bilan lid narxi mantiqiymi.

## Hisobot uchun 6 ta prompt

O‘zgaruvchilar [qavs] ichida. Yozish asoslari uchun [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/).

**1. Haftalik hisobot matni.** Yuqoridagi namunadagi prompt.

**2. Ikki davrni solishtirish.**
«Mana ikki oyning raqamlari: [jadval]. Eng katta 3 ta farqni ayt va har biri uchun “bu haqiqiy o‘zgarishmi yoki tasodifmi” degan savolga javob uchun yana qanday ma’lumot kerakligini yoz.»

**3. Reklama hisobotiga izoh.**
«Quyidagi reklama raqamlari bo‘yicha (xarajat, ko‘rsatuv, bosish, lid) mijoz uchun 120 so‘zlik tushuntirish yoz. Oddiy til, atamalarsiz. Kafolat va va’da yozma. Raqamlar: [jadval]»

**4. Anomaliyalarni qidirish.**
«Shu jadvalda keskin sakrash yoki tushishlarni top. Faqat topilganlarni va tekshirish usulini yoz, sabab to‘qima.»

**5. Egasi uchun savollar.**
«Hisobotimni o‘qigan egasi qanday 5 ta savol beradi? Har biriga hisobotda javob bor-yo‘qligini ayt.»

**6. Keyingi hafta rejasi.**
«Hafta xulosasi: [matn]. Keyingi hafta uchun 3 ta aniq qadam yoz: kim, nima, qachongacha. Qadamlar xulosadagi muammolarga bog‘liq bo‘lsin.»

Reklama raqamlari uchun alohida: [AI bilan reklama hisoboti tahlili: anomaliyalar, CPL va qarorlar](/blog/ai-bilan-reklama-hisoboti-tahlili/). Hisobotda qaysi raqamlar bo‘lishi kerakligi esa [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/) maqolasida.

## Level Marketing tajribasi: hisobot — taqdimot, hujjat emas

Biz Toshkentdagi marketing agentligimiz: 3 yil, 25 dan ortiq mutaxassis, 30 dan ortiq brend, 600 000 dollardan ko‘p reklama byudjeti boshqarilgan. Hisobot yozish bizning kundalik ishimiz, shuning uchun bir narsani aniq bilamiz: hisobot jo‘natilganida emas, o‘qilib, qaror qabul qilinganida ishlaydi.

Shu sababli oylik hisobotni mijozning ofisida yuzma-yuz taqdim etamiz. Jarayonimizda oltita qadam bor: brif va A nuqtasi, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqtasi. Hisobot oxirgi qadam, lekin u birinchi qadamdagi raqamga qaytadi: A nuqtasi yozilmagan bo‘lsa, B nuqtasiga qanchalik yaqinlashganingizni hisoblab bo‘lmaydi. Hisobotga AI qo‘shayotgan bo‘lsangiz ham, bu qoida o‘zgarmaydi: avval boshlang‘ich raqamni belgilang.

Ikkinchi nuqta: mutaxassislarimizning bonusi mijoz hamkorlikni uzaytirishiga bog‘liq. Shuning uchun hisobotda «ko‘rsatuv ko‘p bo‘ldi» emas, mijoz uchun muhim natija turishi kerak. AI bu ishda yordam beradi, lekin qaysi raqam muhimligini egasi biladi.

Amaliy qoida shundan chiqadi: har bir hisobot satri «bu raqam qaysi qarorga olib keladi?» degan savolga javob berishi kerak. Javobi bo‘lmagan satrni olib tashlang, hisobot qisqa va o‘qiladigan bo‘ladi. Biz ham mijozga ko‘rsatiladigan hisobotni shu savol orqali qisqartiramiz, AI yozgan matn uchun ham xuddi shu filtr ishlaydi.

Uchinchisi: o‘z CRM’imizdagi AI yordamchi qo‘ng‘iroq sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi. Bu yerda ham tamoyil o‘sha: mashina qatorlarni ko‘radi, qarorni odam qabul qiladi.

Hisobotingizni mutaxassis ko‘zi bilan ko‘rib chiqishimizni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Diagramma va jadvallar

AI diagramma chizmaydi, uni jadval chizadi. AI’ning o‘rni: qaysi diagramma mosligini tanlash va sharh yozish.

| Savol | Diagramma | Odam nimani tekshiradi |
|---|---|---|
| Vaqt bo‘yicha o‘zgarish | Chiziqli | Sanalar va o‘q boshlanishi |
| Kanallarni solishtirish | Ustunli | Bir xil o‘lchov birligi |
| Voronka bosqichlari | Gorizontal ustunlar | Bosqichlar tartibi |
| Ulush | Doira (5 tadan kam bo‘lak) | Yig‘indi 100% |

Doimiy panel kerak bo‘lsa, [Looker Studio’da biznes egasi uchun hisobot: qadamma-qadam](/blog/looker-studio-hisobot/) maqolasi qadamlarni beradi.

## Hisobotda AI’ga nimani topshirmaslik kerak

- **Yakuniy narx va chegirma qarori:** AI taxminiy fikr beradi, narxni siz belgilaysiz.
- **Xodimning shaxsiy ma’lumotlari va maoshi:** bunday jadvalni bepul chat’ga yuklamang. [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/) maqolasiga qarang.
- **Soliq va yuridik hisobot:** buxgalter yoki rasmiy manba bilan tekshiring.
- **Sababni aniq bilgandek yozish:** agar sabab jadvalda ko‘rinmasa, AI taxmin qiladi va uni fakt deb ko‘rsatadi.

## 2 haftalik boshlash rejasi

**1-hafta.** Haftalik jadvalingizni tartibga keltiring: har bir ko‘rsatkich bitta joyda, formulalar bilan. Eski 2–3 hisobotni jadvalga kiritib, raqamlarni qo‘lda tekshiring. Birinchi promptni sinab, natijani o‘z hisobotingiz bilan solishtiring.

**2-hafta.** Hisobotni AI bilan yozing va har bir raqamni jadvalga solishtiring. Egasi uchun 5 ta savol (prompt №5) yordamida kamchiliklarni toping. Shablonni bir sahifaga qotiring va har dushanba 15 daqiqada to‘ldiring.

Natijani o‘lchang: hisobot tayyorlash vaqti qisqardimi va sizdagi raqamlarda xato qoldimi.

## Savol-javob

### Hisobot uchun AI qaysi vazifalarga yaraydi?

Matn va izoh: jadvaldan haftalik xulosa, mijozga tushuntirish, savollar ro‘yxati va keyingi qadamlar. Hisoblash va manba ma’lumotini yig‘ish uchun u yaramaydi.

### AI hisobot generatsiyasida xato qilmaydimi?

Qiladi, ayniqsa arifmetikada va sababni taxmin qilishda. Shuning uchun raqamlarni jadval hisoblasin, AI esa faqat tayyor natijani sharhlasin, siz esa har bir raqamni jadvalga solishtiring.

### Hisobot uchun AI bepul bo‘ladimi?

Oddiy matn va kichik jadval uchun ko‘p chat-assistentlarning bepul tarifi yetadi. Katta fayllar va limitlar tarifga bog‘liq, shartlar o‘zgaradi: rasmiy saytdan tekshiring.

### Hisobotni mijozga AI yozganini aytish kerakmi?

Bu sizning qoidangizga bog‘liq, lekin mas’uliyat sizda qoladi: mijoz raqamlar to‘g‘riligini siz bilan bog‘laydi, AI bilan emas. Kompaniyada umumiy qoida uchun [Kompaniyada AI siyosati: bir sahifalik shablon va qoidalar](/blog/kompaniya-ai-siyosati/) shablonidan foydalaning.

## Xulosa

Hisobot uchun AI — vaqtni tejaydigan yozuvchi, lekin hisobchi emas. Raqamlarni jadval hisoblasin, AI sharh yozsin, odam solishtirsin. Hisobot tizimini noldan yoki yangilab quraylik desangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/)
- [Sotuv bo‘limi hisobotlari: kunlik, haftalik va oylik shablonlar](/blog/sotuv-hisobotlari/)
- [AI bilan reklama hisoboti tahlili: anomaliyalar, CPL va qarorlar](/blog/ai-bilan-reklama-hisoboti-tahlili/)
