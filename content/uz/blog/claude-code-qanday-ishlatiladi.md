---
title: Claude Code qanday ishlatiladi: buyruqlar va misol
description: Claude Code qanday ishlatiladi: ishga tushirish, ruxsat rejimlari, buyruqlar, CLAUDE.md va vazifa shabloni, so‘mda hisob va yangi boshlovchi xatolari.
date: 2026-12-24
slug: claude-code-qanday-ishlatiladi
type: article
tags: Claude Code, AI agent, buyruqlar, Anthropic, avtomatlashtirish
key: claude-code-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Claude Code qanday ishlatiladi: dasturni o‘rnating, loyiha papkasida `claude` deb yozing, akkauntga kiring va vazifani oddiy so‘z bilan ayting. Agent fayllarni o‘qiydi, o‘zgartiradi va buyruq ishga tushiradi. Sizdan vazifani aniq qo‘yish, ruxsat rejimini tanlash, natijani tekshirish va xato bo‘lsa `/rewind` bilan qaytarish talab qilinadi.

Bu mustaqil qo‘llanma, Anthropic sahifasi emas. Buyruqlar va rejim nomlari 2026-yil dekabr holatiga [rasmiy Claude Code hujjatlari](https://code.claude.com/docs/en/quickstart) bilan solishtirilgan; mahsulot tez yangilanadi, sizdagi ekran farq qilishi mumkin.

## Claude Code qanday boshlanadi: birinchi 10 daqiqa

Uch narsa kerak: kompyuter, ustida ishlaydigan fayllar papkasi va pullik kirish. Claude Pro, Max, Ultra, Team yoki Enterprise tarifi, Claude Console akkaunti yoki bulut provayderi mos keladi. O‘rnatish tartibi [Claude Code yuklab olish](/blog/claude-code-yuklab-olish/) maqolasida, kirish esa [Claude Code kirish](/blog/claude-code-kirish/) maqolasida.

1. Papka nusxasini oling yoki git yoqing. Natija yoqmasa, ortga qaytasiz.
2. Terminalni oching va papkaga o‘ting: `cd papka/yo‘li`.
3. `claude` deb yozing. Birinchi marta brauzerda akkauntni tasdiqlaysiz.
4. «Bu qanday loyiha va nimalardan iborat?» deb so‘rang. Agent fayllarni o‘qib javob beradi, hech narsani o‘zgartirmaydi.
5. Bitta kichik vazifa bering va nima o‘zgarganini ko‘ring.

Fayllarni qo‘lda qo‘shish shart emas: Claude vazifaga kerakligini o‘zi o‘qiydi. Aniq faylni ko‘rsatmoqchi bo‘lsangiz, `@` va uning yo‘lini yozing.

## Terminalda va terminalsiz foydalanish

Terminal asosiy yo‘l, lekin yagona emas.

| Qayerda | Qanday ochiladi | Kimga qulay |
|---|---|---|
| Terminal (CLI) | loyiha papkasida `claude` | buyruq qatoridan qo‘rqmaydiganlarga |
| Kompyuterdagi Claude ilovasi | Code bo‘limi | tadbirkorga: o‘zgarishlar ko‘z bilan ko‘rinadi |
| Brauzer | [claude.ai/code](https://claude.ai/code) | hech narsa o‘rnatishni istamaganga |
| VS Code, JetBrains | kengaytma yoki plagin | dasturchilarga |

Quyida asosan terminal haqida gap boradi, ammo vazifa qo‘yish usuli hamma joyda bir xil. Bu vosita nima ekani va biznesga qanday ish berishini alohida yozganmiz: [tadbirkor uchun Claude Code](/blog/claude-code-biznes-uchun/).

## Ruxsat rejimlari: qarorni kim qabul qiladi

Xavfsizlik uchun eng muhim joy shu, yangi boshlovchilar esa ko‘pincha o‘tkazib yuboradi. [Hujjatlarga ko‘ra](https://code.claude.com/docs/en/permission-modes), yangi versiyalarda terminal va VS Code sessiyalari odatda **auto** rejimida ochiladi: amallarni siz emas, xavfsizlik filtri tekshiradi. Rejim **Shift+Tab** bilan almashadi; auto rejimidan birinchi bosish qo‘lda tasdiqlash rejimiga o‘tkazadi.

| Rejim | So‘ramasdan nima bajariladi | Qachon tanlash kerak |
|---|---|---|
| Manual (qo‘lda) | ishchi papkadagi fayllarni o‘qish | birinchi kunlar, muhim yoki begona loyiha |
| Accept edits | fayl tahriri va oddiy fayl buyruqlari | o‘zgarishni baribir ko‘rib chiqsangiz |
| Plan | o‘qish va filtr tekshirgan buyruqlar, tahrir yo‘q | avval rejani muhokama qilishda |
| Auto | deyarli hammasi, fon tekshiruvi bilan | nusxa va test bor uzun vazifalarda |
| Bypass permissions | deyarli tekshiruvsiz | faqat ajratilgan konteyner, o‘z noutbukingiz emas |

Maslahatimiz: birinchi hafta dasturni ochishingiz bilan Shift+Tab bosib, qo‘lda rejimda ishlang. Agent qaysi buyruqni bajarmoqchi ekanini ko‘rasiz va shubhalisini sezishga o‘rganasiz. Joriy rejim kiritish maydoni ostida yozib turiladi.

## Har kuni kerak bo‘ladigan buyruqlar

Buyruqlar qiya chiziq bilan boshlanadi va sessiya ichida yoziladi.

| Buyruq | Vazifasi |
|---|---|
| `/help` | mavjud buyruqlar ro‘yxati |
| `/init` | loyiha haqida CLAUDE.md faylini yaratadi |
| `/plan` | ishdan oldin reja |
| `/clear` | bo‘sh kontekstli yangi suhbat |
| `/compact` | suhbatni qisqartirib, joy ochadi |
| `/context` | kontekst nimalar bilan band ekani |
| `/rewind` | suhbat va fayllarni ortga qaytarish |
| `/resume` | oldingi sessiyaga qaytish |
| `/model` | modelni almashtirish |
| `/usage` | tarif limiti va sarf |
| `/status` | akkaunt, versiya, ulanish |
| `/permissions` | nima ruxsat, nima so‘ralsin, nima taqiqlansin |

Eng ko‘p vaqt tejaydigan uch odat: bog‘liq bo‘lmagan vazifalar orasida `/clear`, agent adashgan zahoti `Esc` va katta ishdan oldin `/usage`.

## Vazifani qanday qo‘yish kerak: shablon

Zaif so‘rov — «hisobot qilib ber». Kuchli so‘rov faylni, muammoni va tayyor natija ko‘rinishini aytadi. Nusxa oling va to‘ldiring:

> **Vazifa:** oxirida nima bo‘lsin (fayl, skript, tuzatish).
> **Ma’lumot:** `@fayl/yo‘li`, ustunlar nimani bildiradi.
> **Qoidalar:** nima sanaladi, nima chiqarib tashlanadi, qaysi valyutada.
> **Mumkin emas:** qaysi faylga tegmaslik, nimani tashqariga yubormaslik.
> **Tekshiruv:** to‘g‘riligini qanday bilamiz (javobi ma’lum misol).
> **Avval:** reja ko‘rsat va savol ber, faylni hozircha o‘zgartirma.

To‘ldirilgan shartli misol:

> Vazifa: haftalik arizalar bo‘yicha report.md fayli. Ma’lumot: `@leads_test.csv`, ustunlar: sana, manba, holat, summa (so‘mda). Qoidalar: manbalar bo‘yicha arizalar sonini va «to‘lov» holatidagi ulushni hisobla. Bir telefon raqami ikki marta sanalmasin. Mumkin emas: asl faylni o‘zgartirish va ma’lumotni tashqariga yuborish. Tekshiruv: test faylida 20 ta ariza, 4 tasi to‘lov, konversiya 20% chiqishi kerak. Avval reja ko‘rsat.

Agentga o‘zini tekshirish imkonini bering: test, tayyor son, namuna skrinshoti. Aks holda u «tayyor» deydi, xatoni esa keyinroq bilasiz. Tushuncha yangi bo‘lsa, [konversiya nima](/blog/konversiya-nima/) maqolasini ko‘ring.

## CLAUDE.md: har safar qaytadan tushuntirmaslik uchun

Claude Code har sessiya boshida CLAUDE.md faylini o‘qiydi. Unga fayllardan bilib bo‘lmaydigan narsalar yoziladi. `/init` buyrug‘i qoralama tayyorlaydi, keyin asosiysini qoldiring. [Hujjatlar](https://code.claude.com/docs/en/memory) faylni 200 qatordan qisqa tutishni maslahat beradi. Shablon:

- **Bu nima:** do‘kon arizalari hisobi, hisobot dushanba kuni.
- **Ishga tushirish:** hisobot yig‘adigan buyruq.
- **Tekshiruv:** o‘zgarishdan keyin test fayli ishlatiladi, konversiya 20%.
- **Qoidalar:** summa so‘mda, sana KK.OO.YYYY, hisobot o‘zbek tilida.
- **Taqiq:** `real_data/` papkasidagi fayllar o‘qilmaydi va o‘zgartirilmaydi.

Matndagi taqiq iltimos, qulf emas. Hech qachon bo‘lmasligi kerak bo‘lgan amal uchun `/permissions` qoidalaridan foydalaning.

## Level Marketing tajribasi: avval o‘lchanadigan qoida, keyin agent

Biz Toshkentdagi marketing agentligimiz: 25 dan ortiq mutaxassis, 50 dan ko‘p loyiha, 600 000 dollardan ortiq boshqarilgan reklama byudjeti. Ishni olti bosqichda olib boramiz: brif va A nuqta, strategiya, kontent, ishga tushirish, optimallashtirish, hisobot. Shu tartibni AI agentga beriladigan har qanday vazifaga ham ko‘chirish qulay: A nuqtani bilmasangiz, yaxshilanish bo‘lganini ayta olmaysiz.

CRM tizimimizda qo‘ng‘iroqlar sifatini tekshiradigan va qo‘ng‘iroq qilinmagan lidlarni eslatadigan AI yordamchi ishlaydi. Undan chiqadigan sodda xulosa: aniq tekshirib bo‘ladigan narsani avtomatlashtirish mumkin. «O‘z vaqtida qo‘ng‘iroq qilish» tekshiriladi, «mijozga yaxshiroq xizmat ko‘rsatish» esa yo‘q. Bizda arizaga javob me’yori 30 daqiqa, va aynan shunday sonni vazifaga yozish mumkin: «kelganidan birinchi qo‘ng‘iroqqacha 30 daqiqadan ko‘p vaqt o‘tgan arizalarni ko‘rsat».

Birinchi loyihadan oldin maslahatimiz:

1. Hozirgi holatni yozib oling: vazifaga haftada necha soat ketadi va nechta xato chiqadi.
2. Natijasi tekshiriladigan bitta tor vazifa tanlang.
3. Agentga mijozlarning ismi va raqami yo‘q test ma’lumotini bering.
4. Ikki haftadan keyin solishtiring: soat, xato, necha marta qayta ishlandi.

Chegarani ham belgilang. Mijoz ko‘radigan hamma narsani — arizaga javob, xat, e’lon — yuborishdan oldin odam o‘qishi kerak. Agentga qora ishni topshirgan qulay: jadval yig‘ish, takroriy raqamlarni topish, qo‘ng‘iroq ro‘yxatini tayyorlash. Kimga nima va’da qilishni esa o‘zingiz hal qiling: model kecha telefonda nimaga kelishganingizni yoki omborda qaysi tovar tugaganini bilmaydi.

Jarayon qog‘ozda yozilmagan bo‘lsa, agent faqat tartibsizlikni tezlashtiradi. Voronkaning qaysi joyini avval tuzatishni [bepul auditda](/ariza/) ko‘rib chiqamiz.

## So‘mda hisob: obuna o‘zini oqlaydimi

Shartli misol. Xodim haftada bir marta arizalar hisobotini qo‘lda 3 soat yig‘adi, ya’ni oyiga taxminan 13 soat. Uning bir soati 30 000 so‘m turadi.

| Xarajat | Oldin | Keyin |
|---|---|---|
| Oyiga hisobotga soat | 13 | 2 (tekshirish) |
| Vaqt qiymati | 390 000 | 60 000 |
| Pro obunasi | 0 | taxminan 241 000 |
| Oyiga jami | 390 000 | 301 000 |

Bu misolda foyda oyiga atigi 89 000 so‘m, birinchi sozlashga ketgan soatlar esa minusga yoziladi. Obuna bir nechta vazifa bo‘lganda o‘zini oqlaydi: bitta obunada ikki-uch shunday hisobot manzarani o‘zgartiradi. Pro oyiga 20 dollar, 23-dekabr kursida taxminan 241 000 so‘m; [barcha tariflar so‘mda bu yerda](/blog/claude-code-narxi/).

## Claude Code bepulmi va qaysi davlatlarda ishlaydi

Claude’ning bepul tarifiga Claude Code kirmaydi: obuna yoki API orqali to‘lov kerak ([tariflar](https://claude.com/pricing)). «Tekin kalit», sotiladigan akkaunt va Telegramdagi yig‘malardan foydalanmang: kod va pul yo‘qotish xavfi bor.

Mavjudlik davlatga bog‘liq. O‘zbekiston va Qozog‘iston [Anthropic qo‘llab-quvvatlaydigan davlatlar ro‘yxatida](https://www.anthropic.com/supported-countries) bor, Rossiya va Belarus esa 2026-yil dekabrda ro‘yxatda yo‘q. Cheklovni VPN yoki begona raqam bilan chetlab o‘tishni maslahat bermaymiz: bu shartlarga zid va akkaunt bloklanishi mumkin.

## Yangi boshlovchilarning ko‘p xatolari

| Xato | Oqibati | To‘g‘ri yo‘l |
|---|---|---|
| Butun «Hujjatlar» papkasida ishga tushirish | agent ortiqcha, shaxsiy fayllarni ko‘radi | alohida loyiha papkasi |
| Hamma ishga bitta sessiya | eski vazifalar aralashadi, limit tez tugaydi | vazifalar orasida `/clear` |
| Bitta xatoni ketma-ket uch marta tuzattirish | kontekst muvaffaqiyatsiz urinishga to‘ladi | `/clear` va aniqroq yangi so‘rov |
| Haqiqiy mijozlar bazasini berish | ma’lumot sizib chiqishi xavfi | test yoki shaxssiz ma’lumot |
| Parol va kalitlar loyiha faylida | kodga yoki hisobotga tushishi mumkin | alohida saqlang, o‘qishni taqiqlang |
| «Tayyor» degan gapga ishonish | xato mijozda chiqadi | namuna bilan tekshirish |
| Faqat `/rewind`ga tayanish | ba’zi o‘zgarish qaytmaydi | git yoki papka nusxasi |

## Claude Code nimani almashtirmaydi

`/rewind` tahrir vositalari qilgan o‘zgarishni qaytaradi, lekin [terminal buyruqlari o‘zgartirgan hamma narsani emas](https://code.claude.com/docs/en/checkpointing). Agent hisobda xato qilishi va noto‘g‘ri javobni ishonch bilan tushuntirishi mumkin. Kelishuvlaringizni yozmasangiz, u bilmaydi. Mijozga xat yuborish, to‘lov va ma’lumot o‘chirishni odamlarga qoldiring. Ishga tushirish yoki kirishda xato chiqsa, [Claude Code ishlamayapti](/blog/claude-code-ishlamayapti/) maqolasini oching; oddiy chat uchun esa [Claude promptlari](/blog/claude-uchun-promptlar/) foydali.

## Savol-javob

### Dasturchi bo‘lmasam, Claude Code’dan qanday foydalanaman?

Claude ilovasidagi Code bo‘limidan boshlang, avval tushuntirish va reja so‘rang. Natijasini o‘zingiz tekshira oladigan vazifa oling: jadval, hisobot, fayllarni qayta nomlash.

### Windows’da terminalda qanday ishlatiladi?

PowerShell oching, papkaga o‘ting va `claude` yozing. Buyruq topilmasa, yangi oyna oching yoki [o‘rnatish qo‘llanmasidagi](https://code.claude.com/docs/en/setup) PATH bo‘limini tekshiring.

### Claude Code o‘zbek tilida so‘rov qabul qiladimi?

Vazifani o‘zbekcha yozib ko‘ring, ammo muhim joylarda natijani tekshiring. Sifat mavzu va so‘rov aniqligiga bog‘liq, biz uni kafolatlamaymiz.

### Agent noto‘g‘ri ish qilsa, qanday to‘xtataman?

`Esc` bosing: u to‘xtaydi va aniqlik kiritishingiz mumkin. O‘zgarish allaqachon kiritilgan bo‘lsa, `/rewind` oching.

## Xulosa

Tartib sodda: papka nusxasi, qo‘lda rejim, tekshiruvli bitta vazifa, qisqa CLAUDE.md, vazifalar orasida `/clear`. Bu odatga aylangach, agentga vakolatni asta-sekin kengaytiring. Marketing va sotuvda arizalar qayerda yo‘qolayotganini avval bilmoqchi bo‘lsangiz, [Level Marketing bepul auditidan](/ariza/) boshlang.

## Shu mavzuda yana

- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
- [Claude Code narxi: Pro, Max, Team va API so‘mda](/blog/claude-code-narxi/)
- [Claude Code ishlamayapti: xatolar va yechimlar](/blog/claude-code-ishlamayapti/)
