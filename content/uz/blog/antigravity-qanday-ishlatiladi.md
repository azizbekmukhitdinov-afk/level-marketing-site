---
title: Antigravity qanday ishlatiladi: qadamlar va tayyor shablon
description: Antigravity qanday ishlatiladi: loyiha ochish, ruxsatlar, /plan va reja izohi, qoida fayli, CLI va telefon. Kalkulyator misoli, buyruqlar jadvali va so‘mda hisob.
date: 2026-12-24
slug: antigravity-qanday-ishlatiladi
type: article
tags: Antigravity qanday ishlatiladi, Google Antigravity, AI agent, slash buyruqlar, dasturlash
key: antigravity-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

Antigravity’da ishlash tartibi: ilovani o‘rnatib shaxsiy Google akkaunti bilan kiring, alohida papkadan loyiha oching, ruxsat darajasini tanlang, `/plan` bilan vazifa yozing, chiqqan rejaga izoh qoldiring va «Proceed» bosing. Natijani o‘zingiz tekshiring. Quyida har bir qadam, tayyor misol va buyruqlar jadvali bor.

Bu mustaqil qo‘llanma: biz Google emasmiz. Interfeys tez yangilanadi, tugma nomlari sizdagi versiyada biroz farq qilishi mumkin. Mahsulot o‘zi nima va tariflari qanday ekanini [Google Antigravity sharhida](/blog/google-antigravity-biznes-uchun/) yozganmiz, bu yerda faqat ishlatish.

## Boshlashdan oldin: 4 ta narsa

1. **Akkaunt va davlat.** Shaxsiy Google akkaunti, 18+ yosh va rasmiy ro‘yxatdagi davlat kerak. O‘zbekiston [rasmiy FAQ](https://antigravity.google/docs/faq/) ro‘yxatida bor; Belarus va Rossiya esa 2026-yil dekabr holatiga ro‘yxatda ko‘rinmaydi.
2. **Ilova.** O‘rnatish bo‘yicha qadamlar: [Antigravity yuklab olish](/blog/antigravity-yuklab-olish/). Kirmasa: [Antigravity kirish](/blog/antigravity-kirish/).
3. **Ish papkasi.** Kompyuterda yangi, bo‘sh papka oching (masalan, `kalkulyator-sinov`). Butun «Hujjatlar» papkasini bermang.
4. **Bitta aniq natija.** «Sayt yasang» emas, «shkaf narxini hisoblaydigan bir sahifa».

Birinchi ochilishda ilova ish turini so‘raydi: dasturlash yoki bilim ishi (hujjat, tahlil). Bu interfeys ko‘rinishini belgilaydi va keyin «Settings → General → Interface Layout» da o‘zgaradi ([rasmiy qo‘llanma](https://antigravity.google/docs/getting-started/)). Menyu tilini o‘zbekchaga o‘tkazish haqida: [Antigravity tilini o‘zgartirish](/blog/antigravity-tilini-ozgartirish/).

## Antigravity’da loyiha qanday ochiladi

Agentlar «Project» ichida ishlaydi: loyiha — agent ko‘ra oladigan papkalar va o‘sha papkalar uchun sozlamalar. Chap paneldagi «Projects» yonidan yangi loyiha qo‘shing va sinov papkangizni tanlang. Bitta loyihaga bir nechta papka ham ulanadi, lekin boshida bittasi yetadi.

Papka Git bilan yuritilsa, suhbat boshida «Local» yoki «New worktree» tanlanadi. «Local» asl fayllarda ishlaydi, «New worktree» alohida nusxa ochadi va ishchi papkangiz tegilmay qoladi. Muhim kodda ikkinchisini tanlang ([Projects hujjati](https://antigravity.google/docs/projects/)).

## Ruxsat darajasini tanlang

«Settings → Permissions → Permission Preset» yoki xabar yozish maydonidagi tanlagich orqali uch rejimdan biri qo‘yiladi ([ruxsatlar hujjati](https://antigravity.google/docs/permissions/)).

| Rejim | Buyruqlar | Fayllar | Kimga |
|---|---|---|---|
| Request Review (standart) | sandbox ichida o‘tadi, tashqariga so‘raydi | loyiha va vaqtinchalik papkalar | yangi boshlovchi |
| Auto | tashqaridagi buyruqni o‘zi baholaydi, xavflisini so‘raydi | qo‘shimcha xavfsiz o‘zgarishlar | tajribali, tanish loyiha |
| Turbo | cheklovsiz | butun kompyuter | faqat alohida test mashinada |

Bizning maslahat: ish kompyuterida Turbo’ni yoqmang. «Deny» ro‘yxatiga qo‘shilgan amal har qanday rejimda bloklanadi.

## Birinchi vazifa: tayyor misol

Shartli misol: Toshkentdagi mebel do‘koni shkaf narxini mijoz o‘zi hisoblaydigan sahifa istaydi. Xabar maydoniga quyidagini yozing:

```
/plan Bitta HTML sahifa: shkaf narxi kalkulyatori.
Kirish: eni va balandligi metrda, material (LDSP yoki MDF).
Hisob: eni × balandlik × 1 m² narxi + furnitura 600 000 so‘m.
LDSP 1 m² = 900 000, MDF 1 m² = 1 300 000 so‘m.
Pastda: telefon (+998) formasi va «Qo‘ng‘iroq qiling» tugmasi.
Taqiq: internetdan kutubxona o‘rnatmang, hech narsani joylashtirmang.
Tekshiruv: 2,4 × 2,6 m LDSP natijasini ko‘rsating.
```

`/plan` agentga avval o‘rganib, savol berib, reja yozishni buyuradi; kod hali yozilmaydi. Natijada «Implementation Plan» degan hujjat ochiladi.

### Rejaga izoh qoldirish

Rejadagi noto‘g‘ri gapni belgilang va izoh yozing, masalan: «Furnitura narxi alohida maydonda o‘zgartiriladigan bo‘lsin». Keyin «Proceed» tugmasini bosing. Rasmiy hujjatga ko‘ra, `/plan` bilan so‘ralgan reja har doim tasdiqingizni kutadi ([Plan buyrug‘i](https://antigravity.google/docs/plan/)).

### Natijani o‘zingiz tekshiring

2,4 × 2,6 = 6,24 m². 6,24 × 900 000 = 5 616 000 so‘m, plus furnitura 600 000 — jami 6 216 000 so‘m. Sahifa boshqa raqam ko‘rsatsa, qaytaring. Telefon formasiga faqat o‘ylab topilgan raqam yozing va ariza qayerga tushishini so‘rang: chiroyli tugma hali ariza degani emas.

## Antigravity google qanday ishlatiladi: asosiy buyruqlar

Xabar maydonida «/» yozsangiz, buyruqlar chiqadi.

| Buyruq | Qachon | Nima qiladi |
|---|---|---|
| `/plan` | kodga tegishdan oldin | reja yozadi va tasdiq kutadi |
| `/grill-me` | talab noaniq | bittadan savol beradi, javob taklif qiladi |
| `/goal` | uzoq, tekshirsa bo‘ladigan ish | maqsad bajarilguncha to‘xtamaydi |
| `/browser` | sahifani sinash | brauzerda ochadi, bosadi, ekran surati oladi |
| `/boost`, `/teamwork` | katta, murakkab ish | ko‘p agent; pullik tarifda |

Misol: `/browser Sahifani 390px telefon kengligida oching, 2,4 va 2,6 kiriting, natijani va ekran suratini ko‘rsating. Boshqa saytlarga kirmang.` Akkaunt turiga qarab ilovaning ichki brauzeri yoki Chrome ishlatiladi ([Browser buyrug‘i](https://antigravity.google/docs/commands/browser/)). Chrome ishlatilsa, parollaringiz saqlangan asosiy profil o‘rniga toza profil oching.

`/goal`ni kalkulyator kabi kichik ishga qo‘ymang: u iteratsiya chegarasisiz davom etadi va limitni tez sarflaydi.

## Level Marketing tajribasi: agent yozgan sahifani reklamaga qo‘yishdan oldin

Level Marketing — Toshkentdagi 3 yillik marketing agentligi; jamoada 25 dan ortiq mutaxassis, 30 dan ortiq brend bizga ishonadi. Meta kabinetlarimizda 600 000 dollardan ortiq byudjet boshqarilgan.

Kalkulyator sahifasi reklamadan keladigan odam uchun yasaladi, shuning uchun uni lid narxi bilan birga o‘ylash kerak. Reklama kabinetlarimiz bo‘yicha o‘rtacha (lid-forma, 2026-yil noyabrgacha):

| Yo‘nalish | O‘rtacha lid narxi | Amaliy xulosa |
|---|---|---|
| Mebel va interyer | $4,39 | interyer dizayni eng qimmati, tayyor mebel va matraslar $0,2–3 |
| Ta’lim | $1,59 | bepul birinchi qadam (sinov darsi) lidni arzonlashtiradi |
| B2B va ishlab chiqarish | $1,89 | ko‘pincha forma o‘rniga qo‘ng‘iroq tugmasi yaxshiroq ishlaydi |

Shundan uchta amaliy qoida. Birinchisi: kalkulyatorda formadan tashqari qo‘ng‘iroq tugmasi ham bo‘lsin. Ikkinchisi: sahifadan tushgan arizaga 30 daqiqa ichida javob bering, bizda bu belgilangan tartib. Uchinchisi: ariza qayerga tushishini ishga tushirishdan oldin o‘zingiz sinang, CRM’ga yetib bormagan lid uchun pul baribir sarflanadi. Bizning CRM’imizdagi AI yordamchi qo‘ng‘iroq qilinmagan lidlarni eslatadi, siz esa buni hech bo‘lmasa har kuni jadvaldan tekshirib turing.

Yana bir qoida hisobotga tegishli. Biz mijozga oylik hisobotni uning ofisiga borib, yuzma-yuz tushuntiramiz. Shuning uchun har bir raqamning qayerdan olinganini odam bilishi kerak. Agent yig‘gan jadvalga ham shunday qarang: formulani o‘zingiz aytib bera olmasangiz, bu raqam bo‘yicha byudjet o‘zgartirmang. Mebel yoki boshqa niche bo‘lsin, avval bitta kichik sahifa va bitta savoldan boshlang, natija tushunarli bo‘lgach kengaytiring.

Agent ko‘rsatgan «tayyor» belgisi sifat kafolati emas: narx formulasini mebel ustasi, matnni sotuvchi ko‘rib chiqsin. Saytingiz va reklamangiz arizalarni to‘g‘ri yig‘ayotganini birga tekshirish uchun [bepul auditga yoziling](/ariza/).

## Qoida fayli: bir xil talabni qayta yozmang

Har suhbatda takrorlanadigan talablarni loyiha papkasidagi `AGENTS.md` (yoki `GEMINI.md`) fayliga yozing, agent uni o‘zi o‘qiydi ([Rules hujjati](https://antigravity.google/docs/rules/)). Namuna:

```
Javoblarni o‘zbek tilida yoz.
Narxlar so‘mda, sana kk.oo.yyyy shaklida.
Mijoz ma’lumotlari bilan ishlama, sinov ma’lumot o‘ylab top.
Faylni o‘chirishdan oldin har doim so‘ra.
```

## Kod yozmasdan: jadval va hujjat bilan ishlash

Antigravity faqat dasturchilar uchun emas: birinchi ochilishda «Knowledge Work» yo‘nalishini tanlasangiz, interfeys hujjat va tahlil ishiga moslashadi. Masalan, papkaga uchta yetkazib beruvchining narx ro‘yxatini (CSV yoki matn) qo‘ying va yozing:

```
/grill-me Papkadagi 3 ta narx ro‘yxatini bitta jadvalga yig‘.
Ustunlar: mahsulot, har bir yetkazib beruvchi narxi, eng arzoni.
Asl fayllarni o‘zgartirma. Topilmagan narxni bo‘sh qoldir, o‘ylab topma.
```

`/grill-me` avval savol beradi: nomlari har xil yozilgan mahsulotlarni birlashtiramizmi, narx QQS bilanmi. Har birida tavsiya javobi ham chiqadi, siz tasdiqlaysiz yoki o‘zingizni yozasiz ([Grill me buyrug‘i](https://antigravity.google/docs/commands/grill-me/)). Natijadan 5 ta qatorni asl fayl bilan qo‘lda solishtiring.

## Terminalda va telefonda ishlatish

**Antigravity CLI.** Loyiha papkasida `agy` buyrug‘ini ishga tushiring va Google bilan kiring. `Shift+Tab` rejimlarni almashtiradi (default, accept-edits, auto, plan), `/usage` qoldiqni ko‘rsatadi, `?` yordam beradi ([CLI rejimlari](https://antigravity.google/docs/cli/modes/)). Ilgari Gemini CLI ishlatgan bo‘lsangiz, [ikkisining farqini](/blog/gemini-cli-biznes-uchun/) ko‘ring.

**Telefon.** Android va iOS ilovasi kompyuterdagi suhbatni kuzatish va ruxsat so‘rovlariga javob berish uchun qulay. Buning uchun kompyuterda «Remote Control» yoqilgan bo‘lishi kerak.

**«Antigravity Tools» nomli dasturlar.** Bu nom bilan internetda uchraydigan uchinchi tomon utilitalari Google’ning rasmiy mahsuloti emas. Akkaunt tokeni yoki parol so‘raydigan dasturga bermang.

## Limit, narx va obuna foydasi

Bepul tarifda haftalik yangilanadigan limit bor. Google AI Pro’da u besh soatda yangilanadi (haftalik chegara bilan). [Gemini’ning o‘zbekcha obuna sahifasida](https://gemini.google/uz/subscriptions/?hl=uz) Pro oyiga 239 880 so‘m (2026-yil dekabr). Limit qoldig‘ini «Settings → Usage» dan ko‘ring.

Shartli hisob: sotuvchi shkaf narxini qo‘lda 15 daqiqada hisoblaydi, oyiga 80 so‘rov — 20 soat. Kalkulyator bilan 3 daqiqadan — 4 soat. Tejam 16 soat; bir soat 40 000 so‘m bo‘lsa, 640 000 so‘m. Bu vaqt haqiqatan sotuvga sarflansagina foyda. Sahifani bepul limitda yasab chiqsangiz, obuna kerak bo‘lmaydi; har hafta bir necha vazifa bersangiz, Pro’ni o‘ylang. Batafsil: [Gemini narxi](/blog/gemini-narxi/).

## Birinchi hafta uchun mashq rejasi

- **1-kun:** ilovani o‘rnating, bo‘sh papkada loyiha oching, ruxsat rejimini tekshiring.
- **2-kun:** matn fayllarini tartiblash kabi zararsiz vazifa bering va agent qaysi buyruqlarni ishga tushirganini o‘qing.
- **3–4-kun:** kalkulyator misolini `/plan` bilan yig‘ing, kamida ikkita izoh qoldiring.
- **5-kun:** `/browser` bilan telefon kengligida sinang, formulani qo‘lda solishtiring.

Har kuni ikki narsani yozib boring: vazifaga necha daqiqa ketgani va natijada nechta xato topganingiz. Hafta oxirida shu ikki raqam pullik tarif kerakmi, degan savolga javob beradi.

## Ko‘p uchraydigan xatolar

| Xato | Nima bo‘ladi | Tuzatish |
|---|---|---|
| Uzun suhbatda hammasini so‘rash | agent chalkashadi, limit ketadi | har vazifaga yangi suhbat |
| Rejani o‘qimay «Proceed» | keraksiz fayllar | avval izoh yozing |
| Real mijozlar bazasini papkaga qo‘yish | maxfiy ma’lumot agentda | sinov ma’lumot: [AI va maxfiylik](/blog/ai-va-maxfiy-malumotlar/) |
| «Tayyor»ni tekshirmaslik | formula yoki forma xato | 2 ta misolni qo‘lda hisoblang |
| Agent xatosida qayta-qayta yozish | bir xil xato | [xatolar yechimi](/blog/antigravity-ishlamayapti/)ni ko‘ring |

Cheklovlar ham bor: agent o‘zbekcha matnda xato qilishi mumkin, narx siyosatingizni bilmaydi, sayt uchun xosting va domen baribir alohida kerak.

## Savol-javob

### Antigravity’ni dasturlashni bilmasdan ishlatsa bo‘ladimi?

Kichik sahifa va fayl tartibga solish uchun bo‘ladi. Pul, to‘lov va mijoz bazasi bilan ishlaydigan tizimni dasturchi ko‘rib chiqsin.

### Antigravity CLI qanday ishlatiladi?

Loyiha papkasida `agy` ni ishga tushirib kiring, vazifani oddiy til bilan yozing. `?` buyruqlar ro‘yxatini ko‘rsatadi, `/config` sozlamalarni ochadi.

### Antigravity’da o‘zbekcha so‘rov yozsa bo‘ladimi?

Yozsa bo‘ladi, javob sifatini kichik vazifada sinang. Murakkab texnik ishda ruscha yoki inglizcha so‘rov aniqroq chiqishi mumkin.

### Antigravity Belarusda ishlaydimi?

Rasmiy davlatlar ro‘yxatida Belarus ko‘rinmadi. Cheklovni chetlab o‘tishni maslahat bermaymiz.

## Xulosa

Tartib oddiy: toza papka, standart ruxsat, `/plan`, izoh, tekshiruv. Avval bitta kichik sahifada mashq qiling. Sahifangiz reklama arizasini yig‘adigan bo‘lsa, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Google Antigravity nima: narxi va tayyor topshiriq](/blog/google-antigravity-biznes-uchun/)
- [Claude Code qanday ishlatiladi: buyruqlar va misol](/blog/claude-code-qanday-ishlatiladi/)
- [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/)
