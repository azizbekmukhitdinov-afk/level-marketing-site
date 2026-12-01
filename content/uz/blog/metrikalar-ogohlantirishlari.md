---
title: Metrika ogohlantirishlari: CPL, lidlar va konversiya chegaralari
description: Normal diapazonni tarixdan qanday olish, CPL, lid soni, konversiya va javob vaqti uchun chegaralar, kim reaksiya qiladi va Google Sheets’da oddiy ogohlantirish.
date: 2026-12-01
slug: metrikalar-ogohlantirishlari
type: article
tags: analitika, CPL, ogohlantirish, Google Sheets, KPI
key: metrikalar-ogohlantirishlari
rubric: biznes
---

Ko‘p biznesda muammo oylik hisobotda ko‘rinadi: lid narxi uch hafta oldin ikki baravar oshgan, forma esa besh kun ishlamagan. Ogohlantirish tizimi shu kechikishni yo‘qotadi: har bir muhim raqam uchun «normal» chegara belgilanadi va raqam undan chiqsa, aniq bir odam aniq bir tekshiruvni boshlaydi. Bu maqolada chegaralarni tarixdan qanday olish, qaysi metrikalarni kuzatish va hammasini oddiy jadvalda qanday yig‘ishni ko‘rib chiqamiz.

## Nega ogohlantirish dashborddan farq qiladi

Dashbord savolga javob beradi, lekin uni kimdir ochishi kerak. Ogohlantirish esa o‘zi keladi va faqat g‘ayrioddiy holatda keladi. Shuning uchun ularning vazifasi har xil:

- **Dashbord** — vaziyatni tushunish uchun: tendensiya, kanallar, plan va fakt.
- **Ogohlantirish** — tez harakat uchun: «bugun nimadir buzildi, kim tekshiradi».

Yaxshi ogohlantirish uchta shartga javob beradi: u kamdan-kam keladi (aks holda hamma unga e’tibor bermay qo‘yadi), u aniq odamga yo‘naltirilgan va u bilan birga birinchi qadam yozilgan. «CPL oshdi» degan xabar foydasiz. «CPL ketma-ket ikki kun 55 000 so‘mdan yuqori — targetolog to‘lov, moderatsiya va kreativ chastotasini tekshirsin» degan xabar ishlaydi.

## Normal diapazonni tarixdan qanday olish

Chegarani «his bilan» qo‘ymang. Oxirgi 8–12 haftalik ma’lumotni oling va undan diapazon hisoblang. Bu yerda o‘rtacha qiymat emas, mediana va persentillar kerak, chunki bitta g‘alati kun o‘rtachani buzadi. Bu haqda batafsil: [o‘rtacha va mediana farqi](/blog/ortacha-va-mediana/).

Oddiy usul:

1. Har kun yoki har hafta uchun metrikani yozing (masalan, kunlik CPL).
2. Medianani toping — bu «odatdagi» qiymat.
3. 10- va 90-persentilni toping — bu «normal» koridor. Kunlarning taxminan 80% shu oraliqda bo‘ladi.
4. Sariq chegara = 90-persentil (yomon tomonga). Qizil chegara = mediana va 90-persentil orasidagi masofani yana bir marta qo‘shish.

Ikkita tuzatish muhim. Birinchisi — hafta kunlari: dam olish kunlari lid kam bo‘lsa, yakshanbani dushanba bilan solishtirmang, har kun turini alohida hisoblang yoki haftalik raqam bilan ishlang. Ikkinchisi — mavsum: bayram oldidan yoki yozgi pasayishda koridor siljiydi. Agar sizda [mavsumiylik indeksi](/blog/mavsumiylik-indeksi/) bo‘lsa, chegarani shu indeksga ko‘paytiring.

## Qaysi metrikalarga chegara kerak

Hamma narsaga ogohlantirish qo‘ymang. Kichik va o‘rta biznes uchun to‘rt-besh metrika yetarli:

| Metrika | Davr | Qachon signal | Kim reaksiya qiladi | Birinchi tekshiruv |
|---|---|---|---|---|
| CPL (lid narxi) | kunlik, 2 kun ketma-ket | 90-persentildan yuqori | Targetolog | To‘lov, moderatsiya, chastota, auditoriya |
| Lidlar soni | kunlik | 10-persentildan past yoki nol | Targetolog + administrator | Forma, sayt, integratsiya, byudjet |
| Lid → sotuv konversiyasi | haftalik | mediana – 30% dan past | Sotuv rahbari | Lid sifati, menejer, narx |
| Birinchi javob vaqti | kunlik | belgilangan me’yordan oshsa | Sotuv rahbari | Smena, navbat, bildirishnomalar |
| Kunlik sarf | kunlik | plandan ±25% | Targetolog | Byudjet sozlamalari, kampaniya holati |

Bir nechta izoh:

- **CPL** bitta kun uchun shovqinli. Shuning uchun signalni «ketma-ket ikki kun» qoidasi bilan bering. CPL’ning o‘zi haqida: [lid narxi va uni kamaytirish](/blog/lid-narxi-cpl-qanday-kamaytirish/).
- **Lidlar soni nol** — eng muhim ogohlantirish. Odatda bu reklama emas, texnik nosozlik: forma, integratsiya yoki CRM. Kabinetda lid bor-u CRM’da yo‘q bo‘lsa, [kabinet va CRM farqi](/blog/kabinet-va-crm-lidlar/) bo‘yicha tekshiring.
- **Konversiya** kichik sonlarda sakraydi. Haftasiga 15 ta lid bo‘lsa, 2 ta sotuv bilan 4 ta sotuv o‘rtasidagi farq tasodif bo‘lishi mumkin. Konversiya uchun kamida 30–50 lidli davrni oling.
- **Javob vaqti** — tarixdan emas, standartdan olinadi. Masalan, Level Marketing’da lidga 30 daqiqa ichida javob berish qoidasi bor. Nega bu sotuvga ta’sir qiladi: [arizaga javob berish tezligi](/blog/arizaga-javob-tezligi/).

## Shartli misol: CPL chegarasini hisoblash

Shartli misol. Ta’lim markazi oxirgi 10 haftada kunlik CPL’ni yozib borgan. Saralangan qiymatlardan:

- mediana: 38 000 so‘m;
- 10-persentil: 31 000 so‘m;
- 90-persentil: 47 000 so‘m.

Chegaralar:

- **Yashil:** 47 000 so‘mgacha — hech narsa qilinmaydi.
- **Sariq:** 47 000 dan yuqori, ketma-ket ikki kun — targetolog kun oxirigacha sababni yozadi.
- **Qizil:** 38 000 + 2 × (47 000 – 38 000) = 56 000 so‘mdan yuqori — o‘sha kuni harakat: kreativni almashtirish yoki kampaniyani qayta ko‘rib chiqish.

Lidlar soni uchun: kunlik mediana 24 ta, 10-persentil 15 ta. Qoidalar: 15 tadan kam — sariq, 8 tadan kam yoki soat 14:00 gacha bitta ham lid yo‘q — qizil, darhol forma va integratsiya tekshiriladi.

Endi pul ma’nosida. Kuniga 900 000 so‘m sarf bilan CPL 38 000 dan 56 000 ga ko‘tarilsa, kuniga taxminan 24 o‘rniga 16 ta lid keladi. Ogohlantirishsiz bu holat hisobotgacha 10 kun davom etsa — 80 ta lid yo‘qotiladi. Lid → sotuv konversiyasi 10% bo‘lsa, bu 8 ta sotuv. Bitta ogohlantirish qoidasi shu yo‘qotishni bir-ikki kunga qisqartiradi.

## Kim va qanday reaksiya qiladi

Ogohlantirishning yarmi — texnika, yarmi — tartib. Har bir qoida uchun uch narsani yozing:

- **Egasi.** Bitta odam, guruh emas. «Marketing bo‘limi» degan javob — hech kim degani.
- **Muddat.** Sariq — kun oxirigacha izoh. Qizil — 2 soat ichida birinchi harakat.
- **Birinchi uchta tekshiruv.** Masalan, lidlar nol bo‘lsa: (1) saytdagi formani o‘zingiz to‘ldiring; (2) reklama kabinetida kampaniya va to‘lov holatini ko‘ring; (3) integratsiya yoki CRM’ga test lid tushdimi.

Ogohlantirish yopilganda sababi bir qatorda yoziladi: «karta limiti», «kreativ charchagan», «bayram kuni». Bir oydan keyin bu jurnal eng foydali hujjatga aylanadi: qaysi muammo qayta-qayta takrorlanayotgani ko‘rinadi va uni tizim darajasida yopish mumkin.

## Google Sheets’da oddiy ogohlantirish

Maxsus servis shart emas. Bitta jadval yetarli:

| Ustun | Mazmuni |
|---|---|
| A | Sana |
| B | Sarf |
| C | Lidlar |
| D | CPL = B / C |
| E | Mediana (oxirgi 70 kun) |
| F | 90-persentil |
| G | Holat: «yashil / sariq / qizil» |

Formulalar g‘oyasi: E ustunida `MEDIAN` oxirgi 70 qatorga, F ustunida `PERCENTILE` 0,9 bilan, G ustunida `IF` bilan holat. Keyin shartli formatlash: sariq va qizil kataklar rangga bo‘yaladi. Kim kerak bo‘lsa, ertalab bitta ustunga qaraydi — bu besh soniya oladi.

Keyingi bosqich — avtomatik xabar. Google Sheets’da Apps Script bilan holat «qizil» bo‘lganda pochtaga xat yuborish mumkin, Telegram bot orqali xabar yuborish ham texnik jihatdan qiyin emas. Lekin avval qo‘lda bir oy ishlating: chegaralar to‘g‘ri tanlanganini shunda ko‘rasiz.

Ma’lumot manbai muhim. CPL reklama kabinetidan, lidlar soni esa CRM’dan olinsa yaxshi: kabinetda lid bor-u CRM’da yo‘q bo‘lsa, bu o‘zi bir ogohlantirish.

## Ko‘p uchraydigan xatolar

- **Juda ko‘p qoida.** Kuniga o‘nta xabar kelsa, bir haftada hech kim o‘qimaydi. 5 tadan boshlang.
- **Mutlaq chegara.** «CPL 50 000 dan yuqori — yomon» qoidasi mavsumni hisobga olmaydi. Diapazonni tarixdan oling va har chorakda yangilang.
- **Bir kunlik shovqinga reaksiya.** CPL bir kun oshdi — kampaniya o‘chirildi — o‘rganish bosqichi qaytadan. Ikki kunlik qoida shunday asabiy qarorlardan saqlaydi.
- **Egasiz ogohlantirish.** Umumiy guruhga tushgan xabarni hamma ko‘radi, hech kim bajarmaydi.
- **Faqat yomon tomonga qarash.** CPL keskin tushib, lidlar ikki barobar oshsa — bu ham signal: ko‘pincha spam yoki noto‘g‘ri auditoriya. Sifatni tekshiring.

Qaysi ko‘rsatkichlar umuman kuzatishga arziydi, qaysilari faqat chiroyli ko‘rinadi — bu haqda [KPI nima](/blog/kpi-nima/) maqolasida.

## Savol-javob

### Tarix kam bo‘lsa, chegarani qanday qo‘yish mumkin?

4 haftadan kam ma’lumot bo‘lsa, vaqtinchalik chegara qo‘ying: rejadagi CPL’dan +30% sariq, +60% qizil. Har hafta yangi ma’lumot qo‘shib, 8 haftadan keyin persentil usuliga o‘ting.

### Kunlik yoki haftalik ogohlantirish yaxshiroqmi?

Texnik nosozliklar (lid nol, sarf to‘xtadi) uchun — kunlik, hatto kun ichida. Samaradorlik metrikalari (konversiya, sotuv narxi) uchun — haftalik, chunki kunlik sonlar juda kichik.

### Platformaning o‘z ogohlantirishlari yetarli emasmi?

Reklama kabinetlaridagi qoidalar faqat o‘sha platformani ko‘radi. Ular CRM’dagi sotuvni, javob vaqtini va menejer ishini bilmaydi. Ularni qo‘shimcha sifatida ishlating, lekin asosiy jadval kabinet va CRM’ni birlashtirishi kerak.

### Chegaralarni qanchalik tez-tez yangilash kerak?

Har chorakda bir marta yoki biznesda katta o‘zgarish bo‘lganda: yangi mahsulot, narx o‘zgarishi, yangi kanal. Eski chegara bilan yangi vaziyatni baholash noto‘g‘ri signal beradi.

## Xulosa

Ogohlantirish — bu murakkab dasturiy ta’minot emas, kelishilgan qoidalar: tarixdan olingan normal koridor, ikki darajali chegara, aniq ega va birinchi uchta tekshiruv. Bir oyda shu tizim qo‘lda ishlasa, keyin uni avtomatlashtirish oson. Agar reklama va CRM raqamlaringiz bir joyga yig‘ilmagan bo‘lsa, Level Marketing’ning bepul auditidan boshlang: qaysi metrikalar kuzatilishi va qayerda ma’lumot yo‘qolayotganini birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/)
- [AI bilan reklama hisoboti tahlili: anomaliyalar, CPL va qarorlar](/blog/ai-bilan-reklama-hisoboti-tahlili/)
- [Arizaga javob berish tezligi sotuvga qanday ta'sir qiladi](/blog/arizaga-javob-tezligi/)
