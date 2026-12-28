---
title: Xaridlar va ombor uchun sun’iy intellekt: 5 vazifa va promptlar
description: Kichik kompaniyada xaridlar va ombor uchun AI: yetkazuvchilarni solishtirish, so‘rov xati, talab prognozi, buyurtma nuqtasi, inventarizatsiya farqi. Promptlar va reja.
date: 2026-12-11
slug: xaridlar-va-ombor-uchun-suniy-intellekt
type: article
tags: xaridlar, ombor, sun’iy intellekt, zaxira, yetkazuvchi
key: xaridlar-va-ombor-uchun-suniy-intellekt
rubric: biznes
---

Xaridlar va ombor uchun sun’iy intellekt — yetkazuvchilarni solishtirish, narx so‘rovi xatini yozish, sotuv tarixidan talabni taxmin qilish va inventarizatsiya farqlarini tahlil qilishda yordam beruvchi chat-yordamchi. U buyurtma bermaydi va shartnoma imzolamaydi: raqamni tekshirish va qaror odamda. Quyida 5 vazifa, tayyor promptlar va 2 haftalik reja.

## Xaridlar va omborda AI nima qila oladi: jadval

Kichik kompaniyada xarid menejeri va omborchi ko‘pincha bitta odam yoki ikki kishi. AI ularning jadval va xat bilan bog‘liq vaqtini oladi. Hamma vazifa oddiy chat-yordamchi va Excel yoki Google Sheets bilan bajariladi.

| Vazifa | Vosita turi | Odam nimani tekshiradi |
|---|---|---|
| Yetkazuvchilar jadvali | Chat-yordamchi | Narx, to‘lov muddati, yetkazish: har bir raqam asl taklifdan |
| So‘rov xati (RFQ) | Chat-yordamchi | Texnik talab, miqdor, muddat |
| Talab prognozi | Chat + jadval | Mavsum, aksiya, kutilmagan holatlar |
| Buyurtma nuqtasi | Jadval formulasi, chat tushuntirishi | Yetkazish muddati va minimal partiya |
| Inventarizatsiya farqi | Chat + jadval | Sababni omborda ko‘z bilan tekshirish |

## 1. Yetkazuvchilarni solishtirish jadvali

Yetkazuvchilarni solishtirish — bir xil mahsulot bo‘yicha taklifni narx, muddat va shart bilan yonma-yon qo‘yish. AI uchta PDF yoki xabardagi taklifni yagona jadvalga yig‘adi.

Prompt: «Mana [3] yetkazuvchining taklifi: [matnlar]. Jadval qil: yetkazuvchi, narx 1 dona, minimal partiya, to‘lov muddati, yetkazish muddati, kafolat. Taklifda ko‘rsatilmagan katakka ‘ko‘rsatilmagan’ yoz, taxmin qilma.»

Tekshiruv: jadvaldagi har bir raqamni asl taklif bilan solishtiring. Narx bo‘yicha qaror faqat narx emas: umumiy xarajat = narx + yetkazish + to‘lov muddatining qiymati + nuqson xavfi. Yetkazuvchining ishonchliligini AI aytmaydi: [Kontragentni tekshirish: 15 daqiqalik ro‘yxat](/blog/kontragentni-tekshirish/).

## 2. Narx so‘rovi xati (RFQ)

RFQ — yetkazuvchidan narx va shart so‘rab yuboriladigan xat. AI matnni bir xil tuzilmada yozadi, shunda javoblarni solishtirish oson.

Prompt: «Yetkazuvchiga [uz/ru] tilida rasmiy, qisqa xat yoz. Mahsulot: [nomi, o‘lchami, sifat talabi], miqdor: [son], yetkazish joyi: [shahar], kerak sana: [sana]. Narx, minimal partiya, to‘lov va yetkazish shartini, javob muddatini so‘ra. 6 jumladan oshirma.»

Tekshiruv: texnik talab va miqdorni odam tekshiradi, kompaniya rekvizitlari va narx chegaralari xatga AI orqali kiritilmaydi.

## 3. Talab prognozi sotuv tarixidan

Talab prognozi — keyingi oy qancha sotilishini taxmin qilish. Kichik kompaniya uchun oddiy usul yetarli: oxirgi 4–8 haftaning o‘rtachasi, mavsum va aksiya uchun tuzatish. AI murakkab model qurmaydi; u jadvalni tozalaydi, formulani yozib beradi va natijani tushuntiradi. Formulalar uchun [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/) maqolasiga qarang.

Prompt: «Mana oxirgi 8 haftalik sotuv: [hafta — dona]. Har haftaning o‘rtachasi va 4 haftalik harakatlanuvchi o‘rtachani hisobla. Keyingi hafta uchun taxminiy oraliqni yoz. Qaysi haftalarda keskin o‘zgarish bor, ko‘rsat.»

Reklama o‘sishi talabni oshirsa, prognozni lidlar bilan bog‘lang: [Lidlar prognozi](/blog/lidlar-prognozi/).

## 4. Buyurtma nuqtasi va xavfsizlik zaxirasi

Buyurtma nuqtasi — zaxira shu darajaga tushganda yangi buyurtma berish kerak bo‘lgan miqdor. Formula: kunlik sotuv × yetkazish kunlari + xavfsizlik zaxirasi. Xavfsizlik zaxirasi — kutilmagan kechikish yoki talab o‘sishiga qarshi qo‘shimcha zaxira.

Prompt: «Mahsulot [nomi]. Kunlik o‘rtacha sotuv [son], yetkazish [son] kun, kechikish bo‘lishi mumkin [son] kun. Buyurtma nuqtasini hisoblab, formulani qadamma-qadam ko‘rsat.»

Tekshiruv: yetkazish muddatini haqiqiy buyurtmalardan oling, taklifdagi va’dadan emas.

## Xarid bo‘limi uchun AI: ABC tahlil bilan boshlang

Hamma mahsulotga bir xil e’tibor bermaslik uchun ABC tahlil kerak. A guruh — tushumning taxminan 80 foizini beradigan oz sonli mahsulot, B — o‘rta, C — ko‘p, ammo kam tushum beradigan mahsulotlar. AI jadvaldagi sotuvni tushum bo‘yicha saralab, guruhlarni belgilab beradi.

Prompt: «Mana mahsulot va oylik tushum jadvali: [jadval]. Tushum bo‘yicha kamayish tartibida saralab, yig‘ma ulushni hisobla. 80 foizgacha A, 95 foizgacha B, qolgani C deb belgila.»

Natija nima beradi: A guruh uchun buyurtma nuqtasi va xavfsizlik zaxirasi qat’iy hisoblanadi, C guruh uchun esa oddiy qoida yetadi. Shu tariqa xarid menejeri vaqtini eng qimmat tovarlarga sarflaydi. Tekshiruv: AI’ning guruhlarini 3–4 mahsulotda qo‘lda qayta hisoblang.

## Level Marketing tajribasi: talab o‘sganda ombor tayyormi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz. 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet. Biz omborni boshqarmaymiz; lekin reklama talab yaratadi, talab esa zaxiraga borib taqaladi, shuning uchun xarid va ombor reklama bilan to‘g‘ridan to‘g‘ri bog‘liq.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lid-forma reklamasi, 2026-yil noyabrgacha): elektronika va asbob-uskuna do‘konlarida taxminan 0,39 dollar, B2B va ishlab chiqarishda 1,89 dollar. Bular reklama raqami, sotuv emas. Muhim xulosa: arzon lid ko‘p murojaat degani; murojaat ko‘p bo‘lsa, tovar bor-yo‘qligini ombor tezda aytishi kerak.

| Soha | Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi |
|---|---|
| Elektronika va asbob-uskuna do‘konlari | ≈ $0,39 |
| B2B va ishlab chiqarish | ≈ $1,89 |

Amaliy qoida: reklamani kuchaytirishdan oldin xaridchi bilan 2 haftalik prognozni solishtiring. Biz lidga 30 daqiqa ichida javob berishni standart qilganmiz, ammo agar javobda «tovar yo‘q» bo‘lsa, bu tezlik foydasiz. Ulgurji asbob-uskuna savdosining ochiq keysi: [TEH keysi](/blog/keys-teh-elektr-asboblar/).

Taxminan 3 000 ta o‘z reklama videomizni tahlil qilib, qaysi hook ishlashini bilganmiz: xuddi shunday, ombor ham o‘z ma’lumotini (qaysi tovar tez ketadi) tahlil qilishi kerak.

Reklama va zaxirani birga rejalashtirmoqchi bo‘lsangiz, [bepul auditga ariza qoldiring](/ariza/).

## 5. Inventarizatsiya farqini tahlil qilish

Inventarizatsiya farqi — hisobdagi qoldiq bilan haqiqiy sanoq o‘rtasidagi tafovut. AI sababni topmaydi, lekin farqlarni guruhlab, ehtimoliy sabablar ro‘yxatini beradi: noto‘g‘ri kirim, qaytarilgan tovar, boshqa nomdagi bir xil mahsulot, ikki marta hisob.

Prompt: «Mana farqlar jadvali: [artikul, hisobdagi, sanalgan]. Farqni mutlaq va foizda hisobla, eng katta 10 tasini ko‘rsat va har biri uchun 3 ta ehtimoliy sabab yoz. Sabab deb tasdiqlama, tekshirish savolini ber.»

Tekshiruv: omborchi har bir sababni hujjat va jismoniy ko‘rik bilan tasdiqlaydi. Qarzlar bilan bog‘liq jadvallar uchun [Debitor va kreditor qarz](/blog/debitor-va-kreditor-qarz/).

## Qo‘shimcha vazifalar: tarjima, hujjat va muddati o‘tgan tovar

Chet eldan olinadigan tovarda yetkazuvchi bilan yozishma ko‘pincha ingliz yoki rus tilida bo‘ladi. AI xatni tarjima qiladi va qisqa mazmun beradi, lekin raqam va shartni o‘zingiz tekshirasiz. Hujjatlar (invoys, yuk xati) bo‘yicha farqni topish uchun ikkita hujjatni solishtirishni so‘rang: «Ikki hujjatdagi miqdor va narx farqini jadvalda ko‘rsat».

Muddati o‘tadigan tovarda (oziq-ovqat, kosmetika, dori) AI qoldiqni yaroqlilik muddati bo‘yicha saralaydi va birinchi sotilishi kerak bo‘lgan partiyalar ro‘yxatini beradi. Bu FIFO qoidasi: birinchi kelgan birinchi chiqadi. Faqat sana ustunini toza saqlang: sana turli formatda yozilgan bo‘lsa, model xato qiladi. Shuning uchun jadvalni oldin bir formatga keltiring.

## Shartli misol: buyurtma nuqtasi va prognoz

Raqamlar shartli misol. Do‘kon bir mahsulotdan kuniga o‘rtacha 12 dona sotadi. Oxirgi 4 hafta: 78, 90, 84, 96 dona. O‘rtacha 87 dona haftasiga, ya’ni 12,4 dona kuniga.

- yetkazish 7 kun: 12 × 7 = 84 dona;
- xavfsizlik zaxirasi 3 kunlik: 12 × 3 = 36 dona;
- buyurtma nuqtasi: 84 + 36 = 120 dona.

Qoldiq 120 donaga tushganda buyurtma beriladi. Agar reklama talabni 30 foizga oshirsa, kunlik sotuv 12 × 1,3 = 15,6 dona bo‘ladi, nuqta esa 15,6 × 10 = 156 dona. Reklama boshlanishidan oldin 36 dona ko‘proq zaxira kerak. Bu formulani AI yozib beradi, lekin yetkazish muddatini xaridchi tekshiradi.

## Xarid va omborda AI’ga nima topshirilmaydi

- yakuniy narx va to‘lov shartini kelishishni;
- shartnomani imzolashni va yetkazuvchini «ishonchli» deb baholashni;
- bank rekvizitlari va maxfiy narxlar ro‘yxatini umumiy chat-xizmatga: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/);
- jadvaldagi raqamni tekshirmasdan qabul qilishni: model xato qilishi mumkin, qarang [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/).

Yetkazib berish va marshrut vazifalari uchun [Logistikada sun’iy intellekt](/blog/logistikada-suniy-intellekt/) maqolasini ko‘ring.

## Boshlash rejasi: 2 hafta

1. 1–2-kun: eng ko‘p sotiladigan 20 ta mahsulot va ularning 8 haftalik sotuvini bitta jadvalga yig‘ing.
2. 3–4-kun: har biri uchun yetkazish muddatini haqiqiy buyurtmalardan yozing.
3. 5–7-kun: buyurtma nuqtasini hisoblang, farqni xaridchi bilan ko‘rib chiqing.
4. 8–10-kun: 3 ta yetkazuvchiga bir xil RFQ yuboring, javobni jadvalga yig‘dirib solishtiring.
5. 11–14-kun: bitta bo‘limda inventarizatsiya o‘tkazib, farqni tahlil qiling.

## Savol-javob

### Xaridlar uchun sun’iy intellektdan qanday foydalaniladi?

Taklifni jadvalga yig‘ish, RFQ xati yozish, narxlarni solishtirish va hisobot tayyorlash uchun. Narx va shartni kelishish odamda qoladi.

### AI ombor uchun talabni to‘g‘ri prognoz qiladimi?

Oddiy tarix bo‘yicha taxminiy oraliq beradi. Mavsum, aksiya va kutilmagan holatlarni odam qo‘shadi.

### Omborchi AI’dan nimaga foydalansin?

Inventarizatsiya farqini guruhlash, buyurtma nuqtasini hisoblash va qoldiq hisobotini tushuntirish uchun.

### Yetkazuvchi taklifini ChatGPT’ga yuklasam bo‘ladimi?

Maxfiy narx va rekvizitlarsiz bo‘ladi. Kompaniya siyosatini oldindan belgilang va nomlarni almashtiring.

## Xulosa

Xarid va omborda AI vaqtni jadval, xat va hisob-kitobda tejaydi. Narxni kelishish, yetkazuvchini tanlash va sanoqni tasdiqlash esa odamda qoladi. Bitta mahsulot guruhidan boshlang va 2 hafta o‘lchang. Reklama va zaxirani muvofiqlashtirish uchun Level Marketing’ning bepul auditiga yozing.

## Shu mavzuda yana

- [Logistikada sun’iy intellekt: 6 vazifa va tayyor promptlar](/blog/logistikada-suniy-intellekt/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Lidlar prognozi: byudjet, CPL trendi va mavsum bo‘yicha hisob](/blog/lidlar-prognozi/)
