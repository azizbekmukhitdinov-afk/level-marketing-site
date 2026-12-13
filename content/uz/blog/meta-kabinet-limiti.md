---
title: Meta kabinet limiti: hisob, kunlik va kampaniya chegaralari
description: Meta reklama kabinetidagi uch xil limit: hisob sarflash limiti, yangi kabinetlar uchun kunlik limit va kampaniya chegarasi. Farqi, tekshirish va limitni o‘stirish.
date: 2026-12-01
slug: meta-kabinet-limiti
type: article
tags: target reklama, meta ads, reklama kabineti, reklama byudjeti
key: meta-kabinet-limiti
rubric: target
---

Byudjetni oshirdingiz, lekin xarajat o‘sha joyda qoldi. Yoki reklama juma kuni kechqurun birdan to‘xtadi, dushanbagacha esa hech kim sababini bilmadi. Ko‘pincha aybdor — Meta kabinetidagi limitlardan biri. Bu maqolada uch xil limitni ajratamiz: siz qo‘yadigan hisob limiti, Meta qo‘yadigan kunlik limit va kampaniya chegarasi — har biri qanday ishlaydi, qayerda ko‘rinadi va qanday o‘stiriladi.

## Uch xil limit — uch xil mantiq

Chalkashlik shundan kelib chiqadi: uchala limit ham «spending limit» deb ataladi, lekin ularni turli odamlar qo‘yadi va turli maqsadga xizmat qiladi.

| Limit | Kim qo‘yadi | Nimaga ta’sir qiladi | Yetganda nima bo‘ladi |
|---|---|---|---|
| Hisob sarflash limiti (account spending limit) | Siz | Kabinetdagi barcha kampaniyalarning umumiy xarajati | Barcha reklama to‘xtaydi |
| Kunlik sarflash limiti (daily spending limit) | Meta | Bir kundagi maksimal xarajat | Shu kun xarajat limitdan oshmaydi |
| Kampaniya sarflash chegarasi (campaign spending limit) | Siz | Bitta kampaniyaning umumiy xarajati | Shu kampaniya to‘xtaydi |

Bularga reklama to‘plami va kampaniya byudjetlari ham qo‘shiladi — lekin ular rejalashtirish vositasi, limit esa himoya chizig‘i.

## Hisob sarflash limiti: o‘zingiz qo‘ygan tormoz

Bu ixtiyoriy sozlama: kabinet umumiy hisobda qancha sarflashi mumkinligini belgilaysiz. Meta API hujjatlarida u kabinetning [spend_cap maydoni](https://developers.facebook.com/docs/marketing-api/reference/ad-account/) sifatida tasvirlangan: yangi limit faqat shundan keyingi xarajatga qo‘llanadi, nol esa limit yo‘qligini bildiradi.

Qachon foydali:

- **Agentlik yoki frilanser bilan ishlaganda** — oylik byudjetdan ortiq sarflanmasligiga kafolat.
- **Kartadagi pul cheklangan bo‘lsa** — to‘lov o‘tmay qolishi va qarzga tushish xavfini kamaytiradi. To‘lov mexanikasi haqida — [Meta reklamasi uchun to‘lov](/blog/meta-reklama-tolovi/) maqolasida.
- **Sinov davrida** — yangi taklif yoki yangi targetolog bilan birinchi oy.

Asosiy xavf: limit unutiladi. Limitga yetganda kabinetdagi hamma reklama to‘xtaydi, ko‘pincha dam olish kunlari yoki kechasi. Shuning uchun limitni oylik byudjet bilan bog‘lang va xarajat 80% ga yetganda eslatma qo‘ying.

## Kunlik sarflash limiti: Meta qo‘ygan chegara

Bu limitni siz emas, Meta belgilaydi. U ko‘pincha yangi kabinetlarda, yangi biznes portfellarida yoki tarixi qisqa sahifalarda paydo bo‘ladi. Mantiq oddiy: Meta yangi reklama beruvchiga ishonchni asta-sekin beradi, firibgarlik va to‘lanmagan qarz xavfini kamaytiradi.

Muhim nuqtalar:

- Limit kabinet, biznes portfel yoki sahifa darajasida bo‘lishi mumkin — ya’ni bir nechta kabinet bitta umumiy limitni bo‘lishishi mumkin.
- Uni to‘g‘ridan-to‘g‘ri sozlab bo‘lmaydi. U kabinet tarixi yaxshi bo‘lgani sari o‘sadi.
- Kunlik byudjetlar yig‘indisi limitdan yuqori bo‘lsa, reklama to‘liq sarflanmaydi va siz buni «Meta byudjetni sarflamayapti» deb qabul qilasiz.

Limitingiz qancha ekanini Billing yoki kabinet umumiy ko‘rinishi (Account overview) bo‘limida tekshiring — joylashuv interfeys versiyasiga qarab o‘zgaradi. Agar xarajat bir necha kun ketma-ket bir xil summada «qotib» qolsa, birinchi navbatda shu limitni tekshiring. Boshqa sabablar ro‘yxati — [byudjet sarflanmasligining 6 sababi](/blog/reklama-byudjeti-sarflanmayapti/) maqolasida.

## Kampaniya chegarasi: bitta kampaniya uchun shift

Kampaniya sarflash chegarasi bitta kampaniyaning umumiy xarajatini cheklaydi. Meta API hujjatlariga ko‘ra, [kampaniya chegarasi](https://developers.facebook.com/docs/marketing-api/reference/ad-campaign-group/) kamida 100 AQSh dollari yoki mahalliy valyutadagi taxminiy ekvivalenti bo‘lishi kerak, chegaraga yetganda kampaniya to‘xtaydi.

Qachon kerak:

- Aksiya yoki tadbir uchun aniq summa ajratilgan bo‘lsa.
- Bir kabinetda bir nechta yo‘nalish (masalan, ikki filial) ishlasa va har biriga o‘z byudjeti bo‘lsa.
- Sinov kampaniyasini ma’lum summadan oshirmaslik kerak bo‘lsa.

Kampaniya chegarasi kunlik byudjetni almashtirmaydi. U faqat «tepasini» belgilaydi, xarajat kunlarga qanday taqsimlanishini esa byudjet hal qiladi.

## Hisob-kitob bilan misol

Shartli misol. Toshkentdagi stomatologiya klinikasi yangi kabinet ochdi. Meta kunlik limiti — 250 $. Klinika uchta kampaniya ishga tushirdi:

| Kampaniya | Kunlik byudjet |
|---|---|
| Implantatsiya, lidlar | 150 $ |
| Breketlar, lidlar | 100 $ |
| Retargeting | 50 $ |
| Jami | 300 $ |

Kunlik limit 250 $ bo‘lgani uchun kabinet kuniga 300 $ emas, ko‘pi bilan 250 $ sarfladi. Meta qaysi kampaniyani «qisqartirishini» nazorat qilib bo‘lmaydi — retargeting kampaniyasi bir necha kun deyarli sarflanmadi va hisobotlarda notekis natija chiqdi.

Tuzatish: kunlik byudjetlar yig‘indisi limitning taxminan 80–90% iga tushirildi (implantatsiya 120 $, breketlar 70 $, retargeting 30 $ = 220 $). Ikki hafta davomida to‘lovlar muvaffaqiyatli o‘tdi, reklamalar rad etilmadi, va klinika limit o‘sganini ko‘rgach byudjetni bosqichma-bosqich oshirdi. Oylik xarajat rejadagi 6 600 $ dan oshmasligi uchun hisob limiti ham qo‘yildi.

## Kunlik limit qanday o‘sadi

Meta aniq formulani e’lon qilmaydi, lekin amalda limit o‘sishiga quyidagilar yordam beradi:

| Omil | Nima qilish kerak |
|---|---|
| To‘lov tarixi | To‘lovlar rad etilmasin, kartada zaxira bo‘lsin |
| Limitdan to‘liq foydalanish | Byudjetni limitga yaqin ushlab turing, uni bir necha kun ketma-ket sarflang |
| Reklama sifati | Rad etilgan reklamalar va qoidabuzarliklar bo‘lmasin |
| Biznes ma’lumotlari | Biznes portfelida ma’lumotlar to‘liq, iloji bo‘lsa biznes tasdiqlangan |
| Barqaror ishlash | Kabinetni haftalab to‘xtatib qo‘ymang, karta va adminlarni tez-tez almashtirmang |

Yangi kabinetda limit bir necha haftada sezilarli o‘sishi mumkin, lekin buni kafolatlab bo‘lmaydi. Rad etilgan reklamalar yoki to‘lov muammolari o‘sishni to‘xtatadi, jiddiy qoidabuzarlik esa cheklovga olib keladi — bu haqda [reklama kabineti bloklanishi](/blog/reklama-kabineti-bloklandi/) maqolasida.

## Byudjetni oshirishda limit va o‘rganish

Limit o‘sgach, byudjetni bir zumda ikki baravar oshirish istagi paydo bo‘ladi. Bu ikkita muammo tug‘diradi. Birinchidan, keskin o‘zgarish o‘rganish bosqichiga ta’sir qiladi va natijalar beqaror bo‘ladi — bu haqda [Learning limited](/blog/learning-limited-meta/) maqolasida. Ikkinchidan, agar sotuv bo‘limi arizalarni qayta ishlay olmasa, qo‘shimcha byudjet behuda ketadi. Oshirishdan oldin [7 ta tekshiruv](/blog/reklama-byudjetini-oshirishdan-oldin/) qiling.

## Limitlarni kim boshqaradi

Limitlar bilan bog‘liq muammolarning yarmi texnik emas, tashkiliy: kabinetda bir nechta odam ishlaydi va hech kim limitlar uchun javobgar emas. Targetolog byudjetni oshiradi, buxgalter kartani to‘ldirishni kechiktiradi, egasi esa hisob limitini o‘zi qo‘yganini unutadi.

Oddiy taqsimot yordam beradi:

| Vazifa | Kim javob beradi |
|---|---|
| Hisob limitini qo‘yish va o‘zgartirish | Biznes egasi yoki moliya mas’uli |
| Kunlik byudjetlarni Meta limitiga moslash | Targetolog |
| Kartadagi zaxirani ushlab turish | Buxgalter yoki moliya mas’uli |
| Haftalik tekshiruv | Targetolog, natijani egasiga yuboradi |

Level Marketing’da oylik hisobot mijoz ofisida taqdim etiladi va unda reja bilan fakt solishtiriladi — limitlar tufayli sarflanmagan byudjet ham shu yerda ko‘rinadi.

## Eng ko‘p uchraydigan xatolar

- **Hisob limitini qo‘yib, unutish.** Reklama dam olish kunida to‘xtaydi, arizalar oqimi uziladi.
- **Kunlik byudjetlar yig‘indisini Meta limitidan yuqori qilish.** Sarflanmagan byudjet emas, balki nazoratsiz taqsimot.
- **Kampaniya chegarasini kunlik byudjet o‘rniga ishlatish.** Kampaniya birinchi kunlarda ko‘p sarflab, oyning o‘rtasida to‘xtab qolishi mumkin.
- **Limit o‘smayapti deb yangi kabinetlar ochish.** Ko‘p yangi kabinet — shubhali belgi va har biri yana noldan boshlanadi.
- **Bir nechta kabinetning umumiy limitni bo‘lishishini hisobga olmaslik.** Biznes portfel darajasidagi limit barcha kabinetlarga tegishli bo‘lishi mumkin.

## Haftalik tekshiruv ro‘yxati

- Hisob limiti qancha qolgan, 80% ga yetganmi?
- Meta kunlik limiti va kunlik byudjetlar yig‘indisi mos keladimi?
- Kampaniya chegaralari aksiya muddatiga mosmi?
- Oxirgi 7 kunda rad etilgan to‘lov yoki reklama bo‘lganmi?
- Xarajat bir necha kun bir xil summada «qotib» qolmaganmi?

## Savol-javob

### Hisob limiti va kunlik limitni qanday farqlash mumkin?

Hisob limitini siz Billing sozlamalarida qo‘yasiz va o‘zgartira olasiz. Kunlik limitni Meta qo‘yadi va u faqat vaqt va yaxshi tarix bilan o‘sadi. Agar sozlamalarda hisob limiti yo‘q bo‘lsa-yu, xarajat har kuni bir xil summada to‘xtasa, gap Meta limitida.

### Limitga yetgan kampaniyani qanday qayta yoqish mumkin?

Kampaniya chegarasini oshiring yoki olib tashlang, hisob limiti bo‘lsa uni oshiring yoki nolga qaytaring. Shundan keyin reklama yana sarflana boshlaydi.

### Biznesni tasdiqlash limitni oshiradimi?

Tasdiqlangan biznes Meta uchun qo‘shimcha ishonch belgisi bo‘lishi mumkin, lekin limitning o‘sishi kafolatlanmaydi. To‘lov tarixi va qoidalarga rioya qilish baribir asosiy omil.

### Kampaniya chegarasini 100 dollardan kam qo‘ysa bo‘ladimi?

Meta hujjatlariga ko‘ra, minimal qiymat 100 dollar yoki uning mahalliy ekvivalenti. Kichikroq summani nazorat qilish uchun kunlik yoki umumiy byudjetdan foydalaning.

## Xulosa

Uch xil limitni ajratib olish ko‘p vaqtni tejaydi: hisob limiti — sizning tormozingiz, kunlik limit — Meta’ning ishonch o‘lchovi, kampaniya chegarasi — bitta kampaniya uchun shift. Byudjetlarni Meta limitiga moslang, to‘lovlarni barqaror qiling va limit o‘sishiga qarab byudjetni bosqichma-bosqich oshiring. Agar kabinetingiz byudjetni sarflamayotgan bo‘lsa va sababini topa olmasangiz, Level Marketing’da bepul audit so‘rang — limitlar, to‘lovlar va kampaniya tuzilmasini birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Meta reklamasi uchun to‘lov: O‘zbekistondan karta va xatolar](/blog/meta-reklama-tolovi/)
- [Reklama hisobi vaqt mintaqasi va valyutasi: xato va tuzatish](/blog/reklama-hisobi-vaqt-mintaqasi-valyuta/)
- [Meta biznes portfeli (Business Manager): ochish va sozlash](/blog/meta-business-portfolio/)
