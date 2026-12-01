---
title: AI bilan Excel va Google Sheets: formula, tozalash, pivot
description: Excel va Google Sheets’da AI: formula yozish, ma’lumotlarni tozalash, pivot jadvallar, Gemini va Copilot imkoniyatlari, formulani tekshirish va sotuv jadvalida misol.
date: 2026-12-01
slug: ai-bilan-excel-jadvallar
type: article
tags: AI, Excel, Google Sheets, formulalar, tahlil
key: ai-bilan-excel-jadvallar
rubric: biznes
---

Ko‘p bizneslarda sotuv, ombor va reklama hisoboti hali ham jadvalda yuradi. Muammo shundaki, jadvalni yaxshi biladigan odam kam, formulalar esa bir xodimning boshida saqlanadi. AI bu bo‘shliqni yopadi: formulani yozadi, tartibsiz ma’lumotni tozalash yo‘lini ko‘rsatadi va jadvaldan xulosa chiqarishga yordam beradi. Lekin u xato formulani ham xuddi shunday ishonch bilan yozadi — shuning uchun maqolaning yarmi tekshiruv haqida.

## AI jadvalda nimaga yaraydi

Jadval bilan ishlashda AI’ning to‘rtta asosiy vazifasi bor:

| Vazifa | AI nima qiladi | Xavf darajasi |
|---|---|---|
| Formula yozish | vazifani so‘z bilan aytasiz, formula olasiz | o‘rtacha: noto‘g‘ri diapazon |
| Ma’lumotni tozalash | dubllar, yozuv farqlari, sana formatlarini topadi | yuqori: asl ma’lumot buzilishi mumkin |
| Pivot va xulosa jadvallar | qaysi kesimda ko‘rish kerakligini taklif qiladi | past |
| Natijani tushuntirish | raqamlarni so‘z bilan izohlaydi | yuqori: sababni o‘ylab topishi mumkin |

Eng xavfsiz foydalanish — AI’dan formula va qadamlarni so‘rash, ma’lumotni esa o‘zingiz o‘zgartirish. Eng xavfli — butun faylni yuklab, «xulosa ber» deyish va raqamlarni tekshirmasdan rahbarga yuborish.

## Qaysi vosita: Gemini, Copilot yoki oddiy chat

Uch yo‘l bor, va ular bir-birini almashtirmaydi.

**Google Sheets ichida Gemini.** Sheets’da `=AI("vazifa"; diapazon)` funksiyasi bor (`=Gemini()` ham ishlaydi): u katakdagi matnni toifalarga ajratadi, qisqartiradi yoki kayfiyatini aniqlaydi. Google yordam markazi ma’lumotiga ko‘ra, funksiya mos Google Workspace yoki Google AI tarifini talab qiladi, faqat matn qaytaradi, butun jadvalni ko‘rmaydi va kunlik limitlarga ega — [rasmiy sahifadagi](https://support.google.com/docs/answer/15877199) joriy shartlarni tekshiring. Formula hisob-kitoblari uchun emas, matnli ustunlar uchun qulay: masalan, mijoz izohini «narx», «yetkazib berish», «sifat» toifalariga ajratish.

**Excel ichida Copilot.** Microsoft Copilot paneli Excel’da formula taklif qiladi, ma’lumotni tahlil qiladi va diagramma yasaydi; u mos Microsoft 365 tarifini talab qiladi. E’tibor bering: alohida `COPILOT` funksiyasi 2026-yil 14-sentabrdan Excel’da ishlamaydi, eski fayllarda u qayta hisoblanganda xato beradi — bu [Microsoft yordam sahifasida](https://support.microsoft.com/en-us/excel/copilot-function) yozilgan. Agar shunday faylingiz bo‘lsa, natijalarni oddiy qiymat sifatida saqlab qo‘ying.

**Oddiy AI chat.** ChatGPT, Gemini yoki Claude’ga ustunlar tavsifini berib formula so‘rash — eng arzon va universal yo‘l. Qaysi chatni tanlash haqida [ChatGPT yoki Gemini](/blog/chatgpt-yoki-gemini/) maqolasida yozganmiz.

## Formulani qanday so‘rash kerak

AI formulani to‘g‘ri yozishi uchun unga jadvalni ko‘rsatish kerak, lekin butun faylni emas. Promptga to‘rt narsani yozing:

1. Ustunlar harfi va mazmuni: «A — sana, B — menejer, C — kanal, E — summa so‘mda, F — holat».
2. 3–5 ta namuna qator (shaxsiy ma’lumotsiz).
3. Natija qayerda va qanday ko‘rinishda bo‘lishi kerak.
4. Dastur va til: Excel yoki Sheets, rus yoki ingliz interfeysi, ajratuvchi «;» yoki «,».

Oxirgi band ko‘pincha unutiladi. Interfeys tili va hududiy sozlamaga qarab funksiya nomlari va argument ajratuvchisi farq qilishi mumkin, shuning uchun AI bergan formula sizda darhol xato chiqarsa, avval shuni tekshiring. AI’dan formula bilan birga uning har bir qismini tushuntirishni ham so‘rang — keyin o‘zingiz tuzata olasiz.

## Ma’lumotlarni tozalash

O‘zbekistondagi sotuv jadvallarida xatolarning tipik to‘plami bor: telefon raqami turli formatda (+998, 998, 90...), shahar nomi uch xil yozilgan (Toshkent, Tashkent va kirillchadagi varianti), holat ustunida ortiqcha probel, sana matn sifatida saqlangan. AI bularni tez topadi, lekin uni to‘g‘ri ishlatish tartibi bor:

- **Asl ustunni o‘zgartirmang.** Yonida yangi ustun oching va tozalangan qiymatni formula bilan oling.
- **AI’dan qoida so‘rang, natija emas.** «Telefonni 998XXXXXXXXX ko‘rinishiga keltiradigan formula yoz» — bu takrorlanadi. «Mana 500 ta raqam, tozala» — bu tekshirib bo‘lmaydi.
- **Tozalashdan oldin va keyin sanang.** Qatorlar soni, unikal mijozlar soni va umumiy summa o‘zgarmasligi kerak (dubllarni olib tashlashdan tashqari).
- **Kelajakda oldini oling.** Holat va kanal ustunlari uchun ochiladigan ro‘yxat (ma’lumotlarni tekshirish) qo‘ying — shunda qo‘lda yozish xatolari yo‘qoladi.

## Pivot jadvallar

Pivot jadval — biznes egasi uchun eng foydali, lekin eng kam ishlatiladigan vosita. AI bu yerda «qaysi savolga qaysi pivot javob beradi» degan masalani hal qiladi. Unga savolni bering: «Qaysi kanal oyma-oy ko‘proq sotuv beryapti?» — va u qatorlar, ustunlar, qiymatlar va filtrni aytadi: qatorlar — kanal, ustunlar — oy, qiymat — summa yig‘indisi, filtr — holat «Sotildi».

Oy ustuni bo‘lmasa, AI yordamchi ustun formulasini ham beradi: `=TEXT(A2;"YYYY-MM")`. Pivot natijasini doimiy panelga aylantirish haqida [marketing dashboard](/blog/marketing-dashboard/) maqolasida, mijozlar qaytishini o‘qish haqida esa [kogorta tahlili](/blog/kogorta-tahlili/) maqolasida yozganmiz.

## Formulani tekshirish: 5 qadam

AI formulasi «ishladi» degani «to‘g‘ri hisobladi» degani emas. Har bir yangi formula bu besh tekshiruvdan o‘tsin:

| Qadam | Nima qilish kerak |
|---|---|
| 1. Qo‘lda hisob | 2–3 qator uchun natijani kalkulyatorda qayta hisoblang |
| 2. Yig‘indini solishtirish | barcha guruhlar yig‘indisi umumiy summaga tengmi |
| 3. Bo‘sh va xato kataklar | bo‘sh qator, matn ko‘rinishidagi raqam natijani buzmayaptimi |
| 4. Chegaraviy holatlar | oy oxiri, nol summa, qaytarilgan buyurtma qanday hisoblanadi |
| 5. Nusxalash | formulani pastga tortganda diapazon siljimayaptimi ($ belgilari) |

Ikkinchi qadam eng ko‘p xatoni ushlaydi — buni quyidagi misolda ko‘rasiz.

## Sotuv jadvalida misol

Shartli misol. Mebel do‘konining oktabr oyi jadvalida 1 200 qator bor: sana, menejer, kanal, mahsulot, summa va holat. Rahbar kanallar bo‘yicha sotuvni bilmoqchi.

AI’dan so‘ralgan formula: `=SUMIFS($E:$E;$C:$C;H2;$F:$F;"Sotildi")`, bu yerda H ustunida kanal nomlari. Natija:

| Kanal | Sotuv, mln so‘m |
|---|---|
| Instagram | 186 |
| Telegram | 94 |
| Sayt | 61 |
| Jami | 341 |

Ikkinchi tekshiruv: holat ustuni bo‘yicha oddiy filtr «Sotildi» qatorlarida 372 mln so‘m ko‘rsatadi. 31 mln so‘m farq bor. AI’dan sababni topishni so‘raymiz va u ikki narsani topadi: 37 qatorda holat «Sotildi » deb oxirida probel bilan yozilgan, 9 qatorda esa kanal «Insta» deb kiritilgan. SUMIFS ularni sanamagan.

Tuzatish: holat va kanal uchun TRIM bilan yordamchi ustun, «Insta»ni «Instagram»ga almashtirish va ikkala ustunga ochiladigan ro‘yxat. Shundan keyin jami 372 mln so‘mga teng bo‘ladi, Instagram ulushi esa birinchi hisobdagidan yuqoriroq chiqadi. Agar tekshiruv qilinmaganda, rahbar Instagram reklamasini kamaytirish haqida noto‘g‘ri qaror qabul qilishi mumkin edi.

Menejerlar konversiyasi uchun AI shunday formula beradi: `=COUNTIFS(B:B;"Menejer A";F:F;"Sotildi")/COUNTIF(B:B;"Menejer A")`. Bu yerda ham avval holat ustuni tozalangan bo‘lishi shart. Kunlik va oylik hisobot shakllari [sotuv bo‘limi hisobotlari](/blog/sotuv-hisobotlari/) maqolasida.

## Maxfiylik: jadvalni AI’ga berishdan oldin

Sotuv jadvalida mijozlar ismi va telefoni bo‘ladi. Formula olish uchun ular kerak emas. AI’ga faylni yuklashdan oldin:

- ism va telefon ustunlarini o‘chiring yoki «Mijoz 001» kabi kod bilan almashtiring;
- faqat kerakli ustunlarni qoldiring;
- xizmatning biznes tarifi va ma’lumotlardan foydalanish sozlamalarini tekshiring.

Mijozlar ma’lumotlari O‘zbekistonda qonun bilan himoyalangan — bu haqda [AI va qonun](/blog/ai-va-qonun/) maqolasida o‘qing.

## Ko‘p uchraydigan xatolar

- **AI tushuntirgan «sabab»ga ishonish.** AI raqam o‘zgarganini ko‘radi, lekin sababni bilmaydi — u faqat taxmin qiladi.
- **Butun faylni o‘zgartirishga berish.** Asl nusxa saqlanmasa, xatoni qaytarib bo‘lmaydi.
- **Marja va ustamani adashtirish.** AI so‘zingizni so‘zma-so‘z oladi; qaysi birini nazarda tutganingizni aniq yozing, farqi [marja va ustama](/blog/marja-va-ustama/) maqolasida.
- **Bir marta tekshirib, abadiy ishonish.** Yangi qatorlar yangi xato olib keladi; yig‘indini har oy solishtiring.

## Savol-javob

### Excel’ni bilmasdan AI bilan ishlasa bo‘ladimi?

Oddiy vazifalar uchun ha. Lekin diapazon, nisbiy va absolyut havola, filtr kabi asosiy tushunchalarni bilish kerak — aks holda AI xatosini ko‘ra olmaysiz. Bir-ikki kunlik asosiy kurs AI bilan ishlashni ancha xavfsiz qiladi.

### Gemini yoki Copilot uchun alohida pul to‘lash kerakmi?

Ikkalasi ham ma’lum tariflarga bog‘langan va shartlar tez-tez o‘zgaradi. Avval oddiy AI chat bilan formula yozib ko‘ring; jadval bilan har kuni ishlasangiz, keyin ichki vositaga o‘tishni baholang.

### AI pivot jadvalni o‘zi yasay oladimi?

Excel’dagi Copilot va ba’zi chat xizmatlari yuklangan fayldan xulosa jadval tuza oladi. Lekin natijani baribir yig‘indi bilan solishtiring va pivot sozlamalarini o‘zingiz ko‘rib chiqing.

### Qaysi ma’lumotni hech qachon yuklamaslik kerak?

Mijozlarning telefon raqamlari, pasport ma’lumotlari, karta raqamlari va xodimlarning maoshi. Formula uchun bularning hech biri kerak emas.

## Xulosa

AI jadval bilan ishlashni tezlashtiradi: formulani, tozalash qoidasini va pivot tuzilmasini daqiqalarda beradi. Lekin har bir natija yig‘indini solishtirish va qo‘lda hisobdan o‘tishi kerak — aks holda chiroyli jadval noto‘g‘ri qarorga olib keladi. Reklama va sotuv raqamlaringiz bir-biriga mos keladimi, bilmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Sotuv bo‘limi hisobotlari: kunlik, haftalik va oylik shablonlar](/blog/sotuv-hisobotlari/)
- [Marketing dashboard: biznes egasi uchun bir sahifalik panel](/blog/marketing-dashboard/)
- [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/)
