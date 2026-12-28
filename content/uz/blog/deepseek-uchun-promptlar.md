---
title: DeepSeek uchun promptlar: 30 ta tayyor shablon va qoidalar
description: DeepSeek uchun promptlar: oddiy va fikrlash rejimi qachon kerak, biznes va o‘qish uchun 30 ta tayyor shablon, o‘zbek tilini sinash va maxfiylik qoidalari.
date: 2026-12-13
slug: deepseek-uchun-promptlar
type: article
tags: deepseek promptlar, deepseek prompt, tayyor promptlar, AI prompt shablon, deepseek biznes
key: deepseek-uchun-promptlar
rubric: biznes
---

DeepSeek uchun prompt — bu chat-yordamchiga yozib beriladigan aniq ko‘rsatma: kim bo‘lib javob berishi, qanday ma’lumot bilan ishlashi, natija qanday ko‘rinishda chiqishi kerakligi. DeepSeek’da ham boshqa chatlardagi kabi sifatni vazifaning aniqligi belgilaydi. Quyida fikrlash rejimini qachon yoqish, 30 ta nusxalab ishlatiladigan shablon va maxfiylik chegarasi berilgan.

## DeepSeek’da yaxshi prompt nimadan iborat

Yaxshi prompt beshta qismdan tuziladi: rol, kontekst, vazifa, format va cheklov. Umumiy qoidalar [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/) maqolasida bor, bu yerda DeepSeek’ga xos tomonlari yoziladi.

DeepSeek’ning rasmiy hujjatlarida modellar ikki usulda ishlashi aytilgan: oddiy javob rejimi va fikrlash (thinking) rejimi. Fikrlash rejimida model javob berishdan oldin oraliq mulohazalar yuritadi. Bu rejim narxi va vaqtini oshiradi, shuning uchun uni har vazifaga emas, faqat murakkab vazifaga yoqish ma’qul. Rasmiy API hujjatida bu rejimlar [Thinking Mode](https://api-docs.deepseek.com/guides/thinking_mode) sahifasida tushuntirilgan. Chat saytida tugma nomi va joyi o‘zgarishi mumkin, shuning uchun hozirgi ko‘rinishni sayt interfeysidan tekshiring.

Besh qismli andoza:

| Qism | Savol | Misol |
|---|---|---|
| Rol | Kim bo‘lib javob beradi? | «Sen Toshkentdagi savdo kompaniyasining marketing tahlilchisisan» |
| Kontekst | Qanday vaziyat? | «Oyiga 60 ta ariza keladi, sotuvga 12 tasi aylanadi» |
| Vazifa | Aniq nima qilinadi? | «Past konversiyaning 3 ehtimoliy sababini ayt» |
| Format | Natija qanday bo‘ladi? | «Jadval: sabab, qanday tekshirish, qancha vaqt» |
| Cheklov | Nimani qilmaslik kerak? | «Taxmin qilsang, ‘taxmin’ deb yoz; raqam to‘qima» |

## Fikrlash rejimi qachon kerak, qachon keraksiz

Fikrlash rejimi ko‘p bosqichli hisob, mantiqiy tekshiruv, kod xatosini topish va ziddiyatli shartlarni solishtirishda foydali. Sodda matn, tarjima, qisqartirish va ton o‘zgartirishda u ortiqcha: javob sekinroq, sifat esa deyarli bir xil.

Qaror jadvali:

| Vazifa | Rejim | Sabab |
|---|---|---|
| Post matnini qayta yozish | Oddiy | Mantiq kam, tezlik muhim |
| Reklama byudjetini 3 variantda hisoblash | Fikrlash | Ko‘p bosqichli hisob |
| Mijozga javob qoralamasi | Oddiy | Qisqa, ton asosiy |
| Ikki taklifning foydasini solishtirish | Fikrlash | Shartlar ko‘p |
| Matematik masala yechimi | Fikrlash | Bosqichma-bosqich tekshiruv |
| Sarlavha variantlari | Oddiy | Ijodiy, ko‘p variant |

Qoida: avval oddiy rejimda so‘rang, javob yuzaki yoki hisobi noto‘g‘ri chiqsa, o‘sha so‘rovni fikrlash rejimida takrorlang.

## DeepSeek uchun tayyor promptlar: 30 ta shablon

Qavs ichidagi joylarni o‘zingiznikiga almashtiring. Har bir shablonni alohida suhbatda boshlang, shunda eski kontekst aralashmaydi.

### Savdo va mijozlar bilan ishlash (1–5)

1. «Sen savdo bo‘limi rahbarisan. Mana ariza matni: [matn, ismsiz]. Mijozga 3 gapdan oshmaydigan, hurmatli va aniq javob yoz. Narx yozma, faqat qo‘ng‘iroqqa taklif qil.»
2. «Mijoz [e’tiroz]. dedi. 5 xil javob ber: 2 tasi savol bilan, 2 tasi dalil bilan, 1 tasi qisqa va do‘stona. Har birini 25 so‘zdan oshirma.»
3. «Mana 10 ta mijoz savoli: [ro‘yxat]. Ularni 4 guruhga ajrat va har guruh uchun FAQ javob qoralamasini yoz.»
4. «Mijoz 3 kundan beri javob bermayapti. [vaziyat]. Qaytarib yozish uchun 3 xabar yoz: yumshoq eslatma, yangi foyda, oxirgi taklif. Bosim ishlatma.»
5. «Sotuv skriptini tekshir: [skript]. Qaysi joyda mijoz suhbatni tugatishi mumkin? 3 ta xavfli nuqta va ularni tuzatish variantini ber.»

### Reklama va kontent (6–10)

6. «[Mahsulot] uchun 8 ta Instagram post g‘oyasi ber. Auditoriya: Toshkentda yashovchi 25–40 yoshdagi ayollar. Har biriga: sarlavha, 1 gaplik mazmun, kadr g‘oyasi.»
7. «Mana reklama matni: [matn]. Uni uch xil ohangda qayta yoz: ishonchli, do‘stona, qisqa va aniq. Aldamchi va‘da bermang, narx va muddat to‘qima.»
8. «Mana Reels ssenariysi: [ssenariy]. Birinchi 3 soniya uchun 5 ta hook variantini ber. Har biri 12 so‘zdan oshmasin va ovoz chiqarib o‘qilganda tabiiy bo‘lsin.»
9. «30 kunlik kontent-reja tuz: [soha], 4 ustun: foydali, ishonch, sotuv, shaxsiy. Jadvalda: kun, ustun, mavzu, format (Reels/post/Stories).»
10. «Telegram kanal posti: [mavzu]. 600 belgidan oshmasin, 1 ta aniq foyda, oxirida ariza havolasiga chaqiruv. Izohga kod so‘z yozdirma.»

### Tahlil va hisob (11–15)

11. «Mana reklama natijalari: [jadval]. Har kampaniya uchun lid narxini hisobla, eng qimmat va eng arzonini top. Hisobni bosqichma-bosqich ko‘rsat.»
12. «Konversiya: [arizalar] ariza, [sotuvlar] sotuv. Qaysi bosqichda yo‘qotish katta bo‘lishi mumkin? 3 ta gipoteza ber va har birini qanday tekshirishni yoz.»
13. «Ikkita taklifni solishtir: A — [shartlar], B — [shartlar]. Foyda, xavf va oylik to‘lov bo‘yicha jadval tuz. Yakunida tavsiya emas, qaror savollarini ber.»
14. «Mana mijozlarning 30 ta izohi: [izohlar]. Takrorlanadigan 5 ta shikoyat va 3 ta maqtovni toping, har biriga 1 ta iqtibos keltir.»
15. «Mana oylik hisobot raqamlari: [raqamlar]. Menejer uchun 5 qatorli xulosa yoz: nima o‘sdi, nima tushdi, nima qilish kerak. Raqamni o‘zgartirma.»

### Matn, tarjima, tahrir (16–20)

16. «Matnni o‘zbek tilida (lotin) soddalashtir: [matn]. Gaplar 18 so‘zdan oshmasin, rus tilidan kalka bo‘lgan iboralarni toping va almashtiring.»
17. «Rus tilidagi matnni o‘zbekchaga tarjima qil, so‘ng o‘zing tarjimani qayta o‘qib, qo‘shimchalar va apostrof xatolarini ro‘yxat qilib ko‘rsat: [matn].»
18. «Mana uchrashuv yozuvi: [matn, maxfiy ma’lumotsiz]. 5 band xulosa va masʼul/muddat ko‘rsatilgan vazifalar jadvalini chiqar.»
19. «Mana uzun xat: [matn]. Uni 4 gapga qisqartir va oxirida bitta aniq savol qo‘y.»
20. «Mana matn: [matn]. Faktlarni ro‘yxatga ol va har biri uchun ‘matnda bor’ yoki ‘matnda yo‘q, tekshirish kerak’ deb belgila.»

### Kod va jadvallar (21–25)

21. «Google Sheets’da A ustunida sana, B ustunida summa bor. Oy bo‘yicha jami hisoblaydigan formulani yoz va qanday ishlashini 3 gapda tushuntir.»
22. «Mana formula xato beryapti: [formula]. Xatoning sababini top va to‘g‘rilangan variantni ber. Taxmin qilsang, ‘taxmin’ deb yoz.»
23. «Mana kod: [kod, kalitlarsiz]. Nima qilishini oddiy tilda tushuntir va 3 ta xavfli joyini ayt.»
24. «Excel’da dublikat telefon raqamlarini ajratish uchun 3 usul ber, eng sodda tanlovdan boshla.»
25. «Qaytarilayotgan vazifani avtomatlashtirish g‘oyasi: [vazifa]. Kod yozishdan oldin 5 ta aniqlovchi savol ber.»

### O‘qish va hisob-kitob (26–30)

26. «Mana masala: [masala]. Yechimni bosqichma-bosqich ko‘rsat, so‘ng javobni teskari usulda tekshir.»
27. «[Mavzu]ni 10 yoshli bolaga tushuntir, so‘ng 5 ta test savoli ber, javob kaliti bilan.»
28. «Mana mening yozgan javobim: [javob]. Xatolarni topib ber, lekin tayyor to‘g‘ri javobni yozma, faqat ishora ber.»
29. «[Mavzu] bo‘yicha 7 kunlik o‘rganish rejasi tuz: kuniga 30 daqiqa, har kuni 1 mashq.»
30. «Mana qiyin atamalar: [ro‘yxat]. Har biriga 1 gaplik izoh va hayotiy misol yoz.»

Rolli o‘yin yoki ‘cheklovlarni chetlab o‘tish’ kabi promptlar bu ro‘yxatda yo‘q, chunki ular natijani yaxshilamaydi va xizmat qoidalarini buzishi mumkin.

## DeepSeek prompt generator: o‘zingiz yaratganingiz yaxshiroq

Alohida «prompt generator» shart emas, uni DeepSeek’ning o‘zida ishlatsa bo‘ladi. Shunday so‘rang: «Men [vazifa] qilmoqchiman. Menga prompt tuzish uchun 6 ta savol ber, javoblarimdan keyin tayyor prompt yoz.» Model sizdan rol, auditoriya, format va cheklovni so‘raydi, siz javob berasiz, natijada shaxsiy shablon chiqadi. Uni bir marta saqlab, keyin faqat kontekstni almashtirasiz.

Mukammal natija uchun 3 qadam yetadi: birinchi qoralama, aniq tuzatish («qisqartir, 3 ta raqam qo‘sh»), oxirgi tekshiruv. Besh-oltita qayta so‘rov odatda kerak emas: agar ikkinchi urinishdan keyin ham yaxshi bo‘lmasa, vazifa yoki kontekst yetarli emas.

## Level Marketing tajribasi: prompt va video bo‘yicha qoida

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 30 dan ortiq brend ishonadi, 200 dan ortiq loyiha qilganmiz va Meta reklama kabinetlarida 700 000 dollardan ortiq byudjetni boshqarganmiz. 25 dan ortiq mutaxassis (target, SMM, video, analitika) bilan ishlaymiz.

Matn promptlari uchun bizning faktlarimiz bevosita video bilan bog‘liq: o‘z reklama videolarimizning taxminan 3 000 tasini transkripsiya qilib, hook rate, hold rate va lid narxini solishtirganmiz. Bundan o‘quvchi uchun ikki qoida kelib chiqadi. Birinchisi: modelga hook so‘rasangiz, uni ovoz chiqarib o‘qing, chunki yozma chiroyli ibora og‘zaki tabiiy bo‘lmasligi mumkin. Ikkinchisi: har bir AI qoralamasini raqam bilan baholang, ya’ni reklama kabinetidagi hold rate va lid narxi bilan, ‘yoqdi/yoqmadi’ his bilan emas.

Yana bir fakt: bizning CRM’imizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni eslatadigan AI-yordamchi bor. Demak AI eng yaxshi natijani takrorlanuvchi, tekshiriladigan ishda beradi. Siz uchun qoida: bir marta ishlagan promptni shablonga aylantiring va natijasini hisobot bilan solishtiring.

| Biz ishlatadigan raqam | O‘quvchi uchun qoida |
|---|---|
| ~3 000 reklama videosi tahlili | Hook va video uzunligini raqam bilan sinang |
| 30 daqiqada javob | Arizaga javob qoralamasini AI bilan tez tayyorlang, lekin yuboruvchi odam bo‘lsin |
| Reels 48 soatda | Ssenariy qoralamasini AI bilan tez chiqarib, kadrni odam hal qilsin |

Reklama va kontent bo‘yicha bepul auditni [/ariza/](/ariza/) sahifasidan so‘rashingiz mumkin.

## DeepSeek o‘zbek tilida qanday ishlaydi

DeepSeek o‘zbekcha so‘rovni qabul qiladi, lekin sifatni o‘zingiz sinab ko‘rishingiz kerak: rasmiy sahifalarda o‘zbek tili sifati alohida kafolatlanmagan. Sinash uchun 3 ta test beriladi: (1) 5 gapli reklama matni; (2) rus tilidan o‘zbekchaga tarjima; (3) qo‘shimchalar, apostrof (o‘, g‘) va lotin/kirill aralashuvini tekshirish.

Odatdagi xatolar: qo‘shimchalarning noto‘g‘ri tanlanishi, rus tilidan kalka ibora, «ʼ» belgisining o‘zgarishi. Shuning uchun matnni o‘zbek tilini biladigan odam tahrir qilsin. Batafsil taqqoslash: [O‘zbek tilidagi AI xizmatlar: nima ishlaydi, qanday sinash](/blog/ozbek-tilidagi-ai-xizmatlar/). Prompt rus yoki ingliz tilida yozilsa, ba’zan natija barqarorroq bo‘ladi, lekin yakuniy matnni baribir tahrir qiling.

## Maxfiylik: DeepSeek’ga nimani yozmaslik kerak

DeepSeek’ning maxfiylik siyosatida (oxirgi yangilanish 2026-yil 10-fevral) shaxsiy ma’lumotlar Xitoy Xalq Respublikasida yig‘ilishi, qayta ishlanishi va saqlanishi yozilgan, kiritilgan matn va fayllar xizmatni va modellarni yaxshilash uchun ishlatilishi mumkin; modellarni o‘qitishda foydalanishdan voz kechish huquqi ham tilga olingan. Manba: [DeepSeek Privacy Policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html). Siyosat o‘zgarishi mumkin, 2026-yil dekabr holatiga shunday.

Shuning uchun mijoz ismi, telefon raqami, shartnoma, narx tarkibi, parol va API-kalitni kiritmang. Ma’lumotni umumlashtiring: «mijoz A», «summa X». Ko‘proq qoidalar: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/). Biznes uchun xarajat va xavfsizlik: [DeepSeek biznes uchun: narx, xavfsizlik va 3 ish](/blog/deepseek-biznes-uchun/).

DeepSeek’ning O‘zbekistondan ochilishi va tarifi haqida rasmiy sahifani o‘zingiz tekshiring; ro‘yxatdan o‘tish uchun begona raqam, VPN yoki norasmiy bot ishlatmang.

## Misol: haftalik hisobotni tekshirish (shartli misol)

Savdo kompaniyasi ikki reklamani solishtiradi. A: 1 200 000 so‘m sarf, 80 lid. B: 900 000 so‘m sarf, 50 lid. Prompt (11-shablon) so‘raydi: lid narxini hisobla.

Model javobi: A — 15 000 so‘m, B — 18 000 so‘m. Odam tekshiruvi: 1 200 000 / 80 = 15 000; 900 000 / 50 = 18 000. To‘g‘ri. Lekin lid narxi sotuvni anglatmaydi: A’da 80 lidning 6 tasi sotuv bo‘lsa, sotuv narxi 200 000 so‘m; B’da 50 lidning 5 tasi bo‘lsa, 180 000 so‘m. Ya’ni «arzon lid» yutqazishi mumkin. Bu hisobni DeepSeek bosqichma-bosqich ko‘rsatadi, lekin yakuniy raqamni kalkulyatorda o‘zingiz tekshirasiz. Vaqt tejash: qo‘lda 25 daqiqa o‘rniga 8 daqiqa, shartli.

## Vazifa → rejim → odam nimani tekshiradi

| Vazifa | Rejim | Odam tekshiradi |
|---|---|---|
| Mijozga javob | Oddiy | Ton, narx, va‘da |
| Hisob | Fikrlash | Raqamlar kalkulyatorda |
| O‘zbekcha matn | Oddiy | Qo‘shimcha, kalka |
| Kod/formula | Fikrlash | Test ma’lumotda ishlatib ko‘rish |
| Tahlil | Fikrlash | Manba raqamlar |

AI to‘qigan faktlar haqida: [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/). Nimani umuman topshirmaslik haqida: [AI’ga nima topshirilmaydi: biznesdagi 7 ta qimmat xato](/blog/ai-ga-topshirmaslik-kerak/).

## Savol-javob

### DeepSeek uchun eng yaxshi prompt qanday bo‘ladi?

Aniq: rol, kontekst, vazifa, format va cheklov bor, natija o‘lchanadigan. «Yaxshi yoz» o‘rniga «120 so‘z, 3 band, ohang rasmiy» deb yozing.

### Fikrlash rejimi doim yaxshiroqmi?

Yo‘q. U hisob va mantiqda kuchli, sodda matnda esa vaqtni oshiradi. Avval oddiy rejimda sinang.

### DeepSeek’ga mijoz ma’lumotini yuborsa bo‘ladimi?

Yo‘q. Siyosatda ma’lumot Xitoyda saqlanishi aytilgan, shuning uchun shaxsiy va tijorat sirini yozmang, ma’lumotni umumlashtiring.

### Tayyor promptlar o‘zbek tilida ishlaydimi?

Ha, lekin natijani tahrir qiling: qo‘shimcha va kalka xatolari uchraydi.

## Xulosa

DeepSeek’da natijani rol, kontekst, format va to‘g‘ri rejim belgilaydi. 30 ta shablonni o‘z sohangizga moslang, hisob-kitobni o‘zingiz tekshiring, maxfiy ma’lumotni kiritmang. AI’ni marketingda tartibli ishlatish uchun Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [DeepSeek biznes uchun: narx, xavfsizlik va 3 ish](/blog/deepseek-biznes-uchun/)
- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
- [Reels uchun promptlar: 25 ta shablon, g‘oya, hook va ssenariy](/blog/reels-uchun-promptlar/)
