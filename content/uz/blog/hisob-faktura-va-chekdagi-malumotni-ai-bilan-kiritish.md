---
title: Hisob-faktura va chekdagi ma’lumotni AI bilan kiritish
description: Hisob-faktura va chekdagi ma’lumotni AI bilan kiritish: rasmni tayyorlash, prompt namunasi, summani tekshirish qoidalari va maxfiylik bo‘yicha ogohlantirish.
date: 2026-12-27
slug: hisob-faktura-va-chekdagi-malumotni-ai-bilan-kiritish
type: article
tags: AI, hisob-faktura, chek, hujjat kiritish
key: hisob-faktura-va-chekdagi-malumotni-ai-bilan-kiritish
rubric: biznes
cohort: biz3
---

Hisob-faktura va chekdagi ma’lumotni AI bilan kiritish — surat yoki PDF dan sana, yetkazib beruvchi, tovar, miqdor va summani jadvalga ko‘chirish. Model qo‘lda terishni kamaytiradi, ammo har bir summa arifmetik tekshiruvdan va asl hujjat bilan solishtirishdan o‘tishi kerak.

## Avval elektron hujjatni tekshiring

O‘zbekistonda ko‘plab yetkazib beruvchilar elektron hisob-faktura beradi, va unda ma’lumot allaqachon tuzilgan holda bo‘ladi. Bunday hujjatni rasmga olib qayta o‘qitishning hojati yo‘q: operator tizimidan yuklab olish aniqroq. AI qog‘oz chek, qo‘lda to‘ldirilgan yuk xati va xorijiy invoys uchun foydali. Elektron hujjat tartibi [Elektron hisob-faktura: kim beradi, muddat va namuna 2026](/blog/elektron-hisob-faktura/) va [Didox nima: tarif, ERI va birinchi hisob-faktura](/blog/didox-biznes-uchun/) maqolalarida yoritilgan.

## Rasmni qanday tayyorlash kerak

Natija sifati rasm sifatidan boshlanadi:

- hujjatni tekis joyda, butun qirralari bilan suratga oling;
- soya va chaqnashdan saqlaning;
- bir rasmda bitta hujjat bo‘lsin;
- qog‘oz chek vaqt o‘tishi bilan o‘chishi mumkin, tezda skanerlang;
- fayl nomiga sana va raqam qo‘ying.

## Tayyor prompt

Ustunlarni aniq sanab bering va noaniqlikni belgilashni talab qiling:

«Rasmdagi hujjatdan jadval tuz: hujjat raqami, sana, yetkazib beruvchi, tovar nomi, o‘lchov birligi, miqdor, narx, summa, soliq (agar yozilgan bo‘lsa), jami. O‘qib bo‘lmagan joyga “noaniq” deb yoz, taxmin qilma. Raqamlarni qanday yozilgan bo‘lsa, shunday ko‘chir. Oxirida qatorlar summasi jami bilan mos kelishini tekshir.»

Natija namunasi (shartli):

| Tovar | Miqdor | Narx | Summa |
|---|---|---|---|
| Qog‘oz A4 | 10 | 45 000 | 450 000 |
| Ruchka | 50 | 2 000 | 100 000 |
| Jami | | | 550 000 |

## Tekshirish formulalari

Har bir hujjatda uch nazoratni avtomatik qo‘ying. Birinchi: miqdor × narx = qator summasi. Ikkinchi: qatorlar yig‘indisi = hujjat jami. Uchinchi: agar soliq ko‘rsatilgan bo‘lsa, soliqsiz summa + soliq = to‘lanadigan summa. Shartli misol: 10 × 45 000 = 450 000 va 50 × 2 000 = 100 000, jami 550 000. Agar jamida 505 000 yozilsa, raqamlardan biri noto‘g‘ri o‘qilgan.

| Tekshiruv | Nima qidiriladi |
|---|---|
| Takror | bir xil raqam va sana ikki marta |
| Sana | kelajakdagi yoki noreal sana |
| Valyuta | so‘m va dollar aralashuvi |
| Birlik | dona, quti, kg chalkashligi |

## Jadvaldan hisob dasturiga

Jadvalni buxgalteriya dasturiga import qilishdan oldin ustun formati (sana, raqam) mos kelishini tekshiring va kichik partiyada sinang. Har bir qatorga asl fayl nomini bog‘lab qo‘ying, tekshiruv paytida topish oson bo‘ladi. Soliq hisobiga oid savolda buxgalterga murojaat qiling: AI rasmiy hisobot o‘rnini bosmaydi.

## Level Marketing tajribasi: ma’lumot kiritishda nazorat

Level Marketing — Toshkentdagi 3 yillik agentlik, jamoada 25 dan ortiq mutaxassis, bizga 30 dan ortiq brend ishonadi. Ish jarayonimizdan bitta qoidani eslatib o‘tamiz: CRM tizimimizdagi sun’iy intellekt yordamchisi sotuv qo‘ng‘iroqlari sifatini tekshiradi va e’tiborsiz qolgan lidlarni eslatadi, ammo qarorni odamlar qabul qiladi. Hujjat kiritishda ham shu tartibni maslahat beramiz: model qoralama tayyorlasin, buxgalter yoki mas’ul xodim tasdiqlasin, o‘zgartirishlar izi qolsin. Xarajatlar toza bo‘lsa, reklama xarajatining foydasini ham aniqroq hisoblaysiz. Marketing xarajatlaringizni ko‘rib chiqish uchun [bepul audit so‘rang](/ariza/).

Reklama to‘lovlari cheklarini ham alohida toifada yuriting: shunda oy oxirida reklama xarajatini lidlar soniga bo‘lib, bitta ariza narxini o‘zingiz hisoblaysiz.

Buning uchun alohida dastur shart emas: chekni rasmga olib, shu kuni jadvalga qo‘shish odati kifoya. Toifalarni bir marta kelishib oling va keyin o‘zgartirmang, aks holda oylarni solishtirib bo‘lmaydi.

## Maxfiylik

Hujjatda rekvizit, telefon va mijoz ma’lumoti bo‘lishi mumkin. Tashqi xizmatga yuklashdan oldin kompaniya siyosatini va tarifdagi ma’lumot sozlamalarini o‘qing, keraksiz qismini yoping. Tovar kirimi qog‘ozlari haqida [Yuk xati nima: turlari, rekvizitlar va namuna](/blog/yuk-xati-nima/) maqolasi bor.

## Xatolarning ko‘p uchraydigan turlari

Model o‘qishda ko‘pincha bir necha joyda adashadi. Ularni bilsangiz, tekshirish tezroq bo‘ladi.

| Xato | Misol | Qanday ushlanadi |
|---|---|---|
| O‘xshash raqamlar | 1 va 7, 3 va 8 | qator summasi mos kelmaydi |
| Ming ajratgichi | 45.000 va 45,000 | narx juda kichik yoki katta |
| Surilgan ustun | miqdor narx ustuniga tushadi | formulalar buziladi |
| Qisqartma nom | “Qog‘. A4” boshqa tovar bo‘lib ko‘rinadi | tovar ro‘yxati bilan solishtirish |

Shu sababli tovar nomlari uchun o‘zingizning ma’lumotnomangizni tuzing: har bir qisqartmani asosiy kod bilan bog‘lang. ChatGPT ga “nomni ro‘yxatdagi kodga moslab ber, mos kelmasa “yangi” deb yoz” deb ko‘rsatma bering.

## Ish jarayonini tashkil qilish

Kuniga o‘nlab hujjat bo‘lsa, navbat tizimi yarating: “kiritildi”, “tekshirildi”, “tasdiqlandi”. Kirituvchi va tasdiqlovchi bir odam bo‘lmasin. Haftada bir tasodifiy beshta hujjatni asl nusxa bilan solishtirib, xato foizini yozib boring: 100 maydondan 3 tasi noto‘g‘ri bo‘lsa, xato 3 %. Foiz oshsa, rasm sifati yoki prompt muammosi.

Kichik biznesga ko‘pincha jadval va qo‘lda tasdiqlash yetadi. Hujjat soni ko‘payganda hisob dasturining o‘z import imkoniyati yoki maxsus tanib olish xizmatini sinab ko‘rish mumkin; tanlashda o‘zbek va rus tilidagi hujjatlarda sinov talab qiling.

## Sinov bilan boshlang

Avval o‘tgan oyning yigirmata hujjatini oling va ularni qo‘lda ham, AI bilan ham kiriting. Ikki natijani maydon bo‘yicha solishtiring va ketgan vaqtni yozing. Shartli misol: qo‘lda bitta hujjatga 4 daqiqa, AI va tekshiruv bilan 1,5 daqiqa ketsa, 200 hujjatda oyiga 500 daqiqa, ya’ni 8 soatdan ko‘proq tejaladi. Xato ulushi qo‘lda kiritishdan yuqori chiqsa, promptni va rasm sifatini yaxshilang, keyin qayta sinang. Natijaga ishonch hosil bo‘lgach, jarayonni yozma ko‘rsatmaga aylantiring, shunda xodim almashsa ham tartib saqlanadi.

## Hujjat arxivi

Jadval bilan birga asl fayllarni ham saqlang: papkalarni yil va oy bo‘yicha, nomlarni sana-yetkazib beruvchi-raqam shaklida yuriting. Saqlash muddati soliq va buxgalteriya talablariga bog‘liq, buxgalteringizdan aniqlang. Qog‘oz asli ham kerak bo‘lishi mumkin, shuning uchun rasm uning o‘rnini bosadi deb hisoblamang.

Model hujjat haqiqiyligini tekshirmaydi: shubhali chek bo‘lsa, yetkazib beruvchidan aniqlang. Tovar qabul qiluvchi miqdorni amalda sanasin, chunki to‘g‘ri o‘qilgan yuk xati ham kelgan tovarga mos kelmasligi mumkin.

## Savol-javob

### Qo‘lda yozilgan chekni AI o‘qiy oladimi?
Ba’zan o‘qiydi, lekin xato ehtimoli yuqori. Summalarni albatta solishtiring.

### Jami to‘g‘ri chiqsa, hammasi to‘g‘rimi?
Har doim emas: ikki xato bir-birini qoplashi mumkin. Nazorat uchun tasodifiy qatorlarni ham tekshiring.

### Bir vaqtda nechta hujjat yuklash mumkin?
Xizmat limitiga bog‘liq. Kichik partiyalarda ishlash xatoni topishni osonlashtiradi.

## Xulosa

Elektron hujjat bo‘lsa, uni to‘g‘ridan-to‘g‘ri yuklab oling; qog‘oz uchun AI qoralama, odam tasdig‘i va uchta formula yetarli boshlanish.

## Shu mavzuda yana

- [Elektron hisob-faktura: kim beradi, muddat va namuna 2026](/blog/elektron-hisob-faktura/)
- [Didox nima: tarif, ERI va birinchi hisob-faktura](/blog/didox-biznes-uchun/)
- [Yuk xati nima: turlari, rekvizitlar va namuna](/blog/yuk-xati-nima/)
