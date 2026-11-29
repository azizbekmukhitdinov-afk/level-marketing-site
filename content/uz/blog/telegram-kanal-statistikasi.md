---
title: Telegram kanal statistikasi: o‘qish va oylik hisobot tuzish
description: Telegram kanal statistikasi qanday o‘qiladi: ko‘rishlar, ulashishlar, reaksiyalar va manbalar, 8 raqamli oylik hisobot shabloni va qaysi post ishlaganini topish.
date: 2026-11-29
slug: telegram-kanal-statistikasi
type: article
tags: Telegram, kanal, statistika, hisobot
key: telegram-kanal-statistikasi
rubric: smm
weight: 1
---

**Telegram kanal statistikasi** ko‘p biznes kanallarda faqat bitta raqamga — obunachilar soniga qisqaradi. Holbuki kanal sozlamalaridagi «Statistika» bo‘limi qaysi post o‘qilganini, qaysisi ulashilganini va yangi obunachilar qayerdan kelayotganini ko‘rsatadi. Bu maqolada statistikadagi asosiy ko‘rsatkichlarni, oyiga bir marta to‘ldiriladigan 8 raqamli hisobotni va «qaysi post ishladi» degan savolga javob topish tartibini ko‘rib chiqamiz.

![Statistika qayerda va kim ko‘radi](/img/blog/illus/telegram-kanal-statistikasi-1.jpg 1200x675)

## Statistika qayerda va kim ko‘radi

Telegram ilovasida kanalni oching, kanal nomiga bosing, so‘ng uch nuqta (yoki «Yana») menyusidan **Statistika**ni tanlang. Menyu nomi ilova versiyasiga qarab biroz farq qilishi mumkin.

Ikki muhim shart bor:

- **Statistikani faqat kanal adminlari ko‘radi.** Oddiy obunachi yoki reklama beruvchi uni ko‘rmaydi — reklama sotib olayotganda admindan skrinshot so‘rash shuning uchun kerak (batafsil — [Telegram kanallarda reklama](/blog/telegram-kanallarda-reklama/) maqolasida).
- **Bo‘lim ma’lum hajmdagi kanallarda ochiladi.** Telegram dasturchilar hujjatida ([core.telegram.org/api/stats](https://core.telegram.org/api/stats)) chegarani server belgilashi aytilgan, aniq obunachi soni e’lon qilinmagan. Kanal endi ochilgan bo‘lsa, statistika bo‘limi hali ko‘rinmasligi normal.

Statistika bo‘limi bo‘lmasa ham, har bir post ostidagi ko‘rishlar soni (ko‘zcha belgisi) va reaksiyalar hammaga ko‘rinadi. Kichik kanal hisobotni shu raqamlardan qo‘lda yig‘ishi mumkin.

## Asosiy ko‘rsatkichlar nimani anglatadi

Telegram hujjatida kanal statistikasi tarkibi sanab o‘tilgan. Biznes uchun foydalisi — quyidagilar:

| Ko‘rsatkich | Nimani ko‘rsatadi | Qaysi savolga javob beradi |
|---|---|---|
| Obunachilar va o‘sish grafigi | Davr oxiridagi obunachilar soni va kunlik qo‘shilish/chiqish | Kanal o‘syaptimi yoki «oqib» ketyaptimi |
| Bir postga o‘rtacha ko‘rish | Davrda chiqqan postlar ko‘rishlari yig‘indisi ÷ postlar soni | Odatdagi post nechta odamga yetadi |
| Bir postga o‘rtacha ulashish va reaksiya | Xuddi shunday, ulashish va reaksiyalar bo‘yicha | Kontent qanchalik «tirik» |
| Bildirishnoma yoqilganlar ulushi | Obunachilarning necha foizi ovozni o‘chirmagan | Yangi post nechta odamga darhol yetib boradi |
| Ovozni o‘chirganlar grafigi | Qaysi kunlarda odamlar bildirishnomani o‘chirgan | Qaysi post yoki chastota bezovta qilgan |
| Soatlar bo‘yicha ko‘rishlar | Kunning qaysi soatida ko‘proq o‘qishadi | Postni qachon joylash |
| Ko‘rish manbalari | Ko‘rishlar qayerdan: kanalning o‘zi, ulashishlar, qidiruv, havolalar va boshqalar | Kontent kanal tashqarisiga chiqyaptimi |
| Yangi obunachilar manbalari | Obunachilar qayerdan kelgan | Qaysi reklama yoki hamkorlik obunachi berdi |
| Obunachilar tili | Ilova tili bo‘yicha taqsimot | Qaysi tilda yozish kerak |

Bir nozik jihat: hujjatga ko‘ra «bir postga o‘rtacha» ko‘rsatkichlar tanlangan davr bilan **undan oldingi xuddi shunday uzunlikdagi davr**ni solishtiradi. Ya’ni ekrandagi o‘sish yoki pasayish — o‘tgan oy bilan emas, o‘tgan shu uzunlikdagi davr bilan taqqoslash.

## Oylik hisobot: 8 ta raqam

Hamma grafikni har oy ko‘chirish shart emas. Rahbarga va o‘zingizga kerak bo‘lgan 8 ta raqamni oyning birinchi kuni bitta jadvalga yozing:

| № | Raqam | Qayerdan olinadi |
|---|---|---|
| 1 | Oy oxiridagi obunachilar | Statistika → obunachilar |
| 2 | Oy davomidagi sof o‘sish (qo‘shilgan − chiqqan) | O‘sish grafigi |
| 3 | Chiqib ketganlar soni | O‘sish grafigi |
| 4 | Bir postga o‘rtacha ko‘rish | Statistika → o‘rtacha ko‘rishlar |
| 5 | Qamrov ulushi: 4-raqam ÷ 1-raqam | O‘zingiz hisoblaysiz |
| 6 | Bir postga o‘rtacha ulashish + reaksiya | Statistika |
| 7 | Eng ko‘p ko‘rilgan 3 post va eng past 3 post | So‘nggi postlar ro‘yxati |
| 8 | Kanaldan kelgan arizalar | CRM yoki bot (statistikada yo‘q) |

8-raqam eng muhimi va u Telegram statistikasida yo‘q. Uni olish uchun postdagi tugma yoki havola orqali arizani botga yo‘naltiring va manbani belgilang — usul [kanaldagi tugmali post](/blog/kanalda-tugmali-post/) maqolasida yozilgan. Agar kanal reklama hisobotining bir qismi bo‘lsa, umumiy tuzilma uchun [reklama hisobotida qanday raqamlar bo‘lishi shart](/blog/reklama-hisoboti/) maqolasiga qarang.

Qamrov ulushi (5-raqam) obunachilar sonidan ko‘ra rostgo‘yroq. 10 000 obunachili kanalda o‘rtacha post 800 marta ko‘rilsa, «jonli» auditoriya — 10 000 emas. Bu raqam oydan oyga tushsa, kanalda «o‘lik» obunachilar ko‘payyapti yoki kontent qiziqarli bo‘lmay qolgan.

![Qaysi post ishlaganini topish: 5 qadam](/img/blog/illus/telegram-kanal-statistikasi-2.jpg 1200x675)

## Qaysi post ishlaganini topish: 5 qadam

Oylik raqam kanal holatini ko‘rsatadi, lekin keyingi oy nimani yozishni aytmaydi. Buning uchun postlarni solishtiring.

1. **Postlarni turlarga bo‘ling.** Masalan: mahsulot posti, foydali maslahat, mijoz savoliga javob, aksiya, so‘rovnoma, video. Har bir postga jadvalda tur yozing.
2. **Har bir postning ko‘rishlari, ulashishlari va reaksiyalarini yozing.** Statistika bo‘limida so‘nggi postlar ro‘yxati bor; admin alohida post statistikasini ham ochishi mumkin (ko‘rishlar grafigi va reaksiyalar).
3. **Bir xil yoshdagi postlarni solishtiring.** Kecha chiqqan post bilan 3 hafta oldingi postni ko‘rish soni bo‘yicha taqqoslash noto‘g‘ri — eski post ko‘proq vaqt «yashagan». Oyning oxirida, kamida 7 kun o‘tgan postlarni solishtiring.
4. **Faollik ulushini hisoblang:** (ulashish + reaksiya) ÷ ko‘rish. Ko‘rish ko‘p, lekin hech kim ulashmagan post — sarlavhasi tortgan, mazmuni esa ushlamagan post.
5. **Tur bo‘yicha o‘rtacha chiqaring.** Qaysi tur kanal o‘rtachasidan yuqori — keyingi oyda o‘shandan ko‘proq qo‘ying. Qaysi tur doim past — formatini o‘zgartiring yoki kamaytiring.

So‘rovnoma natijalari ham shu jadvalga tushadi; ularni qarorga aylantirish haqida [Telegram kanalda so‘rovnoma](/blog/telegram-kanalda-sorovnoma/) maqolasida yozganmiz.

## Shartli misol: mebel do‘koni kanali

*Shartli misol, raqamlar tushuntirish uchun o‘ylab topilgan.* Toshkentdagi mebel do‘konining kanali noyabr oyini yakunladi:

| Raqam | Oktabr | Noyabr |
|---|---|---|
| Obunachilar (oy oxiri) | 4 200 | 4 450 |
| Chiqib ketganlar | 90 | 210 |
| Bir postga o‘rtacha ko‘rish | 1 300 | 1 150 |
| Qamrov ulushi | 31 % | 26 % |
| Kanaldan arizalar (bot) | 18 | 15 |

Obunachilar o‘sgan, lekin chiqib ketganlar ikki baravardan ko‘p va qamrov tushgan. Postlar jadvaliga qaralsa, noyabrda kuniga 3 ta aksiya posti chiqqan, «uydagi interyer» va «material tanlash» maslahatlari esa deyarli yo‘q. Ovozni o‘chirganlar grafigida ham aksiya postlari chiqqan kunlarda sakrash bor. Xulosa: dekabrda aksiyalarni kuniga bitta qilish va har haftada 2 ta maslahat posti qaytarish.

## Raqamdan qarorga

| Nima ko‘rdingiz | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Obunachi o‘syapti, qamrov tushyapti | Sifatsiz reklama yoki giveaway obunachilari | Obunachi manbalarini tekshiring, manbani to‘xtating |
| Bitta postdan keyin ko‘p chiqish | Mavzu yoki chastota bezovta qilgan | Shu turdagi postlarni kamaytiring |
| Ulashishlar deyarli nol | Kontent faqat sotuvga qaratilgan | Saqlab qo‘yiladigan va ulashiladigan foydali postlar qo‘shing |
| Ko‘rishlarning katta qismi tun yoki ish vaqtidan keyin | Auditoriya kechqurun o‘qiydi | Post vaqtini soatlar grafigiga moslang |
| Qamrov yaxshi, arizalar yo‘q | Postda aniq keyingi qadam yo‘q | Tugma va botga yo‘naltirish qo‘shing |

Kanalni o‘stirish bo‘yicha umumiy reja kerak bo‘lsa — [Telegram kanalni noldan qanday o‘stirish mumkin](/blog/telegram-kanal-osish/).

![Ko‘p uchraydigan xatolar](/img/blog/illus/telegram-kanal-statistikasi-3.jpg 1200x675)

## Ko‘p uchraydigan xatolar

1. **Faqat obunachilar soniga qarash.** Sotib olingan yoki giveaway obunachilari raqamni oshiradi, ko‘rish va arizani emas.
2. **Bir kunlik postni oylik post bilan solishtirish.** Postlarni bir xil yoshda solishtiring.
3. **Hisobotni har gal boshqa davr uchun olish.** Har doim kalendar oy — 1-sanadan oxirgi sanagacha, aks holda oylar o‘zaro solishtirilmaydi.
4. **Arizalarni hisobga olmaslik.** Telegram ko‘rishni sanaydi, sotuvni emas. Bot yoki CRM’siz kanal foydasini isbotlab bo‘lmaydi.
5. **Raqamni yozib, qaror qilmaslik.** Har bir oylik hisobot oxirida bitta qator bo‘lsin: «Keyingi oy nimani o‘zgartiramiz».

## Savol-javob

**Statistika bo‘limi ko‘rinmayapti, nima qilish kerak?**
Siz admin ekaningizni tekshiring. Admin bo‘lsangiz, ehtimol kanal hali Telegram belgilagan hajmga yetmagan. Unda post ostidagi ko‘rishlar va reaksiyalarni har oy qo‘lda jadvalga yozing.

**Telegram kanal statistikasini telefon va kompyuterda ko‘rish mumkinmi?**
Ha, rasmiy ilovalarda bor, lekin grafiklar ko‘rinishi qurilmaga qarab farq qiladi. Oylik hisobot uchun bitta qurilmadan foydalaning, shunda raqamlarni bir joydan olasiz.

**Tashqi analitika servislariga ishonsa bo‘ladimi?**
Ular ochiq kanallarning ommaviy ko‘rinadigan raqamlarini (ko‘rishlar, obunachilar) yig‘adi va raqobat muhitini ko‘rish uchun qulay. Lekin bildirishnomalar, manbalar va chiqib ketganlar faqat admin statistikasida bor.

**Hisobotni kim to‘ldirishi kerak?**
Kanalni yuritadigan SMM mutaxassis. Rahbar esa oyiga bir marta 8 raqamni va «keyingi oy nimani o‘zgartiramiz» qatorini ko‘radi.

## Xulosa

Telegram kanal statistikasi — kanal sozlamalarida yotgan bepul hisobot. Oyiga bir marta 8 ta raqamni yozing, qamrov ulushini kuzating, postlarni tur bo‘yicha solishtiring va arizalarni bot orqali sanang. Shunda kanal «obunachilar soni» emas, aniq qarorlar manbaiga aylanadi. Level Marketing mijozlar bilan ishlashda kanal raqamlarini reklama va sotuv hisoboti bilan bir jadvalda ko‘rib chiqadi.

## Shu mavzuda yana

- [Telegram kanalda so‘rovnoma: 7 g‘oya va natijadan foydalanish](/blog/telegram-kanalda-sorovnoma/)
- [Kanaldagi tugmali post: bot orqali joylash va bosishni sanash](/blog/kanalda-tugmali-post/)
- [Telegram kanalni noldan qanday o‘stirish mumkin](/blog/telegram-kanal-osish/)
