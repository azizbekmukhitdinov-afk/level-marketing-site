---
title: Click va Payme ulash: to‘lov havolasi, integratsiya, solishtirish
description: Onlayn do‘kon uchun Click va Payme ulash: nima kerak, to‘lov havolasi yoki saytga integratsiya, komissiya mantiqi, pulni qaytarish va to‘lovlarni solishtirish.
date: 2026-12-01
slug: click-payme-ulash
type: article
tags: Click, Payme, onlayn to‘lov, onlayn do‘kon, integratsiya
key: click-payme-ulash
rubric: biznes
---

O‘zbekistonda onlayn to‘lov deganda ko‘pchilik Click va Payme’ni tushunadi: bu ilovalar millionlab odamlarning telefonida bor. Do‘kon uchun ularni ulash naqd to‘lov va rad etishlar ulushini kamaytiradi, pul tezroq tushadi. Bu maqolada ulash uchun nima kerakligini, to‘lov havolasi va saytga integratsiya farqini, komissiya, pulni qaytarish va solishtirishni ko‘rib chiqamiz.

Shartlar va talablar vaqt o‘tishi bilan o‘zgaradi, shuning uchun aniq ro‘yxat va tariflarni to‘lov tizimining o‘zidan so‘rang.

## Ulash uchun nima kerak

Ikkala tizim ham biznes bilan shartnoma asosida ishlaydi: siz «merchant» (provayder) bo‘lasiz va to‘lovlar hisob raqamingizga tushadi.

Asosiy talablar:

- **Huquqiy maqom.** Payme’ning [dasturchilar uchun hujjatlarida](https://developer.help.paycom.uz/) aytilishicha, kassalar yuridik shaxslar va yakka tartibdagi tadbirkorlar uchun ochiladi (YaTT, MChJ, AJ va boshqalar). Click uchun ham biznes ro‘yxatdan o‘tgan bo‘lishi kerak. O‘zini o‘zi band qilgan shaxs bo‘lsangiz, maqomingiz mos kelishini to‘lov tizimidan so‘rang.
- **Bank hisob raqami.** To‘lovlar shu hisobga o‘tkaziladi.
- **Shartnoma.** Ariza ko‘rib chiqilgach, shartnoma imzolanadi. Unda komissiya, pul o‘tkazish muddati va qaytarish tartibi yoziladi.
- **Sayt yoki boshqa savdo kanali.** Odatda nima sotayotganingiz va qayerda sotayotganingiz so‘raladi. Sayt bo‘lsa, unda taklif, narxlar, aloqa va qaytarish shartlari ko‘rinib tursin.

Qaytarish shartlarini qanday yozish haqida [onlayn do‘kon qaytarish siyosati](/blog/onlayn-dokon-qaytarish-siyosati/) maqolasida batafsil yozganmiz.

Click ham, Payme ham shartnomadan keyin merchant kabineti beradi: unda tranzaksiyalar, hisobotlar va sozlamalar bor.

## Ulanish usullari: havoladan to‘liq integratsiyagacha

To‘lovni qabul qilishning bir necha darajasi bor. Ularni biznes hajmiga qarab tanlang.

| Usul | Qanday ishlaydi | Kimga mos |
|---|---|---|
| To‘lov havolasi | Operator summani kiritib, mijozga havola yuboradi | Instagram va Telegram orqali sotuv, kam buyurtma |
| Telegram bot orqali to‘lov | Bot buyurtma oladi va to‘lov sahifasini ochadi | Telegram’da faol do‘konlar |
| CMS plagini | Tayyor modul sayt platformasiga o‘rnatiladi | Tayyor platformadagi saytlar |
| API integratsiya | Sayt to‘lov tizimi bilan to‘g‘ridan-to‘g‘ri ishlaydi | Ko‘p buyurtmali do‘konlar, o‘z tizimi borlar |

Click’ning [rasmiy hujjatlarida](https://docs.click.uz/) Shop API, Merchant API, to‘lov havolasi, CMS plaginlari va Telegram orqali to‘lov bo‘limlari bor. Shop API’da provayder tizimi ikkita so‘rovni qo‘llab-quvvatlashi kerak: Prepare va Complete. Payme hujjatlarida esa Merchant API, Subscribe API, to‘lovni boshlash va CMS plaginlari bo‘limlari bor.

**To‘lov havolasi** eng tez yo‘l: dasturchi kerak emas. Kamchiligi — operator har bir buyurtmada qo‘lda havola yaratadi va to‘lovni tekshiradi. Kuniga 10–15 ta buyurtmagacha bu normal ishlaydi.

**API integratsiya** buyurtma va to‘lovni avtomatik bog‘laydi: mijoz to‘laydi, buyurtma holati o‘zi «to‘langan»ga o‘tadi. Buning uchun dasturchi va test muhitida tekshirish kerak. Telegram do‘kon uchun bot yaratish asoslarini [Telegram bot yaratish](/blog/telegram-bot-yaratish/) maqolasida ko‘rib chiqqanmiz.

### Qaysi usulni tanlash: oddiy qoida

- **Kuniga 15 tagacha buyurtma, sayt yo‘q** — to‘lov havolasi. Operator uchun havola yaratish va to‘lovni tekshirish bo‘yicha qisqa yo‘riqnoma yozing.
- **Asosiy sotuv Telegram’da** — bot orqali to‘lov. Mijoz chatdan chiqmasdan to‘laydi.
- **Sayt tayyor platformada** — avval platforma uchun rasmiy plagin bor-yo‘qligini tekshiring, bu dasturchi xarajatini kamaytiradi.
- **Kuniga o‘nlab buyurtma va o‘z tizimingiz** — API integratsiya. Shu bosqichda qo‘lda ishlash xatolari integratsiya narxidan qimmatga tushadi.

Usulni o‘zgartirish mumkin: ko‘p do‘konlar havoladan boshlaydi va buyurtmalar o‘sgach integratsiyaga o‘tadi.

## Komissiya va uning narxga ta’siri

To‘lov tizimi har bir to‘lovdan foiz oladi. Aniq foiz shartnomada yoziladi va biznes turi, aylanma va kelishuvga qarab farq qilishi mumkin, shuning uchun uni to‘lov tizimining o‘zidan so‘rang.

Komissiyani narxga qanday qo‘shish kerak? Uni alohida xarajat sifatida unit-ekonomikaga kiriting.

**Shartli misol.** O‘rtacha chek 300 000 so‘m, komissiya 2 foiz deb olaylik. Har bir onlayn to‘lovda 6 000 so‘m to‘lov tizimiga ketadi. Oyiga 500 ta onlayn to‘lov bo‘lsa, bu 3 000 000 so‘m. Endi naqd to‘lov bilan solishtiring: avvalgi maqolada hisoblaganimizdek, rad etilgan bitta naqd buyurtma do‘konga taxminan 65 000 so‘mga tushadi (o‘sha shartli misol). Agar onlayn to‘lov oyiga atigi 50 ta rad etishning oldini olsa, tejov 3 250 000 so‘m bo‘ladi — komissiyadan ko‘p. Batafsil hisob [yetkazib berishda naqd to‘lov](/blog/naqd-tolov-yetkazib-berishda/) maqolasida.

Komissiyani mijozga «ustama» qilib qo‘shish odatda yomon g‘oya: odam onlayn to‘lovni jarima deb his qiladi. Aksincha, onlayn to‘lovni rag‘batlantiring: bepul yetkazib berish, kichik bonus yoki tezroq jo‘natish. Marjani hisoblashda [marja va ustama](/blog/marja-va-ustama/) farqini adashtirmang.

## Pulni qaytarish

Qaytarish jarayoni oldindan o‘ylangan bo‘lishi kerak, aks holda birinchi nizo kuni vahima boshlanadi.

Asosiy qoidalar:

- **Qanday to‘langan bo‘lsa, shunday qaytariladi.** Mijoz kartadan to‘lagan bo‘lsa, pul odatda shu kartaga qaytariladi. Qonun ham buni asosiy qoida deb belgilaydi, agar tomonlar boshqacha kelishmagan bo‘lsa.
- **Bekor qilish va qaytarish farqi.** Ba’zan tranzaksiyani bekor qilish (masalan, buyurtma jo‘natilmagan bo‘lsa) va keyingi qaytarish turlicha amalga oshiriladi. Qaysi holatda nima qilish mumkinligini va muddatlarni shartnoma hamda merchant kabinetida tekshiring.
- **Kim qaror qiladi.** Qaytarishni faqat belgilangan xodim tasdiqlaydi, har bir qaytarish CRM’da sabab bilan yoziladi.
- **Mijozga xabar.** «Pul qaytarildi, kartangizga tushishi bank tomonidan bir necha kun olishi mumkin» — bu ko‘p qo‘ng‘iroqlarning oldini oladi.

## To‘lovlarni solishtirish

Solishtirish — bu merchant kabinetidagi to‘lovlar, bankka tushgan pul va CRM’dagi buyurtmalar bir-biriga mos kelishini tekshirish. Busiz «pul qayerga ketdi?» degan savollar to‘planib boradi.

Haftalik solishtirish tartibi:

1. Merchant kabinetidan hafta bo‘yicha tranzaksiyalar ro‘yxatini yuklab oling.
2. CRM’dan shu davrdagi «onlayn to‘langan» buyurtmalarni oling.
3. Buyurtma raqami bo‘yicha ikki ro‘yxatni solishtiring.
4. Bank ko‘chirmasidagi tushumni tranzaksiyalar summasidan komissiya ayirilgan holda tekshiring.
5. Farqlarni alohida varaqqa yozing va sababini toping.

| Farq turi | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| To‘lov bor, buyurtma yo‘q | Operator buyurtmani kiritmagan | CRM’ga kiritish, mijozga qo‘ng‘iroq |
| Buyurtma «to‘langan», to‘lov yo‘q | Qo‘lda xato belgilangan | Mijozdan chek so‘rash, holatni tuzatish |
| Summa mos emas | Chegirma yoki qisman to‘lov | Buyurtma summasini yangilash |
| Bankka kam tushgan | Komissiya yoki qaytarish | Shartnoma bo‘yicha tekshirish |

Naqd pul oqimi va onlayn tushumni alohida kuzatish [kassa uzilishi](/blog/kassa-uzilishi/) xavfini kamaytiradi.

Fiskal chek masalasi alohida: onlayn to‘lovlar uchun chek va mahsulot kodlari bo‘yicha amaldagi talablarni buxgalteringiz bilan tekshiring. Click hujjatlarida fiskalizatsiya uchun alohida bo‘lim bor.

## Ko‘p uchraydigan xatolar

- **Faqat bitta tizim.** Mijozlarning bir qismi Click’dan, boshqasi Payme’dan foydalanadi. Iloji bo‘lsa, ikkalasini ham ulang.
- **To‘lov tugmasini yashirish.** Onlayn to‘lov checkout’da birinchi va ko‘rinadigan variant bo‘lsin.
- **Test qilmaslik.** Integratsiyadan keyin kichik summa bilan haqiqiy to‘lov, bekor qilish va qaytarishni sinab ko‘ring.
- **Solishtirishni oy oxiriga qoldirish.** Bir oylik farqlarni topish bir haftalikdan ancha qiyin.
- **Kabinetga hamma kirishi.** Kirish huquqini faqat kerakli xodimlarga bering va ikki bosqichli himoyani yoqing.

## Savol-javob

### Saytsiz Click va Payme ulash mumkinmi?

Ko‘pincha mumkin: to‘lov havolasi va Telegram bot orqali to‘lov sayt talab qilmaydi. Lekin har bir tizim arizani o‘zicha ko‘rib chiqadi, shuning uchun savdo kanalingiz bo‘yicha talablarni oldindan so‘rang.

### Ulash qancha vaqt oladi?

Bu hujjatlar to‘liqligi va tanlagan usulga bog‘liq. To‘lov havolasi shartnomadan keyin tez ishga tushadi, API integratsiya esa dasturchi ishi va test bilan ko‘proq vaqt oladi.

### Mijoz to‘lab, keyin buyurtmani bekor qilsa-chi?

Buyurtma hali jo‘natilmagan bo‘lsa, pulni tez qaytaring va buni CRM’da belgilang. Bekor qilish muddatlari va usullarini shartnomangiz bo‘yicha tekshiring.

### Komissiyani mijozga o‘tkazsak bo‘ladimi?

Texnik jihatdan narxni oshirish mumkin, lekin bu onlayn to‘lovni kamaytiradi. Mijoz to‘lovni «jarima» deb his qilmasligi uchun komissiyani umumiy narx va marjaga kiritgan ma’qul.

## Xulosa

Click va Payme’ni ulash — onlayn do‘kon uchun eng tez foyda beradigan qadamlardan biri: naqd pul bilan bog‘liq rad etishlar kamayadi, pul tezroq tushadi. Kichik hajmda to‘lov havolasidan boshlang, buyurtmalar ko‘payganda API integratsiyaga o‘ting, komissiyani unit-ekonomikaga kiriting va har hafta to‘lovlarni solishtiring. Agar to‘lov va buyurtmalar tartibga tushgan, lekin reklama kutilgan sotuvni bermayotgan bo‘lsa, Level Marketing’ning bepul auditi muammo qayerdaligini ko‘rsatadi.

## Shu mavzuda yana

- [Telegram bot yaratish: BotFather’dan birinchi arizagacha](/blog/telegram-bot-yaratish/)
- [Landing sahifa: ariza olib keladigan tuzilma](/blog/landing-sahifa/)
- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
