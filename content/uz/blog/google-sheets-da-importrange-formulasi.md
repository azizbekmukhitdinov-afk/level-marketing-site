---
title: Google Sheets da IMPORTRANGE formulasi: misol va xatolar
description: Google Sheets da IMPORTRANGE formulasi: sintaksis, filiallar jadvalini birlashtirish misoli, ruxsat berish, #REF! xatosi va limitlar haqida qo‘llanma.
date: 2026-12-27
slug: google-sheets-da-importrange-formulasi
type: article
tags: Google Sheets, IMPORTRANGE, formulalar, hisobot
key: google-sheets-da-importrange-formulasi
rubric: biznes
cohort: biz3
---

Google Sheets da IMPORTRANGE formulasi boshqa jadval (boshqa fayl) dagi kataklar diapazonini joriy jadvalga olib keladi: =IMPORTRANGE("fayl manzili"; "Varaq!A2:D100"). Manba o‘zgarsa, ma’lumot ham yangilanadi. Birinchi marta #REF! chiqadi va «Allow access» tugmasi bilan ruxsat berish kerak bo‘ladi.

## Formula sintaksisi

Funksiya ikkita argument oladi. Birinchisi — manba jadvalning manzili (URL) yoki manzil yozilgan katak. Ikkinchisi — varaq nomi va diapazon matn ko‘rinishida, masalan "Savdo!A2:D100". Varaq nomi ko‘rsatilmasa, birinchi varaq olinadi. Ikkala argument qo‘shtirnoq ichida yoziladi; bu [Google yordam sahifasida](https://support.google.com/docs/answer/3093340) ham shunday ko‘rsatilgan.

Ajratgich belgisi jadvalning hududiy sozlamasiga (File → Settings → Locale) bog‘liq: ayrim sozlamalarda argumentlar vergul (,) bilan, boshqalarida nuqtali vergul (;) bilan ajratiladi. Formula xato bersa, avval shu belgini almashtirib ko‘ring.

## Misol: ikki filial savdosini bitta faylga yig‘ish

Toshkent va Samarqand filiallari alohida fayl yuritadi deylik. Har birida «Savdo» varag‘i bor:

| Sana | Mahsulot | Soni | Summa, so‘m |
|---|---|---|---|
| 01.12.2026 | Choynak | 12 | 1 440 000 |
| 02.12.2026 | Piyola to‘plami | 8 | 1 200 000 |
| 03.12.2026 | Qozon | 3 | 1 350 000 |

Bu shartli misol. Rahbarning jamlovchi faylida A1 katakka Toshkent fayli manzilini, B1 katakka Samarqand manzilini yozing. So‘ng A3 katakda ikkala diapazonni ustma-ust joylang:

=IMPORTRANGE(A1; "Savdo!A2:D500")

Ikkala filialni bitta massivga birlashtirish uchun figurali qavs ishlatiladi: ={IMPORTRANGE(A1;"Savdo!A2:D500"); IMPORTRANGE(B1;"Savdo!A2:D500")}. Qavs ichidagi nuqtali vergul qatorlarni ustma-ust qo‘yadi. Vergul-ajratgichli sozlamada argumentlar orasiga vergul qo‘yiladi, qatorlarni ustma-ust qo‘yish uchun esa nuqtali vergul qoladi.

Bo‘sh qatorlarni olib tashlash uchun natijani QUERY ichiga oling: =QUERY({IMPORTRANGE(A1;"Savdo!A2:D500"); IMPORTRANGE(B1;"Savdo!A2:D500")}; "select * where Col1 is not null"; 0). Massivda ustunlar Col1, Col2 deb chaqiriladi. Batafsil: [Google Sheets da QUERY funksiyasi: tayyor misollar](/blog/google-sheets-da-query-funksiyasi/).

## Ruxsat berish va #REF! xatosi

Ikki faylni birinchi marta ulaganda katakda #REF! chiqadi, ustiga kursor olib borsangiz «Allow access» taklifi ko‘rinadi. Bir marta bosilgandan keyin ma’lumot kela boshlaydi. Muhim: avval har bir manbani alohida katakda oddiy IMPORTRANGE bilan ulab ruxsat bering, keyin ularni massivga birlashtiring. Aks holda butun formula xato ko‘rsatishi mumkin.

Manba fayl sizniki bo‘lmasa, unga ko‘rish huquqi so‘rashingiz kerak. Diqqat: ruxsat berilgach, jamlovchi jadvalni tahrirlay oladigan har kim manba faylning istalgan qismini import qila oladi. Xodimlarning shaxsiy ma’lumotlari turgan fayldan to‘g‘ridan-to‘g‘ri import qilmang, kerakli ustunlarni alohida faylga chiqaring.

## Level Marketing tajribasi: hisobot manbasi bitta bo‘lsin

Level Marketing — Toshkentdagi 25 dan ortiq mutaxassisli marketing agentligi, 200 dan ortiq loyiha tajribasi bilan. Reklama kabinetlarimizda arizaning o‘rtacha narxi sohaga qarab keskin farq qiladi: ta’limda $1,59, tibbiyotda $0,49, mebelda $4,39. Shuning uchun filial yoki yo‘nalishlar hisobotini bitta jadvalga yig‘ganda har qatorga «soha» va «hudud» ustunini qo‘shishni maslahat beramiz: aks holda umumiy o‘rtacha hech nimani tushuntirmaydi. Masalan, ta’limda Toshkentda ariza $1,27, viloyatlarda $2,13.

Amaliy qoida: manbada qo‘lda kiritiladigan varaq, jamlovchida esa faqat formulalar bo‘lsin. Xarajat va arizalar qanday bog‘lanishini ko‘rmoqchi bo‘lsangiz, [bepul auditga](/ariza/) yozing.

Yana bir odat: jamlovchi jadvalning yuqorisiga «oxirgi yangilangan sana» va manba egasining ismini yozib qo‘ying. Raqam shubhali ko‘rinsa, kimdan so‘rash kerakligi darhol ma’lum bo‘ladi.

## Tez-tez uchraydigan xatolar va limitlar

| Belgi | Sababi | Nima qilish |
|---|---|---|
| #REF! | ruxsat berilmagan yoki natija joyi band | ruxsat bering, pastdagi kataklarni bo‘shating |
| Loading… uzoq turadi | import so‘rovlari ko‘p | diapazonni qisqartiring |
| Ma’lumot kech yangilanadi | zanjirli import | zanjirni qisqartiring |
| Xato: juda katta hajm | bir so‘rovda 10 MB chegarasi | manbada avval jamlab, keyin import qiling |

10 MB chegarasi va zanjirlar bo‘yicha tavsiyalar 2026-yil dekabr holatiga Google yordam sahifasida yozilgan. Millionlab qatorni ko‘chirish o‘rniga manba faylda summani hisoblab, faqat natijani olib kelish tezroq ishlaydi.

## Qachon IMPORTRANGE kerak, qachon yo‘q

Ma’lumot bitta faylning ikki varag‘i orasida bo‘lsa, oddiy =Savdo!A2 havolasi yetadi. Fayllar alohida bo‘lsa va ularni turli odamlar to‘ldirsa, IMPORTRANGE mos keladi. Savdo hajmi katta bo‘lib, hisobot sekinlashsa, ma’lumotlar bazasi yoki CRM haqida o‘ylash vaqti keladi: [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/) shu oraliq bosqich. Excel va Sheets farqini [Excel yoki Google Sheets farqi: biznesga qaysi biri](/blog/excel-yoki-google-sheets-farqi/) maqolasida ko‘rish mumkin.

## Formulani tekshirish tartibi

Yangi ulanishni ishga tushirgach, uch narsani solishtiring. Birinchisi — qatorlar soni: manbada nechta yozuv bo‘lsa, jamlovchida shuncha chiqishi kerak. =COUNTA(A3:A) formulasi yordam beradi. Ikkinchisi — summa: manbadagi =SUM(D2:D500) natijasi bilan jamlovchidagi yig‘indi bir xil bo‘lsin. Yuqoridagi uch qatorli misolda u 3 990 000 so‘m. Uchinchisi — sana formati: ikki faylning hududiy sozlamasi har xil bo‘lsa, kun va oy o‘rni almashib ko‘rinishi mumkin, shuning uchun bitta sanani ko‘z bilan tekshiring.

Yangi qatorlar ham kelishi uchun diapazonni zaxira bilan oling: A2:D500 kabi. Juda katta zaxira (masalan, butun ustunlar) esa hisobotni sekinlashtiradi. Manba jadvalda ustun qo‘shilsa yoki joyi o‘zgarsa, IMPORTRANGE buni bilmaydi: ustun tartibini o‘zgartirmaslikni jamoa bilan kelishing.

## Savol-javob

### IMPORTRANGE bilan format ham ko‘chadimi?

Yo‘q, qiymatlar keladi, ranglar va ustun kengligi jamlovchi faylda alohida sozlanadi.

### Manba faylni o‘chirsam nima bo‘ladi?

Formula ma’lumot ololmay xato beradi. Jamlovchi hisobot saqlanishi kerak bo‘lsa, oy yakunida qiymatlarni «faqat qiymat» sifatida alohida varaqqa nusxalang.

### URL o‘rniga katakka havola yozsa bo‘ladimi?

Ha, va shunisi qulay: manba almashsa, faqat bitta katakni yangilaysiz.

### Manbadagi varaq nomi o‘zgarsa-chi?

Diapazon matn ko‘rinishida yozilgani uchun u o‘zi yangilanmaydi. Formuladagi nomni qo‘lda tuzating, varaq nomida probel bo‘lsa, 'Oylik savdo'!A2:D100 shaklida bir tirnoq ichida yozing.

## Xulosa

IMPORTRANGE uchun uchta narsa kifoya: manba manzili, aniq diapazon va bir marta berilgan ruxsat. Keyin QUERY yoki SUMIFS bilan hisobot qurasiz. Filiallar hisobotini reklama xarajatlari bilan bog‘lash kerak bo‘lsa, bepul auditdan boshlash mumkin.

## Shu mavzuda yana

- [Google Sheets da QUERY funksiyasi: tayyor misollar](/blog/google-sheets-da-query-funksiyasi/)
- [Excel yoki Google Sheets farqi: biznesga qaysi biri](/blog/excel-yoki-google-sheets-farqi/)
- [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/)
