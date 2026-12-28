---
title: Moliya uchun promptlar: 20 ta tayyor shablon va tekshiruv
description: Moliya uchun promptlar: pul oqimi, foyda, zararsizlik, kredit va shaxsiy byudjet uchun 20 ta nusxa ko‘chiriladigan prompt va qo‘lda tekshirish tartibi.
date: 2026-12-11
slug: moliya-uchun-promptlar
type: article
tags: moliya uchun promptlar, shaxsiy moliya, pul oqimi, zararsizlik nuqtasi, byudjet
key: moliya-uchun-promptlar
rubric: biznes
---

Moliya uchun promptlar — bu ChatGPT, Gemini yoki Claude’ga raqamlar jadvalini berib, tahlil, hisob-kitob va xulosa so‘rash uchun tayyor ko‘rsatmalar. AI tahlilni tezlashtiradi, lekin moliyaviy maslahatchi emas: har bir raqamni kalkulyator yoki Excel’da qayta hisoblash shart. Quyida 20 ta prompt va ularning har biri uchun tekshiruv bor.

## Moliya uchun promptlar qanday yoziladi

Moliya promptida uchta narsa bo‘lishi kerak: raqamlar, davr va savol. «Mening moliyam qanday?» deb yozsangiz, AI umumiy gap aytadi. «Mana 3 oylik tushum va xarajat, qaysi moddalar tushumdan tez o‘syapti?» desangiz, aniq javob oladi. Prompt tuzilishi haqida umumiy qoidalar [Prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/) maqolasida bor; bu yerda faqat moliyaga xos qismi.

Ishlaydigan tuzilma:

- **Rol:** «Sen kichik biznes uchun moliyaviy tahlilchisan».
- **Ma’lumot:** jadvalni matn yoki CSV ko‘rinishida joylashtiring, ustun nomlarini yozing.
- **Birlik:** hamma summa so‘mda, mingga yaxlitlanmagan.
- **Cheklov:** «Hisob-kitobni bosqichma-bosqich ko‘rsat, taxmin qilma, ma’lumot yetmasa so‘ra».
- **Format:** jadval va 3 qatorli xulosa.

Eng muhim qator — «bosqichma-bosqich ko‘rsat». Shunda formulani ko‘rasiz va xatoni topasiz. Chunki til modellari matn yozishda kuchli, arifmetikada esa ba’zan adashadi. Shu sababli har bir prompt ostida «Tekshiruv» qatori berilgan.

## Qaysi vazifada qaysi vosita ishlaydi

| Vazifa | Vosita turi | Odam nimani tekshiradi |
|---|---|---|
| Xarajatlarni guruhlash | Chat yordamchi | Har bir guruhga tushgan summalar yig‘indisi umumiy summaga teng |
| Zararsizlik nuqtasi | Chat + Excel | Formulani o‘zingiz qayta hisoblang |
| Pul oqimi jadvali | Chat + jadval muharriri | Qoldiq har oyda oldingi oyning yakuni bilan mos |
| Kredit taqqoslash | Chat + kredit kalkulyatori | Bankning rasmiy grafigi bilan solishtiring |
| Hisobotga izoh | Chat yordamchi | Har bir foiz va o‘sish ko‘rsatkichi |
| Hujjat/chek o‘qish | Matn aniqlash (OCR) | Summa va sana qo‘lda |

## Pul oqimi uchun promptlar (1–4)

Tadbirkorlar uchun eng foydali yo‘nalish — pul oqimi. Foyda va hisobdagi pul bir narsa emasligi haqida [Pul oqimi hisoboti](/blog/pul-oqimi-hisoboti/) maqolasida yozganmiz; quyidagi promptlar shu mantiqda ishlaydi.

**1-prompt. Oylik pul oqimi jadvali.**

> Sen kichik biznes uchun moliyaviy tahlilchisan. Mana [oy] oyi tushumlari va xarajatlari (so‘mda): [jadval]. Boshlang‘ich qoldiq: [summa]. Pul oqimi jadvalini tuz: kirim, chiqim, sof oqim, oy oxiridagi qoldiq. Hisobni bosqichma-bosqich ko‘rsat.

Tekshiruv: kirim va chiqim yig‘indisini o‘zingiz qo‘shing; oy oxiri qoldig‘i bank hisobi va kassa bilan mos kelsin.

**2-prompt. Pul uzilishi bashorati.**

> Mana so‘nggi [3] oy pul oqimi: [jadval]. Keyingi 8 haftaga haftalik taxminiy qoldiqni hisobla. Qaysi haftada qoldiq [minimal summa] dan pastga tushadi? Taxminlaringni alohida yoz.

Tekshiruv: bu bashorat, va’da emas. Taxminlarni (tushum o‘zgarmaydi, to‘lov muddatlari bir xil) o‘z kalendaringiz bilan solishtiring.

**3-prompt. Qarzdorlik tahlili.**

> Mana mijozlar qarzi ro‘yxati: [mijoz, summa, to‘lov muddati]. Muddati o‘tganlarni 0–15, 16–30, 30+ kun bo‘yicha guruhla va har guruh yig‘indisini ayt. Eng xavfli 3 qarzni belgila.

Tekshiruv: guruhlar yig‘indisi umumiy qarzga teng bo‘lishi kerak.

**4-prompt. Eslatma matni.**

> Mijoz [ism] [summa] so‘m to‘lovni [kun] kundan beri kechiktirmoqda. Qisqa Telegram eslatmasi yoz, 3 ta ohangda: yumshoq, aniq, qat’iy. Hech qanday tahdid yo‘q.

Tekshiruv: xabarni yuborishdan oldin summa va muddatni o‘zingiz yozing.

## Foyda va xarajat promptlari (5–8)

**5-prompt. Xarajat auditi.**

> Mana oylik xarajatlar ro‘yxati: [modda, summa]. Ularni doimiy va o‘zgaruvchan guruhlarga ajrat. Tushumdagi ulushi eng katta 5 ta moddani ko‘rsat. Qaysilarini qisqartirish mumkinligini taxmin sifatida yoz, qaror qilma.

Tekshiruv: har bir «qisqartirish mumkin» moddaning shartnomasi yoki egasi bilan gaplashing.

**6-prompt. Foyda va zarar hisobotiga izoh.**

> Mana ikki oy hisoboti: [jadval]. O‘zgarishlarni izohla: tushum, tannarx, yalpi foyda, xarajatlar, sof foyda. Har bir o‘zgarish foizda. 5 qatordan oshmasin. Sabab bilmasang, «sabab ma’lum emas» deb yoz.

Tekshiruv: foizlarni qayta hisoblang. Sababni AI emas, siz bilasiz. Hisobot tuzilishi — [Foyda va zarar hisoboti](/blog/foyda-va-zarar-hisoboti/) maqolasida.

**7-prompt. Marja hisobi.**

> Mahsulotlar: [nomi, sotish narxi, tannarx]. Har biri uchun marja so‘mda va foizda. Marjasi 30% dan past mahsulotlarni ko‘rsat.

Tekshiruv: tannarxga yetkazish, qadoq va to‘lov komissiyasi kirganmi, shuni o‘zingiz qo‘shing.

**8-prompt. Xarajat toifalash.**

> Mana bank ko‘chirmasidan xarajatlar matni: [matn]. Har bir qatorni toifaga qo‘y: ijara, maosh, reklama, soliq, tovar, boshqa. Aniq bo‘lmagan qatorlarni «?» bilan belgila.

Tekshiruv: «?» qatorlarini qo‘lda bajaring; bank ko‘chirmasini yuklashdan oldin hisob raqami va tashkilot ma’lumotlarini o‘chiring.

## Narx va zararsizlik promptlari (9–12)

**9-prompt. Zararsizlik nuqtasi.**

> Oylik doimiy xarajat: [summa] so‘m. O‘rtacha chek: [summa]. O‘zgaruvchan xarajat ulushi: [%]. Zararsizlik nuqtasini formulasi bilan hisobla: oyda nechta chek va kuniga nechta.

Tekshiruv: formula — doimiy xarajat ÷ (o‘rtacha chek − o‘zgaruvchan xarajat). Hisob quyida misolda.

**10-prompt. Narx stsenariylari.**

> Hozirgi narx [summa], oyiga [soni] ta sotuv, tannarx [summa]. Narx 5%, 10% va 15% oshsa va sotuv 3%, 8%, 15% kamaysa, yalpi foyda qanday o‘zgaradi? Jadval ber.

Tekshiruv: sotuv pasayishi taxmin, haqiqatni faqat kichik test ko‘rsatadi: [Narx testi](/blog/narx-testi/).

**11-prompt. Xizmat narxi.**

> Xizmat: [nomi]. Mutaxassis vaqti [soat], soatiga [summa] so‘m, materiallar [summa], ijara ulushi [summa], maqsadli marja [%]. Minimal narxni hisobla va hisob yo‘lini ko‘rsat.

Tekshiruv: raqobatchilar narxini AI’ga «top» deb topshirmang, bozordan o‘zingiz qarang; metodlar — [Narx belgilash](/blog/narx-belgilash/) maqolasida.

**12-prompt. Chegirmaning narxi.**

> Marja [%]. [X]% chegirma bersam, foydani avvalgi darajada ushlab turish uchun sotuv necha foiz oshishi kerak? Formulani va hisobni ko‘rsat.

Tekshiruv: natija marjaga juda sezgir; marja noto‘g‘ri bo‘lsa, javob ham noto‘g‘ri.

## Kredit va qarz promptlari (13–15)

**13-prompt. Ikki taklifni solishtirish.**

> Taklif A: [summa] so‘m, [yillik %], [muddat] oy, annuitet. Taklif B: [summa], [%], [muddat], komissiya [%]. Oylik to‘lov, jami to‘lov va ortiqcha to‘lovni ikkala taklif uchun hisobla. Effektiv narxni solishtir.

Tekshiruv: bank grafigi bilan solishtiring; shartnomada yashirin to‘lovlar bo‘lishi mumkin.

**14-prompt. Qarzni yopish tartibi.**

> Qarzlarim: [nomi, qoldiq, foiz, minimal to‘lov]. Oyiga qo‘shimcha [summa] so‘m bor. Ikki usulni solishtir: avval eng yuqori foizli, avval eng kichik qoldiqli. Qaysi biri qancha foiz to‘lovini tejaydi?

Tekshiruv: qarz shartnomasida muddatidan oldin yopish jarimasi bor-yo‘qligini bankdan so‘rang.

**15-prompt. Banka uchun savollar.**

> Men [maqsad] uchun [summa] kredit olmoqchiman. Bankka berish kerak bo‘lgan savollar ro‘yxatini tuz: effektiv stavka, komissiyalar, sug‘urta, muddatidan oldin yopish.

Tekshiruv: javoblarni bankdan yozma oling.

## Byudjet va shaxsiy moliya promptlari (16–18)

**16-prompt. Oylik byudjet.**

> Daromadim [summa] so‘m. Majburiy xarajatlar: [ro‘yxat]. Qolganini 50/30/20 qoidasi bo‘yicha taqsimla va mening oilam holatiga moslab 2 ta variant ber. Bu rasmiy maslahat emasligini eslat.

Tekshiruv: 50/30/20 umumiy qoida, sizning oilangiz uchun moslang.

**17-prompt. Favqulodda zaxira.**

> Oylik majburiy xarajatim [summa]. 3 va 6 oylik zaxira qancha? Oyiga [summa] qo‘ysam, necha oyda yig‘iladi?

Tekshiruv: oddiy bo‘lish hisobi; kalkulyatorda tekshiring.

**18-prompt. Moliyaviy savodxonlik mashqi.**

> Menga [mavzu: foiz, inflyatsiya, depozit] haqida 12 yoshli bolaga tushuntirgandek tushuntir, so‘ng 5 ta test savol ber va javoblarimni tekshir.

Tekshiruv: depozit foizi va soliq qoidalari tez o‘zgaradi; bank yoki soliq.uz saytidan joriy shartlarni tekshiring.

## Level Marketing tajribasi: raqamlar bilan ishlash

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz. Jamoamizda 25 dan ortiq mutaxassis (targetolog, SMM, video, analitik) bor, 30 dan ortiq brend bizga ishonadi, 200 dan ortiq loyiha bilan ishlaganmiz va Meta reklama kabinetlarida 700 000 dollardan ortiq byudjetni boshqarganmiz. Moliya mavzusida amaliy qoidamiz oddiy: raqam yo‘q joyda qaror ham yo‘q.

Biz har oy hisobotni mijozga uning ofisida yuzma-yuz taqdim etamiz, ishimiz 6 qadamdan iborat: brif va «A nuqta», strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va «B nuqta». Reklamada lid narxini o‘lchaymiz, lekin bu raqam yolg‘iz yetarli emas: uni sotuv narxi va marja bilan birga ko‘rish kerak. Marja past bo‘lsa, arzon lid ham foyda bermaydi. Shu uch raqamni bitta jadvalda yonma-yon yuriting.

Shuning uchun 9–12-promptlarni reklama byudjetini rejalashdan oldin ishlatishni maslahat beramiz: avval zararsizlik nuqtasi va chegirmaning narxi, keyin reklamaga qancha sarflash mumkinligi.

AI bilan ishlashda ham shu tartibni tutamiz. O‘z CRM tizimimizda AI yordamchi bor: u sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni jamoaga eslatadi. Shuningdek, o‘z reklama videolarimizdan taxminan 3 000 tasini matnga aylantirib, hook ko‘rsatkichi, ushlab turish va lid narxini solishtirganmiz. Xulosamiz: AI ishni tezlashtiradi va tartibga soladi, ammo tekshiruv va qaror odamda qoladi. Lidga 30 daqiqa ichida javob berish qoidasi kabi.

| Nimani o‘lchash kerak | Moliyada qaysi savolga javob beradi |
|---|---|
| Lid narxi | Bitta ariza qancha turadi |
| Sotuvga o‘tish | Arizalarning qanchasi pulga aylanadi |
| Marja | Sotuvdan nima qoladi |

Raqamlar jadvalini va reklama byudjetini birga ko‘rib chiqmoqchi bo‘lsangiz, [bepul auditga ariza qoldiring](/ariza/).

## Misol: kichik studiya zararsizlik hisobi (shartli misol)

Quyidagi raqamlar shartli misol, haqiqiy kompaniyaga tegishli emas. Tasavvur qiling, kichik kofe-bar:

| Ko‘rsatkich | Qiymat |
|---|---|
| Oylik doimiy xarajat (ijara, maosh, kommunal) | 18 000 000 so‘m |
| O‘rtacha chek | 85 000 so‘m |
| O‘zgaruvchan xarajat ulushi | 40% |
| Bitta chekdan qoladigan hissa | 85 000 × 0,6 = 51 000 so‘m |
| Zararsizlik nuqtasi | 18 000 000 ÷ 51 000 ≈ 353 chek/oy |
| Kuniga (30 kun) | ≈ 12 chek |

AI shu natijani 9-prompt bilan bir daqiqada beradi. Lekin sizning ishingiz — «40%» haqiqatmi, yo‘qmi, tekshirish. Agar kofe va sut narxi oshgan bo‘lsa, ulush 45% bo‘ladi va zararsizlik nuqtasi 18 000 000 ÷ 46 750 ≈ 385 chekka ko‘tariladi. Bitta taxmin 32 chekka farq qiladi.

Kredit misoli ham shunday. 60 000 000 so‘m, 24 oy, annuitet (shartli): A taklif 28% yillik — oylik ≈ 3 293 000, jami ortiqcha ≈ 19,04 mln. B taklif 26% yillik + 2% komissiya (1,2 mln) — oylik ≈ 3 232 000, ortiqcha ≈ 17,58 mln + 1,2 mln = 18,78 mln. Farq atigi ≈ 0,26 mln so‘m: past stavka ko‘zga yaxshi ko‘rinadi, komissiya esa ustunlikni deyarli yeb qo‘yadi. AI buni 13-promptda ko‘rsatadi, ammo haqiqiy shartlarni bankdan faqat siz olasiz.

## AI’ga nima topshirilmaydi

- **Shaxsiy va tijorat ma’lumotlari.** Pasport, karta raqami, hisob raqami, STIR, mijoz ismlari va telefonlarini promptga yozmang; [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasidagi qoidaga amal qiling. Jadvalni yuklashdan oldin ma’lumotlarni «Mijoz 1, Mijoz 2» bilan almashtiring.
- **Yakuniy narx va kredit qarori.** AI variantlarni hisoblaydi, siz tanlaysiz va javobgarsiz.
- **Soliq va qonun.** Stavkalar va muddatlar o‘zgaradi; AI eski ma’lumot aytishi mumkin. Joriy qoidani soliq.uz va lex.uz’dan tekshiring; murakkab holatda buxgalterga murojaat qiling. Shaxsga doir ma’lumotlar qoidalari — [qonun matni](https://lex.uz/docs/4396419).
- **Investitsiya maslahati.** «Qaysi aksiya yoki kriptovalyutaga pul qo‘yay?» savoliga AI ishonchli javob bera olmaydi. Bu moliyaviy maslahat emas.
- **Fakt to‘qish.** Manba keltirilmagan «stavka», «qonun moddasi» — ehtimol to‘qima: [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/). Umuman nima topshirilmasligi haqida — [AI’ga nima topshirilmaydi](/blog/ai-ga-topshirmaslik-kerak/).

## Boshlash rejasi: 7 kun

1. **1-kun.** Oxirgi 3 oy xarajatlarini bir jadvalga yig‘ing (nomlarsiz).
2. **2-kun.** 5-promptni ishga tushiring; eng katta 5 moddani yozib qo‘ying.
3. **3-kun.** 9-prompt bilan zararsizlik nuqtangizni hisoblang, kalkulyatorda tasdiqlang.
4. **4-kun.** 1-prompt bilan pul oqimi jadvalini tuzing.
5. **5-kun.** 6-prompt bilan o‘tgan oy hisobotiga izoh yozdiring, sababni o‘zingiz to‘ldiring.
6. **6-kun.** Jadvaldagi xatolarni buxgalter bilan ko‘rib chiqing; kerak bo‘lsa, [Buxgalter uchun promptlar](/blog/buxgalter-uchun-promptlar/) ga qarang.
7. **7-kun.** Hamma promptlarni «Moliya» papkasiga saqlang va har oy bir xil jadvaldan foydalaning.

Raqamlarni jadvalda yuritish uchun [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/) maqolasi yordam beradi. Moliya bo‘limi uchun to‘liq yo‘nalish — [Moliyachi uchun sun’iy intellekt](/blog/moliyachi-uchun-suniy-intellekt/).

## Savol-javob

### Moliya uchun promptlarni shaxsiy moliyada ishlatsa bo‘ladimi?

Ha, byudjet, zaxira va qarz hisobi uchun mos. Lekin bu rasmiy maslahat emas, shaxsiy ma’lumotlarni kiritmang va natijani kalkulyatorda tekshiring.

### ChatGPT moliyaviy hisobotni to‘g‘ri hisoblaydimi?

Ba’zan adashadi, ayniqsa uzun jadvallarda. Bosqichma-bosqich hisob so‘rang, jami summalarni o‘zingiz qayta qo‘shing yoki Excel formulasidan foydalaning.

### Moliyaviy savodxonlik uchun qaysi prompt yaxshi?

18-prompt: tushuncha, 12 yoshli bolaga tushuntirish, 5 ta test. Foiz, inflyatsiya, depozit kabi mavzularda yaxshi ishlaydi, lekin joriy stavkalarni bankdan tekshiring.

### Tadbirkor AI’ga qaysi ma’lumotni bermasligi kerak?

Hisob raqami, karta, STIR, shaxsiy ma’lumotlar va mijozlar ro‘yxatini. Raqamlarni belgilarga almashtirib bering.

## Xulosa

Moliya promptlari raqamni emas, tartibni beradi: jadval, taqqoslash, formulalar va savollar ro‘yxati. Qaror va tekshiruv sizda qoladi. Marketing xarajatlari ham shu mantiqda hisoblanadi; reklama byudjetingiz va lid narxini birga ko‘rib chiqish uchun Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Moliyachi uchun sun’iy intellekt: P&L izoh, pul oqimi, promptlar](/blog/moliyachi-uchun-suniy-intellekt/)
- [Buxgalter uchun promptlar: 25 ta tayyor shablon va tekshiruv](/blog/buxgalter-uchun-promptlar/)
- [Pul oqimi hisoboti: foyda nega hisobdagi pul emas](/blog/pul-oqimi-hisoboti/)
