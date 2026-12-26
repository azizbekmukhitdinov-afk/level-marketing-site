---
title: AI agent bilan kunlik hisobot yig‘ishni avtomatlashtirish
description: AI agent bilan har kunlik hisobot yig‘ishni avtomatlashtirish: manbalar, jadval, tayyor promptlar, Telegramga yuborish va raqamlarni tekshirish tartibi.
date: 2026-12-27
slug: ai-agent-bilan-har-kunlik-hisobot-yigishni-avtomatlashtirish
type: article
tags: AI agent, hisobot, avtomatlashtirish, biznes
key: ai-agent-bilan-har-kunlik-hisobot-yigishni-avtomatlashtirish
rubric: biznes
cohort: biz3
---

AI agent bilan har kunlik hisobot yig‘ishni avtomatlashtirish — raqamlarni CRM, reklama kabineti va kassadan jadval orqali avtomatik yig‘ish, farqlarni hisoblash va agentga qisqa xulosa yozdirib, belgilangan soatda Telegramga yuborishdir. Hisobni formula qiladi, agent esa izoh va e’tibor kerak joyni ko‘rsatadi.

## Avval hisobot shaklini belgilang

Agentdan oldin hisobot nimani ko‘rsatishini yozing. Rahbar ertalab bir daqiqada o‘qiydigan 5–7 ko‘rsatkich yetadi. Ko‘p raqam foydani kamaytiradi.

| Ko‘rsatkich | Manba | Solishtirish |
|---|---|---|
| Yangi lidlar | CRM | kechagi va 7 kunlik o‘rtacha |
| Qo‘ng‘iroqsiz lidlar | CRM | 0 bo‘lishi kerak |
| Sotuvlar soni va summasi | kassa yoki CRM | reja bilan |
| Reklama xarajati | reklama kabineti | byudjet bilan |
| Lid narxi | xarajat / lid | oylik o‘rtacha |
| Muammo | xodim izohi | ochiq savollar |

Tayyor shakl kerak bo‘lsa, [haftalik hisobot namuna](/blog/haftalik-hisobot-namuna/) dan bir qismini olib, kunlik variantga qisqartiring.

## Ishlash sxemasi

Zanjir besh bo‘g‘indan iborat.

1. **Manbalar:** CRM, reklama kabineti, kassa va xodimlar izohi.
2. **Jadval:** har manba bitta varaqqa sana bilan yoziladi.
3. **Hisob varag‘i:** formulalar farq va o‘rtachani hisoblaydi.
4. **Agent:** tayyor raqamlarni o‘qib, 5 qatorli xulosa yozadi.
5. **Yuborish:** belgilangan soatda Telegramga.

Vositalar: Google Sheets va Apps Script, n8n yoki Make. Yuborish qismi [Excel’dan Telegramga hisobot yuborish](/blog/excel-dan-telegramga-hisobotni-avtomatik-yuborish/) maqolasida, n8n haqida esa [n8n nima](/blog/n8n-biznes-uchun/).

## Agentga beriladigan tayyor promptlar

**1-prompt, kunlik xulosa:** «Quyida bugungi ko‘rsatkichlar, kechagi va 7 kunlik o‘rtacha. 5 qatorda yoz: nima yaxshi, nima yomon, bugun kim nima qilsin. Faqat berilgan raqamlardan foydalan, sabab o‘ylab topma».

**2-prompt, anomaliya:** «Qaysi ko‘rsatkich o‘rtachadan 30 foizdan ko‘p farq qiladi? Har biriga tekshirish uchun bitta savol ber».

**3-prompt, to‘liqlik:** «Jadvalda bo‘sh yoki mantiqsiz qiymat bormi (manfiy son, kelajak sanasi)? Ro‘yxat qil».

**4-prompt, xodimlar izohi:** «Quyidagi izohlardan hal qilinmagan muammolarni va mas’ulni ajratib ol. Muddat aytilmagan bo‘lsa “muddat yo‘q” de».

## Kirish va natija misoli

Shartli misol: kiritildi — lidlar 18 (o‘rtacha 25), qo‘ng‘iroqsiz 4, xarajat 600 000 so‘m, lid narxi 33 300 so‘m (o‘rtacha 24 000).

Natija: «Lidlar o‘rtachadan 28 foiz past, lid narxi qimmatlashgan. 4 ta lid qo‘ng‘iroqsiz — menejer 11:00 gacha bog‘lansin. Reklamani o‘zgartirishdan oldin qaysi e’lon to‘xtab qolganini tekshiring».

Agent sababni taxmin qilsa ham, uni «taxmin» deb belgilashni so‘rang.

## Raqamni qanday tekshirish

Model hisobda adashishi mumkin, shuning uchun yig‘indi va foizlarni jadval hisoblasin, agent faqat o‘qisin. Birinchi ikki haftada hisobotni manba bilan qo‘lda solishtiring. Har xabarda ma’lumot qaysi sana va soatdan olingani yozilsin. Manba ishlamay qolsa, hisobot nol ko‘rsatmasin, «ma’lumot kelmadi» desin: nol va yo‘q ma’lumot bir xil emas.

Mijoz ismi va telefonini modelga yubormang, faqat jamlangan raqamlar yetadi. Agentga o‘zgartirish huquqi bermang: [agent ruxsatlari](/blog/ai-agentga-qaysi-ruxsatlarni-bermaslik-kerak/).

## Jadvalni qanday tuzish

Har kun uchun bitta qator yozing va ustunlar nomini o‘zgartirmang: agent va formulalar aynan shu nomlarga tayanadi.

| Ustun | Namuna (shartli) | Qoida |
|---|---|---|
| sana | 2026-12-27 | bir xil format |
| lidlar | 18 | butun son |
| qo‘ng‘iroqsiz | 4 | CRM filtridan |
| xarajat_som | 600000 | faqat raqam |
| sotuv_soni | 3 | to‘lov kelganlari |
| izoh | yetkazib berish kechikdi | qisqa |

7 kunlik o‘rtachani formula bilan hisoblang: AVERAGE funksiyasi oxirgi yetti qatorni oladi. Lid narxi xarajatni lidlarga bo‘lish bilan chiqadi; lid nol bo‘lsa, formula xato bermasligi uchun shart qo‘ying. Valyuta aralashmasin: reklama dollarda, kassa so‘mda bo‘lsa, kurs ustunini alohida qo‘shing va qaysi kunning kursi ekanini yozing.

## Qayerda to‘xtab qoladi

Eng ko‘p uchraydigan nosozliklar: manba kaliti muddati tugashi, ustun nomining o‘zgartirilishi, xodim ma’lumotni kechikib kiritishi va limit. Har birida hisobot jimgina noto‘g‘ri bo‘lishi mumkin, shuning uchun xabar oxiriga «oxirgi yangilanish: sana va soat» qatorini qo‘shing. Oyda bir marta qo‘lda tekshiruv kuni belgilang va shu kuni uchta raqamni manba tizimining o‘zi bilan solishtiring.

Rahbar xabarni o‘qimay qo‘ygan bo‘lsa, bu ham signal: ko‘rsatkichlar kerakli qarorga bog‘lanmagan. Har ko‘rsatkich yonida «bu o‘zgarsa nima qilamiz» degan savolga javob bo‘lsin.

## Level Marketing tajribasi: hisobot qarorga olib borsin

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz. Mijozlarga oylik hisobotni ofisida shaxsan taqdim etamiz, mutaxassis mukofoti esa mijoz shartnomani uzaytirishiga bog‘liq.

Shu tajribadan kelib chiqqan maslahat: kunlik avtomatik xabar oylik tahlil o‘rnini bosmaydi, u muammoni erta ko‘rsatadi. Har hisobot bitta amal bilan tugasin. Lid narxini sohaga qarab o‘qing: kabinetlarimiz bo‘yicha o‘rtacha ta’limda $1,59, mebel va interyerda $4,39, elektronika do‘konlarida $0,39.

Lidga 30 daqiqada javob berish bizning me’yorimiz, shuning uchun «qo‘ng‘iroqsiz lidlar» qatorini eng tepaga qo‘ying. Reklama va hisobot zanjirini sozlash uchun [bepul auditga yoziling](/ariza/).

Yana bir amaliy maslahat: reklama va sotuv raqamlarini bitta xabarda yonma-yon ko‘rsating. Lidlar ko‘paysa-yu sotuv o‘zgarmasa, muammo reklamada emas, qabul qilishda bo‘lishi mumkin va buni ikki alohida hisobotda sezish qiyin.

## Bosqichma-bosqich joriy qilish

Birinchi haftada hisobotni qo‘lda, jadvalda to‘ldiring va rahbar qaysi qatorni o‘qiyotganini kuzating. Ikkinchi haftada manbalardan avtomatik yuklashni ulang. Uchinchi haftada agent xulosasini qo‘shing. To‘rtinchi haftada keraksiz ko‘rsatkichlarni o‘chiring. Shunday qilib, avtomatlashtirilgan narsa haqiqatan ham o‘qiladigan hisobot bo‘ladi.

Mas’ulni yozib qo‘ying: kim manbani tekshiradi, kim xabar kelmasa sabab qidiradi. Xato bildirishnomasi alohida chatga kelsin, aks holda jimlik «hammasi joyida» deb tushuniladi.

## Savol-javob

### Agent shartmi, oddiy avtomatlashtirish yetmaydimi?

Raqamlarni yuborishga oddiy skript yetadi. Agent izoh va matnli ma’lumot kerak bo‘lganda foydali.

### Qaysi soatda yuborish yaxshi?

Rahbar qaror qiladigan vaqtdan oldin, odatda ertalab yoki ish kuni oxirida.

### CRM bo‘lmasa-chi?

Xodimlar kunlik bitta shaklni to‘ldirsin, keyin avtomatlashtiring.

### Xarajati qancha?

Vosita tarifi va model so‘rovlariga bog‘liq; bir kunlik qisqa xulosa kam token sarflaydi, narxni rasmiy sahifadan tekshiring.

## Xulosa

Raqamni jadval hisoblasin, agent izohlasin, odam qaror qilsin. Qisqa shakl, to‘g‘ri manba va xato bildirishnomasi bilan boshlang. Qaysi ko‘rsatkichni kuzatishni aniqlash uchun bepul auditdan foydalaning.

## Shu mavzuda yana

- [Haftalik hisobot namuna: 1 varaqli tayyor shablon](/blog/haftalik-hisobot-namuna/)
- [Hisobot uchun sun’iy intellekt: haftalik hisobot shabloni](/blog/hisobot-uchun-suniy-intellekt/)
- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
