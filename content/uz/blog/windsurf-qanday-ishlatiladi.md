---
title: Windsurf qanday ishlatiladi: o‘rnatishdan birinchi natijagacha
description: Windsurf qanday ishlatiladi: Devin Desktop’ni o‘rnatish, agent rejimlari, Tab va Ctrl+I, qoidalar fayli, tayyor so‘rov shabloni va so‘mda hisob misoli.
date: 2026-12-25
slug: windsurf-qanday-ishlatiladi
type: article
tags: windsurf qanday ishlatiladi, Devin Desktop, AI kod muharriri, agent rejimlari, so‘rov shabloni
key: windsurf-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Windsurf’dan foydalanish uchun uni [devin.ai/download](https://devin.ai/download) sahifasidan o‘rnating (dastur endi Devin Desktop deb ataladi), akkaunt bilan kiring, loyiha papkasining nusxasini oching va agentga vazifani oddiy til bilan yozing. Natijani o‘zgarishlar ro‘yxatida tekshirib, qabul qiling yoki rad eting.

Bu mustaqil qo‘llanma, Cognition sahifasi emas. Quyida ish tartibi, rejimlar, tayyor so‘rov shabloni, to‘liq misol va xatolar jadvali bor. Tugma va sozlama nomlari rasmiy hujjatdagidek inglizcha yozilgan, versiyaga qarab ekraningiz farq qilishi mumkin.

## Boshlashdan oldin nima kerak

- Kompyuter: Windows 10 yoki undan yangi, macOS yoki Linux. Telefonda bu muharrir ishlamaydi.
- Devin akkaunti. Bepul ochish mumkin, tariflar va limit haqida alohida maqola: [Windsurf bepulmi](/blog/windsurf-bepul/).
- Loyiha papkasi: sayt fayllari, skript yoki jadvallar. Bo‘sh papkadan ham boshlasa bo‘ladi.
- Nusxa. Asl fayllar ustida emas, ko‘chirilgan papka ustida ishlang.

Mahsulot nima ekani, egasi va narxlar umumiy sharhda: [Windsurf AI nima](/blog/windsurf-ai-biznes-uchun/). [Rasmiy hujjat](https://docs.devin.ai/desktop/getting-started) ogohlantiradi: «Account unavailable» xabari chiqsa, xizmat hududingiz yoki akkauntingiz uchun yopiq bo‘lishi mumkin. O‘zbekiston bo‘yicha alohida tasdiq topmadik, shuning uchun pul to‘lashdan oldin bepul akkaunt bilan kirib ko‘ring. Cheklovni aylanib o‘tish yo‘llarini tavsiya qilmaymiz.

## Windsurf qanday ishlatiladi: 7 qadam

1. **O‘rnating.** Faylni rasmiy sahifadan yuklab, ishga tushiring.
2. **Mavzu va tugmalarni tanlang.** Birinchi oynada VS Code yoki Cursor sozlamalarini import qilish taklif etiladi. Ularni ishlatmagan bo‘lsangiz, o‘tkazib yuboring.
3. **Kiring.** Devin akkaunti bilan kiring yoki ro‘yxatdan o‘ting.
4. **Papkani oching.** Boshlang‘ich sahifada **Open project** tugmasini bosib, nusxa papkani tanlang.
5. **Vazifa yozing.** Markazdagi agent maydoniga nima qilish kerakligini yozib yuboring. Yangi sessiyalarda Devin Local agenti ishlaydi.
6. **So‘rovlarga javob bering.** Agent buyruq ishga tushirmoqchi bo‘lsa, ruxsat so‘raydi. Buyruqni o‘qing, tushunmasangiz, «bu buyruq nima qiladi?» deb so‘rang.
7. **Tekshiring.** O‘zgargan fayllarni ko‘ring, natijani brauzerda yoki jadvalda oching, keyin qabul qiling.

Eski qo‘llanmalarda Cascade degan agent tilga olinadi. [Rasmiy sahifaga](https://docs.devin.ai/desktop/cascade) ko‘ra, u eskirgan: yangi Cascade suhbati ochilmaydi, o‘rnida Devin Local ishlaydi.

## Qaysi rejimni tanlash kerak

Rejim tugmasi matn maydoni ostida. [Hujjatda](https://docs.devin.ai/desktop/devin-local/modes) besh rejim bor.

| Rejim | Nima qiladi | Qachon tanlanadi |
|---|---|---|
| Ask | savolga javob beradi, fayl o‘zgartirmaydi | loyihani tushunish, birinchi kun |
| Plan | o‘qiydi va reja yozadi, siz tasdiqlaysiz | bir nechta faylga tegadigan ish |
| Code | fayllarni o‘zi o‘zgartiradi, buyruqlar uchun ruxsat so‘raydi | kundalik aniq vazifalar (standart rejim) |
| Smart | Code’ga qo‘shimcha, xavfsiz deb topgan amallarni o‘zi bajaradi | tajriba yig‘ilgach; hamma akkauntda chiqmasligi mumkin |
| Bypass Permissions | hamma amalni so‘ramasdan bajaradi | yangi boshlovchiga tavsiya etilmaydi |

Dasturchi bo‘lmagan odam uchun oddiy tartib: avval Ask bilan «bu papkada nima bor» deb so‘rash, keyin Plan bilan reja olish, rejani o‘qib chiqib, Code’da bajarish.

## Tab va Ctrl+I: agentsiz tahrir

Katta vazifa bo‘lmasa, agent chaqirish shart emas.

- **Tab.** Yozayotganingizda dastur davomini taklif qiladi. `Tab` tugmasi qabul qiladi, `Esc` bekor qiladi.
- **Command.** Matn bo‘lagini belgilab, `Ctrl+I` (Mac’da `⌘+I`) bosing va ko‘rsatma yozing, masalan «bu narxlar ro‘yxatini jadvalga aylantir». Taklifni qabul qilasiz yoki rad etasiz.
- **Terminalda** ham `Ctrl+I` oddiy tildagi gapdan buyruq yasaydi. Ishga tushirishdan oldin o‘qing.
- **Sayt ko‘rinishi.** Agentdan «saytni ko‘rsat» deb so‘rasangiz, [Preview](https://docs.devin.ai/desktop/previews) ochiladi; o‘ng pastdagi **Send element** tugmasi bilan elementni tanlab, «shu tugmani kattaroq qil» deyish mumkin.

## Level Marketing tajribasi: vazifani brif kabi yozing

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet. Ishimiz 6 bosqichdan iborat: brif va boshlang‘ich nuqta, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot. AI agent bilan ishlashda ham shu ketma-ketlik yordam beradi, ayniqsa birinchi bosqich. Muharrirni ochishdan oldin uch qatorni yozib qo‘ying: hozir sahifa nima qilyapti, nima o‘zgarishi kerak, natijani nimadan bilasiz. Uchinchi savolga javob bo‘lmasa, agent ham, siz ham ish tugaganini bilmaysiz.

Tekshiruvni pulga bog‘lang. Lead-forma reklamalarimiz bo‘yicha bitta arizaning o‘rtacha narxi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Mebel va interyer | $4,39 |

Bular reklama raqamlari, savdo emas, va saytdagi forma narxi boshqacha chiqishi mumkin. Lekin xulosa oddiy: sahifadagi forma buzilsa, to‘langan bosishlar yo‘qoladi. Shuning uchun agent o‘zgartirgan har bir sahifada formani o‘zingiz to‘ldiring va ariza qabul qiluvchiga yetganini ko‘ring.

Tekshiruvni odamning xotirasiga tashlab qo‘ymaslik ham muhim. O‘z CRM’imizda AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi: ya’ni mashina nazorat qiladi, qarorni esa jamoa qabul qiladi. Kod muharririda ham shunday ajrating. Agent bajaradi, «tayyor» degan xulosani esa siz chiqarasiz. Kimdir natijani tasdiqlamaguncha, o‘zgarish ishlab turgan saytga chiqmaydi. Buni kichik jamoada ham joriy qilsa bo‘ladi: tekshiradigan odamning ismini vazifa yoniga yozib qo‘yish kifoya.

Yana bir odat: optimallashtirishda bir vaqtda bitta narsani o‘zgartiring. Sarlavha, tugma va formani birdan almashtirsangiz, qaysi biri ta’sir qilganini bilmaysiz. Reklama, sahifa va arizalarni birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## So‘rov shabloni: nusxa oling va to‘ldiring

> **Kontekst:** bu papka [nima]ning nusxasi. Asosiy fayl: [fayl nomi].
> **Vazifa:** [bitta aniq o‘zgarish].
> **Tegma:** [o‘zgarmasligi kerak bo‘lgan qismlar].
> **Tayyor deb hisoblanadi:** [tekshiriladigan natija].
> **Oxirida:** o‘zgargan fayllar ro‘yxatini va qanday tekshirishimni oddiy tilda yoz. Noaniq joy bo‘lsa, avval savol ber.

## Marketing vazifalari uchun tayyor so‘rovlar

Quyidagilar boshlash uchun qulay, chunki natijasini ko‘z bilan tekshirish oson:

- **UTM havolalar.** «links.csv faylidagi har bir sahifa uchun utm_source, utm_medium va utm_campaign qo‘shilgan havola yasa, natijani yangi faylga yoz.»
- **Lidlarni tozalash.** «leads.csv nusxasida telefon raqamlarini +998 ko‘rinishiga keltir, takrorlarni alohida faylga chiqar, hech narsani o‘chirma.»
- **Sahifa tezligi.** «Saytdagi katta rasmlarni top va ro‘yxat qil. Hozircha hech narsani o‘zgartirma.»
- **Tushuntirish.** «Forma yuborilgandan keyin ma’lumot qayerga ketadi? Fayl va qator raqamini ko‘rsatib, oddiy tilda ayt.»

Oxirgi so‘rovni Ask rejimida bering: saytni boshqa odam yasagan bo‘lsa, undan qanday ishlashini shu yo‘l bilan bilib olasiz. Haqiqiy mijoz raqamlari bor faylni yuklashdan oldin quyidagi maxfiylik bo‘limini o‘qing, sinov uchun o‘ylab topilgan raqamlar kifoya.

## To‘liq misol: saytdagi forma

Shartli misol. O‘quv markazining bir sahifali sayti bor, formada faqat ism maydoni bor, telefon yo‘q.

**So‘rov:** «Bu papka o‘quv markazi saytining nusxasi. index.html dagi formaga majburiy “Telefon raqami” maydonini qo‘sh, namuna +998 ko‘rinishida bo‘lsin. Dizayn va matnlarga tegma. Tayyor deb: raqamsiz yuborib bo‘lmaydi va telefonda maydon ekrandan chiqmaydi.»

**Tekshiruv ro‘yxati:**

1. Raqamsiz «Yuborish»ni bosing: xato chiqishi kerak.
2. Harf yozib ko‘ring: qabul qilinmasligi kerak.
3. Brauzer oynasini toraytiring yoki telefonda oching.
4. Sinov arizasi yuboring va u qayerga tushishini tekshiring: pochta, jadval yoki CRM.

To‘rtinchi band muhim: maydon ekranda paydo bo‘lgani uni serverga yuborilyapti degani emas. Forma tashqi xizmatga ulangan bo‘lsa, o‘sha xizmatda ham ustun qo‘shish kerak bo‘lishi mumkin.

## Loyiha qoidalari: AGENTS.md

Har safar bir xil gapni takrorlamaslik uchun loyiha ildizida `AGENTS.md` nomli oddiy matn fayli oching. [Hujjatga ko‘ra](https://docs.devin.ai/desktop/devin-local/customizations) u har sessiya boshida o‘qiladi.

> Matnlar o‘zbek tilida, lotin yozuvida.
> Ranglar va logotipga tegma.
> Telefon namunasi +998 bilan.
> Fayl o‘chirishdan oldin so‘ra.

Qisqa yozing: qoidalar har so‘rovga qo‘shiladi va kvotani sarflaydi. Eski `.windsurfrules` fayli ham o‘qiladi.

## Maxfiy fayllar va ruxsatlar

`.env` kabi parol saqlanadigan fayllar va mijozlar bazasini loyiha papkasiga qo‘ymang. [`.devinignore`](https://docs.devin.ai/desktop/context-awareness/devin-ignore) faylni indeksdan chiqaradi, lekin agentning o‘qishini to‘smaydi. To‘sish uchun hujjat faylni `.gitignore` ga qo‘shib, Devin Local sozlamalarida **Gitignore access** ni o‘chirishni ko‘rsatadi. Eng ishonchli yo‘l: maxfiy narsa papkada umuman bo‘lmasin. Batafsil: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Oyiga qancha foyda: so‘mda hisob

Shartli misol, raqamlar o‘rniga o‘zingiznikini qo‘ying. Kurs: 1 dollar ≈ 12 065 so‘m ([Markaziy bank](https://cbu.uz/uz/arkhiv-kursov-valyut/), 24.12.2026).

| Band | Hisob | Summa |
|---|---|---|
| Frilanserga 5 ta mayda tuzatish | 5 × 150 000 | 750 000 so‘m |
| Pro tarif | $20 × 12 065 | 241 300 so‘m |
| O‘zingizning vaqtingiz | 5 × 0,5 soat × 60 000 | 150 000 so‘m |
| Farq | 750 000 − 241 300 − 150 000 | 358 700 so‘m |

Oyiga tuzatish bitta-ikkita bo‘lsa, pullik tarif o‘zini oqlamaydi: bepul tarifni sinang. Birinchi oyda o‘rganishga ketadigan vaqtni ham hisobga oling.

## Ko‘p uchraydigan xatolar

| Xato | Natija | To‘g‘ri yo‘l |
|---|---|---|
| «Saytni yaxshila» deb yozish | agent hamma narsani o‘zgartiradi | bitta aniq vazifa va «tegma» ro‘yxati |
| Asl papkada ishlash | qaytarish qiyin | nusxa yoki Git |
| Ruxsatlarni o‘qimay tasdiqlash | keraksiz o‘chirish yoki o‘rnatish | har buyruqni o‘qish |
| Bitta suhbatni haftalab cho‘zish | kvota tez tugaydi | yangi vazifa uchun yangi sessiya |
| Parolni chatga yozish | sir tashqariga chiqadi | parolni hech qayerga yozmang |

## Agent noto‘g‘ri qilsa, nima qilish kerak

- **Darrov to‘xtating.** Ketma-ket «yana tuzat» deyish xatoni chalkashtiradi.
- **O‘zgarishni rad eting** yoki nusxa papkani qaytadan ko‘chiring. Aynan shuning uchun asl fayllarga tegmaymiz.
- **Xatoni aniq yozing:** «tugmani bosdim, hech narsa bo‘lmadi», brauzerdagi xato matni yoki skrinshot bilan.
- **Sababini so‘rang**, keyin tuzatishni buyuring: avval Plan rejimida.
- **Uchinchi urinishda ham chiqmasa,** yangi sessiya oching va vazifani kichikroq bo‘laklarga bo‘ling yoki dasturchini chaqiring.

Ishning tarixini saqlash uchun Git’dan foydalanish eng ishonchli yo‘l. Bilmasangiz, hech bo‘lmasa har katta o‘zgarishdan oldin papkani sana bilan nusxalab qo‘ying, masalan `sayt-24-12`.

## Qayerda to‘xtash kerak

To‘lov qabul qilish, mijozlar shaxsiy ma’lumoti, kirish tizimi va ishlab turgan serverdagi o‘zgarishlar dasturchi tekshiruvisiz chiqmasin. Agent ishonch bilan noto‘g‘ri javob berishi mumkin. Boshqa vositalarni solishtirmoqchi bo‘lsangiz, [Vibe coding biznes uchun](/blog/vibe-coding-biznes/) maqolasidan boshlang.

## Savol-javob

### Windsurf’dan bepul foydalansa bo‘ladimi?

Ha, Free tarif bor, agent kvotasi kichik va modellar ro‘yxati cheklangan. Kvota kunlik va haftalik yangilanadi ([qoida](https://docs.devin.ai/desktop/accounts/quota)).

### Windsurf Rossiyada ishlaydimi, u yerdan qanday ishlatiladi?

Rasmiy hujjat xizmat ayrim hududlarda cheklanganini aytadi, mamlakatlar ro‘yxatini biz tasdiqlay olmadik. Akkaunt ochilmasa, rasmiy yordamga yozing yoki muqobil vosita tanlang.

### O‘zbek tilida vazifa yozsa bo‘ladimi?

Odatda yirik modellar o‘zbekcha so‘rovni tushunadi, lekin buni o‘z vazifangizda sinab ko‘ring. Muhim o‘zgarishda ko‘rsatmani inglizcha yoki ruscha ham takrorlash mumkin.

### Dasturlashni bilmasam ham bo‘ladimi?

Matn, tugma va oddiy skript darajasida ha. Murakkab tizim uchun yo‘q: kodni tushunadigan odam ko‘rib chiqishi kerak.

## Xulosa

Ish tartibi qisqa: nusxa, aniq vazifa, reja, tekshiruv. Bitta kichik o‘zgarishdan boshlang va natijani o‘z qo‘lingiz bilan sinang. Saytingiz arizani to‘g‘ri yetkazyaptimi, buni Level Marketing bilan [bepul auditda](/ariza/) ko‘rib chiqing.

## Shu mavzuda yana

- [Windsurf bepulmi: Free tarif, limitlar va yuklab olish](/blog/windsurf-bepul/)
- [Windsurf AI nima: Devin Desktop, narxi va xavflari (2026)](/blog/windsurf-ai-biznes-uchun/)
- [Vibe coding biznes uchun: AI bilan dasturchisiz vosita yasash](/blog/vibe-coding-biznes/)
