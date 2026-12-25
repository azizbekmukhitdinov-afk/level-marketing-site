---
title: AI bilan dashboard yaratish: jadvaldan tayyor panelgacha
description: AI bilan dashboard yaratish bosqichlari: ko‘rsatkich tanlash, ma’lumot jadvali, Google Sheets formulalari, tayyor prompt va so‘mdagi haftalik namuna.
date: 2026-12-25
slug: ai-bilan-dashboard-yaratish
type: article
tags: dashboard, sun’iy intellekt, Google Sheets, analitika
key: ai-bilan-dashboard-yaratish
rubric: biznes
cohort: biz
---

AI bilan dashboard yaratish — bu chatbot yordamida ko‘rsatkichlarni tanlash, ma’lumot jadvalini tartiblash, formula va diagrammalarni sozlab, bitta ekranda biznes holatini ko‘rsatadigan panel yig‘ishdir. Boshlash uchun Google Sheets va 5–7 ta ko‘rsatkich yetadi. AI yo‘l ko‘rsatadi va formula yozadi, ma’lumot to‘g‘riligini siz ta’minlaysiz.

## Dashboard uchun qaysi ko‘rsatkichlar kerak

Dashboard qaror uchun kerak: har bir raqam «yomonlashsa nima qilamiz?» degan savolga javob berishi shart. Sotuv va reklama uchun boshlang‘ich to‘plam:

| Ko‘rsatkich | Formula | Yomonlashsa nima qilinadi |
|---|---|---|
| Ariza soni | jamlanma | reklama va takliflarni tekshirish |
| Ariza narxi (CPL) | xarajat ÷ arizalar | kreativ va auditoriyani almashtirish |
| Sifatli ariza ulushi | sifatli ÷ jami | shakl savollarini o‘zgartirish |
| Savdoga o‘tish | xaridlar ÷ sifatli | qo‘ng‘iroqlarni tinglash |
| Mijoz narxi | xarajat ÷ xaridlar | byudjetni qayta taqsimlash |

Butun biznes bo‘yicha kengroq ro‘yxat [tadbirkor dashbordi](/blog/tadbirkor-dashbordi/) maqolasida.

## Ma’lumot jadvalini qanday tayyorlash

AI dan diagramma so‘rashdan oldin xom jadvalni tartibga soling: har qator — bitta ariza yoki bitta kun, har ustun — bitta ma’no. Masalan: sana, manba, kampaniya, holat, summa. Qoidalar:

- birlashtirilgan katak va jadval ichida jami qator bo‘lmasin;
- holatlar ro‘yxatdan tanlansin («yangi», «sifatli», «sotildi»);
- reklama xarajati alohida varaqda sana va kampaniya bilan yozilsin;
- mijoz telefoni chatga yuborilmasin — AI ga ustun nomlari va 5 ta to‘qima qator kifoya.

## Bosqichma-bosqich prompt

AI bilan ishlashni to‘rt so‘rovga bo‘ling:

1. «Ustunlarim: sana, manba, holat, summa. Sotuv bo‘limi uchun 6 ta ko‘rsatkich taklif qil va har birining formulasini yoz».
2. «“Lidlar” varag‘idan haftalik arizalar sonini hisoblaydigan Google Sheets COUNTIFS formulasini ber va har argumentini tushuntir».
3. «Nolga bo‘lish xatosi chiqmasligi uchun formulalarni IFERROR bilan qayta yoz».
4. «Bir ekranli panel maketini chiz: tepada 4 ta katta raqam, pastda 2 ta diagramma. Har diagramma qaysi savolga javob beradi?»

Formula xato bersa, xato matnini va ustun joylashuvini yuboring. Jadval asoslari uchun [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/) qo‘llanmasi bor.

## Haftalik dashboard namunasi

Shartli misol: bir haftada reklamaga 6 000 000 so‘m sarflandi.

| Ko‘rsatkich | Qiymat |
|---|---|
| Arizalar | 200 |
| Ariza narxi | 30 000 so‘m |
| Sifatli arizalar | 80 (40%) |
| Xaridlar | 20 (sifatlining 25%) |
| Mijoz narxi | 300 000 so‘m |
| Tushum | 40 000 000 so‘m |

Bu yerda zaif joy — arizalarning 60% sifatsizligi. Qaror: shaklga byudjet yoki muddat haqida bitta savol qo‘shib, keyingi haftada solishtirish.

## Level Marketing tajribasi: panelda nimaga qaraymiz

Biz Toshkentda 3 yildan beri ishlayotgan marketing agentligimiz. Ish jarayonimiz olti bosqichdan iborat: brif, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish va hisobot; oylik hisobotni mijoz ofisida shaxsan taqdim etamiz. Shundan kelib chiqqan maslahatimiz: dashboardda har ko‘rsatkich yonida reja ustuni bo‘lsin. Faktning o‘zi yaxshi yoki yomonligini aytmaydi.

Ikkinchi maslahat — javobsiz qolgan arizalarni alohida katakda qizil bilan ko‘rsating. O‘z CRM tizimimizda AI yordamchi qo‘ng‘iroq qilinmagan lidlar haqida jamoaga eslatadi, o‘zimiz esa arizaga 30 daqiqa ichida javob berishga intilamiz. Kichik jadvalda ham buni oddiy filtr bilan qilish mumkin. Ko‘rsatkichlaringizni birga ko‘rib chiqishni istasangiz, [bepul auditga ariza qoldiring](/ariza/). Uchinchi maslahat: panelni haftada bir marta sotuv bo‘limi bilan birga ko‘ring. Reklama va sotuv bitta raqamlarga qarasa, «lidlar sifatsiz» bahsi aniq qatorlar bo‘yicha hal bo‘ladi.

## Qaysi vositada qilish

Boshlanishiga Google Sheets yetadi. Ma’lumot ko‘payib, bir nechta manba paydo bo‘lsa, alohida vizualizatsiya xizmatiga o‘ting — masalan, [DataLens orqali dashboard yig‘ish](/blog/datalens-biznes-uchun/) tartibini ko‘ring. Vositani tanlashda kim yangilashi, kim ko‘rishi va telefonda o‘qilishini hisobga oling. Avval bir oy qo‘lda yuritib, keyin avtomatlashtirishni maslahat beramiz: qaysi raqam haqiqatan ishlatilayotgani shunda ma’lum bo‘ladi.

## Diagrammani qanday tanlash

Diagramma savolga qarab tanlanadi, chiroyiga qarab emas. AI dan har diagramma uchun «qaysi savolga javob beradi?» deb so‘rang va javobi bo‘lmaganini olib tashlang.

| Savol | Mos ko‘rinish |
|---|---|
| Hozir holat qanday? | katta raqam va yonida reja |
| Vaqt bo‘yicha qanday o‘zgardi? | chiziqli grafik |
| Qaysi manba ko‘proq beryapti? | gorizontal ustunlar |
| Qayerda mijoz yo‘qolyapti? | ariza → sifatli → xarid voronkasi |
| Qaysi kampaniya qimmat? | saralangan jadval va shartli rang |

Doiraviy diagrammada bo‘lak ko‘p bo‘lsa, o‘qib bo‘lmaydi; ustunlar aniqroq. Rangni tejang: qizil faqat harakat talab qiladigan joyda bo‘lsin.

## Ishga tushirishdan oldin tekshirish

Panelni ko‘rsatishdan oldin uch narsani sinang. Birinchidan, bir haftani qo‘lda sanab, formula natijasi bilan solishtiring. Ikkinchidan, bo‘sh kun yoki nol arizali kampaniyada xato chiqmasligini ko‘ring. Uchinchidan, telefonda ochib, asosiy to‘rt raqam aylantirmasdan ko‘rinishini tekshiring. Sana matn ko‘rinishida kiritilgan bo‘lsa, haftalik hisob jimgina noto‘g‘ri chiqadi — bu eng ko‘p uchraydigan muammo, shuning uchun sana ustuniga ma’lumot tekshiruvini qo‘ying. Har ko‘rsatkichga mas’ul va ko‘rib chiqish kunini yozing: masalan, har dushanba 20 daqiqa. Egasi yo‘q dashboard tez orada ochilmay qoladi.

## Haftalik tahlil uchun savollar

Panel ochilganda uchta savolga javob bering: qaysi raqam rejadan eng ko‘p chetga chiqdi, sababi haqida qanday taxmin bor va keyingi haftada bitta nimani o‘zgartiramiz. Javobni dashboard yonidagi jurnalga sana bilan yozing. Bir vaqtda ko‘p narsani o‘zgartirsangiz, qaysi biri ta’sir qilganini bilolmaysiz.

## Savol-javob

### Dasturlashni bilmasdan dashboard yasasa bo‘ladimi?
Ha. Google Sheets formulalari va tayyor diagrammalar yetadi, AI formulani tushuntirib beradi.

### Nechta ko‘rsatkich bo‘lishi kerak?
Bir ekranda 5–7 ta asosiy raqam qulay. Qolganlarini ikkinchi varaqqa chiqaring.

### Ma’lumot avtomatik yangilanadimi?
Manba jadvalga o‘zi tushsa (shakl, CRM eksporti yoki integratsiya), panel qayta hisoblanadi. Ulanishni bir marta sinab, qatorlar sonini solishtiring.

### AI dashboarddan xulosa chiqara oladimi?
Umumlashgan raqamlarni bersangiz, gipotezalar taklif qiladi. Sababni baribir qo‘ng‘iroqlar, sharhlar va test bilan tekshiring.

## Xulosa

Avval qaror uchun kerakli ko‘rsatkichlar, keyin toza jadval, so‘ng formula va diagramma. AI har bosqichni tezlashtiradi, lekin noto‘g‘ri ma’lumotni to‘g‘rilab bermaydi. Reklama qismidagi raqamlaringizni ko‘rib chiqish kerak bo‘lsa, bepul auditdan foydalaning.

## Shu mavzuda yana

- [Marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/)
- [Tadbirkor dashbordi: butun biznes uchun 15 ko‘rsatkich](/blog/tadbirkor-dashbordi/)
- [KPI nima: KPI tizimi, turlari, formulasi va tayyor jadval](/blog/kpi-nima/)
