---
title: AI bilan moliyaviy model tuzish: formulalar va so‘mda misol
description: AI bilan moliyaviy model tuzish bosqichlari: farazlar jadvali, formulalar, qahvaxona misolida so‘mdagi hisob, uch ssenariy, promptlar va tekshiruv.
date: 2026-12-25
slug: ai-bilan-moliyaviy-model-tuzish
type: article
tags: moliyaviy model, sun’iy intellekt, biznes reja, hisob-kitob
key: ai-bilan-moliyaviy-model-tuzish
rubric: biznes
cohort: biz
---

AI bilan moliyaviy model tuzish — farazlar (narx, savdo soni, xarajat) asosida daromad, foyda va pul qoldig‘ini hisoblaydigan jadvalni chatbot yordamida yaratishdir. AI tuzilma va formulalarni taklif qiladi, raqamlarni esa siz bozordan olasiz. Model Excel yoki Google Sheets’da yashaydi, chat ichida emas.

## Moliyaviy model nimalardan iborat

Kichik biznes uchun to‘rt varaq yetadi:

- **Farazlar** — narx, kunlik buyurtma, o‘zgaruvchan xarajat ulushi, ijara, ish haqi;
- **Foyda-zarar** — oylik daromad va xarajat;
- **Pul oqimi** — pul qachon kirib, qachon chiqishi;
- **Ssenariylar** — yomon, o‘rta va yaxshi holat.

Asosiy qoida: raqam faqat «Farazlar» varag‘ida yoziladi, qolgan varaqlar unga havola qiladi. Shunda narxni o‘zgartirsangiz, hammasi qayta hisoblanadi.

## Formulalar

Modelning yuragi beshta oddiy formula:

| Ko‘rsatkich | Formula |
|---|---|
| Daromad | o‘rtacha chek × buyurtmalar soni |
| Marjinal daromad | daromad − o‘zgaruvchan xarajat |
| Foyda (soliqdan oldin) | marjinal daromad − doimiy xarajat |
| Zararsizlik nuqtasi | doimiy xarajat ÷ bitta buyurtmaning marjinal daromadi |
| Qoplanish muddati | boshlang‘ich sarmoya ÷ oylik foyda |

Soliq rejimi va stavkasi faoliyat turiga bog‘liq, shuning uchun uni AI dan so‘ramang: [soliq.uz](https://soliq.uz) yoki buxgalterdan aniqlab, alohida qator qilib qo‘shing.

## So‘mdagi misol: kichik qahvaxona

Bu shartli misol. Farazlar: o‘rtacha chek 35 000 so‘m, kuniga 80 buyurtma, oyda 30 kun, o‘zgaruvchan xarajat 35%.

| Qator | Yomon (60/kun) | O‘rta (80/kun) | Yaxshi (100/kun) |
|---|---|---|---|
| Daromad | 63 000 000 | 84 000 000 | 105 000 000 |
| O‘zgaruvchan xarajat | 22 050 000 | 29 400 000 | 36 750 000 |
| Doimiy xarajat | 43 000 000 | 43 000 000 | 43 000 000 |
| Foyda (soliqdan oldin) | −2 050 000 | 11 600 000 | 25 250 000 |

Doimiy xarajat: ijara 15 mln, ish haqi 20 mln, kommunal va boshqa 5 mln, marketing 3 mln. Bitta buyurtma 22 750 so‘m marjinal daromad beradi, demak zararsizlik uchun oyiga 1 891 ta, kuniga taxminan 63 ta buyurtma kerak. Sarmoya 120 mln so‘m bo‘lsa, o‘rta ssenariyda qoplanish taxminan 10,3 oy — ochilishdagi sekin oylar va soliq hisobga olinmagan.

## Level Marketing tajribasi: marketing qatorini qanday to‘ldirish

Biz Toshkentda 3 yildan beri ishlayotgan marketing agentligimiz, Meta reklama kabinetlarida 600 000 dollardan ortiq byudjet boshqarganmiz. Moliyaviy modelda marketing ko‘pincha «oyiga 3 million» degan bitta yumaloq raqam bo‘lib qoladi. Maslahatimiz: uni zanjirga ajrating — arizalar soni, bitta ariza narxi, arizadan xaridga o‘tish foizi.

Ariza narxi bo‘yicha tayanch sifatida o‘z kabinetlarimizdagi lid shakli o‘rtachalarini aytishimiz mumkin: ta’limda 1,59 dollar, mebel va interyerda 4,39 dollar, B2B va ishlab chiqarishda 1,89 dollar. Restoran va kafelar bilan ishlaganmiz, lekin ular bo‘yicha ishonchli o‘rtacha raqamimiz yo‘q, shuning uchun bunday biznesda avval kichik test byudjeti bilan o‘z narxingizni o‘lchang va modelga shuni yozing. Raqamlaringizni birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

## AI ga beriladigan promptlar

Promptda rol, faraz va natija shaklini aniq yozing:

1. «Men [biznes turi] ochyapman. Moliyaviy model uchun so‘rashing kerak bo‘lgan barcha farazlarni ro‘yxat qil, raqam o‘ylab topma».
2. «Quyidagi farazlar bilan Google Sheets uchun 12 oylik jadval tuzilmasini va katak formulalarini ber».
3. «Formulalarimni tekshir: qaysi joyda qo‘lda yozilgan raqam, takror hisob yoki unutilgan xarajat bor?»
4. «Qaysi 3 ta farazga foyda eng sezgir? Har birini 20% o‘zgartirib hisobla».

Hisob natijasini chatning o‘ziga ishonib qabul qilmang: kamida bitta oyni kalkulyatorda qayta hisoblang. Formulalar bilan ishlashda [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/) qo‘llanmasi yordam beradi.

## Ko‘p uchraydigan xatolar

Eng xavfli xato — birinchi oydanoq to‘liq savdoni kutish. Bundan tashqari tekshiring:

- foyda bilan naqd pul aralashtirilmaganmi ([pul oqimi hisoboti](/blog/pul-oqimi-hisoboti/) farqni ko‘rsatadi);
- egasining ish haqi, ta’mir zaxirasi va qaytarilgan tovar yozilganmi;
- mavsumiylik hisobga olinganmi;
- quvvatdan ortiq savdo rejalashtirilmaganmi.

Xizmat yoki mahsulot birligi bo‘yicha foydani [unit-ekonomika](/blog/unit-ekonomika/) orqali alohida tekshirish ham foydali.

## Google Sheets’da varaqlarni qanday bog‘lash

Har bir faraz bitta katakda tursin va formulalar o‘sha katakka mutlaq havola bilan murojaat qilsin. Qahvaxona misolida «Farazlar» varag‘ida B2 — o‘rtacha chek, B3 — kunlik buyurtma, B4 — ish kunlari, B5 — o‘zgaruvchan xarajat ulushi, B6 — doimiy xarajat deb oling.

| Qator | Formula |
|---|---|
| Daromad | =Farazlar!$B$2*Farazlar!$B$3*Farazlar!$B$4 |
| O‘zgaruvchan xarajat | =daromad*Farazlar!$B$5 |
| Foyda | =daromad−o‘zgaruvchan−Farazlar!$B$6 |
| Zararsizlik (buyurtma) | =ROUNDUP(Farazlar!$B$6/(Farazlar!$B$2*(1−Farazlar!$B$5));0) |

Jadvalga ko‘chirganda ayirish belgisi oddiy «-» bo‘lishiga, ajratgich (vergul yoki nuqtali vergul) esa hisobingiz sozlamasiga mosligiga e’tibor bering. Tekshirish oson: kunlik buyurtmani 80 dan 0 ga tushirsangiz, foyda aynan doimiy xarajat miqdorida manfiy chiqishi kerak. Boshqa natija chiqsa, qaysidir formulada qo‘lda yozilgan raqam qolgan. Har o‘zgarishdan oldin faylning nusxasini saqlang va alohida varaqqa sana, o‘zgargan faraz hamda sababini yozib boring — bir necha oydan keyin raqam qayerdan kelganini eslash qiyin bo‘ladi.

## Modelni fakt bilan yangilash

Har oy yakunida «Reja» yoniga «Fakt» ustunini to‘ldiring. Farq katta bo‘lsa, sababini bitta jumlada yozing: chek kichik chiqdimi, buyurtma kammi yoki xarajat oshdimi. Keyin farazni o‘zgartiring, formulaga tegmang. AI ga umumlashgan reja-fakt jadvalini berib, qaysi faraz eng ko‘p og‘ganini va keyingi oy uni qanday tekshirishni so‘rash mumkin. Shunda model ochilishda bir marta yozilgan hujjat emas, har oylik boshqaruv vositasiga aylanadi.

## Savol-javob

### AI to‘liq moliyaviy modelni o‘zi tuzib bera oladimi?
Tuzilma va formulalarni beradi, lekin farazlarni sizdan yaxshi bilmaydi. Tekshirilmagan model bilan qarz yoki sarmoya qarorini qabul qilmang.

### Model necha oyga tuziladi?
Ochilayotgan biznes uchun 12 oylik, oyma-oy hisob qulay. Undan uzog‘ini choraklab yozish mumkin.

### Bank yoki investorga bu yetadimi?
Ularning talabi turlicha, shuning uchun shaklini oldindan so‘rang va mutaxassisga ko‘rsating.

### Qoldiq moliyaviy ma’lumotni chatga yuklash mumkinmi?
Mijoz va xodimlarning shaxsiy ma’lumotini olib tashlang; umumlashgan summalar bilan ishlash xavfsizroq.

## Xulosa

Yaxshi model — kichik, tushunarli va har oy haqiqiy raqam bilan yangilanadigan jadval. AI uni tezroq qurishga yordam beradi, javobgarlik esa egasida qoladi. Marketing qatorini aniqlashtirmoqchi bo‘lsangiz, bepul auditdan boshlang.

## Shu mavzuda yana

- [AI bilan biznes reja: tuzilma, moliya modeli va xatolar](/blog/ai-bilan-biznes-reja/)
- [Zararsizlik nuqtasi: dona va so‘mda hisoblash, reklama byudjeti](/blog/zararsizlik-nuqtasi/)
- [Moliya uchun promptlar: 20 ta tayyor shablon va tekshiruv](/blog/moliya-uchun-promptlar/)
