---
title: Onlayn do‘kon analitikasi: asosiy metrikalar va haftalik dashbord
description: Onlayn do‘kon uchun asosiy metrikalar: sessiyalar, konversiya, o‘rtacha chek, takroriy xarid ulushi va CAC. Voronka qadamlari, haftalik dashbord va vositalar.
date: 2026-12-01
slug: onlayn-dokon-analitikasi
type: article
tags: onlayn do‘kon, analitika, konversiya, CAC, dashbord
key: onlayn-dokon-analitikasi
rubric: biznes
---

Ko‘p onlayn do‘kon egalari bitta raqamga qaraydi — kunlik savdo. Savdo tushganda esa sababini topish qiyin: trafik kamaydimi, sayt buzildimi, narx raqobatchilardan oshib ketdimi yoki reklama qimmatladimi? Analitika aynan shu savolga tez javob berish uchun kerak. Quyida — qaysi metrikalarni kuzatish, voronkani qadamlarga qanday bo‘lish va bir sahifali haftalik dashbordni qanday tuzish.

## Daromad formulasi: hamma narsa shundan boshlanadi

Onlayn do‘kon daromadini uchta ko‘paytuvchiga ajratish mumkin:

**Daromad = Sessiyalar × Konversiya × O‘rtacha chek**

Bu formula foydali, chunki har bir ko‘paytuvchiga turli odamlar va turli harakatlar javob beradi:

| Ko‘paytuvchi | Nima ta’sir qiladi | Kim javobgar |
|---|---|---|
| Sessiyalar | Reklama, SEO, Telegram va Instagram, takroriy tashriflar | Marketing |
| Konversiya | Sayt tezligi, mahsulot sahifasi, narx, checkout, ishonch | Mahsulot va sayt |
| O‘rtacha chek | To‘plamlar, bepul yetkazib berish chegarasi, tavsiyalar | Assortiment va sotuv |

Savdo tushsa, birinchi navbatda qaysi ko‘paytuvchi o‘zgarganini qarang. Agar sessiyalar o‘sha darajada, konversiya esa tushgan bo‘lsa — reklama emas, sayt yoki taklif muammosi.

## Asosiy metrikalar va ularni qanday hisoblash

Har bir metrikani qanday hisoblashni bir marta kelishib oling va doim bir xil formuladan foydalaning — aks holda oylarni solishtirib bo‘lmaydi.

| Metrika | Formula | Nima uchun kerak |
|---|---|---|
| Sessiyalar | Analitika tizimidagi tashriflar soni | Trafik hajmi |
| Konversiya (CR) | Buyurtmalar / Sessiyalar × 100% | Sayt sotishni qanchalik yaxshi qiladi |
| O‘rtacha chek (AOV) | Daromad / Buyurtmalar soni | Bir buyurtma qiymati |
| Takroriy xarid ulushi | 2+ marta xarid qilgan mijozlar / Barcha mijozlar | Mijozlar qaytadimi |
| CAC | Reklama va marketing xarajati / Yangi mijozlar | Bitta yangi mijoz narxi |
| Bekor qilish ulushi | Bekor qilingan / Barcha buyurtmalar | Tasdiqlash va yetkazib berish sifati |

Konversiya haqida batafsil — [Konversiya nima: formulasi, hisoblash va oddiy misollar](/blog/konversiya-nima/), CAC haqida — [Mijoz jalb qilish narxi (CAC): qanday hisoblash va qanday kamaytirish](/blog/mijoz-jalb-qilish-narxi-cac/).

Muhim nuans: o‘rtacha chekni hisoblashda bekor qilingan buyurtmalarni chiqarib tashlang. Agar do‘koningizda naqd to‘lov ko‘p bo‘lsa, “berilgan buyurtma” va “yetkazilgan buyurtma” orasidagi farq katta bo‘lishi mumkin — haqiqiy daromad aynan yetkazilgan buyurtmalardan keladi.

## Voronka: qaysi qadamda mijoz yo‘qoladi

Umumiy konversiya bitta raqam, lekin u nima buzilganini ko‘rsatmaydi. Shuning uchun xaridni qadamlarga bo‘ling. Google Analytics 4’da onlayn savdo uchun tavsiya etilgan hodisalar bor: tovar ro‘yxatini ko‘rish, tovarni ko‘rish (view_item), savatga qo‘shish (add_to_cart), rasmiylashtirishni boshlash (begin_checkout), to‘lov ma’lumoti va xarid (purchase) — to‘liq ro‘yxat [Google’ning rasmiy hujjatida](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce). Yandex Metrika’da ham shunga o‘xshash e-commerce ma’lumotlari dataLayer orqali yuboriladi — [Yandex yordam sahifasi](https://yandex.ru/support/metrica/ru/ecommerce/data).

Shartli misol — bir haftalik voronka:

| Qadam | Foydalanuvchilar | Oldingi qadamdan o‘tish |
|---|---|---|
| Tovar sahifasini ko‘rdi | 8 000 | — |
| Savatga qo‘shdi | 1 200 | 15% |
| Rasmiylashtirishni boshladi | 600 | 50% |
| Buyurtma berdi | 300 | 50% |

Bu yerda eng katta yo‘qotish — tovar sahifasidan savatga o‘tish (85% ketadi). Bu odatda foto, narx, tavsif yoki yetkazib berish shartlarining noaniqligi bilan bog‘liq. Savatdan rasmiylashtirishgacha yarim foydalanuvchi ketishi esa kutilmagan yetkazib berish narxi yoki majburiy ro‘yxatdan o‘tish belgisi bo‘lishi mumkin.

Qoida: har hafta faqat bitta qadamni yaxshilang — eng ko‘p odam yo‘qoladigan va siz ta’sir qila oladigan qadamni. Bir vaqtda hamma narsani o‘zgartirsangiz, nima yordam berganini bilmay qolasiz.

## Ishlangan misol: haftalik raqamlar

Shartli misol, bitta onlayn do‘kon, bir hafta:

- Sessiyalar: 20 000.
- Buyurtmalar: 300 → konversiya 300 / 20 000 = 1,5%.
- Daromad: 75 000 000 so‘m → o‘rtacha chek 75 000 000 / 300 = 250 000 so‘m.
- Reklama xarajati: 9 000 000 so‘m, yangi mijozlar 200 → CAC 9 000 000 / 200 = 45 000 so‘m.
- O‘rtacha yalpi marja 35% → bir buyurtmadan yalpi foyda 87 500 so‘m.

Endi “nima qilish kerak?” degan savolga raqam bilan javob beramiz. Konversiyani 1,5% dan 1,8% ga ko‘tarish (sessiyalar o‘zgarmasa) 60 ta qo‘shimcha buyurtma beradi: 60 × 87 500 = 5 250 000 so‘m qo‘shimcha yalpi foyda. Xuddi shu natijani reklama orqali olish uchun sessiyalarni 20% oshirish kerak bo‘ladi, bu esa reklama byudjetini ham oshiradi. Shuning uchun konversiya muammosi bo‘lsa, avval saytni tuzating, keyin trafikni ko‘paytiring.

Yana bir tekshiruv: CAC (45 000 so‘m) birinchi buyurtma foydasidan (87 500 so‘m) past — demak birinchi xarid allaqachon o‘zini qoplaydi. Agar CAC foydadan yuqori bo‘lsa, takroriy xaridlar hisobiga qoplanish muddatini hisoblash kerak.

## Takroriy xaridlar: ko‘pincha unutilgan metrika

Yangi mijoz jalb qilish odatda qaytgan mijozga sotishdan qimmatroq. Shuning uchun takroriy xarid ulushini oyiga bir marta hisoblang:

- 90 kun ichida 2 va undan ko‘p xarid qilgan mijozlar ulushi.
- Birinchi va ikkinchi xarid orasidagi o‘rtacha kunlar.
- Takroriy mijozlardan kelgan daromad ulushi.

Bu ma’lumotlar uchun buyurtmalar telefon raqami yoki mijoz ID bilan bog‘langan bo‘lishi kerak — CRM yoki hatto Google Sheets’da. Oylar bo‘yicha qaytishni ko‘rish uchun kogorta jadvali qulay: [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/).

## Haftalik dashbord: bitta sahifa

Dashbord murakkab bo‘lishi shart emas. Har dushanba to‘ldiriladigan oddiy jadval yetarli:

| Ko‘rsatkich | Shu hafta | O‘tgan hafta | 4 haftalik o‘rtacha | Izoh |
|---|---|---|---|---|
| Sessiyalar | | | | |
| Konversiya, % | | | | |
| Buyurtmalar | | | | |
| O‘rtacha chek | | | | |
| Daromad | | | | |
| Reklama xarajati | | | | |
| CAC | | | | |
| Bekor qilish, % | | | | |
| Takroriy mijozlar ulushi | | | | |
| Top-5 tovar | | | | |

Ikki qoida: birinchidan, har raqam yonida o‘tgan hafta va 4 haftalik o‘rtacha bo‘lsin — bitta hafta ko‘pincha tasodifiy. Ikkinchidan, “Izoh” ustunida nima o‘zgarganini yozing: aksiya, yangi tovar, reklama to‘xtadi. Bir oydan keyin bu izohlar sabab-natijani tushunishga yordam beradi. Butun biznes uchun kengroq panel kerak bo‘lsa — [Tadbirkor dashbordi: butun biznes uchun 15 ko‘rsatkich](/blog/tadbirkor-dashbordi/).

Top-5 tovarlar ro‘yxatini assortiment tahlili bilan birga qarang: qaysi tovar daromad beradi, qaysi biri omborda yotibdi — bu haqda [SKU va assortiment boshqaruvi: ABC/XYZ tahlil va o‘lik zaxira](/blog/sku-assortiment-boshqaruvi/).

## Vositalar: nimadan boshlash

| Vazifa | Vosita | Izoh |
|---|---|---|
| Sayt trafigi va voronka | Google Analytics 4 | E-commerce hodisalarini sozlash kerak |
| Tashriflar, xarita, Vebvizor | Yandex Metrika | Rus tilidagi auditoriya va Yandex reklamasi uchun qulay |
| Trafik manbalari | UTM-belgilar | Har bir reklama va post havolasiga |
| Buyurtmalar va mijozlar | CRM yoki Google Sheets | Takroriy xaridlar va bekor qilishlar shu yerda |
| Telegram bot orqali savdo | Bot analitikasi | Bot voronkasini alohida o‘lchang |

Sozlash bo‘yicha qo‘llanmalar: [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/) va [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/).

Analitika tizimi va CRM raqamlari hech qachon to‘liq mos kelmaydi: reklama blokerlari, cookie rad etilishi, telefon orqali buyurtmalar farq yaratadi. Daromad bo‘yicha CRM yoki buxgalteriyaga ishoning, analitika tizimidan esa nisbatlar va trendlar uchun foydalaning.

## Ko‘p uchraydigan xatolar

- **Faqat reklama kabinetiga qarash.** Reklama tizimi o‘ziga ko‘proq konversiyani yozadi. Natijani buyurtmalar bazasi bilan solishtiring.
- **Bekor qilinganlarni hisobga olmaslik.** Naqd to‘lovda bu daromadni sezilarli oshirib ko‘rsatadi.
- **Juda ko‘p metrika.** 40 ta ko‘rsatkichli dashbordni hech kim o‘qimaydi. 10–12 ta yetarli.
- **Kunlik tebranishlarga javob berish.** Bitta yomon kun asosida reklamani o‘chirmang; haftalik trendni qarang.
- **Hech kim mas’ul emas.** Har bir metrikaning “egasi” bo‘lsin, aks holda dashbord to‘ldiriladi, lekin qaror qabul qilinmaydi.

## Savol-javob

### Onlayn do‘kon uchun yaxshi konversiya qancha?

Universal raqam yo‘q: u nisha, narx, trafik manbai va qurilmaga bog‘liq. O‘zingizni boshqa do‘konlar bilan emas, o‘z o‘tgan davringiz bilan solishtiring va voronkaning eng zaif qadamini yaxshilang.

### GA4 yoki Yandex Metrika — qaysi birini tanlash kerak?

Ko‘pincha ikkalasini ham o‘rnatish mantiqli: GA4 Google Ads bilan bog‘lanadi, Yandex Metrika esa Vebvizor va Yandex reklamasi uchun qulay. Asosiy shart — e-commerce hodisalari to‘g‘ri sozlangan bo‘lishi.

### Sayt yo‘q, faqat Telegram va Instagram orqali sotsam-chi?

Xuddi shu mantiq ishlaydi: so‘rovlar soni, buyurtmaga aylanish, o‘rtacha chek, takroriy xaridlar. Ma’lumotlarni CRM yoki jadvalda yuriting va har bir manbaga alohida havola yoki belgi qo‘ying.

### Dashbordni qanchalik tez-tez ko‘rish kerak?

Asosiy ko‘rsatkichlarni haftada bir marta, takroriy xaridlar va kogortalarni oyiga bir marta. Kunlik monitoring faqat reklama xarajati va sayt ishlashi uchun kerak.

## Xulosa

Onlayn do‘kon analitikasi murakkab tizimdan emas, to‘g‘ri savollardan boshlanadi: trafik, konversiya yoki o‘rtacha chekda nima o‘zgardi, voronkaning qaysi qadamida mijoz yo‘qoladi va bitta mijoz qanchaga tushadi. Bir sahifali haftalik dashbord va bitta mas’ul odam ko‘p hollarda yetarli. Level Marketing har oy mijozning ofisida reja va faktni solishtirib hisobot taqdim etadi. Agar raqamlaringizni birga ko‘rib chiqmoqchi bo‘lsangiz, bepul auditga yoziling.

## Shu mavzuda yana

- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/)
- [Tadbirkor dashbordi: butun biznes uchun 15 ko‘rsatkich](/blog/tadbirkor-dashbordi/)
