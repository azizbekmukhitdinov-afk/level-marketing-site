---
title: Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish
description: Kogorta tahlili nima: birinchi xarid oyi bo‘yicha retention jadvalini Google Sheets’da qurish, uni o‘qish, misol, qaror qoidalari va keng tarqalgan xatolar.
date: 2026-11-30
slug: kogorta-tahlili
type: article
tags: kogorta tahlili, retention, takroriy xarid, Google Sheets, analitika
key: kogorta-tahlili
rubric: biznes
---

**Kogorta tahlili** — bu mijozlarni bitta umumiy belgi bo‘yicha guruhlarga (kogortalarga) ajratib, har bir guruh vaqt o‘tishi bilan qanday harakat qilishini kuzatish usuli. Eng ko‘p ishlatiladigan belgi — birinchi xarid oyi: yanvarda birinchi marta sotib olganlar bir kogorta, fevraldagilar boshqa. Shunda «mijozlar qaytyaptimi?» degan savolga umumiy o‘rtacha emas, har bir oy uchun alohida javob olasiz.

## Nega umumiy raqamlar aldaydi

Oddiy hisobotda «bu oy 1 200 ta buyurtma, shundan 40% takroriy» deb yoziladi. Muammo shundaki, bu raqamda turli vaqtda kelgan mijozlar aralashib ketgan. Agar bahorda katta aksiya o‘tkazib, ko‘p yangi mijoz olgan bo‘lsangiz, takroriy ulush vaqtincha tushadi, garchi eski mijozlar avvalgidek qaytayotgan bo‘lsa ham. Yoki aksincha: reklama yomonlashib, yangi mijozlar kamaysa, takroriy ulush o‘sadi va hammasi yaxshidek ko‘rinadi.

Kogorta tahlili bu aralashmani ajratadi. Har bir qator — bitta oyda kelgan mijozlar. Har bir ustun — ular kelganidan keyin o‘tgan oylar. Natijada ikki narsani alohida ko‘rasiz: mijoz «hayoti» qanday so‘nadi va yangi kelayotgan mijozlar sifati yaxshilanyaptimi yoki yomonlashyaptimi.

## Retention jadvali qanday tuziladi

| Element | Nima | Misol |
|---|---|---|
| Kogorta | Birinchi xarid oyi | 2026-yil yanvar |
| Kogorta hajmi | Shu oyda birinchi marta sotib olgan mijozlar soni | 400 kishi |
| Oy indeksi | Birinchi xariddan keyin o‘tgan oylar | 0, 1, 2, 3… |
| Retention N-oy | N-oyda kamida bitta xarid qilganlar ÷ kogorta hajmi | 112 ÷ 400 = 28% |

0-oy har doim 100%, chunki kogortadagi hamma o‘sha oyda sotib olgan. Qiziq joyi 1-oydan boshlanadi.

Formulani ikkinchi xil ham qurish mumkin: mijozlar soni o‘rniga tushum yoki buyurtmalar soni. Mijozlar bo‘yicha retention — «necha kishi qaytdi», tushum bo‘yicha — «kogorta qancha pul olib keldi». Ikkalasi ham kerak, lekin boshlash uchun mijozlar soni yetarli.

## Google Sheets’da 6 qadamda

Sizga CRM yoki kassadan bitta jadval kerak: har bir qatorda buyurtma, ustunlar — mijoz ID (telefon raqami ham bo‘ladi), buyurtma sanasi, summa. CRM’ni qanday tanlash va ma’lumotni toza saqlash haqida — [CRM nima: CRM tizimi qanday ishlaydi va qaysi biri mos](/blog/crm-tanlash/).

1. Eksportni yangi varaqqa qo‘ying: A — mijoz ID, B — sana, C — summa.
2. D ustuni — buyurtma oyi boshi: `=EOMONTH(B2,-1)+1`.
3. E ustuni — mijozning birinchi xarid sanasi: `=MINIFS(B:B,A:A,A2)`, keyin F ustunida undan oy boshi: `=EOMONTH(E2,-1)+1`. Bu kogorta.
4. G ustuni — oy indeksi: `=DATEDIF(F2,D2,"M")`.
5. Insert → Pivot table: Rows = F (kogorta), Columns = G (oy indeksi), Values = A, summarize by COUNTUNIQUE. Shunda har katakda shu oyda xarid qilgan noyob mijozlar soni chiqadi.
6. Yonida foiz jadvali: har bir katakni shu qatorning 0-oy qiymatiga bo‘ling va shartli formatlash bilan rang bering (yuqori — to‘q, past — och).

Rus lokalidagi jadvalda vergul o‘rniga nuqta-vergul ishlatiladi: `=MINIFS(B:B;A:A;A2)`. Telefon raqamlari bir xil formatda bo‘lishi shart: «+998 90…» va «90…» ikki xil mijoz bo‘lib hisoblanadi va retention sun’iy pasayadi.

Saytda onlayn sotuv bo‘lsa, GA4’da tayyor [Cohort exploration](https://support.google.com/analytics/answer/9670133) hisoboti bor: kunlik, haftalik yoki oylik kogortalar, kirish va qaytish mezonlari tanlanadi. Lekin Toshkentdagi ko‘p biznesda sotuv telefon, Telegram yoki do‘konda yopiladi, shuning uchun CRM ma’lumoti asosiy manba bo‘lib qoladi.

## Ishlangan misol

Shartli misol: kosmetika onlayn-do‘koni, o‘rtacha chek 250 000 so‘m, yalpi marja 40%. Mijozlar bo‘yicha retention jadvali:

| Kogorta | Hajm | 0-oy | 1-oy | 2-oy | 3-oy | 4-oy | 5-oy |
|---|---|---|---|---|---|---|---|
| Yanvar | 400 | 100% | 28% | 22% | 19% | 18% | 17% |
| Fevral | 380 | 100% | 27% | 21% | 18% | 17% | |
| Mart | 520 | 100% | 18% | 13% | 11% | | |
| Aprel | 450 | 100% | 26% | 20% | | | |
| May | 410 | 100% | 25% | | | | |
| Iyun | 390 | 100% | | | | | |

Nimani ko‘ramiz:

- **Egri chiziq tekislanadi.** Yanvar kogortasi 3-oydan keyin 17–19% atrofida to‘xtaydi. Bu — «yadro»: mahsulotni chinakam yoqtirgan mijozlar. Tekislanmay nolga tushsa, mahsulot yoki xizmatda muammo bor.
- **Mart kogortasi kattaroq, lekin zaif.** Martda Navro‘z aksiyasi bo‘lgan: 520 yangi mijoz, ammo 1-oyda faqat 18% qaytgan. Chegirma uchun kelganlar keyin to‘liq narxda sotib olmagan.
- **Pulga o‘giramiz.** Yanvar kogortasidagi bitta mijoz 5 oyda o‘rtacha 1 + 0,28 + 0,22 + 0,19 + 0,18 + 0,17 = 2,04 ta buyurtma qilgan, ya’ni 510 000 so‘m tushum va 204 000 so‘m yalpi marja. Mart kogortasida 3-oygacha 1,42 buyurtma, yanvarda esa shu davrga 1,69.

Agar bitta mijozni jalb qilish narxi (CAC) 120 000 so‘m bo‘lsa, yanvar mijozi birinchi xaridda 100 000 so‘m marja beradi va 1-oydagi qaytishlar bilan xarajatni qoplaydi. Mart mijozi uchun CAC aksiya sabab past ko‘ringan bo‘lishi mumkin, lekin marja chegirmaga ketgan va qaytish kam — real qoplanish ancha kechroq. CAC’ni qanday hisoblash — [Mijoz jalb qilish narxi (CAC): qanday hisoblash va qanday kamaytirish](/blog/mijoz-jalb-qilish-narxi-cac/).

## Jadvalni uch yo‘nalishda o‘qing

- **Qator bo‘ylab (gorizontal).** Bitta kogortaning hayoti: qaysi oyda eng ko‘p mijoz yo‘qoladi. Odatda eng katta tushish 0-oydan 1-oyga. Shu nuqtaga ta’sir qilish eng arzon: birinchi xariddan keyingi xabar, qo‘llanma, ikkinchi xarid uchun sabab.
- **Ustun bo‘ylab (vertikal).** Bir xil yoshdagi kogortalarni solishtirish: aprel mijozlarining 1-oyi yanvar mijozlarining 1-oyidan yaxshimi? Agar yangi kogortalarda 1-oy retention pasaysa, reklama auditoriyasi, taklif yoki birinchi xarid tajribasi yomonlashgan.
- **Diagonal bo‘ylab.** Bir kalendar oyidagi kataklar diagonalda yotadi. Agar bir diagonal hamma kogortalarda birdan yorqin bo‘lsa, bu mavsum yoki aksiya ta’siri (masalan, Ramazon oldidan yoki 8-mart). Buni mahsulot yaxshilandi deb o‘qimang.

## Qaror qoidalari

| Nima ko‘rindi | Ehtimoliy sabab | Nima qilish kerak |
|---|---|---|
| 1-oy retention yangi kogortalarda tushyapti | Reklama yangi, «sovuqroq» auditoriyaga ketgan yoki taklif o‘zgargan | Kanal bo‘yicha kogortalarni alohida qurib, qaysi manba zaif mijoz olib kelayotganini toping |
| Egri chiziq nolga tushadi | Mahsulot bir martalik yoki tajriba yomon | Sabablarini qo‘ng‘iroq qilib so‘rang, xizmat sifatini tekshiring |
| Aksiya kogortasi katta, lekin zaif | Chegirma ovchilari | Aksiyani yangi mijoz soni bilan emas, 3-oy retention va marja bilan baholang |
| Kech oylarda retention ko‘tariladi | Qayta faollashtirish ishlayapti yoki mavsum | Diagonalni tekshiring, faollashtirish kampaniyasini davom ettiring |
| Tekis yadro 25%+ | Kuchli takroriy talab | Takroriy sotuv va obunaga sarmoya kiriting, CAC chegarasini ko‘tarish mumkin |

Takroriy daromadni oshirish usullari — [Takroriy sotuv va LTV: mavjud mijozlardan ko‘proq daromad](/blog/takroriy-sotuv-ltv/). Retention’ning teskari tomoni — ketish ko‘rsatkichi; uning erta signallari haqida — [Mijozlar ketishi (churn): formula, erta signallar va qaytarish](/blog/mijozlar-ketishi-churn/).

## Keng tarqalgan xatolar

- **Kogortani har xil belgi bilan aralashtirish.** «Ro‘yxatdan o‘tgan oy» va «birinchi xarid oyi» turli savolga javob beradi. Bitta jadvalda bittasini ishlating.
- **Yosh kogortalarni xulosaga qo‘shish.** Iyun kogortasida hali 1-oy yo‘q. Bo‘sh katakni 0% deb hisoblasangiz, o‘rtacha retention sun’iy tushadi.
- **Kichik kogortalar.** 20–30 kishilik kogortada bir-ikki mijoz foizni 5–10 punktga siljitadi. Kichik biznesda kvartal bo‘yicha guruhlash ishonchliroq.
- **Takroriy xaridi tabiatan siyrak biznes.** Mebel yoki ta’mirda oylik retention ma’nosiz; bunday holda yillik kogorta va tavsiyalar (referral) bo‘yicha tahlil qiling.
- **Dubllar.** Bir mijoz ikki raqam bilan yozilgan bo‘lsa, u ikki marta «yangi» hisoblanadi. Avval CRM’ni tozalang.
- **Faqat foizga qarash.** 30% retention 50 kishilik kogortada ham, 500 kishilikda ham bir xil ko‘rinadi, lekin pul farqi o‘n barobar. Hajm ustunini doim yonida saqlang.

## Kanal bo‘yicha kogortalar

Eng foydali keyingi qadam — kogortani kanal bilan kesish. Har bir mijozning birinchi manbasini CRM’da saqlang: Instagram reklamasi, Google qidiruv, Telegram post, tavsiya. Buning uchun saytdagi har bir havolani belgilang — [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/). Keyin pivot jadvalga filtr qo‘shing va har bir kanal uchun alohida retention chizig‘ini oling.

Ko‘pincha ma’lum bo‘ladiki, lid narxi arzon kanal mijozlari bir marta sotib olib ketadi, qimmatroq kanal esa qaytadigan mijoz olib keladi. Bu reklama byudjetini taqsimlashda CPL’dan ko‘ra ishonchliroq signal.

## Savol-javob

### Kogorta tahlili uchun qancha ma’lumot kerak?

Kamida 6 oylik buyurtmalar tarixi va har oyda bir necha o‘nlab yangi mijozlar. Kamroq bo‘lsa, kvartal kogortalariga o‘ting yoki haftalik emas, oylik bo‘lakdan foydalaning.

### Retention necha foiz bo‘lsa yaxshi?

Universal norma yo‘q: suv yetkazib berish va kofe do‘koni uchun yuqori retention tabiiy, maishiy texnika uchun past. Eng yaxshi mezon — o‘zingizning o‘tgan kogortalaringiz. Yangi kogortalar eskilaridan yomon bo‘lmasligi kerak.

### Kogorta tahlili va churn farqi nima?

Churn — ma’lum davrda ketgan mijozlar ulushi, bitta raqam. Kogorta jadvali esa shu jarayonni har bir guruh va har bir oy kesimida ko‘rsatadi, shuning uchun sababni topishga yordam beradi.

### Buni Excel’da ham qilsa bo‘ladimi?

Ha. MINIFS, EOMONTH va DATEDIF Excel’da ham bor, pivot jadvalda «Distinct Count» uchun ma’lumotni Data Model’ga qo‘shish kerak bo‘ladi. Google Sheets’ning qulayligi — jadvalni jamoa bilan bo‘lishish oson.

## Xulosa

Kogorta tahlili «mijozlar qaytyaptimi» degan savolni o‘rtacha raqamdan aniq javobga aylantiradi: qaysi oyning mijozlari yaxshi, qaysi aksiya zaif mijoz olib kelgan va qachon mijoz o‘z narxini qoplaydi. Boshlash uchun CRM eksporti va bitta pivot jadval yetarli. Agar qaysi reklama kanali qaytadigan mijoz olib kelayotganini bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditida raqamlaringizni birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Takroriy sotuv va LTV: mavjud mijozlardan ko‘proq daromad](/blog/takroriy-sotuv-ltv/)
- [Mijozlar ketishi (churn): formula, erta signallar va qaytarish](/blog/mijozlar-ketishi-churn/)
- [Unit-ekonomika: reklamaga qancha to‘lash mumkinligini qanday bilish](/blog/unit-ekonomika/)
