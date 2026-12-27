---
title: Reklama hisoboti uchun Google Sheets formulalari
description: Reklama hisoboti uchun Google Sheets formulalari: CTR, CPC, lid narxi, ROAS, SUMIFS va QUERY bilan kanal bo‘yicha yig‘ish, tayyor jadval va so‘mdagi misol.
date: 2026-12-27
slug: reklama-hisoboti-uchun-google-sheets-formulalari
type: article
tags: Google Sheets, reklama hisoboti, formulalar, analitika
key: reklama-hisoboti-uchun-google-sheets-formulalari
rubric: sotuv
cohort: biz3
---

Reklama hisoboti uchun Google Sheets formulalari olti raqamni chiqarishi kerak: CTR, bosish narxi, lid narxi, lidning sotuvga aylanishi, mijoz narxi va ROAS. Ular oddiy bo‘lish amallari, ustiga IFERROR qo‘yiladi. Kanallar bo‘yicha jamlash uchun SUMIFS yoki QUERY yetadi.

## Avval jadval tuzilishi

Bitta qator — bir kun, bir kanal, bir kampaniya. Xom ma’lumotni bitta «Data» varag‘ida saqlang, hisobot esa boshqa varaqda tursin.

| Ustun | Nima | Namuna qiymat |
|---|---|---|
| A | Sana | 2026-12-01 |
| B | Kanal | Meta |
| C | Kampaniya | Sinov darsi |
| D | Xarajat, so‘m | 200 000 |
| E | Ko‘rsatish | 13 000 |
| F | Bosish | 160 |
| G | Lid | 8 |
| H | Sotuv | 1 |
| I | Tushum, so‘m | 900 000 |

Ustun tartibini o‘zgartirmang va katakka «200 ming» deb yozmang: faqat son, aks holda formulalar ishlamaydi.

## Asosiy formulalar

Quyidagilar 2-qator uchun. Jadval sozlamalaringiz vergulli kasrdan foydalansa, argumentlar orasiga nuqtali vergul qo‘yiladi; vergul bilan ishlasa, «;» o‘rniga «,» yozing. Sozlamani [Google yordam sahifasida](https://support.google.com/docs/answer/58515?hl=en) ko‘rsatilganidek File → Settings orqali tekshirasiz.

| Ko‘rsatkich | Formula | Format |
|---|---|---|
| CTR | =IFERROR(F2/E2;0) | foiz |
| CPC, bosish narxi | =IFERROR(D2/F2;0) | so‘m |
| CPM | =IFERROR(D2/E2*1000;0) | so‘m |
| CPL, lid narxi | =IFERROR(D2/G2;0) | so‘m |
| Lid → sotuv | =IFERROR(H2/G2;0) | foiz |
| CAC, mijoz narxi | =IFERROR(D2/H2;0) | so‘m |
| ROAS | =IFERROR(I2/D2;0) | marta |

IFERROR bo‘linuvchi nol bo‘lganda xato yozuvi o‘rniga 0 qaytaradi. Ehtiyot bo‘ling: lid yo‘q kunda CPL 0 ko‘rinsa, bu «bepul» degani emas. Bunday kunlarda 0 o‘rniga bo‘sh qator "" qaytarsangiz, grafik ham adashtirmaydi.

## Kanal bo‘yicha jamlash: SUMIFS

[SUMIF va SUMIFS](https://support.google.com/docs/answer/3093583?hl=en) shartga mos qatorlarni qo‘shadi. Hisobot varag‘ida A2 katakda kanal nomi (Meta), B1 va C1 katakda davr boshi va oxiri bo‘lsa:

=SUMIFS(Data!D:D;Data!B:B;A2;Data!A:A;">="&$B$1;Data!A:A;"<="&$C$1)

Bu xarajatni beradi. Lid uchun D ustunini G ga, sotuv uchun H ga, tushum uchun I ga almashtiring. Keyin nisbiy ko‘rsatkichlarni **jami summalardan** hisoblang: kunlik CPL’larning o‘rtachasini olmang, bu noto‘g‘ri natija beradi.

## Bitta formulada butun hisobot: QUERY

[QUERY funksiyasi](https://support.google.com/docs/answer/3093343?hl=en) ma’lumotga so‘rov yuboradi:

=QUERY(Data!A1:I1000;"select B, sum(D), sum(F), sum(G), sum(H), sum(I) where B is not null group by B";1)

Kanallar avtomatik guruhlanadi, yangi kanal qo‘shilsa o‘zi paydo bo‘ladi. So‘rov ichidagi ustun harflari Data varag‘idagi harflarga mos kelishi shart.

## Misol: uch kanal, bir oy

Raqamlar shartli misol.

| Kanal | Xarajat | Lid | Sotuv | CPL | CAC | ROAS |
|---|---|---|---|---|---|---|
| Meta | 6 000 000 | 240 | 36 | 25 000 | 166 667 | 4,5 |
| Google | 4 000 000 | 100 | 20 | 40 000 | 200 000 | 4,5 |
| Telegram | 2 000 000 | 40 | 4 | 50 000 | 500 000 | 1,5 |
| Jami | 12 000 000 | 380 | 60 | 31 579 | 200 000 | 4,0 |

Tushum mos ravishda 27, 18 va 3 million so‘m. Telegram’da lid qimmat va sotuvga aylanishi 10 foiz, qolganlarda 15–20 foiz. Lekin ROAS foyda emas: 4,0 ROAS tovar tannarxi yuqori bo‘lsa zarar ham bo‘lishi mumkin.

## Level Marketing tajribasi: hisobot reja bilan boshlanadi

Level Marketing — Toshkentdagi marketing agentlik, 25 dan ortiq mutaxassis ishlaydi va oylik hisobot mijoz ofisida shaxsan taqdim etiladi. Ishimizning strategiya bosqichida reja va fakt yonma-yon turadi. Shu odatdan jadvalga maslahat: har ko‘rsatkich yoniga «reja» ustunini qo‘shing va farqni =IFERROR(fakt/reja-1;0) bilan foizda chiqaring. Rejasiz raqam yaxshi yoki yomonligini aytmaydi.

Solishtirish uchun mo‘ljal ham kerak: Meta kabinetlarimizdagi lid-forma reklamasida o‘rtacha lid narxi ta’limda 1,59 dollar, B2B va ishlab chiqarishda 1,89 dollar, ko‘chmas mulkda 2,02 dollar. Bu reklama raqamlari, sotuv emas, va sizning narxingiz boshqacha bo‘lishi mumkin. Hisobotingizni birga ko‘rib chiqish uchun [bepul auditga yozing](/ariza/).

Hisobotni yuritadigan odamni ham belgilang: kim qaysi kuni ma’lumot kiritadi va kim tekshiradi. Egasi bo‘lmagan jadval ikki haftada eskiradi, qaror esa eski raqam asosida qabul qilinadi.

## Hisobot ko‘rinishini sozlash

- Sarlavha qatorini va birinchi ustunni muzlatib qo‘ying.
- So‘m ustunlariga mingliklar ajratgichli format bering.
- Shartli formatlash bilan CPL chegaradan oshsa qizil rang chiqaring.
- Izoh ustunida nima o‘zgartirilganini yozing: «10-kuni yangi video», «15-kuni byudjet oshdi».
- Boshqa fayldan ma’lumot olish kerak bo‘lsa, [IMPORTRANGE](https://support.google.com/docs/answer/3093340?hl=en) ishlating va kimga ruxsat berganingizni nazorat qiling: mijoz telefonlari bor faylni ochiq havola bilan ulashmang.

## Haftalik solishtirish formulasi

Egasi odatda bitta savol beradi: bu hafta o‘tgan haftaga nisbatan yaxshiroqmi? Buning uchun hisobot varag‘ida joriy davr boshi va oxirini B1 va C1 ga, oldingi davrnikini B2 va C2 ga yozing. Har davr uchun SUMIFS bilan xarajat va lidni alohida oling, keyin lid narxini bo‘lib chiqaring. O‘zgarish foizi: =IFERROR(joriy/oldingi-1;0).

| Ko‘rsatkich (shartli) | O‘tgan hafta | Bu hafta | O‘zgarish |
|---|---|---|---|
| Xarajat | 1 500 000 | 1 800 000 | +20% |
| Lid | 60 | 63 | +5% |
| Lid narxi | 25 000 | 28 571 | +14% |

Jadval darhol ko‘rsatadi: byudjet 20 foizga oshdi, lidlar esa atigi 5 foizga. Bu holatda byudjetni yana ko‘tarishdan oldin qaysi kampaniya qo‘shimcha pulni yeb ketganini tekshirish kerak. Teskari holat ham bo‘ladi: xarajat kamaygan, lid narxi tushgan, lekin lid soni rejadan past. Shuning uchun uchala qatorni birga o‘qing.

## Ma’lumotni tekshirish uchun yordamchi formulalar

Hisobot xato bo‘lsa, sabab ko‘pincha kiritishda. Data varag‘ida bitta «Tekshiruv» ustuni oching: =IF(F2>E2;"bosish ko‘rsatishdan ko‘p";IF(H2>G2;"sotuv liddan ko‘p";"")). Sotuv lid tushganidan keyinroq sodir bo‘lsa, u boshqa kunga yozilishi mumkin, shuning uchun bunday qatorni xato deb o‘chirmang, izoh yozing. Kanal nomlarini bir xil saqlash uchun B ustuniga ochiluvchi ro‘yxat (Data → Data validation) qo‘ying: «Meta» va «meta » ikki xil kanal bo‘lib ko‘rinmasin.

## Savol-javob

### Nima uchun formula xato beradi?

Ko‘pincha argument ajratgichi sozlamaga mos kelmaydi yoki son matn ko‘rinishida kiritilgan.

### ROAS va ROI bir xilmi?

Yo‘q. ROAS tushumni reklama xarajatiga bo‘ladi, ROI esa foydani hisobga oladi.

### Meta dollarda yechsa, so‘mga qanday o‘tkazaman?

Kurs ustunini alohida qo‘shing va har qatorda qaysi kurs ishlatilganini saqlang. Kursni bankingiz yoki cbu.uz’dan oling.

### Sotuvni qayerdan olaman?

CRM yoki sotuvchi jadvalidan. Lidga manba yozilmasa, kanal bo‘yicha sotuv hisobi chiqmaydi.

## Xulosa

Yaxshi hisobot uch qismdan iborat: toza xom ma’lumot, IFERROR bilan nisbiy ko‘rsatkichlar va SUMIFS yoki QUERY yig‘indisi. Unga reja va izoh ustunlarini qo‘shsangiz, jadval qaror qabul qilishga yaraydi.

## Shu mavzuda yana

- [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/)
