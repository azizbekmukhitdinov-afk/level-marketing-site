---
title: Parsing uchun neyroset: qoidalar, skript va narx monitoringi
description: Parsing uchun neyroset nima qiladi, qaysi ma’lumotni yig‘ish mumkin va qaysi biri mumkin emas, 7 qadamli reja, tayyor promptlar va narx monitoringi misoli.
date: 2026-12-13
slug: parsing-uchun-neyroset
type: article
tags: parsing, neyroset, ma’lumot yig‘ish, narx monitoringi, skript
key: parsing-uchun-neyroset
rubric: target
---

Parsing uchun neyroset — bu veb-sahifadagi ma’lumotni (narx, nom, aloqa, sharh) jadvalga yig‘ish ishini yengillashtiradigan AI yordamchi: u skript yozadi, xatosini tuzatadi va yig‘ilgan axlatni tartibli ustunlarga aylantiradi. Lekin ruxsat masalasini hal qilmaydi: ochiq ma’lumotni yig‘ish mumkin, shaxsga doir ma’lumotni va sayt qoidasi taqiqlagan narsani yig‘ish mumkin emas. Quyida nima, qanday va qayerda to‘xtash kerakligi.

## Parsing nima va neyroset unda nimani qiladi

Parsing — sahifadagi tuzilmagan matnni (HTML’ni) kerakli maydonlarga ajratib, jadvalga tushirish. Masalan, ta’minotchi saytidagi 400 ta mahsulotning nomi, narxi va qoldig‘ini qo‘lda ko‘chirish o‘rniga dastur buni bir necha daqiqada bajaradi.

Neyroset bu jarayonda to‘rt joyda yordam beradi:

- **Skript yozish.** Siz vazifani oddiy tilda tushuntirasiz, chat-yordamchi esa Python yoki Google Sheets uchun kod beradi.
- **Xatoni topish.** Skript xato bersa, xabarni yordamchiga tashlaysiz va u sababini tushuntiradi.
- **Tozalash.** «1 250 000 so‘m», «1.250.000 soum» va «narx so‘rang» kabi turli yozuvlarni bitta formatga keltiradi.
- **Tuzilma berish.** Erkin yozilgan e’londan (masalan, «3 xonali, 5/9, 78 m², ta’mirli») alohida ustunlar ajratadi.

Neyroset **sayt ochmaydi, ruxsat so‘ramaydi va qonunni tekshirmaydi** — bularni odam qiladi. Shuning uchun «neyroset parsing qilib beradi» degan va’da yarim haqiqat: kod yozish AI’dan, qaror inson’dan.

Agar sizga avval kodning o‘zi kerak bo‘lsa, [Dasturchi uchun sun’iy intellekt: vositalar, test va muddatlar](/blog/dasturchi-uchun-suniy-intellekt/) maqolasida AI bilan kod yozish va uni tekshirish tartibi bor.

## Parsing uchun qaysi neyroset va vosita turi kerak

Bitta «sehrli» dastur yo‘q; vazifaga qarab vosita turi tanlanadi. Mahsulot nomlari va narxlari tez o‘zgargani uchun bu yerda turlar beriladi, aniq xizmatni o‘zingiz rasmiy saytidan tekshirasiz.

| Vazifa | Vosita turi | Qachon mos |
|---|---|---|
| 1–2 sahifadan jadval olish | Brauzerdagi jadval funksiyasi yoki Google Sheets formulasi | Bir martalik, kod yozmaslik kerak |
| 50–5 000 qatorli katalog | Chat-yordamchi yozgan Python-skript | Takrorlanadigan ish, o‘zingizda kompyuter bor |
| Har kuni yangilanadigan narx | Skript + jadval + avtomatik ishga tushirish | Monitoring, har kuni bir xil sayt |
| Murakkab sayt (JavaScript, login) | Dasturchi yoki tayyor xizmat | Oddiy skript sahifani ko‘rmaydi |
| Axlat matnni ustunlarga ajratish | Chat-yordamchi (sifatli tahlil) | Yig‘ilgan e’lonlar, sharhlar |
| Avtomatik zanjir (yig‘ish → jadval → xabar) | Kodsiz avtomatlashtirish xizmati | Texnik bilimi kam jamoa; [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/) ga qarang |

Oddiy qoida: agar ma’lumot sahifada ko‘zga ko‘rinib tursa va jadval ko‘rinishida bo‘lsa, kod shart emas. Kod faqat takrorlanadigan yoki katta hajmli ishda kerak bo‘ladi.

## Nima mumkin va nima mumkin emas

Bu bo‘lim parsingning eng muhim qismi: texnik jihatdan yig‘ish mumkin bo‘lgan narsa har doim qonuniy yoki axloqiy emas. Hukm chiqarmaymiz, tekshiruv tartibini beramiz.

**1. Sayt qoidalari.** Ko‘p saytda foydalanish shartlari bor va ularda avtomatik yig‘ish taqiqlanishi mumkin. Parsingdan oldin shu bandni o‘qing.

**2. robots.txt fayli.** Sayt manzilining oxiriga `/robots.txt` qo‘shsangiz, sayt qaysi bo‘limlarni robotlarga yopganini ko‘rasiz. Bu standart [RFC 9309 (Robots Exclusion Protocol)](https://www.rfc-editor.org/rfc/rfc9309.html) bilan tasvirlangan. U ruxsat tizimi emas, odob qoidasi; ammo yopilgan bo‘limni chetlab o‘tish yomon belgi.

**3. Shaxsga doir ma’lumot.** Ism, telefon raqami, rasm va boshqa odamni aniqlaydigan ma’lumot O‘zbekistonda [«Shaxsga doir ma’lumotlar to‘g‘risida»gi qonun (O‘RQ-547, 2019-yil 2-iyul)](https://lex.uz/docs/-4396419) bilan tartibga solinadi. Qonunning joriy matnini lex.uz’da o‘zingiz o‘qing; muayyan holat bo‘yicha yurist bilan maslahatlashing, bu maqola huquqiy maslahat emas.

**4. Spam uchun yig‘ish — yo‘q.** Saytlardan telefon raqamlarini yig‘ib, ularga ommaviy xabar yuborish ham qoidabuzarlik, ham obro‘ga zarar. Bunday baza bilan ishlagan reklama kabineti ham, Telegram-akkaunt ham bloklanishi mumkin.

**5. Hajm va tezlik.** Saytga sekundiga yuzlab so‘rov yuborish uni sekinlashtiradi. Skriptda so‘rovlar orasida pauza qo‘ying.

Ruxsat etilgan ishlarning odatiy ro‘yxati:

- ochiq narx va assortimentni o‘zingizning bozor tahlilingiz uchun kuzatish;
- ta’minotchi bilan kelishuv asosida uning katalogini o‘z jadvalingizga olish;
- o‘z saytingiz, o‘z reklama kabinetingiz va o‘z CRM’ingizdagi ma’lumotni eksport qilish.

Raqobatchilarni tahlil qilishning yengilroq yo‘li ham bor: [Raqobatchilar tahlili: 1 kunda nimani bilib olish mumkin](/blog/raqobatchilar-tahlili/) va [AI bilan raqobatchilar va bozor tahlili: 1 kunlik reja](/blog/ai-bilan-raqobatchilar-tahlili/) maqolalarida qo‘lda va AI bilan bir kunlik reja berilgan, ko‘p holatda parsingsiz ham yetadi.

## Neyroset bilan sayt parsingi: 7 qadam va tayyor promptlar

Quyidagi tartib «Python bilmayman» deydigan egasi yoki marketolog uchun. Har bir qadamda prompt nusxalash uchun tayyor; qavs ichidagisini o‘zingiznikiga almashtiring.

1. **Maqsadni yozing.** «Nega bu ma’lumot kerak va qaysi qarorni o‘zgartiradi?» Javobsiz parsing — vaqt yo‘qotish.
2. **Maydonlarni belgilang.** Masalan: nom, narx, mavjudligi, havola, yig‘ilgan sana.
3. **Ruxsatni tekshiring** (yuqoridagi 5 band).
4. **Sahifa namunasini bering.** Sahifadan bitta mahsulot blokining HTML’ini nusxalab, yordamchiga tashlang (shaxsiy ma’lumotsiz).
5. **Skript so‘rang.**
6. **Natijani 10 ta qatorda qo‘lda tekshiring.**
7. **Jadvalga o‘tkazing va jadval ustida tahlil qiling.**

Promptlar:

- **Skript uchun:** «Sen Python bo‘yicha yordamchisan. Quyida bitta mahsulot kartasining HTML’i. Shundan nom, narx va havolani ajratib oladigan oddiy skript yoz: requests va BeautifulSoup, so‘rovlar orasida 2 soniya pauza, natija CSV’ga. Kodni qadam-baqadam izohla, men dasturchi emasman. HTML: (…)»
- **Xato uchun:** «Skript mana bu xabarni berdi: (xato matni). Sababini oddiy tilda tushuntir va tuzatilgan kodni ber. Boshqa narsani o‘zgartirma.»
- **Tozalash uchun:** «Quyidagi 30 ta narx yozuvini bitta formatga keltir: faqat raqam, so‘mda. ‘Narx so‘rang’ bo‘lsa — bo‘sh qoldir. Natijani jadval qilib ber: asl matn | tozalangan narx.»
- **Tuzilma uchun:** «Har bir e’londan xona soni, maydon (m²), qavat, ta’mir va narxni ajrat. Matnda yo‘q maydonni to‘qima, ‘yo‘q’ deb yoz.»
- **Tekshiruv uchun:** «Yuqoridagi natijada shubhali qatorlarni (narx 0, juda arzon yoki juda qimmat, takror) belgila va sababini yoz.»

Eslatma: promptni aniq yozish qoidalari [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/) maqolasida. Jadvalda formula bilan ishlash uchun [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/) va [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/) foydali.

## Level Marketing tajribasi: raqobatchi narxini kuzatish va B2B lidlar

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25+ mutaxassis, 30+ brend, 200+ loyiha, Meta reklama kabinetlarida $700 000 dan ortiq byudjet boshqarilgan. Parsing mavzusiga eng yaqin bo‘lgan raqamlarimiz va ulardan kelib chiqadigan qoidalar quyida.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lead-form reklamalari, barcha davrlar, 2026-yil noyabrgacha) B2B va ishlab chiqarish nishasida $1,89, Toshkentda $2,18, viloyatlarda $1,33. Shundan ikki qoida kelib chiqadi:

- **Raqobatchi narxini ko‘rishdan oldin o‘z raqamingizni biling.** O‘z CRM’ingizdagi lid narxi va qo‘ng‘iroq natijasi tashqi saytdan yig‘ilgan narxlardan muhimroq: parsing «ular nima qilyapti»ni ko‘rsatadi, «siz qayerda yo‘qotyapsiz»ni emas.
- **Ma’lumotni qayerga yig‘sangiz, o‘sha yerda qoling.** B2B’da ko‘pincha forma o‘rniga qo‘ng‘iroq tugmasi yaxshiroq ishlaydi; demak, yig‘ilgan raqamlarni qo‘ng‘iroq natijasi bilan birga bitta jadvalda ko‘rish kerak.

Yana bir fakt: biz o‘zimizning taxminan 3 000 ta reklama videomizni matnga o‘girib, hook rate, hold rate va lid narxini solishtirdik — shu tahlildan hook va video uzunligi bo‘yicha qoidalarimiz chiqqan. Ya’ni eng foydali «parsing» o‘z ma’lumotingizni tartibga solish bo‘lishi mumkin. O‘z CRM’imizdagi AI yordamchi esa savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi: ya’ni ichki ma’lumotda tashqi saytdagidan ko‘proq foyda bor.

| Nisha | O‘rtacha lid narxi (kabinetlarimiz bo‘yicha) |
|---|---|
| B2B va ishlab chiqarish | $1,89 |
| Elektronika va asbob do‘konlari | $0,39 |
| Ko‘chmas mulk va qurilish | $2,02 |

Ma’lumot yig‘ish va reklamangiz natijasini birga ko‘rishni xohlasangiz, [bepul auditga ariza qoldiring](/ariza/).

## Misol: 40 ta mahsulot narxini haftada bir kuzatish (shartli misol)

Aytaylik, qurilish mollari do‘koni egasi ochiq narxli 3 ta ta’minotchi saytidagi 40 ta pozitsiyani har dushanba solishtirmoqchi. Quyidagi raqamlar shartli misol, haqiqiy natija emas.

| Ko‘rsatkich | Qo‘lda | Skript bilan |
|---|---|---|
| Bir marta yig‘ish vaqti | 40 pozitsiya × 3 sayt × 1,5 daqiqa = 3 soat | 5 daqiqa (ishga tushirish + tekshiruv) |
| Bir oyda (4 hafta) | 12 soat | 20 daqiqa + 1 marta sozlash |
| Boshlang‘ich sozlash | 0 | 2–3 soat (yordamchi bilan) |
| Xato ehtimoli | charchoqdan yuqori | sayt o‘zgarsa skript buziladi |

Hisob: agar menejerning soati 25 000 so‘m deb olinsa, qo‘lda yig‘ish oyiga 12 × 25 000 = 300 000 so‘m, skript bilan taxminan 3 soat × 25 000 = 75 000 so‘m (birinchi oy, sozlash bilan), keyingi oylarda esa 10 000 so‘m atrofida. Tejash kichik ko‘rinadi; lekin asosiy foyda — narx o‘zgarishini o‘z vaqtida ko‘rish, ya’ni chegirmani yoki narxni kerakli kuni qo‘yish.

Muhim: skript sayt tuzilishiga bog‘liq. Sayt dizaynini o‘zgartirsa, ustunlar bo‘sh chiqadi. Shuning uchun har yig‘ishdan keyin 10 ta qatorni qo‘lda tekshiring.

## Jadval: qadam, vosita turi va inson nimani tekshiradi

| Qadam | Vosita turi | Inson tekshiradi |
|---|---|---|
| Maqsad va maydonlar | Chat-yordamchi (fikr almashish) | Bu ma’lumot qaysi qarorni o‘zgartiradi |
| Ruxsat | Yo‘q (inson) | Sayt shartlari, robots.txt, shaxsga doir ma’lumot |
| Skript | Chat-yordamchi | Kod boshqa narsani yubormayaptimi, kalit va parol yo‘qmi |
| Yig‘ish | Skript yoki jadval | 10 ta qatorni asl sahifa bilan solishtirish |
| Tozalash | Chat-yordamchi | To‘qib qo‘yilgan qiymat bormi, birliklar to‘g‘rimi |
| Tahlil | Jadval + yordamchi | Xulosa ma’lumotga mosmi ([AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/)) |

## Neyroset parsingda nimada adashadi

- **Sahifani «ko‘rmaydi».** Agar siz faqat sahifa manzilini bersangiz, ayrim yordamchilar ichiga kira olmaydi yoki o‘zi to‘qigan ma’lumot beradi. Har doim matn yoki HTML’ni o‘zingiz tashlang.
- **Selektorni taxmin qiladi.** HTML’siz yozilgan skript ko‘pincha ishlamaydi, chunki sinf nomlari taxmin qilinadi.
- **JavaScript sahifalar.** Narx sahifa ochilgandan keyin yuklansa, oddiy skript uni topmaydi.
- **Saytni bloklash.** Juda tez so‘rov yuborsangiz, IP manzilingiz vaqtincha yopilishi mumkin.
- **Hajm.** Bir vaqtda 200 sahifani chatga tashlash o‘rniga skript yozdirish va natijani tekshirish samaraliroq.

Maxfiy ma’lumotni yordamchiga tashlamang: parol, API kalit, mijoz bazasi. Bu haqda [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/) maqolasida to‘liq yozilgan.

## Qachon mutaxassis kerak

- sahifa login, kapcha yoki murakkab JavaScript bilan yopilgan;
- har kuni minglab sahifa kerak va natija savdo qaroriga ta’sir qiladi;
- ma’lumotda mijozlar yoki xodimlarning shaxsiy ma’lumoti bor (avval yurist, keyin dasturchi);
- yig‘ilgan raqamlar reklama byudjetini boshqarishda ishlatiladi.

Oxirgi holatda foydali ish — yig‘ishni emas, ma’lumotni bog‘lashni to‘g‘rilash: reklama, CRM va qo‘ng‘iroq bir joyda bo‘lsa, tashqi parsing deyarli kerak bo‘lmaydi.

## Savol-javob

### Neyroset parsing qilib beradimi?

Ko‘p holatda bevosita emas. Chat-yordamchi kod yozadi va tuzatadi, lekin sahifani siz ochasiz, kodni o‘zingiz yoki dasturchi ishga tushirasiz va natijani tekshirasiz. «Bir tugma — tayyor baza» ko‘pincha reklama va’dasi.

### Parsing qonuniymi?

Bu manbaga va maqsadga bog‘liq. Ochiq narx va assortimentni kuzatish bir narsa, shaxsga doir ma’lumotni yig‘ish boshqa. Saytning shartlari, robots.txt va [shaxsga doir ma’lumotlar qonuni](https://lex.uz/docs/-4396419) tekshiriladi; shubha bo‘lsa yuristga murojaat qiling.

### Telefon raqamlarini yig‘ib, reklama yuborsa bo‘ladimi?

Yo‘q, bunday bazani tavsiya qilmaymiz: bu shaxsga doir ma’lumot, rozilik yo‘q, va bloklanish xavfi yuqori. Mijoz bazasini o‘z lidlaringiz va rozi bo‘lgan odamlardan yig‘ing ([Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)).

### Kod bilmasam ham parsing qila olamanmi?

Oddiy ishlarda ha: jadvalga nusxalash, Google Sheets formulasi yoki yordamchi yozgan kichik skript. Katta, har kuni ishlaydigan tizim uchun esa dasturchi kerak.

## Xulosa

Parsing uchun neyroset — kod va tozalashda yaxshi yordamchi, lekin qaror va javobgarlik sizda. Avval maqsadni yozing, ruxsatni tekshiring, 40 ta mahsulotlik kichik sinovdan boshlang va natijani qo‘lda tekshiring. Ma’lumotni reklama va savdo natijasi bilan bog‘lashda yordam kerak bo‘lsa, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Dasturchi uchun sun’iy intellekt: vositalar, test va muddatlar](/blog/dasturchi-uchun-suniy-intellekt/)
- [AI bilan raqobatchilar va bozor tahlili: 1 kunlik reja](/blog/ai-bilan-raqobatchilar-tahlili/)
- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
