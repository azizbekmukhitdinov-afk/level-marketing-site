---
title: Google Sheets’da CRM shablon: ustunlar, formulalar va tartib
description: Google Sheets’da CRM shablon: tayyor ustunlar ro‘yxati, status va ogohlantirish formulalari, himoya, filtrlar va qachon CRM’ga o‘tish.
date: 2026-12-26
slug: google-sheetsda-crm-shablon
type: article
tags: Google Sheets, CRM shablon, lidlar jadvali, kichik biznes, sotuv
key: google-sheetsda-crm-shablon
rubric: sotuv
cohort: biz2
---

Google Sheets’da CRM shablon — har bir ariza bitta qator bo‘lib yoziladigan jadval: sana, manba, ism, telefon, status, mas’ul, keyingi aloqa sanasi va summa. Kuniga 10–20 tagacha ariza bo‘lgan kichik biznes uchun shu yetadi; formulalar kechikkan aloqalarni va konversiyani o‘zi ko‘rsatadi.

## Shablonda qaysi varaqlar bo‘ladi

Uchta varaq kifoya: arizalar, ro‘yxatlar va hisobot. Ko‘p varaq jadvalni chalkashtiradi.

| Varaq | Nima saqlanadi |
|---|---|
| Arizalar | Har qator bitta lid |
| Ro‘yxatlar | Status, manba, xodimlar nomi |
| Hisobot | Jami va konversiya formulalari |

## Arizalar varag‘i ustunlari

Quyidagi ro‘yxatni birinchi qatorga ko‘chiring (A dan K gacha).

| Ustun | Nomi | Misol |
|---|---|---|
| A | Sana | 05.12.2026 |
| B | Manba | Instagram |
| C | Ism | Sardor |
| D | Telefon | +998 90 000 00 00 |
| E | Ehtiyoj | Qidirayotgan xizmat |
| F | Mas’ul | Nigora |
| G | Status | Yangi |
| H | Keyingi aloqa | 07.12.2026 |
| I | Summa | 1 500 000 |
| J | Rad sababi | narx |
| K | Izoh | «kechqurun qo‘ng‘iroq qilsin» |

Statuslar: Yangi, Bog‘lanildi, Uchrashuv, Taklif, Sotildi, Rad. Ma’nosini hamma bir xil tushunishi uchun [lid statuslari](/blog/crm-lid-statuslari/) tartibiga qarang.

## Ro‘yxat, himoya va filtrlar

Status va manba qo‘lda yozilmasin: aks holda «Instagram», «instagram» va «insta» uch manba bo‘lib chiqadi. Google Sheets’da ochiladigan ro‘yxat yaratish [rasmiy yordam sahifasida](https://support.google.com/docs/answer/186103) tushuntirilgan. Formulali ustun va varaqlarni tasodifan o‘chirishdan [himoyalash](https://support.google.com/docs/answer/1218656) mumkin, xodimlar esa o‘z qatorlarini ko‘rishi uchun [filtr ko‘rinishlari](https://support.google.com/docs/answer/3540681)dan foydalaning. Jadvalga kirishni faqat kerakli odamlarga bering, «havolasi bor hamma» rejimini o‘chiring.

## Tayyor formulalar

Formulalar status va sanalar ustunlariga mo‘ljallangan. Jadvalingizda ajratuvchi boshqacha bo‘lsa (vergul o‘rniga nuqtali vergul), moslang.

- Bog‘lanilmagan yangi arizalar soni: `=COUNTIFS(G:G,"Yangi")`
- Sotuvlar soni: `=COUNTIF(G:G,"Sotildi")`
- Konversiya: `=COUNTIF(G:G,"Sotildi")/(COUNTA(A:A)-1)`
- Muddati o‘tgan aloqalar: `=COUNTIFS(H:H,"<"&TODAY(),G:G,"<>Sotildi",G:G,"<>Rad",H:H,"<>")`
- Manba bo‘yicha sotuv summasi: `=SUMIFS(I:I,B:B,"Instagram",G:G,"Sotildi")`

Konversiya katagiga foiz formatini bering. Muddati o‘tgan qatorlarni ranglash uchun shartli formatlashda `=AND($H2<>"",$H2<TODAY(),$G2<>"Sotildi",$G2<>"Rad")` shartini qo‘ying.

## Level Marketing tajribasi: jadval ham nazorat talab qiladi

Level Marketing — Toshkentdagi marketing agentlik, 3 yildan beri ishlaymiz va 25 dan ortiq mutaxassisimiz bor. Ish jarayonimiz olti bosqich: brif, strategiya, kontent, ishga tushirish, optimizatsiya va hisobot; hisobotda reklama natijasi va sotuv yo‘li birga ko‘rinsin, deb maslahat beramiz — buning uchun manba ustuni shart. Lidga 30 daqiqa ichida javob berish amaliy qoidamiz. O‘zimizda esa qo‘ng‘iroq qilinmagan lidlarni eslatadigan AI yordamchili CRM ishlaydi; jadvalda shu vazifani yuqoridagi «muddati o‘tgan» formulasi va kunlik tekshiruv bajaradi. Reklama arizalari jadvalingizga to‘g‘ri tushayotganini tekshirishni xohlasangiz, [bepul audit so‘rang](/ariza/).

Kichik biznesga maslahatimiz: avval jadvalda jarayonni yo‘lga qo‘ying, keyin qimmat dasturga o‘ting, chunki tartibsiz jarayonni dastur o‘zi tuzatmaydi. Jadvalda statuslar va sanalar bir oy to‘liq to‘ldirilsa, qaysi funksiya kerakligi ham aniq bo‘ladi.

## Kunlik ish tartibi

1. Ertalab «Yangi» va «muddati o‘tgan» qatorlarni ko‘ring.
2. Har qo‘ng‘iroqdan keyin status va keyingi sanani yozing.
3. Kun oxirida bo‘sh sanali faol qatorlar qolmasin.
4. Juma kuni manbalar bo‘yicha sotuvni va rad sabablarini ko‘ring.
5. Oyda bir marta faylning zaxira nusxasini oling.

## Misol: hisobot qanday o‘qiladi

Shartli misol: oyda 180 ariza, shulardan 54 uchrashuv, 18 sotuv, sotuv summasi 36 000 000 so‘m. Konversiya 18 ÷ 180 = 10 %. O‘rtacha chek 36 000 000 ÷ 18 = 2 000 000 so‘m. Reklamaga 4 000 000 so‘m sarflangan bo‘lsa, bitta sotuv reklama bo‘yicha 4 000 000 ÷ 18 ≈ 222 000 so‘mga tushgan. Bu raqamlar faqat barcha qatorlar to‘ldirilganda ishonchli.

## Qachon CRM tizimiga o‘tish kerak

Uch holatdan bittasi takrorlansa o‘ylang: ikki-uchdan ko‘p odam bir vaqtda jadvalni tahrirlaydi va ma’lumot buziladi; arizalar reklama va messenjerlardan avtomatik tushishi kerak; vazifa va eslatmalar qo‘lda eslanmayapti. Tanlash tartibi [CRM nima](/blog/crm-tanlash/), xarajati [CRM narxi](/blog/crm-narxi/)da. Lid formasini ulash usullari [bu yerda](/blog/lid-formani-crmga-ulash/).

## Ma’lumotlarni himoya qilish

Mijoz telefonlari shaxsga doir ma’lumot. Faylni shaxsiy elektron pochtalarga yubormang, xodim ketganda ruxsatini darhol olib tashlang va [tegishli qonun](https://lex.uz/uz/docs/-4396419) talablarini yurist bilan tekshiring.

## Xodimlar uchun qoidalar

Jadval ishlashi uchun 5 ta qoida yetadi va ular birinchi varaqda turadi.

1. Har ariza shu kuni kiritiladi.
2. Status va keyingi sana bo‘sh qolmaydi.
3. Telefon raqami +998 formatida yoziladi.
4. Boshqa xodim qatori o‘chirilmaydi, «Rad» statusi qo‘yiladi.
5. Izohda mijoz haqida hurmatsiz so‘z yozilmaydi.

## Hisobot varag‘ini qurish

Hisobot varag‘ida chapda manba nomlari, o‘ngda uchta ustun bo‘lsin: arizalar, sotuvlar, sotuv summasi. Masalan, A2 katagida manba nomi turgan bo‘lsa, arizalar soni `=COUNTIF(Arizalar!B:B,A2)`, sotuvlar `=COUNTIFS(Arizalar!B:B,A2,Arizalar!G:G,"Sotildi")`, summa esa `=SUMIFS(Arizalar!I:I,Arizalar!B:B,A2,Arizalar!G:G,"Sotildi")` bo‘ladi. Bu yerda «Arizalar» — birinchi varaq nomi. Varaq nomini o‘zgartirsangiz, formulani ham moslang. Summani bir xil valyutada yozing, aks holda jamlash noto‘g‘ri chiqadi.

## Oxirgi tekshiruv

Ishga tushirishdan oldin o‘nta sinov qatorini kiriting: biri sotildi, biri rad, biri muddati o‘tgan. Formulalar kutilgan natija berayotganini ko‘ring, keyin sinov qatorlarini o‘chiring. Xodimlardan birinchi haftada qaysi ustun ortiqcha yoki yetishmayotganini so‘rang va jadvalni haftada bir marta yangilang, har o‘zgarishni bitta odam kiritsin.

## Savol-javob

### Shablonni telefondan ishlatsa bo‘ladimi?
Ha, Google Sheets ilovasi bor, lekin katta jadval telefonda noqulay. Menejerlarga filtr ko‘rinishi bering.

### Takroriy raqamlarni qanday topish mumkin?
Telefon ustuniga shartli formatlashda `=COUNTIF($D:$D,$D2)>1` shartini qo‘ying va [dubllar bilan ishlash](/blog/crmda-dubllar/) tartibini belgilang.

### Google Forms javoblarini jadvalga tushirsa bo‘ladimi?
Ha, forma javoblari jadvalga yoziladi, so‘ng ularni arizalar varag‘iga ulaysiz.

### Formulalar ishlamasa nima qilish kerak?
Status matni ro‘yxatdagi bilan harfma-harf mosligini va ajratuvchi belgini tekshiring.

## Xulosa

Yaxshi jadval CRM — o‘n bitta ustun, ochiladigan ro‘yxatlar, sana bilan eslatma va haftalik ko‘rik. Jadval torayganda tizimga o‘tasiz. Reklama arizalari yo‘qolayotganini bepul auditda tekshiring.

## Shu mavzuda yana

- [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/)
- [CRM’da lid statuslari: har birining ta’rifi va o‘tish qoidasi](/blog/crm-lid-statuslari/)
- [CRM narxi: litsenziya, joriy etish va 12 oylik umumiy xarajat](/blog/crm-narxi/)
