---
title: Kamera yozuvlaridan AI bilan mijozlar oqimini sanash usuli
description: Kamera yozuvlaridan AI bilan mijozlar oqimini sanash: usullar farqi, kamera joylashuvi, aniqlikni tekshirish, konversiya hisobi va shaxsiy ma’lumot qoidalari.
date: 2026-12-27
slug: kamera-yozuvlaridan-ai-bilan-mijozlar-oqimini-sanash
type: article
tags: AI, videokuzatuv, chakana savdo, konversiya
key: kamera-yozuvlaridan-ai-bilan-mijozlar-oqimini-sanash
rubric: biznes
cohort: biz3
---

Kamera yozuvlaridan AI bilan mijozlar oqimini sanash — eshik yonidagi video tasvirda odamlarni aniqlab, chiziqni kesib o‘tganlarni soat va kun bo‘yicha hisoblash. Buning uchun shaxsni tanish shart emas: do‘konga faqat nechta odam kirgani va qachon kirgani kerak.

## Qaysi usulni tanlash kerak

Tanlov do‘kon hajmi va mavjud kameraga bog‘liq. Uchta asosiy yo‘l bor:

| Usul | Qanday ishlaydi | Kimga mos |
|---|---|---|
| Qo‘lda sanash | sotuvchi yoki sanoq tugmasi | bir haftalik sinov, kichik do‘kon |
| Videoni keyin tahlil qilish | yozilgan fayl modelga beriladi | haftada bir tahlil, arzon boshlash |
| Real vaqtda sanash | kamera yoki server o‘zi hisoblaydi | tarmoq do‘konlari, savdo markazi |

Ayrim kameralarda odam sanash funksiyasi ichida bor, ayrimlarida tashqi dastur kerak. Sotib olishdan oldin ishlab chiqaruvchining hujjatida aynan sizning modelingiz uchun bu funksiya yozilganini tekshiring.

## Kamerani qanday joylashtirish kerak

Kamera eshik ustida, imkon qadar yuqoridan pastga qaragan bo‘lishi kerak: shunda odamlar bir-birini to‘smaydi. Sanoq chizig‘i eshikning ichki tomonida, o‘tish yo‘lagiga ko‘ndalang qo‘yiladi. Vitrina oldida to‘xtab turganlar va ko‘chadan o‘tuvchilar kadrga kirmasin. Quyosh tushishi, kechki yorug‘lik va ochiq eshik soyasi natijani buzishi mumkin, shu sababli sinovni kunning turli vaqtida o‘tkazing.

## Aniqlikni qanday tekshirish kerak

Modelga ishonishdan oldin uni qo‘lda sanash bilan solishtiring. Xato foizi = |AI soni − qo‘l soni| ÷ qo‘l soni × 100. Shartli misol: bir soatda siz 200 kirishni sanadingiz, tizim 188 ta ko‘rsatdi. Xato = 12 ÷ 200 × 100 = 6 %. Sinovni kamida uch xil holatda takrorlang: tinch soat, gavjum soat va qorong‘i vaqt. Xodimlar va kuryerlar ham sanalsa, ularni ayirish qoidasini yozib qo‘ying, masalan xizmat eshigidan yurish.

## Sanoqdan foydali ko‘rsatkich: konversiya

Faqat kirganlar soni kam narsa aytadi; uni chek soni bilan bog‘lang. Konversiya = chek soni ÷ kirganlar × 100.

| Soat | Kirgan | Chek | Konversiya |
|---|---|---|---|
| 11:00–13:00 | 80 | 20 | 25 % |
| 13:00–17:00 | 150 | 30 | 20 % |
| 17:00–20:00 | 160 | 24 | 15 % |

Bu shartli misol. Unda kechki vaqtda odam ko‘p, lekin xarid ulushi past: sotuvchi yetishmayaptimi, navbat bormi yoki odamlar shunchaki qarab ketyaptimi — kuzatib aniqlang. Smena jadvalini oqimga moslash shu tahlildan boshlanadi.

## Shaxsiy ma’lumot va e’lon

Sanash uchun yuzni tanimang va videoni keragidan uzoq saqlamang. O‘zbekistonda biometrik ma’lumot shaxsni aniqlash uchun ishlatilsa, subyektning roziligi talab qilinadi va bunday ma’lumotlar mamlakat hududida saqlanishi shart, deb belgilaydi [«Shaxsga doir ma’lumotlar to‘g‘risida»gi qonun](https://lex.uz/docs/-4396419) (2026-yil dekabr holatiga, 26 va 27¹-moddalar). Kirishda videokuzatuv borligi haqida ko‘rinadigan e’lon osing, yozuvlarga kim kira olishini cheklang va yurist bilan o‘z holatingizni tekshiring. Mijoz bazasi bilan ishlash qoidalari [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasida ko‘rib chiqilgan.

## Level Marketing tajribasi: oqim va reklamani bog‘lash

Level Marketing — Toshkentdagi marketing agentligi; 3 yil ichida 200 dan ortiq loyiha yuritganmiz va Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet boshqarilgan. Elektronika va asboblar do‘konlarida kabinetlarimiz bo‘yicha o‘rtacha lid 0,39 dollar. Ammo bu onlayn ariza narxi: do‘konga kim kelgani reklama kabinetida ko‘rinmaydi. Shuning uchun eshik sanog‘ini reklama sanalari bilan bitta jadvalga yozishni va aksiya haftasini oddiy hafta bilan solishtirishni maslahat beramiz. Farq bo‘lsa ham, ob-havo yoki bayram ta’sirini unutmang. Elektronika do‘koni bo‘yicha ochiq misol: [iComfort keysi](/blog/keys-icomfort/). Reklama va do‘kon oqimini birga ko‘rib chiqish uchun [bepul audit so‘rang](/ariza/).

Yana bir maslahat: kassada xaridordan bizni qayerdan bilganini qisqa so‘rang va javobni sanoq yoniga yozing.

## Bir haftalik sinov rejasi

Uskunaga pul sarflashdan oldin mavjud kamera bilan kichik sinov qiling. Har bir qadam natijasini yozib boring.

| Kun | Nima qilinadi | Natija |
|---|---|---|
| 1 | kamera burchagi va sanoq chizig‘i tekshiriladi | kadr namunasi |
| 2–3 | ikki xil soatda qo‘lda sanoq | xato foizi |
| 4–6 | tizim o‘zi sanaydi, chek soni yoziladi | soatlik konversiya |
| 7 | natija ko‘rib chiqiladi | davom ettirish yoki o‘zgartirish qarori |

Sinov oxirida uchta savolga javob bering: xato siz uchun maqbulmi, hisobot har kuni kimga boradi va shu raqamga qarab qanday qaror o‘zgaradi. Uchinchi savolga javob bo‘lmasa, sanoq shunchaki chiroyli grafik bo‘lib qoladi.

## Chatbotga hisobot tahlil qildirish

Sanoq dasturi jadval chiqarsa, uni ChatGPT bilan tahlil qilish mumkin. Faqat umumiy raqamlarni bering, video yoki yuz tasvirini yuklamang. Tayyor prompt:

«Jadvalda har soatdagi kirganlar va chek soni bor. Har soat konversiyasini hisobla. O‘rtachadan past uchta vaqtni ko‘rsat va har biri uchun tekshirishim kerak bo‘lgan savollarni yoz. Sabablarni fakt sifatida o‘ylab topma.»

Javobni kuzatuv bilan tasdiqlang: masalan, past konversiyali soatda o‘zingiz zalda turib, navbat, javob berilmagan savollar va tugagan o‘lchamlarni yozib oling.

## Ko‘p uchraydigan xatolar

Birinchi xato — bir odamni kirishda va chiqishda ikki marta sanash; chiziq yo‘nalishini sozlang. Ikkinchisi — bir guruh bo‘lib kirgan oilani alohida xaridor deb hisoblash: konversiyani baholaganda buni yodda tuting. Uchinchisi — boshqa kamerada boshqa burchak bilan olingan raqamlarni solishtirish. Sozlamani o‘zgartirsangiz, sanasini yozib qo‘ying va eski davr bilan to‘g‘ridan-to‘g‘ri solishtirmang.

## Sanoq natijasi bilan qanday qaror qilinadi

Raqam qarorga aylanmasa, uni yig‘ishning ma’nosi yo‘q. Masalan, oqim peshindan keyin ko‘paysa, tushlik navbatini boshqa vaqtga suring va shu soatlarga ikkinchi sotuvchini qo‘ying. Dam olish kuni kirganlar ko‘p, lekin chek kam bo‘lsa, kassadagi navbat va zaldagi narx yorliqlarini tekshiring. Vitrina yoki kirish joyi o‘zgartirilsa, oldingi va keyingi ikki haftani bir xil hafta kunlari bilan solishtiring.

Har bir o‘zgarishni bittadan kiriting. Bir vaqtda vitrina, narx va reklama o‘zgarsa, qaysi biri ta’sir qilganini bilib bo‘lmaydi. Jadvalga sana, o‘zgarish va izoh ustunini qo‘shing: bir oydan keyin u do‘koningiz uchun eng foydali eslatmaga aylanadi.

## Savol-javob

### Oddiy kuzatuv kamerasi yetadimi?
Tasvir aniq va eshik yuqoridan ko‘rinsa, sinab ko‘rish mumkin. Aniqlikni qo‘lda sanoq bilan tekshiring.

### ChatGPT videodan odam sanay oladimi?
Uzoq yozuvlar uchun chatbot mos vosita emas. Sanash uchun video tahlil dasturi, natijani izohlash uchun esa chatbot ishlatiladi.

### Videoni qancha saqlash kerak?
Sanoq natijasi saqlangach, maqsad uchun kerak bo‘lgan muddatdan ortiq saqlamang. Ichki tartibni yozma belgilang.

## Xulosa

Eshik sanog‘i + chek soni = do‘kon ishini ko‘rsatadigan eng oddiy juftlik. Avval bir hafta qo‘lda tekshiring, keyin avtomatlashtiring va reklama sanalari bilan solishtiring.

## Shu mavzuda yana

- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
- [Biznes jarayonlar uchun sun’iy intellekt: tavsifdan sxemagacha](/blog/biznes-jarayonlar-uchun-suniy-intellekt/)
- [Tovar zaxirasini rejalashtirish: qayta buyurtma nuqtasi](/blog/tovar-zaxirasini-rejalashtirish/)
