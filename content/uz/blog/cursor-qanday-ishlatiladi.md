---
title: Cursor qanday ishlatiladi: o‘rnatishdan tayyor sahifagacha
description: Cursor (endi Grok Build) qanday ishlatiladi: papka ochish, Ask, Plan va Agent rejimlari, tayyor topshiriq shabloni va narx kalkulyatori misolida to‘liq yo‘l.
date: 2026-12-24
slug: cursor-qanday-ishlatiladi
type: article
tags: Cursor, Grok Build, AI kod muharriri, qo‘llanma, vibe coding
key: cursor-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Cursor’dan foydalanish besh qadam: dasturni o‘rnatasiz, akkauntga kirasiz, loyiha papkasini ochasiz, Cmd+I yoki Ctrl+I bilan Agent’ga vazifani oddiy tilda yozasiz va o‘zgarishlarni tekshirib qabul qilasiz. 2026-yil 30-noyabrdan dastur **Grok Build** deb ataladi ([rasmiy e’lon](https://grok.com/news/cursor-is-now-grok-build)).

Quyida shu yo‘lni bitta real vazifada ko‘rsatamiz: mebel do‘koni uchun oshxona narxini hisoblaydigan sahifa. Yo‘l davomida rejimlar, tayyor topshiriq shabloni, tekshiruv ro‘yxati va sarf hisobi bor. Bu mustaqil qo‘llanma, dastur egasining sahifasi emas. Yangi Agents Window ochiq beta holatida tarqatilmoqda, shuning uchun sizning ekraningiz biroz boshqacha ko‘rinishi mumkin.

## Boshlashdan oldin nima kerak

- **Kompyuter.** [Rasmiy boshlash qo‘llanmasiga](https://docs.grok.com/build/agents-window/get-started/quickstart) ko‘ra: macOS 12 va yangiroq, Windows 10 va yangiroq yoki Linux.
- **Akkaunt.** Ilova birinchi ochilganda kirishni so‘raydi. Tafsilot: [Cursor kirish](/blog/cursor-kirish/).
- **Papka.** Har bir loyiha uchun alohida bo‘sh papka oching. Ish stoli yoki «Yuklanmalar»ni to‘liq ochmang: agent u yerdagi fayllarni o‘qiy oladi.
- **Aniq vazifa.** «Sayt qil» emas, «mijoz uzunlikni yozsa, taxminiy narx chiqsin».

## Cursor qanday o‘rnatiladi

1. [cursor.com/download](https://cursor.com/download) sahifasidan tizimingizga mos faylni yuklang.
2. Mac’da ilovani Applications papkasiga torting, Windows’da o‘rnatuvchini ishga tushiring.
3. Ilovani ochib, akkauntingiz bilan kiring.
4. VS Code ishlatgan bo‘lsangiz, Settings → General → Account ichidagi **VS Code Import** orqali sozlamalarni ko‘chirishingiz mumkin ([rasmiy izoh](https://docs.grok.com/build/agents-window/help/getting-started/migrate-vscode)).

Fayllar va soxta o‘rnatuvchilar haqida: [Cursor yuklab olish](/blog/cursor-yuklab-olish/). Terminalda ishlashni afzal ko‘rsangiz, alohida Grok Build TUI (`grok` buyrug‘i) ham bor, bu maqola esa oynali ilova haqida.

## Birinchi loyiha: papka ochish va Agent

[Birinchi loyiha yo‘riqnomasi](https://docs.grok.com/build/agents-window/help/getting-started/first-project) bo‘yicha tartib shunday:

1. **File → Open Folder** orqali papkani tanlang.
2. **Cmd+I** (Windows’da **Ctrl+I**) bilan Agent panelini oching.
3. Vazifani yozib, Enter bosing.
4. Agent fayllarni o‘qiydi, yozadi, kerak bo‘lsa terminal buyrug‘ini ishga tushiradi.
5. O‘zgarishlarni diff oynasida ko‘rib chiqing va yoqmaganini rad eting.

Muhim tafsilot: agentning o‘zgarishlari ishlash davomida qo‘llanib boradi. Ya’ni «tasdiqlamagunimcha hech narsa o‘zgarmaydi» deb o‘ylamang, tekshirish sizning zimmangizda.

## Uch rejim: qachon Ask, Plan yoki Agent

Chat maydonida **Shift+Tab** bosib rejimni almashtirasiz.

| Vaziyat | Rejim | Nima bo‘ladi | Misol so‘rov |
|---|---|---|---|
| Kodni tushunmoqchisiz | Ask | faqat o‘qiydi, o‘zgartirmaydi | «Ariza qayerga yuboriladi?» |
| Vazifa katta yoki noaniq | Plan | avval reja, keyin kod | «Kalkulyator va ariza formasi kerak» |
| Vazifa aniq va kichik | Agent | darhol bajaradi | «Tugma matnini almashtir» |

[Plan rejimida](https://docs.grok.com/build/agents-window/help/ai-features/plan-mode) agent savol berishi va reja yozishi mumkin. Rejani o‘qing, tahrirlang, keyin **Build** tugmasini bosing. Dasturchi bo‘lmagan odam uchun bu eng xavfsiz yo‘l: xatoni kodda emas, oddiy matndagi rejada topish oson.

## Topshiriq shabloni (nusxa oling)

```text
Maqsad: kim uchun va nima uchun kerak.
Sahifada nima bo‘ladi: maydonlar, tugmalar, matnlar.
Hisob qoidasi: formula va bitta tekshirilgan misol.
Cheklov: nimaga tegilmasin, qaysi kutubxona ishlatilmasin.
Tayyor deb hisoblaymiz: men qanday tekshiraman.
Avval reja ko‘rsat, tasdiqlamagunimcha kod yozma.
```

### To‘ldirilgan misol: oshxona narxi kalkulyatori

Narxlar shartli misol, o‘z preyskurantingizni qo‘ying.

```text
Maqsad: Toshkentdagi mebel do‘koni mijozi oshxona narxini taxminan bilib, ariza qoldirsin.
Sahifada: uzunlik (metr), material (LDSP / MDF), ism, telefon, «Narxni hisoblash» tugmasi.
Hisob: uzunlik × 1 metr narxi. LDSP 2 500 000 so‘m, MDF 3 400 000 so‘m.
Misol: 3,2 m LDSP = 8 000 000 so‘m.
Cheklov: bitta HTML fayl, telefonda qulay, tashqi kutubxonasiz.
Tayyor: 3,2 va LDSP kiritsam 8 000 000 chiqadi; bo‘sh telefon bilan yuborib bo‘lmaydi.
Avval reja ko‘rsat.
```

E’tibor bering: hisob misoli bilan berilgan. Agent formulani noto‘g‘ri tushunsa, siz buni darhol sezasiz. MDF uchun ham tekshiring: 3,2 × 3 400 000 = 10 880 000 so‘m.

## Natijani qanday tekshirish

1. Faylni brauzerda oching va shablondagi misolni kiriting.
2. Chegara holatlarini sinang: 0, manfiy son, vergul bilan «3,2», juda katta son.
3. Telefondan oching: tugma ekranga sig‘adimi.
4. Formani to‘ldirib yuboring va ariza **qayerga borganini** ko‘ring. Oddiy HTML fayl o‘zi hech qayerga yubormaydi: CRM, jadval yoki bot bilan ulash alohida vazifa.
5. Agentdan so‘rang: «Bu kodda parol yoki token ochiq yozilganmi? Foydalanuvchi ma’lumoti qayerda saqlanadi?»

Natija buzilsa, ikki yo‘l bor. Avvalgi xabar ustidagi **Restore Checkpoint** fayllarni o‘sha holatga qaytaradi ([Agent yo‘riqnomasi](https://docs.grok.com/build/agents-window/help/ai-features/agent)). Muhim loyihada esa git’dan foydalaning: har ishlaydigan holatni saqlab qo‘ying.

## Level Marketing tajribasi: kalkulyator emas, ariza muhim

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz va 200 dan ortiq loyiha qilganmiz. O‘z CRM’imizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan AI yordamchi bor, shuning uchun AI vositasiga munosabatimiz amaliy: u jarayonning bir bo‘lagi, jarayonning o‘zi emas.

Yuqoridagi misolga aynan mos raqam bor. Meta reklama kabinetlarimizda mebel va interyer yo‘nalishi bo‘yicha lid-forma orqali bitta ariza o‘rtacha $4,39 turgan. Markaziy bankning 24-dekabr kursida bu taxminan 53 000 so‘m. Demak, yangi sahifadagi forma xato ishlab, 10 ta arizani yo‘qotsa, qariyb 530 000 so‘mlik reklama behuda ketadi. Bu reklama ko‘rsatkichi, sotuv emas, lekin tekshiruvga yarim soat ajratishga yetarli sabab.

Amaliy maslahatimiz:

- reklamani yangi sahifaga ulashdan oldin o‘zingiz kamida ikki telefondan sinov arizasi yuboring;
- arizaga 30 daqiqa ichida javob beradigan odamni oldindan belgilang;
- kalkulyator narxini «taxminiy» deb yozing, yakuniy narx o‘lchovdan keyin aytiladi;
- forma to‘ldirganlar ulushini kuzating, buni [konversiya](/blog/konversiya-nima/) deyiladi.

Ishimiz olti bosqichda ketadi: brief va boshlang‘ich nuqta, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Shu tartib kichik sahifa uchun ham foydali: avval hozir oyiga nechta ariza kelayotganini yozib qo‘ying, keyin kalkulyatorni ulang. Aks holda bir oydan so‘ng u yordam berdimi yo‘qmi, ayta olmaysiz.

Sahifa tayyor, lekin arizalar kam bo‘lsa, muammo kodda emas, taklif yoki reklamada bo‘lishi mumkin. [Bepul auditga yoziling](/ariza/), yo‘lni birga ko‘rib chiqamiz.

## Qoidalar fayli: bir xil gapni takrorlamaslik

Agent har safar unutmasligi kerak bo‘lgan narsalarni loyiha ildizidagi `AGENTS.md` fayliga oddiy matn bilan yozing, u avtomatik o‘qiladi ([qoidalar haqida](https://docs.grok.com/build/agents-window/help/customization/rules)). Masalan:

```text
- Sahifa matni o‘zbek lotin yozuvida.
- Narxlar so‘mda, mingliklar bo‘sh joy bilan.
- Telefon maydoni +998 bilan.
- Yangi kutubxona qo‘shishdan oldin so‘ra.
```

Kerakli faylni ko‘rsatish uchun chatda `@` belgisini yozib, fayl yoki papkani tanlang. Qaysi fayl kerakligini bilmasangiz, hech narsa biriktirmang: agent o‘zi qidiradi.

## Xavfsizlik: uch sozlama

- **Privacy Mode.** Cmd+Shift+J (Ctrl+Shift+J) → General → Privacy Mode. Yoqilganda kodingiz model o‘qitishda ishlatilmaydi, lekin so‘rov va kod parchalari baribir model provayderlariga yuboriladi ([maxfiylik yordami](https://docs.grok.com/build/agents-window/help/security-and-privacy/privacy)).
- **Buyruqlar ruxsati.** Settings → Agents → Approvals & Execution bo‘limida **Auto-review** yangi boshlovchiga mos. **Run Everything** barcha buyruqlarni so‘ramasdan bajaradi, uni yoqmang ([rejimlar](https://docs.grok.com/build/agents-window/agent/security/run-modes)).
- **Maxfiy fayllar.** `.env` fayllari standart holatda agentdan yopiq, boshqa maxfiy papkalarni `.cursorignore` ga yozing. Lekin terminal buyruqlari bu cheklovdan tashqarida ishlashi mumkin ([izoh](https://docs.grok.com/build/agents-window/help/customization/ignore-files)).

Mijozlar bazasini sinov uchun loyiha papkasiga tashlamang, o‘ylab topilgan ism va raqamlar yetadi.

## Limitni qayerdan ko‘rish va qancha turadi

Yangi tariflarda sarf [grok.com/dashboard/usage](https://grok.com/dashboard/usage) sahifasida ko‘rinadi: haftalik havza qancha ishlatilgani va qachon yangilanishi. Pullik tariflarda bu havza Grok ilovalari bilan umumiy. Eski tarifdagilar Billing bo‘limidan qaraydi ([limitlar](https://docs.grok.com/build/agents-window/help/models-and-usage/usage-limits)).

2026-yil dekabrda Free tarif $0 va cheklangan, Plus oyiga $8, Premium $30 (soliqsiz, [narxlar](https://grok.com/pricing)). 24-dekabr kursida ($1 = 12 064,88 so‘m, [cbu.uz](https://cbu.uz/uz/arkhiv-kursov-valyut/)) Plus taxminan 96 500 so‘m, Premium 362 000 so‘m. Barcha tariflar va bekor qilish: [Cursor narxi](/blog/cursor-narxi/). Avval [bepul tarifda](/blog/cursor-bepul/) bitta vazifani oxirigacha olib boring.

Limitni tejash uchun: bitta suhbatda bitta vazifa, mavzu o‘zgarsa yangi chat, xato matnini to‘liq ko‘chirib berish.

## Ko‘p uchraydigan xatolar

| Xato | Oqibat | To‘g‘risi |
|---|---|---|
| Bir so‘rovda butun loyiha | nima buzilgani bilinmaydi | kichik bosqichlar |
| Rejani o‘qimay Build bosish | keraksiz fayllar, ortiqcha sarf | rejani tahrirlang |
| Natijani ko‘rmay keyingi vazifa | xato ustiga xato | har qadamda brauzerda sinash |
| «Ishlamayapti» deb yozish | agent taxmin qiladi | qadam, kutilgan va chiqqan natija |
| Tokenni chatga yozish | sir tashqariga chiqadi | `.env` va dasturchi yordami |

## Qayerda dasturchi shart

Bitta sahifa, kalkulyator, hisobot skripti — o‘zingiz sinab ko‘rishingiz mumkin. To‘lov qabul qilish, mijozlar shaxsiy ma’lumotini saqlash, ichki tizimga ulanish bo‘lsa, ishga tushirishdan oldin dasturchi tekshirsin. Vositaning imkoni va xavflari kengroq: [Cursor AI nima](/blog/cursor-ai-biznes-uchun/). Muqobil yo‘l: [Claude Code nima](/blog/claude-code-biznes-uchun/).

## Savol-javob

### Cursor’ni o‘zbek tilida ishlatsa bo‘ladimi?

Vazifani o‘zbekcha yozib sinab ko‘rishingiz mumkin, o‘zbek tili sifati haqida rasmiy kafolat topmadik. Menyu tilini almashtirish: [Cursor tilini o‘zgartirish](/blog/cursor-tilini-ozgartirish/).

### Cursor hududni qanday aniqlaydi?

Rasmiy sahifada aniqlash usuli tushuntirilmagan. Faqat ayrim model provayderlarida hududiy cheklov borligi va bunday modellar ro‘yxatda ko‘rinmasligi yozilgan ([hududlar](https://docs.grok.com/build/agents-window/help/security-and-privacy/regions)). Cheklovni aylanib o‘tishni maslahat bermaymiz.

### Cursor limitini qanday ko‘raman?

grok.com/dashboard/usage sahifasida yoki muharrir sozlamalarida qolgan miqdor ko‘rsatiladi.

### Dastur ochilmasa nima qilish kerak?

Sabablar va qadamlar [Cursor ishlamayapti](/blog/cursor-ishlamayapti/) maqolasida.

## Xulosa

Birinchi kuni katta loyiha boshlamang: bo‘sh papka, Plan rejimi, shablonli topshiriq va brauzerda tekshirish yetarli. Sahifa reklamaga ulanadigan bo‘lsa, arizalar yo‘lini [bepul auditda](/ariza/) birga ko‘ramiz.

## Shu mavzuda yana

- [Cursor yuklab olish: endi u Grok Build, rasmiy havola](/blog/cursor-yuklab-olish/)
- [Cursor narxi: tariflar, so‘mda hisob va obunani bekor qilish](/blog/cursor-narxi/)
- [Cursor bepulmi: Free tarif nima beradi va qayerda tugaydi](/blog/cursor-bepul/)
