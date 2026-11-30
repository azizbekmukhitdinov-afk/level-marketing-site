---
title: Advantage+ sotuv kampaniyasi: talablar, mijozlar ulushi, qachon
description: Advantage+ sotuv kampaniyasi (sobiq Advantage+ shopping): uchta avtomatik richag, signal talablari, mavjud mijozlarga ketadigan byudjet va qachon ishlatish kerakligi.
date: 2026-12-01
slug: advantage-plus-sotuv
type: article
tags: Meta Ads, Advantage+, sotuv kampaniyasi, onlayn do‘kon
key: advantage-plus-sotuv
rubric: target
---

Meta reklama kabinetida «Sotuv» maqsadini tanlasangiz, kampaniya endi deyarli avtomatik ravishda **Advantage+ sotuv kampaniyasi** bo‘lib ochiladi. Avvalgi Advantage+ shopping kampaniyalari shu formatga ko‘chirildi va ba’zi eski sozlamalar, jumladan mavjud mijozlarga byudjet chegarasi, yangi kampaniyalarda yo‘q. Bu maqolada Advantage+ sotuv qanday tuzilgani, unga qanday signal kerakligi, byudjetning qancha qismi eski mijozlarga ketayotganini qanday tekshirish va qaysi biznes uchun u mos emasligini ko‘rib chiqamiz.

## Advantage+ sotuv kampaniyasi nima

Meta 2025-yilda kampaniya yaratishni soddalashtirdi: sotuv, ilova va lid kampaniyalari uchun alohida «shopping» oqimi o‘rniga bitta yo‘l qoldi. Kampaniya Advantage+ hisoblanishi uchun uchta richag yoqilgan bo‘lishi kerak. Bu [Meta dasturchilar hujjatida](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns) aniq yozilgan:

| Richag | Talab | Siz nimani boshqarasiz |
|---|---|---|
| Byudjet | Kampaniya darajasidagi byudjet (Advantage campaign budget) | Kunlik yoki umumiy summa, stavka strategiyasi |
| Auditoriya | Advantage+ auditoriya yoki faqat geografiya | Joylashuv, takliflar, istisnolar |
| Joylashuvlar | Joylashuvlar bo‘yicha cheklov yo‘q | Faqat kabinet darajasidagi istisnolar |

Agar bittasini o‘chirsangiz, kampaniya oddiy (qo‘lda sozlangan) sotuv kampaniyasiga aylanadi. Bu xato emas, shunchaki boshqa rejim. Muhimi, nimani tanlayotganingizni bilish.

Auditoriya qismi haqida batafsil: [Advantage+ auditoriya: keng target qachon ishlaydi va qachon yo‘q](/blog/advantage-plus-auditoriya/). Joylashuvlar haqida: [Meta reklama joylashuvlari](/blog/meta-reklama-joylashuvlari/).

## Mavjud mijozlarga byudjet chegarasi qayerga ketdi

Eski Advantage+ shopping kampaniyalarida «mavjud mijozlar uchun byudjet chegarasi» bor edi: masalan, byudjetning ko‘pi bilan 20 foizi oldin sotib olganlarga ketsin, deb belgilash mumkin edi. Meta hujjatiga ko‘ra, bu sozlama **yangi Advantage+ kampaniyalarda mavjud emas**, uni ishlatgan eski kampaniyalar esa API ning v26.0 versiyasida to‘xtatiladi.

Meta o‘rniga boshqa yo‘lni tavsiya qiladi: bitta kampaniyada **ikkita ad set**:

- birinchisida mavjud mijozlar auditoriyasi kiritiladi (kengaytirishsiz);
- ikkinchisida xuddi shu auditoriya istisno qilinadi;
- byudjet kampaniya darajasida, kreativlar ikkala ad setda bir xil.

Shunda «yangi mijoz» va «qaytgan mijoz» natijalari alohida ko‘rinadi. Bundan tashqari, kabinet sozlamalarida auditoriya segmentlarini (faol auditoriya va mavjud mijozlar) belgilab, hisobotni «Breakdown → Audience segments» bo‘yicha ochish mumkin. Bu nazorat emas, faqat hisobot, lekin byudjet qayerga ketayotganini ko‘rsatadi. Menyu nomlari va mavjudligi o‘zgarib turadi, shuning uchun kabinetingizda tekshiring.

Nega bu muhim? Mavjud mijozlarga reklama arzon va «chiroyli» ROAS beradi: ular baribir qaytib kelardi. Agar byudjetning yarmi shularga ketsa, hisobotdagi ROAS yuqori, lekin haqiqiy o‘sish kichik bo‘ladi. Bu farqni tekshirish usuli: [Inkrementallik va lift test: sotuv reklamasiz ham bo‘larmidi?](/blog/inkrementallik-lift-test/)

## Talablar: kampaniyani yoqishdan oldin

Advantage+ sotuv tizimga deyarli to‘liq erkinlik beradi. Tizim faqat siz bergan signal bilan o‘rganadi. Shuning uchun boshlashdan oldin quyidagilarni tekshiring:

| Talab | Nima uchun | Qanday tekshirish |
|---|---|---|
| Pixel va Conversions API | Purchase hodisasi yo‘qolsa, tizim noto‘g‘ri odamlarni topadi | Events Manager’da hodisalar sifati va dublikatlar |
| Purchase hodisasida summa va valyuta | ROAS va qiymat bo‘yicha optimallashtirish uchun | Test xarid qilib, hodisa parametrlarini ko‘rish |
| Yetarli konversiya soni | O‘rganish bosqichidan chiqish uchun | Haftasiga taxminan 50 ta optimallashtirish hodisasi — Meta o‘rganish bosqichi uchun ko‘rsatadigan mo‘ljal |
| Mavjud mijozlar ro‘yxati | Segmentlar va ikki ad set uchun | CRM’dan telefon va email bilan Custom Audience |
| Kamida 4–6 xil kreativ | Tizim turli odamlarga turli xabar ko‘rsatadi | Format, g‘oya va birinchi soniyalar har xil |

Pixel sozlash bo‘yicha qo‘llanma: [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/).

O‘zbekistonda ko‘p savdo saytda emas, Telegram, Direct yoki telefon orqali yopiladi. Agar saytingizda haqiqiy savatcha va to‘lov bo‘lmasa, Purchase hodisasi deyarli yo‘q. Bunday holda Advantage+ sotuv kampaniyasi «sotuv» uchun emas, saytga qo‘shimcha kirish uchun optimallashadi va pul behuda ketadi. Avval savdoni o‘lchashni hal qiling: CRM’dan sotuvlarni Meta’ga qaytarish yoki lid kampaniyasi bilan ishlash.

## Qachon ishlatish kerak va qachon yo‘q

Qaror jadvali:

| Holat | Tavsiya |
|---|---|
| Onlayn do‘kon, saytda to‘lov, oyiga 100+ xarid | Advantage+ sotuv — asosiy kampaniya |
| Onlayn do‘kon, oyiga 20–50 xarid | Advantage+ sotuv, lekin optimallashtirishni «Add to cart» yoki «Initiate checkout» ga tushirib sinash |
| Katalog 50+ mahsulot | Advantage+ sotuv + katalog reklamasi |
| Savdo faqat chatda yoki telefonda | Lid yoki xabar kampaniyasi; sotuvni CRM orqali qaytarish |
| Yangi mahsulot, signal yo‘q | Avval qo‘lda sozlangan test, keyin Advantage+ |
| Bitta qimmat xizmat (klinika, ko‘chmas mulk) | Advantage+ lidlar mosroq |

Lidlar uchun shunga o‘xshash format haqida: [Advantage+ lid kampaniyasi](/blog/advantage-plus-lidlar/).

## Ishlangan misol: ROAS va haqiqiy o‘sish

Shartli misol. Kiyim onlayn do‘koni oyiga 30 mln so‘m reklama byudjeti sarflaydi. Kabinet Advantage+ sotuv kampaniyasi bo‘yicha 150 mln so‘m tushum ko‘rsatadi: ROAS = 150 / 30 = 5,0.

Audience segments bo‘yicha breakdown ochildi:

| Segment | Sarf | Atributsiyalangan tushum | ROAS |
|---|---|---|---|
| Mavjud mijozlar | 12 mln | 84 mln | 7,0 |
| Faol auditoriya | 6 mln | 30 mln | 5,0 |
| Yangi auditoriya | 12 mln | 36 mln | 3,0 |
| Jami | 30 mln | 150 mln | 5,0 |

Byudjetning 40 foizi oldin sotib olganlarga ketgan. Ularning bir qismi reklamasiz ham qaytib kelardi. Agar bu segmentdagi xaridlarning, aytaylik, yarmi reklamasiz ham bo‘lardi deb faraz qilsak (bu faraz test bilan tekshirilishi kerak), haqiqiy qo‘shimcha tushum: 42 + 30 + 36 = 108 mln, haqiqiy ROAS ≈ 3,6.

Qaror: ikki ad setli tuzilmaga o‘tish. Mavjud mijozlar ad setiga, masalan, umumiy sarfning 15 foizi atrofida ketishini kuzatish, yangi auditoriya ad setida esa yangi kolleksiya va birinchi xarid uchun taklif. Ikki hafta o‘tgach yangi mijozlar soni va bitta yangi mijoz narxi (CAC) taqqoslanadi. Agar umumiy kabinet ROAS 5,0 dan 4,2 ga tushsa-yu, oyiga yangi mijozlar soni 40 foiz oshsa, biznes uchun bu yaxshiroq natija.

ROAS va ROMI farqi bo‘yicha: [ROAS nima: reklama qaytimini hisoblash va ROMI’dan farqi](/blog/roas-nima/).

## Ko‘p uchraydigan xatolar

- **Advantage+ ni «qo‘ydim-u unutdim» rejimi deb o‘ylash.** Kreativlarni har 2–3 haftada yangilash kerak, aks holda chastota oshadi va natija tushadi.
- **Byudjetni keskin o‘zgartirish.** Har kuni byudjetni ikki baravar qilish o‘rganishni qayta boshlatadi. Bosqichma-bosqich oshiring.
- **Bir vaqtda ko‘p Advantage+ kampaniya.** Ular bir xil odamlar uchun o‘zaro raqobatlashadi. Kichik va o‘rta byudjetda bitta asosiy kampaniya yetarli.
- **Atributsiya oynasini e’tiborsiz qoldirish.** 7 kunlik bosish va 1 kunlik ko‘rish natijalari bir xil emas; hisobotni CRM bilan solishtiring.
- **Faqat kabinet ROAS ga qarash.** Mavjud mijozlar segmentini alohida ko‘rmasangiz, o‘sishni ortiqcha baholaysiz.

## Birinchi 14 kun: nimani kuzatish

Advantage+ kampaniyasini ishga tushirgach, birinchi ikki hafta ichida tez-tez tahrir qilmang, lekin quyidagi ko‘rsatkichlarni har 2–3 kunda tekshiring:

| Kun | Nimaga qarash | Qachon aralashish |
|---|---|---|
| 1–3 | Byudjet sarflanyaptimi, Purchase hodisalari kelyaptimi | Hodisa kelmasa — Pixel va CAPI ni tekshirish |
| 4–7 | Qaysi kreativ sarfni olyapti, CTR va savatga qo‘shish | Hech qanday sarf olmagan kreativni yangisiga almashtirish |
| 8–14 | Xarid narxi, segmentlar bo‘yicha sarf, chastota | Mavjud mijozlarga ulush 30 foizdan oshsa — ikki ad setli tuzilma |

Asosiy qoida: bitta o‘zgarish, keyin 3–4 kun kuzatish. Bir kunda byudjet, kreativ va auditoriyani birga o‘zgartirsangiz, natija nimadan o‘zgarganini bilib bo‘lmaydi. Qarorlarni kabinet emas, CRM’dagi haqiqiy buyurtmalar bo‘yicha qabul qiling.

## Savol-javob

### Advantage+ sotuvda auditoriyani umuman cheklab bo‘lmaydimi?

Joylashuvni (masalan, faqat Toshkent) belgilash mumkin, istisnolar ham ishlaydi. Yosh, jins va qiziqishlar esa asosan taklif sifatida qabul qilinadi. Qat’iy cheklov kerak bo‘lsa, kampaniya oddiy sotuv kampaniyasiga aylanadi.

### Kichik byudjet bilan ishlaydimi?

Ishlaydi, lekin signal kam bo‘lsa tizim sekin o‘rganadi. Agar haftasiga xaridlar 10–15 tadan kam bo‘lsa, optimallashtirishni oldingi bosqich hodisasiga (savatga qo‘shish) o‘tkazib ko‘ring va ROAS ni CRM bo‘yicha tekshiring.

### Eski Advantage+ shopping kampaniyam bor. Nima qilish kerak?

Meta eski kampaniyalarni yangi formatga ko‘chirishni tavsiya qiladi. Mavjud mijozlar chegarasi ishlatilgan kampaniyalarni kabinet ichida nusxalab, yangi tuzilmada qayta yig‘ish kerak. Joriy muddatlarni Meta hujjatlarida tekshiring.

### Katalogsiz ishlatsa bo‘ladimi?

Ha. Katalog faqat mahsulotlar ko‘p bo‘lganda va dinamik ko‘rsatish kerak bo‘lganda foydali. Bir nechta mahsulotli do‘kon oddiy video va rasm kreativlari bilan ham ishlay oladi.

## Xulosa

Advantage+ sotuv kampaniyasi — onlayn savdo uchun kuchli vosita, lekin u faqat toza Purchase signali va xilma-xil kreativlar bilan ishlaydi. Mavjud mijozlarga ketadigan ulushni ikki ad set va segmentlar hisoboti orqali nazorat qiling, ROAS ni esa yangi mijozlar soni bilan birga baholang. Kabinetingizda Advantage+ to‘g‘ri sozlanganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga ariza qoldiring: signal, tuzilma va byudjet taqsimotini ko‘rib chiqamiz.

## Shu mavzuda yana

- [Advantage+ auditoriya: keng target qachon ishlaydi va qachon yo‘q](/blog/advantage-plus-auditoriya/)
- [Meta Pixel va Conversions API: 2026 uchun o‘rnatish qo‘llanmasi](/blog/meta-pixel-conversions-api/)
- [ROAS nima: reklama qaytimini hisoblash va ROMI’dan farqi](/blog/roas-nima/)
