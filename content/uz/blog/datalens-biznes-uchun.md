---
title: DataLens nima: Google Sheet’dan marketing dashboard yig‘ish
description: Yandex DataLens nima, qaysi manbalarga ulanadi va Google Sheet’dagi xarajat, lid va CPL jadvalidan qadamma-qadam dashboard qanday yig‘iladi. Looker Studio bilan taqqos.
date: 2026-12-12
slug: datalens-biznes-uchun
type: article
tags: datalens, yandex datalens, dashboard, google sheets, marketing hisoboti
key: datalens-biznes-uchun
rubric: biznes
---

DataLens — Yandex Cloud’ning BI-xizmati: jadval, baza yoki Yandex Metrika ma’lumotlaridan grafiklar va dashboard yig‘adigan bulutli vosita. Yandex rasmiy narx sahifasida u yakka foydalanuvchi uchun bepul ekanini, jamoa uchun esa o‘rindiq (seat) bo‘yicha pullik ekanini yozadi. Marketologga u asosan bitta ish uchun kerak: reklama xarajati, lid va lid narxini bir sahifada ko‘rsatish.

## DataLens nima va kim ishlab chiqargan

DataLens — Yandex Cloud ichidagi mahsulot (hujjatlar yandex.cloud/ru/docs/datalens da). U ma’lumotni uch qatlamda ishlatadi: ulanish (connection), to‘plam (dataset) va grafik/dashboard. Ya’ni avval manbaga ulanasiz, keyin maydonlarni (xarajat, lid, kampaniya) tavsiflaysiz, so‘ng grafik chizasiz.

Rasmiy hujjatlarga ko‘ra ulanishlar orasida Google Sheets, Yandex Metrika, ClickHouse, PostgreSQL va fayllar (CSV) bor. Fayl sifatida yuklanadigan CSV hajmi 200 MB bilan cheklangan (2026-yil dekabr holatiga, yandex.cloud/ru/docs/datalens/concepts/limits). Qo‘shimcha ravishda Yandex DataLens’ning ochiq kodli (open source) versiyasi ham chiqarilgan: uni o‘z serveringizga o‘rnatish mumkin, lekin bu dasturchi talab qiladi. Joriy holatni github.com/datalens-tech sahifasida tekshiring.

## DataLens narxi: bepulmi yoki pullikmi

Yandex Cloud narx sahifasida shunday yozilgan: DataLens yakka foydalanuvchilar uchun bepul; jamoalar o‘rindiqlar soniga qarab to‘laydi, har bir foydalanuvchi uchun bitta o‘rindiq kerak. Yangi mijozlarga jamoa imkoniyatlari uchun 15 kunlik sinov beriladi, to‘lov hisobi bog‘lansa 30 kungacha cho‘ziladi. Xususiy joylashtirilgan (embedded) grafiklar uchun o‘rindiq boshiga oyiga 2000 so‘rov limiti bor.

Sahifadagi tarif tuzilmasi “Community”/“Business” nomlari bilan emas, o‘rindiq modeli bilan berilgan; shuning uchun nomlar bo‘yicha taqqoslash yozmaymiz. Aniq summa va O‘zbekistondan to‘lov imkoniyati hududga bog‘liq: bu haqda yandex.cloud narx sahifasini o‘zingiz oching va to‘lov usullarini tekshiring. Biz to‘lov ishlashini va’da qilmaymiz.

## DataLens login: O‘zbekistondan kirish

DataLens login uchun Yandex hisobi kerak. Yandex Cloud’da tashkilot (organization) yaratiladi va DataLens’ning bitta nusxasi tashkilot yoki bulutga bog‘lanadi. O‘zbekistondan ro‘yxatdan o‘tish va to‘lov bo‘yicha rasmiy hujjatda aniq ma’lumot topa olmadik; bepul yakka foydalanuvchi rejimini sinab ko‘rib, keyin jamoa uchun qaror qiling.

## DataLens AI: Neyroanalitik nima qiladi

Hujjatlarda “Neuroanalyst” (Neyroanalitik) funksiyasi tilga olinadi: u grafik ma’lumotlari asosida tahlil qilishga yordam beradi. Cheklovlar rasmiy: avtorizatsiyadan o‘tgan foydalanuvchiga oyiga 2000 so‘rov, avtorizatsiyasiz (embedded, ommaviy) obyektlar uchun nusxaga oyiga 10 000 so‘rov. Funksiya aynan nimani tahlil qilishi va qaysi tillarda ishlashi tez-tez o‘zgaradi; ishlatishdan oldin rasmiy hujjatlarni o‘qing. “DataLens MCP” kabi qo‘shimcha qidiruvlarda rasmiy tasdiq topa olmadik, shuning uchun ularni yozmaymiz.

## Qadamma-qadam: Google Sheet’dan marketing dashboard

Maqsad: kampaniya bo‘yicha xarajat, lid va lid narxi (CPL) bitta sahifada.

**1-qadam. Jadvalni tayyorlang.** Google Sheet’da bir qatorga bir kun va bir kampaniya yozing:

| sana | kampaniya | kanal | xarajat_usd | lid |
|---|---|---|---|---|
| 2026-12-01 | Kurs_A | Meta | 12 | 9 |
| 2026-12-01 | Kurs_B | Meta | 8 | 3 |
| 2026-12-02 | Kurs_A | Meta | 15 | 11 |

Sarlavhalar lotin harflarda, bo‘shliqsiz; bir ustunga bitta tur ma’lumot; jami qatorini jadvalga qo‘shmang, aks holda hisob ikki marta sanaladi.

**2-qadam. Ulanish.** DataLens’da yangi ulanish yarating, turi “Google Sheets”; havolani qo‘ying. Ulanish ruxsatlarini (jadvalga kirish huquqi) ulanish ekranida ko‘rsatilgan talabga muvofiq sozlang.

**3-qadam. Dataset.** Ulanishdan dataset yarating. Maydon turlarini tekshiring: sana — sana, xarajat va lid — raqam.

**4-qadam. CPL maydoni.** Hisoblangan maydon qo‘shing: CPL = SUM([xarajat_usd]) / SUM([lid]). Muhim: CPL ustunini jadvalning o‘zida qator-qator hisoblab, keyin o‘rtachasini olmang. Kunlik CPL’lar o‘rtachasi umumiy CPL’ga teng emas.

Shartli misol: Kurs_A 2 kun: xarajat $27, lid 20 — CPL $1,35. Kurs_B: $8 va 3 lid — $2,67. Qatorlar o‘rtachasi (1,33 va 2,67) bo‘yicha “o‘rtacha” 2,00 chiqadi, to‘g‘ri umumiy CPL esa 35/23 = $1,52.

**5-qadam. Grafiklar.** Uchta grafik yetarli: (a) kunlar bo‘yicha xarajat va lid (chiziq); (b) kampaniya bo‘yicha CPL (ustun); (c) kanal bo‘yicha jami (jadval). Filtr sifatida sana va kampaniya qo‘shing.

**6-qadam. Dashboard.** Grafiklarni dashboard’ga joylang, tepaga uchta raqam qo‘ying: jami xarajat, jami lid, umumiy CPL. Havola orqali ulashing.

Bu sxemaning mantig‘i [marketing dashboard](/blog/marketing-dashboard/) maqolasida batafsil berilgan; Google Sheets’ning o‘zida lidlar bilan ishlash uchun [Google Sheets marketolog uchun](/blog/google-sheets-marketolog-uchun/) maqolasiga qarang.

## DataLens, Looker Studio va Power BI: tanlov jadvali

| Mezon | DataLens | Looker Studio | Power BI |
|---|---|---|---|
| Ishlab chiqaruvchi | Yandex Cloud | Google | Microsoft |
| Google Sheets ulanishi | bor (rasmiy ro‘yxatda) | bor (Google mahsuloti) | rasmiy ro‘yxatda tekshiring |
| Yandex Metrika | bor (rasmiy ro‘yxatda) | rasmiy ro‘yxatda tekshiring | rasmiy ro‘yxatda tekshiring |
| Narx modeli | yakka bepul, jamoa o‘rindiq bo‘yicha | rasmiy sahifada tekshiring | rasmiy sahifada tekshiring |
| O‘zbekistonda to‘lov | tekshirish kerak | tekshirish kerak | tekshirish kerak |

“Tekshiring” kataklari ataylab shunday qoldirilgan: biz ularni rasmiy sahifalardan tasdiqlay olmadik, narx va to‘lov shartlari esa tez o‘zgaradi. Looker Studio bilan qadamlar [Looker Studio’da hisobot](/blog/looker-studio-hisobot/) maqolasida, Power BI bo‘yicha — [Power BI Copilot nima](/blog/power-bi-copilot-biznes-uchun/) maqolasida.

## Level Marketing tajribasi: dashboardga qaysi raqam kerak

Level Marketing — Toshkentdagi 3 yoshli marketing agentligi: 25+ mutaxassis, 200 dan ortiq loyiha, Meta kabinetlarida $700 000 dan ortiq reklama byudjeti boshqarilgan. Ish jarayonimiz 6 qadamdan iborat: brif va A nuqtasi, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqtasi. Oylik hisobot mijoz ofisida shaxsan taqdim etiladi. Dashboard aynan “reja va fakt”ni ko‘rsatsa, foydali bo‘ladi.

Quyidagi raqamlar reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma reklamasi), sotuv emas. Dashboardingizdagi CPL’ni shu mezonlar bilan solishtiring:

| Soha | O‘rtacha CPL |
|---|---|
| Ta’lim | $1,59 |
| Klinika va tibbiyot | $0,49 |
| Mebel va interer | $4,39 |
| Ko‘chmas mulk | $2,02 |

Amaliy qoidalar: birinchidan, CPL’ni shahar bo‘yicha ajrating: kabinetlarimizda ta’limda Toshkent $1,27, viloyatlar $2,13 (tibbiyotda farq deyarli yo‘q). Aralash o‘rtacha ikki xil auditoriyani yashiradi, shuning uchun dashboardga “hudud” ustunini qo‘shing. Ikkinchidan, lid narxi sotuv emas: CPL tushsa-yu, javob berilmagan lid ko‘paysa, foyda tushadi. Shuning uchun jadvalga “bog‘lanilgan” ustunini ham qo‘shing. Uchinchidan, 30 daqiqa ichida javob berish — bizning standartimiz, uni ham dashboardda ko‘rish mumkin.

To‘rtinchidan, dashboardga ko‘p grafik qo‘shish o‘rniga har oy bitta savolga javob beradigan raqam qoldiring: “reja bo‘yicha qancha lid kutgandik, qancha oldik, farq nimadan?”. Reja va fakt ustunlari yonma-yon turmasa, dashboard chiroyli rasm bo‘lib qoladi. Beshinchidan, keyingi oyga qaror dashboarddan chiqishi kerak: qaysi kampaniya o‘chadi, qaysi biri byudjet oladi. Agar raqamdan keyin qaror kelmasa, o‘sha grafik ortiqcha.

Dashboardingizni birgalikda ko‘rib chiqamiz: [bepul audit](/ariza/) uchun ariza qoldiring.

## Dashboardni har hafta qanday o‘qish kerak

Dushanba kuni 10 daqiqa ajrating va tartib bilan javob bering:

1. Jami xarajat rejadan oshdimi? Oshgan bo‘lsa, qaysi kampaniya hisobiga?
2. Umumiy CPL o‘tgan haftadan qancha o‘zgardi? 20% dan ko‘p o‘zgarish — sabab qidirish signali (bu qoidani shartli deb qabul qiling, o‘z nisbatingizni belgilang).
3. Qaysi kampaniyada xarajat bor-u, lid yo‘q? Uni to‘xtatish yoki kreativni almashtirish masalasi.
4. Lidlar sotuv bo‘limiga yetib bordimi? “Bog‘lanilgan” ustuni bilan solishtiring.

Shu to‘rt savol bo‘lmasa, dashboard ochilmay qoladi.

## Yandex Metrika bilan ulash

DataLens’ning kuchli tomoni — Yandex Metrika’ga to‘g‘ridan-to‘g‘ri ulanish. Sayt tashrifi va maqsadlarni Metrika’da sozlang ([Yandex Metrika sozlash](/blog/yandex-metrika-sozlash/)), keyin DataLens’da shu hisoblagich uchun ulanish yarating va tashrif manbai bo‘yicha lidlarni xarajat jadvali bilan bitta dashboardda ko‘rsating. Ikki manbani birlashtirish uchun umumiy kalit (masalan, kampaniya nomi yoki UTM) kerak: shu sababdan UTM nomlarini bir xil yozing.

## Qachon DataLens kerak emas

- Kuniga 3–5 ta lid bo‘lsa, Google Sheet o‘zi yetarli.
- Barcha reklama Google ekotizimida bo‘lsa, Looker Studio qulayroq bo‘lishi mumkin.
- Mijoz ma’lumotlarini (ism, telefon) dashboardga qo‘ymang: hisobotga faqat jamlangan sonlar kerak. Shaxsiy ma’lumotlar qoidalari — [mijozlar bazasi va shaxsga doir ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasida.

## Savol-javob

### DataLens nima?

Yandex Cloud’ning bulutli BI-xizmati: jadval va bazalardan grafik hamda dashboard yig‘adi.

### DataLens bepulmi?

Rasmiy narx sahifasiga ko‘ra yakka foydalanuvchi uchun bepul, jamoalar o‘rindiq bo‘yicha to‘laydi. Joriy shartlarni sahifada tekshiring.

### DataLens open source versiyasi bormi?

Ha, Yandex ochiq kodli versiyani ham e’lon qilgan; uni o‘rnatish dasturchi ishi. Holatini github.com/datalens-tech’da ko‘ring.

### Google Sheets bilan ishlaydimi?

Ha, Google Sheets rasmiy ulanishlar ro‘yxatida bor.

## Xulosa

DataLens kichik jamoa uchun qulay: Google Sheet’ga yozilgan xarajat va lidlarni bir sahifaga yig‘adi, Yandex Metrika bilan ulanadi. Avval jadvalni to‘g‘ri tuzing (bir qator — bir kun va kampaniya), CPL’ni summa bo‘yicha hisoblang va hududni ajrating. Dashboardni reklama natijasi bilan solishtirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/)
- [Looker Studio’da biznes egasi uchun hisobot: qadamma-qadam](/blog/looker-studio-hisobot/)
- [Power BI Copilot nima: talablar, narx va 3 ta biznes vazifa](/blog/power-bi-copilot-biznes-uchun/)
