---
title: Testirovshik uchun sun’iy intellekt: test-keys, bag va avtotest
description: Testirovshik va sayt buyurtmachisi uchun sun’iy intellekt: talabdan test-keys, bag-hisobot, sintetik test ma’lumoti, avtotest qoralamasi, jadval va reja.
date: 2026-12-11
slug: testirovshik-uchun-suniy-intellekt
type: article
tags: testirovshik uchun AI, QA, test-keys, bag-hisobot, avtotest
key: testirovshik-uchun-suniy-intellekt
rubric: biznes
---

Testirovshik uchun sun’iy intellekt — talabdan test-keys qoralamasini, bag-hisobot matnini, test ma’lumotini va avtotest kodining boshlang‘ich variantini tez beradigan yordamchi. U testirovshikni almashtirmaydi: nima xavfli ekanini, mahsulot qanday ishlashi kerakligini va natijani baholashni odam hal qiladi. Sayt yoki ilova buyurtma qilgan egasi uchun ham foydali: qabul chek-listini 1 soatda tuzish mumkin.

## Testirovshik uchun AI nima qila oladi

AI matn va struktura bilan kuchli, testirovshikning ishining katta qismi esa aynan shu: talabni o‘qish, holatlarni sanash, xatoni tushunarli yozish. Quyidagi vazifalar uchun alohida prompt bor; umumiy qoidalar — [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/). Dasturchi tomoni uchun alohida maqola: [dasturchi uchun sun’iy intellekt](/blog/dasturchi-uchun-suniy-intellekt/).

### 1. Talabdan test-keys qoralamasi

Texnik topshiriq yoki user-story’dan holatlar ro‘yxatini olish: ijobiy yo‘l, chegaraviy qiymatlar, xato kirishlar.

```
Quyida funksiya talabi: [matn]. Jadval tuz: № | holat | qadamlar | kutilgan natija | turi (ijobiy / salbiy / chegaraviy). Kamida 3 ta chegaraviy qiymat va 3 ta xato kirish holati qo‘sh. Talabda aytilmagan joyni «savol» deb alohida ro‘yxatga ol, o‘zingdan qoida to‘qima.
```

Eng qimmat qismi «savollar» ro‘yxati: ko‘pincha u talabdagi bo‘shliqni ko‘rsatadi.

### 2. Smoke va regressiya chek-listi

O‘zgargan modul ma’lum bo‘lsa, AI unga bog‘liq joylarni taklif qiladi. Bog‘liqlikni esa bilgan odam tasdiqlaydi.

```
Yangi versiyada o‘zgargan: [modul/funksiyalar]. Mahsulot: [sayt/ilova turi]. Regressiya uchun 15 punktli ro‘yxat ber: avval eng ko‘p pul yoki mijoz yo‘qotiladigan oqimlar (ro‘yxatdan o‘tish, to‘lov, buyurtma, ariza formasi). Har punktga «nega xavfli» deb bir qisqa jumla yoz.
```

### 3. Bag-hisobot matni

Yaxshi bag-hisobotni dasturchi bir o‘qishda tushunadi. Siz faktlarni berasiz, AI tuzilishni.

```
Quyida qo‘pol qaydlarim: [nima qildim, nima chiqdi, nima kutgandim, brauzer/qurilma, versiya]. Bag-hisobot yoz: sarlavha (nima + qayerda), qadamlar 1–2–3, haqiqiy natija, kutilgan natija, muhit, jiddiylik taklifi. Qaydda yo‘q narsani (versiya, qurilma) o‘zingdan qo‘shma; yetishmasa «aniqlash kerak» de.
```

### 4. Test ma’lumoti: faqat sintetik

Test ma’lumoti uchun real mijozlar bazasini hech qachon AI’ga bermang. O‘zbekiston formatlari — telefon, STIR, manzil — shartli ma’lumot bilan to‘ldiriladi.

```
Forma testi uchun 20 ta TO‘QILGAN yozuv yarat: ism-familiya (o‘zbekcha va ruscha, uzun va qisqa, apostrofli), telefon formatlari (+998 XX XXX XX XX, bo‘shliqsiz, noto‘g‘ri uzunlik), email, manzil, 1 ta juda uzun matn, 1 ta maxsus belgi. Haqiqiy odam yoki kompaniyaga o‘xshama.
```

Nega real ma’lumot kiritilmaydi — [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/) maqolasida, qonun tomoni uchun [AI va qonun](/blog/ai-va-qonun/).

### 5. Avtotest qoralamasi

AI Playwright yoki Cypress uchun test skeletini yozadi. Selektorlar va kutish mantig‘i ko‘pincha noto‘g‘ri bo‘ladi, shuning uchun kodni ishga tushirib ko‘rasiz.

```
Playwright (TypeScript) testi yoz: [sahifa manzili]da forma to‘ldirish, yuborish va muvaffaqiyat xabarini tekshirish. Selektorlarni data-testid orqali ol, qattiq kutish (sleep) ishlatma. Qaysi joyda taxmin qilganingni izohda belgila.
```

Kod muharriri va agentlar haqida — [Cursor](/blog/cursor-ai-biznes-uchun/) va [Claude Code](/blog/claude-code-biznes-uchun/) maqolalari.

### 6. Log va xatoni tushuntirish

Xato matni yoki konsol chiqishini AI sodda tilga o‘giradi va tekshirish yo‘nalishini beradi. Maxfiy kalit, token va mijoz ma’lumoti logdan olib tashlanadi.

## Testirovshik uchun AI vositalari va agentlar

«Eng yaxshi» vosita yo‘q, chunki vazifa turi farq qiladi. Tanlash jadvali:

| Vazifa | Vosita turi | Misol ish |
|---|---|---|
| Holat va hisobot matni | chat-yordamchi | test-keys, bag, chek-list |
| Kod bilan ishlash | kod muharriri yoki kod agenti | avtotest, selektor tuzatish |
| Ekran yozuvi → qadamlar | ovozni matnga aylantirish | bag qadamlari |
| Ko‘p qadamli tekshiruv | AI-agent | tasdiqlangan oqim bo‘yicha sinov |

AI-agent (brauzerni o‘zi bosadigan vosita) hali ishonchli emas: bir xil sahifada har gal boshqacha yo‘l tutishi mumkin. Agent bilan test qilsangiz, natijani yozib borib, qo‘lda tasdiqlang. Agentlar haqida umumiy tushuncha — [AI-agent nima](/blog/ai-agent-nima/). Narx va tariflar tez o‘zgaradi, shuning uchun rasmiy saytdan 2026-yil dekabr holatiga tekshiring.

## Level Marketing tajribasi: ariza yo‘lidagi nosozlik qancha turadi

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 200 dan ortiq loyiha, Meta reklama kabinetlarida 700 000 dollardan ko‘p reklama byudjeti. Biz testirovshik emasmiz, lekin reklama olib keladigan har bir lid saytdagi formadan o‘tishini bilamiz: forma buzilsa, to‘lanayotgan reklama pulga aylanmaydi.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid-forma narxi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob do‘konlari | 0,39 dollar |
| Ta’lim | 1,59 dollar |
| B2B va ishlab chiqarish | 1,89 dollar |
| Ko‘chmas mulk | 2,02 dollar |

Bu reklama raqamlari, sotuv emas. Shundan sayt egasiga amaliy qoida: forma yoki «qo‘ng‘iroq» tugmasi 1 kun ishlamasa, kuniga 100 lid keladigan B2B kampaniyada 100 × 1,89 = 189 dollar reklama puli behuda ketishi mumkin (shartli hisob). Shuning uchun ishga tushirishdan oldin ariza yo‘li alohida tekshiriladi: forma, telefon formati, tasdiq xabari, ariza CRM yoki Telegram’ga tushishi.

Ikkinchi tajriba — tezlik. Arizaga 30 daqiqa ichida javob beramiz, o‘z CRM’imizdagi AI yordamchi esa qo‘ng‘iroq qilinmagan lidlarni eslatadi. Yaxshi test mana shu zanjirni ham qamrab olishi kerak: ariza keldi, kimgadir tushdi, kimdir javob berdi. Sahifa tezligi ham lidlarga ta’sir qiladi: [sayt tezligi](/blog/sayt-tezligi/) maqolasida bu haqda yozganmiz. Saytingiz va reklama yo‘lini birga ko‘rib chiqish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Sayt buyurtmachisi uchun: qabul chek-listi

Dasturchidan sayt yoki ilova qabul qilayotgan egaga texnik bilim shart emas. AI yordamida 1 soatda chek-list tuzasiz.

```
Mening [tur] biznesim uchun [sayt/ilova] qabul qilyapman. Asosiy maqsad: [ariza / sotuv / yozilish]. Tadbirkor tilida qabul chek-listi tuz: telefondagi ko‘rinish, ariza formasi, to‘lov, sahifa tezligi, o‘zbek va rus tillari, xato sahifalari. Har punktga «qanday tekshiraman» yoz (1 qadam).
```

Keyin chek-listni telefon va kompyuterda, ikki brauzerda o‘zingiz yurib chiqing. Dizayn tomoni uchun [sayt dizayni chek-listi](/blog/sayt-dizayni-chek-list/), narx va buyurtma uchun [sayt narxi](/blog/sayt-narxi/) va [biznes uchun sayt yasash](/blog/sayt-yasash/).

## Vazifa → vosita → odam nimani tekshiradi

| Vazifa | Vosita turi | Odam nimani tekshiradi |
|---|---|---|
| Test-keys qoralamasi | chat-yordamchi | talabga mosligi, «savollar» ro‘yxati |
| Regressiya ro‘yxati | chat-yordamchi | bog‘liq joylarni mahsulotni biluvchi tasdiqlaydi |
| Bag-hisobot | chat-yordamchi | versiya, qadamlar, takrorlanishi |
| Sintetik ma’lumot | chat-yordamchi | real odamga o‘xshamasligi |
| Avtotest | kod muharriri, kod agenti | kodni ishga tushirish, selektor, kutish |
| Log tahlili | chat-yordamchi | maxfiy ma’lumot olib tashlanganmi |

## Shartli misol: bitta reliz uchun vaqt

Shartli misol (raqamlar illyustrativ). Testirovshik 2 haftalik sprintda 12 ta funksiya tekshiradi.

| Ish | Qo‘lda | AI bilan |
|---|---|---|
| 12 ta funksiyaga test-keys (har biri 8 ta holat) | 6 soat | 2,5 soat (qoralama + tahrir) |
| 15 ta bag-hisobot | 3,5 soat | 2 soat |
| Sintetik ma’lumot to‘plami | 1,5 soat | 20 daqiqa |
| 3 ta avtotest | 6 soat | 3,5 soat (kodni sozlash bilan) |
| Jami | 17 soat | taxminan 8,5 soat |

Tejalgan ≈ 8,5 soatni tadqiqiy testga (ya’ni AI o‘ylamagan holatlarga) sarflash eng foydali. Agar shartli 1 soat 150 000 so‘m tursa, tejash ≈ 1,3 mln so‘m; obuna narxini bundan ayiring. AI yozgan holatlarning 100 foizi to‘g‘ri deb o‘ylamang: har biri talabga solishtiriladi.

## AI’ga nima topshirilmaydi

- **Real mijoz ma’lumoti.** Telefon, ism, buyurtma tarixi, to‘lov ma’lumotini test uchun AI’ga bermang; faqat sintetik yozuv.
- **Yakuniy «chiqarish mumkin» qarori.** Reliz qarorini mas’ul odam oladi.
- **Xavfsizlik va to‘lov oqimining yakuniy tekshiruvi.** AI qoralama beradi, lekin to‘lov xavfsizligini qo‘lda va mutaxassis bilan tekshiring.
- **Manbasiz «xato to‘g‘risida» da’vo.** AI bag to‘qishi yoki mavjud bagni yo‘q deb aytishi mumkin ([AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/)).

Umumiy ro‘yxat — [AI’ga nima topshirilmaydi](/blog/ai-ga-topshirmaslik-kerak/). Kasb kelajagi haqida [AI dasturchilarni almashtiradimi](/blog/ai-dasturchilarni-almashtiradimi/) maqolasi: testirovshik uchun xulosa o‘xshash.

## 2 haftalik boshlash rejasi

| Kun | Nima qilasiz |
|---|---|
| 1–2 | Qoidani yozing: nima AI’ga beriladi (talab, sintetik ma’lumot), nima yo‘q (real ma’lumot, kalit) |
| 3–4 | Bitta funksiya uchun test-keys qoralamasi va uni talab bilan solishtirish |
| 5–6 | Bag-hisobot shabloni; 5 ta eski bagni qayta yozib ko‘rish |
| 7–8 | Sintetik ma’lumot to‘plami va uni formada sinash |
| 9–11 | Bitta avtotest qoralamasi; ishga tushirib, tuzatish |
| 12–13 | Regressiya ro‘yxati; bitta relizda sinash |
| 14 | Vaqt hisobi: nima tejaldi, AI qayerda xato qildi |

## Savol-javob

### Testirovshik uchun eng yaxshi AI qaysi?

Bitta «eng yaxshisi» yo‘q. Holat va hisobot matni uchun chat-yordamchi, avtotest uchun kod muharriri yoki agent yaxshiroq. Tanlashda o‘zbek va rus tillarida ishlashi, ma’lumot maxfiyligi va narxni tekshiring.

### AI testirovshikni almashtiradimi?

Test-keys qoralamasi va hisobot matnini AI tezlashtiradi, lekin mahsulotni bilish, xavfni baholash va yangi holatni topish odamda qoladi. Past malakali takroriy ish kamayadi, tahliliy ish ko‘payadi.

### Testirovshik uchun AI kursi kerakmi?

Kurs shart emas: yuqoridagi 6 vazifani o‘z loyihangizda 2 hafta sinash yetarli. Kurs tanlasangiz, amaliy topshirig‘i va yangi vositalar uchun tez yangilanishiga qarang.

### Test uchun real mijoz ma’lumotini AI’ga berish mumkinmi?

Yo‘q. Shaxsga doir ma’lumot qonun bilan himoyalanadi; test uchun sintetik yozuv yaratiladi. Kompaniya qoidasi uchun [kompaniyada AI siyosati](/blog/kompaniya-ai-siyosati/) shablonidan foydalaning.

## Xulosa

AI testirovshikning matn ishini tezlashtiradi: holatlar, hisobot, ma’lumot va avtotest qoralamasi. Kimga ishonish, nimani chiqarish va qayerda xavf borligini esa odam hal qiladi. Sayt yoki ilova buyurtma qilsangiz, ariza yo‘lini ishga tushirishdan oldin tekshiring va reklama yo‘lini Level Marketing’ning bepul auditida ko‘rib chiqing.

## Shu mavzuda yana

- [Dasturchi uchun sun’iy intellekt: vositalar, test va muddatlar](/blog/dasturchi-uchun-suniy-intellekt/)
- [Cursor AI nima: kod muharriri, narxi va xavflari](/blog/cursor-ai-biznes-uchun/)
- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
