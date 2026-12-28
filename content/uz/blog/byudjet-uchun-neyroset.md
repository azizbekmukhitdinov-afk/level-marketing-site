---
title: Byudjet uchun neyroset: toifalar, jadval formulasi va 8 ta prompt
description: Byudjet uchun neyroset: bank ko‘chirmasidan xarajat toifalari, AI yozgan jadval formulalari, oylik tahlil promptlari va marketing byudjeti reja-fakt misoli.
date: 2026-12-12
slug: byudjet-uchun-neyroset
type: article
tags: byudjet, neyroset, Excel formulalari, xarajatlar, marketing byudjeti
key: byudjet-uchun-neyroset
rubric: biznes
---

Byudjet uchun neyroset — bu xarajatlaringiz ro‘yxatini toifalarga ajratadigan, jadval formulalarini yozib beradigan va oylik natijani tushuntirib beradigan chat-yordamchi. U pul hisoblamaydi, balki hisobni tezlashtiradi: yakuniy raqamlarni jadval ko‘rsatadi, qarorlarni esa siz qabul qilasiz. Investitsiya bo‘yicha maslahat bu yordamchining ishi emas.

## Byudjet uchun neyroset: qaysi vosita turi qaysi qadamga mos

Byudjet — to‘rt ishdan iborat: ma’lumot yig‘ish, toifalarga ajratish, jadvalda hisoblash va qaror qabul qilish. Mahsulot nomlari va tariflar tez o‘zgaradi, shuning uchun bu yerda faqat vosita turlari berilgan.

| Qadam | Vosita turi | Inson nimani tekshiradi |
|---|---|---|
| Ma’lumot yig‘ish | bank ilovasidan hisobot (jadval ko‘rinishida) yoki qo‘lda daftar | barcha hisob va naqd pul kirdimi, takrorlangan yozuv yo‘qmi |
| Tozalash | elektron jadval, chat-yordamchi | sana, summa formati, minus va plyus belgilari to‘g‘rimi |
| Toifalash | chat-yordamchi | qaysi xarajat qaysi toifaga tushganini siz tasdiqlaysiz |
| Hisoblash | elektron jadval formulasi (SUMIFS, SUM) | yig‘indi bank qoldig‘i bilan mosmi |
| Tahlil | chat-yordamchi | xulosa raqamlarga mos kelyaptimi |
| Reja-fakt | elektron jadval | reja qanday asosda tuzilgan |

Asosiy qoida: **hisobni neyroset emas, jadval qiladi**. Neyroset uzoq ro‘yxatda qo‘shishda adashishi mumkin. Shuning uchun undan formula so‘rang, javobni emas. Jadval bilan ishlashning umumiy usullari [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) maqolasida bor.

## Oilaviy byudjet uchun neyroset: bank ko‘chirmasidan toifalarga

Eng ko‘p so‘raladigan vazifa: oy davomidagi xarajatlar ro‘yxatini toifalarga bo‘lish. Qadamlar:

1. **Bank ilovasidan oy hisobotini jadval (CSV yoki Excel) shaklida oling.** PDF’dan ko‘ra jadval qulayroq.
2. **Maxfiy qismini olib tashlang.** Karta raqami, to‘liq ism va hisob raqami ustunlarini o‘chiring (quyida “Maxfiylik” bo‘limi).
3. **Faqat uch ustun qoldiring:** sana, tavsif, summa.
4. **Toifalar ro‘yxatini o‘zingiz bering**, aks holda neyroset har safar yangi nom o‘ylab topadi: oziq-ovqat, transport, uy-joy, aloqa, ta’lim, sog‘liq, ko‘ngilochar, kiyim, boshqa.
5. **Neyrosetdan jadval so‘rang:** har bir qatorga toifa.
6. **“Boshqa” toifasini qo‘lda ko‘ring.** Neyroset noaniq qatorlarni shu yerga tashlaydi: shubhali va tushunarsiz to‘lovlar aynan shu yerda chiqadi.

Natijani jadvalga qaytarib, yig‘indini tekshiring: toifalar yig‘indisi umumiy xarajatga teng bo‘lishi shart. Teng bo‘lmasa, neyroset qatorni tushirib qoldirgan yoki ikki marta hisoblagan.

## Byudjet uchun 8 ta tayyor prompt

Promptlarni yaxshi yozish qoidalari — [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/) maqolasida. Moliya bo‘yicha qo‘shimcha 20 ta shablon: [Moliya uchun promptlar: 20 ta tayyor shablon va tekshiruv](/blog/moliya-uchun-promptlar/). Quyidagi sakkiztasi byudjet uchun.

1. **Toifalash.** “Quyida oy xarajatlari ro‘yxati (sana, tavsif, summa). Har qatorga faqat shu toifalardan birini tanla: [ro‘yxat]. Noaniq bo‘lsa ‘tekshirish kerak’ deb yoz. Natijani jadval qil: sana, tavsif, summa, toifa. Hech qatorni tushirib qoldirma.”
2. **Jadval tuzilmasi.** “Oilaviy byudjet uchun elektron jadval tuz: varaqlar ‘Kirim’, ‘Xarajat’, ‘Oy hisobi’. Ustunlarni va har bir varaq vazifasini yoz.”
3. **Toifa bo‘yicha jami.** “‘Xarajat’ varag‘ida A — sana, B — toifa, C — summa. ‘Oy hisobi’ varag‘ida har toifa bo‘yicha oylik jamini beradigan formula yoz. Formulani Google Sheets va Excel uchun tushuntir.”
4. **Qoldiq.** “Kirim va xarajat yig‘indisidan oy oxiridagi qoldiqni hisoblaydigan formula yoz va uni qanday tekshirishni ayt.”
5. **Reja va fakt.** “Mana reja va fakt jadvali: [jadval]. Qaysi toifada eng katta og‘ish bor? Og‘ish foizini hisoblaydigan formula yoz va 3 ta ehtimoliy sabab ayt.”
6. **Oylik tahlil.** “Mana bu oyning toifalar bo‘yicha xarajati: [jadval]. 3 ta kuzatuv yoz: qaysi toifa o‘sdi, qaysi biri kamaydi, qaysi xarajat bir martalik edi. Maslahat berma, faqat kuzatuvlarni yoz.”
7. **Qisqartirish variantlari.** “Oyiga [___] so‘mni tejash uchun [___] toifasidagi xarajatlardan 3 ta variant tuz. Har birining kamchiligini ham yoz.”
8. **Kichik biznes uchun.** “Kichik do‘kon uchun oylik byudjet jadvali: kirim (savdo, boshqa), doimiy xarajat (ijara, maosh, kommunal), o‘zgaruvchan xarajat (xarid, reklama). Foydani hisoblaydigan formulalarni yoz.”

Sakkizinchi prompt uchun muhim ogohlantirish: neyroset “qaysi xarajat zarur” degan savolga javob bera olmaydi. U sizning oilangiz yoki biznesingizni bilmaydi.

## Excel formulasi uchun neyroset: ishlaydigan formula olish qoidasi

Formula so‘rashda “nima kerak”ni emas, “qanday ko‘rinadi”ni ayting: ustun harflari, birinchi qator, misol natija. Shunda formula sizning jadvalingizga mos tushadi.

| Vazifa | Formula namunasi | Eslatma |
|---|---|---|
| Toifa bo‘yicha oylik jami | `=SUMIFS(C:C;B:B;"Transport")` | “Transport” — toifa nomi, aynan yozilgan bo‘lishi kerak |
| Kalit so‘z bo‘yicha toifa | `=IF(ISNUMBER(SEARCH("taksi";B2));"Transport";"Boshqa")` | oddiy qoidalar uchun, murakkab holatda neyroset yaxshiroq |
| Reja bilan farq, % | `=(fakt-reja)/reja` | reja 0 bo‘lsa xato beradi: IFERROR bilan o‘rang |
| Jami xarajat | `=SUM(C2:C500)` | bank qoldig‘i bilan solishtiring |

Ba’zi sozlamalarda argumentlar nuqtali vergul bilan emas, vergul bilan ajratiladi: formula xato bersa, shuni sinab ko‘ring. Neyroset yozgan formulani avval 3–4 qatordagi oddiy misolda qo‘lda tekshiring, keyin butun jadvalga qo‘llang.

## Level Marketing tajribasi: reklama byudjetini lid narxi bilan hisoblash

Biz reklama byudjetlari bilan ishlaymiz: Level Marketing — Toshkentdagi marketing agentligi, 200 dan ortiq loyiha va Meta kabinetlarida $700 000 dan ortiq byudjet. Bu bizga byudjetni “sezgi” bilan emas, formula bilan yozishni o‘rgatgan.

Kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma reklamalari, 2026-yil noyabrgacha, bu reklama raqamlari, sotuv emas):

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asboblar do‘konlari | $0,39 |
| Klinikalar va tibbiyot | $0,49 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Ko‘chmas mulk va qurilish | $2,02 |
| Mebel va interer | $4,39 |

Shundan kelib chiqadigan qoidalar:

- **Byudjetni maqsaddan boshlang.** Kerakli mijoz soni ÷ lidning mijozga aylanish ulushi × lid narxi. Soha o‘rtachasi faqat boshlang‘ich nuqta: o‘z raqamlaringiz bir-ikki oydan keyin aniqlashadi.
- **Toshkent va butun mamlakat narxi farq qiladi.** Bizning kabinetlarda ko‘p sohada Toshkent bo‘yicha lid qimmatroq (masalan, kurslar $1,58 va $0,55). Byudjet hisobida geografiyani alohida qator qiling.
- **Reja va faktni har oy solishtiring.** Jarayonimizning ikkinchi qadami strategiya bo‘lib, unda reja va fakt bir jadvalda turadi; oyiga bir marta hisobotni mijoz ofisida shaxsan ko‘rsatamiz. Sizning jadvalingizda ham “reja”, “fakt” va “og‘ish” uchta ustun bo‘lsin.
- **Lid narxi — sotuv emas.** Arzon lid sifatsiz bo‘lishi mumkin. Byudjetni lid emas, mijoz va CRM’dagi bosqich bo‘yicha baholang.

Byudjetni kanallarga bo‘lish mantig‘i haqida: [Byudjetni kanallarga taqsimlash: test ulushi va marjinal qoida](/blog/byudjetni-kanallarga-taqsimlash/). Reklama byudjetingiz va arizalaringizni birga ko‘rib chiqish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Misol 1: oilaviy byudjet, bir oy (shartli misol)

Shartli misol, haqiqiy raqamlar emas. Oilaning oylik kirimi 9 000 000 so‘m. Bank hisobotida 74 ta xarajat qatori bor. Toifalash natijasi:

| Toifa | Summa, so‘m | Kirimdagi ulush |
|---|---|---|
| Oziq-ovqat | 2 700 000 | 30 % |
| Uy-joy va kommunal | 2 000 000 | 22 % |
| Transport | 900 000 | 10 % |
| Aloqa va internet | 250 000 | 3 % |
| Ta’lim | 1 000 000 | 11 % |
| Sog‘liq | 300 000 | 3 % |
| Boshqa (tekshirish kerak) | 1 100 000 | 12 % |
| Jami xarajat | 8 250 000 | 92 % |
| Qoldiq | 750 000 | 8 % |

“Boshqa” toifasi 12 %: bu juda katta, chunki bu yerda tushunarsiz qatorlar yashiringan. Qo‘lda ko‘rib chiqsangiz, masalan, 450 000 so‘mi onlayn obunalar, 300 000 so‘mi naqd pul yechish bo‘lib chiqishi mumkin (bu ham shartli). Shundan keyin “boshqa” taxminan 4 % ga tushadi, byudjet haqiqiy rasmni ko‘rsatadi. Vaqt (shartli): qo‘lda 2 soat, neyroset va jadval formulasi bilan taxminan 30 daqiqa, shundan 15 daqiqasi “boshqa” toifasini ko‘rishga ketadi.

## Misol 2: marketing byudjeti, reja va fakt (shartli misol)

Shartli misol. Kichik kompaniya oyiga 20 ta yangi mijoz xohlaydi. Lidning mijozga aylanish ulushi taxminan 10 % deb olingan, bir lid narxi $2 (hammasi shartli). Kurs: 1 dollar = 12 500 so‘m (shartli; o‘z kursingizni qo‘ying).

| Hisob | Natija |
|---|---|
| Kerakli lid: 20 ÷ 0,10 | 200 lid |
| Reklama byudjeti: 200 × $2 | $400 ≈ 5 000 000 so‘m |
| Reja bo‘yicha kunlik byudjet | ≈ 167 000 so‘m |

Oy oxirida fakt: 4 600 000 so‘m sarf, 150 lid, 12 mijoz. Hisob:

| Ko‘rsatkich | Reja | Fakt | Og‘ish |
|---|---|---|---|
| Sarf | 5 000 000 | 4 600 000 | −8 % |
| Lid | 200 | 150 | −25 % |
| Lid narxi | 25 000 so‘m | 30 667 so‘m | +23 % |
| Mijoz | 20 | 12 | −40 % |

Neyrosetga bu jadvalni berib, “og‘ish sabablari bo‘yicha 3 gipoteza” so‘rash mumkin: reklama matni, auditoriya yoki javob tezligi. Lekin gipotezani sinab ko‘rish — sizning ishingiz. Reklama hisobotini tahlil qilish bo‘yicha: [AI bilan reklama hisoboti tahlili: anomaliyalar, CPL va qarorlar](/blog/ai-bilan-reklama-hisoboti-tahlili/). Byudjet foizi va maqsaddan hisoblash: [Marketing byudjetini qanday rejalash: daromaddan foiz va maqsaddan hisob](/blog/marketing-byudjeti-rejasi/).

## Neyroset byudjetda nimani xato qiladi

- **Arifmetikada adashadi.** Uzun ro‘yxatni qo‘shish uning kuchli tomoni emas. Yig‘indini formula va bank qoldig‘i bilan tekshiring.
- **Qatorni tushirib qoldiradi yoki takrorlaydi.** Toifalashdan keyin qatorlar sonini solishtiring.
- **Noma’lum to‘lovni “taxmin” qiladi.** “Oplata 4455” kabi tavsifni ishonch bilan “oziq-ovqat” deb yozishi mumkin. “Tekshirish kerak” guruhini so‘rang.
- **Formulada tizim sozlamasini hisobga olmaydi.** Nuqtali vergul yoki vergul, ruscha yoki inglizcha funksiya nomi: xato bersa, sozlamani ayting.
- **Fakt to‘qiydi.** Soliq stavkasi, bank foizi, qonun yoki kurs haqidagi gapi eskirgan yoki noto‘g‘ri bo‘lishi mumkin: [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/). Soliq va buxgalteriya masalalarida rasmiy manbaga qarang yoki buxgalterdan so‘rang.
- **Investitsiya maslahati bermaydi.** “Qayerga pul qo‘yay” kabi savolga javobi shaxsiy moliyaviy maslahat emas. Bunday qarorni litsenziyalangan mutaxassis bilan ko‘rib chiqing.

Qaysi vazifalarni umuman neyrosetga topshirmaslik kerakligi haqida: [AI’ga nima topshirilmaydi: biznesdagi 7 ta qimmat xato](/blog/ai-ga-topshirmaslik-kerak/).

## Maxfiylik: bank ma’lumotlarini chatga qanday yuborish

Bank ko‘chirmasi — eng nozik hujjatlardan biri. Qoidalar:

- Karta raqami, hisob raqami, pasport va PINfl, telefon, to‘liq ism ustunlarini o‘chiring.
- Kontragent nomlarini kodlar bilan almashtiring (“Yetkazib beruvchi A”).
- Parol, SMS-kod, karta CVV hech qachon chatga yozilmaydi.
- Mumkin bo‘lsa, ma’lumotni yubormasdan, faqat jadval tuzilmasini va namuna 5 qatorni bering, formulani o‘zingiz butun ro‘yxatga qo‘llang.
- Biznes ma’lumoti uchun kompaniyada qoida bo‘lsin: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).

Shaxsiy ma’lumotlar bo‘yicha amaldagi talablarni lex.uz rasmiy saytidan tekshiring.

## Qachon mutaxassis kerak

Agar byudjetda soliq, kredit, kompaniyaning moliyaviy hisoboti yoki investitsiya qarorlari bo‘lsa, buxgalter yoki moliyaviy maslahatchi kerak. Neyroset hisobni tezlashtiradi, mas’uliyatni olmaydi. Marketing byudjeti bo‘yicha esa reja va faktni birga ko‘rish foydali: bu agentlikning kundalik ishi.

## Savol-javob

### Byudjet yuritish uchun qaysi neyroset yaxshi?

Bitta “eng yaxshisi” yo‘q: ko‘pchilik umumiy chat-yordamchi va elektron jadvalni birga ishlatadi. Mahsulot va tariflar tez o‘zgaradi, shuning uchun tanlashdan oldin rasmiy saytda joriy shartlarni va O‘zbekistondan ishlashini tekshiring.

### Neyroset Excel formulasini yozib bera oladimi?

Ha, agar ustun harflari va misolni bersangiz. Lekin formulani avval 3–4 qatordagi misolda tekshiring va tizim sozlamasiga (vergul yoki nuqtali vergul) e’tibor bering.

### Bank ko‘chirmasini neyrosetga yuklasam bo‘ladimi?

To‘liq holda emas. Karta va hisob raqami, ism va telefonni olib tashlang, faqat sana, tavsif va summa qoldiring.

### Neyroset byudjet bo‘yicha qaror qabul qiladimi?

Yo‘q. U toifalarga ajratadi, formula yozadi va kuzatuv beradi. Qaror va investitsiya bo‘yicha javobgarlik sizda.

## Xulosa

Neyroset byudjetda tozalash, toifalash va formula yozishni tezlashtiradi, lekin hisobni jadval qiladi, qarorni esa siz qabul qilasiz. Marketing byudjetingizda reja va fakt orasidagi og‘ishni birga ko‘rish uchun Level Marketing bepul audit o‘tkazadi: [/ariza/](/ariza/).

## Shu mavzuda yana

- [Marketing byudjetini qanday rejalash: daromaddan foiz va maqsaddan hisob](/blog/marketing-byudjeti-rejasi/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Moliya uchun promptlar: 20 ta tayyor shablon va tekshiruv](/blog/moliya-uchun-promptlar/)
