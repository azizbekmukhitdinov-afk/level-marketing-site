---
title: AI bilan tijorat taklifi va follow-up xatlar: shablon, tekshiruv
description: Tijorat taklifi (KP) va follow-up xatlarni AI bilan yozish: brifdan kirish ma’lumotlari, har bir mijozga moslash, prompt shabloni va inson tekshirishi shart bo‘lgan joylar.
date: 2026-12-01
slug: ai-bilan-tijorat-taklifi
type: article
tags: AI, tijorat taklifi, KP, follow-up, B2B
key: ai-bilan-tijorat-taklifi
rubric: sotuv
---

Tijorat taklifi yozish menejerning eng ko‘p vaqt oladigan ishlaridan biri: har bir mijoz uchun alohida hujjat, keyin esa bir necha eslatma xat. AI bu ishni soatlardan daqiqalarga qisqartirishi mumkin — lekin faqat to‘g‘ri kirish ma’lumotlari va qat’iy tekshiruv bilan. Bu maqolada KP va follow-up xatlarni AI bilan qanday yozish, nimani unga ishonish mumkin va nimani albatta odam tekshirishi kerakligini ko‘rib chiqamiz.

## AI nimani tezlashtiradi, nimani emas

AI’ning kuchli tomoni — tuzilma va matn. Zaif tomoni — faktlar va majburiyatlar. KP aynan shu ikkisining aralashmasi, shuning uchun ishni aniq taqsimlang:

| Vazifa | AI | Inson |
|---|---|---|
| Brif yozuvlaridan mijoz muammosini ixcham bayon qilish | yaxshi qiladi | tekshiradi |
| KP tuzilmasi va bo‘limlar matni | yaxshi qiladi | tahrir qiladi |
| Sohaga moslangan misollar va savollar | yaxshi qiladi | tanlaydi |
| Narx, chegirma, to‘lov shartlari | ishonmang | o‘zi yozadi |
| Muddat, kafolat, natija va’dasi | ishonmang | o‘zi yozadi |
| Keyslar va raqamlar | to‘qib chiqarishi mumkin | faqat haqiqiy manbadan |
| Follow-up xat qoralamalari | yaxshi qiladi | yuborishdan oldin o‘qiydi |

Qoida oddiy: AI so‘z yozadi, inson raqam va va’da yozadi. KP’ning umumiy tuzilmasi haqida [tijorat taklifi namunasi](/blog/tijorat-taklifi-namuna/) maqolasida batafsil yozganmiz.

## Kirish ma’lumotlari: brifdan nima olinadi

AI’ga «mebel fabrikasi uchun KP yoz» desangiz, istalgan kompaniyaga mos keladigan umumiy matn olasiz. Shaxsiy KP shaxsiy ma’lumotdan boshlanadi. Har bir mijoz bo‘yicha menejer quyidagilarni yozib qo‘yishi kerak:

- **Mijoz kim:** soha, shahar, kompaniya hajmi, qaror qabul qiluvchi lavozimi.
- **Muammo uning so‘zlari bilan:** uchrashuv yoki qo‘ng‘iroqdagi 2–3 ta iqtibos.
- **Hozirgi holat raqamlarda,** agar mijoz aytgan bo‘lsa: oylik arizalar, o‘rtacha chek, jamoa hajmi.
- **Maqsad va muddat:** nimani va qachongacha xohlaydi.
- **E’tirozlar va xavotirlar:** «oldin urinib ko‘rganmiz», «qimmat», «vaqt yo‘q».
- **Siz taklif qiladigan paket:** narx ro‘yxatingizdagi aniq nom va tarkib.
- **Raqobat holati:** yana kim bilan solishtirmoqda (nomlarsiz, umumiy).

Brif qancha to‘liq bo‘lsa, AI’ning qoralamasi shuncha kam tahrir talab qiladi. Uchrashuvda bu savollarni qanday berish haqida [AI bilan sotuv skripti](/blog/ai-bilan-sotuv-skripti/) maqolasi yordam beradi.

## Prompt shabloni

Quyidagi shablonni jamoangiz uchun saqlab qo‘ying va har safar faqat qavs ichidagi qismlarni almashtiring:

```
Sen B2B sotuv bo‘yicha tajribali menejersan. Quyidagi brif asosida
tijorat taklifi qoralamasini yoz.

Brif: [mijoz haqida yozuvlar]
Bizning paket: [nom va tarkib, narxsiz]
Mijoz tili: [o‘zbek / rus], uslub: [rasmiy / samimiy]

Tuzilma:
1. Mijoz vaziyati va muammosi (uning so‘zlari bilan, 3–4 gap)
2. Biz taklif qiladigan yechim va bosqichlar
3. Mijoz nimani oladi: natija emas, bajariladigan ishlar ro‘yxati
4. Uning e’tirozlariga javob: [e’tirozlar]
5. Keyingi qadam: aniq sana bilan uchrashuv

Qoidalar:
- Narx, chegirma, muddat va kafolatni yozma, joyini [NARX], [MUDDAT] deb qoldir.
- Brifda bo‘lmagan raqam, keys yoki faktni o‘ylab topma.
- 1 sahifadan oshmasin. Umumiy maqtov so‘zlarini ishlatma.
```

Ikki qoida eng muhim: narx o‘rniga belgi qoldirish va fakt o‘ylab topmaslik. Bular bo‘lmasa, AI «30% o‘sish kafolatlanadi» kabi jumlani bemalol yozib qo‘yadi. Boshqa sotuv promptlari [marketing uchun 50 ta tayyor prompt](/blog/marketing-uchun-promptlar/) to‘plamida bor.

## Qoralama bilan qanday ishlash

AI’ning birinchi qoralamasi — xomashyo, tayyor hujjat emas. Ish sikli uch qadamdan iborat. Avval matnni mijoz ko‘zi bilan o‘qing va u «bu biz haqimizda emas» deyishi mumkin bo‘lgan joylarni belgilang. Keyin AI’ga aniq izoh bering: «ikkinchi xatboshi juda umumiy, brifdagi 120 ta ariza raqamini ishlat», «uchinchi bandni olib tashla, u paketda yo‘q». «Yaxshiroq qil» degan umumiy so‘rov odatda o‘sha matnni boshqa so‘zlar bilan qaytaradi. Oxirida belgilar o‘rniga narx va muddatni narx ro‘yxatidan qo‘lda qo‘ying. Ikki marta tahrirdan keyin ham matn mos kelmasa, muammo deyarli har doim brifda — uchrashuv yozuvlariga qayting yoki mijozga aniqlashtiruvchi savol bilan qo‘ng‘iroq qiling.

## Moslash: haqiqiy va soxta

AI bilan «shaxsiylashtirish» oson ko‘rinadi: mijoz nomini va sohasini qo‘yasiz — tayyor. Bu soxta moslash, mijoz uni darhol sezadi. Haqiqiy moslash uch darajada bo‘ladi:

| Daraja | Nima o‘zgaradi | Misol |
|---|---|---|
| Soha | atamalar, mavsum, tipik muammolar | o‘quv markazi uchun — sentabr va yanvar qabul davri |
| Kompaniya | ularning raqamlari va vaziyati | «oyiga 120 ariza, ularning yarmi javobsiz qolmoqda» |
| Shaxs | qaror qabul qiluvchining xavotiri | moliya direktori uchun — to‘lov tartibi va hisobot |

Uchinchi daraja eng kuchli, lekin uni faqat brifdan olish mumkin. Shuning uchun uchrashuvdan keyin 5 daqiqa ichida yozuv qilish — AI’dan ham muhimroq odat.

## Follow-up xatlar

KP yuborilgandan keyin sotuvning katta qismi aynan eslatmalarda hal bo‘ladi. AI bu yerda ayniqsa foydali: har bir xat yangi qiymat berishi kerak, bir xil «ko‘rib chiqdingizmi?» emas.

Shartli ketma-ketlik:

- **1-kun.** Qisqa xat: KP biriktirilgan, uchrashuvdagi asosiy 2 fikr, keyingi qadam sanasi.
- **3-kun.** Mijozning e’tiroziga javob beradigan bitta foydali material yoki hisob-kitob.
- **7-kun.** Qo‘ng‘iroq va qisqa xat: «qaysi savol ochiq qoldi?»
- **14-kun.** Variant taklifi: kichikroq paket yoki bosqichma-bosqich boshlash.

AI’dan har bir xat uchun alohida maqsad bilan qoralama so‘rang va avvalgi xatlar matnini bering — shunda u takrorlamaydi. Kunlar bo‘yicha batafsil jadval [follow-up kadensiyasi](/blog/follow-up-kadensiyasi/) va [B2B taklifdan keyingi aloqa](/blog/b2b-taklifdan-keyingi-aloqa/) maqolalarida.

## Inson nimani tekshiradi

AI yozgan KP yuborishdan oldin bu ro‘yxatdan o‘tishi kerak. Uni menejer emas, boshqa odam — rahbar yoki hamkasb tekshirsa, yaxshiroq.

| Tekshiruv | Nima uchun |
|---|---|
| Narx va chegirma narx ro‘yxatiga mosmi | AI eski yoki «chiroyli» raqam qo‘yishi mumkin |
| Muddat va bosqichlar real bajariladimi | va’da qilingan muddat shartnomaga o‘tadi |
| Natija va’dasi yo‘qmi | «sotuv 2 baravar oshadi» — majburiyat |
| Keys va raqamlar haqiqiymi, ruxsat bormi | o‘ylab topilgan keys obro‘ni buzadi |
| Mijoz nomi, ism va lavozim to‘g‘rimi | boshqa mijozning nomi qolib ketishi tez-tez uchraydi |
| Til va ohang | o‘zbek tilidagi grammatikani alohida o‘qing |
| Ilovalar va havolalar ishlaydimi | eski fayl yoki yopiq havola |

Narx bo‘yicha savol tug‘ilsa, chegirma o‘rniga almashinuvni taklif qilish haqida [narx bo‘yicha muzokara](/blog/narx-boyicha-muzokara/) maqolasini o‘qing.

## Shartli misol: vaqt va natija

Shartli misol. Uskuna yetkazib beruvchi kompaniyada 2 menejer oyiga 20 ta KP yuboradi. Qo‘lda bitta KP va 3 ta follow-up xat taxminan 3 soat oladi.

| Ko‘rsatkich | AI’siz | AI bilan |
|---|---|---|
| Bitta KP + 3 xat | 3 soat | 1 soat (40 daqiqa qoralama va tahrir, 20 daqiqa tekshiruv) |
| Oyiga sarflangan vaqt | 60 soat | 20 soat |
| Bo‘shagan vaqt | — | 40 soat |
| Bo‘shagan vaqtdan qo‘shimcha uchrashuvlar (har biri 4 soat tayyorgarlik bilan) | — | 10 tagacha |

Bu yerda asosiy foyda — tezroq KP emas, balki menejerning ko‘proq mijoz bilan gaplashishi. Agar bo‘shagan vaqt yana yozishmalarga ketsa, AI hech narsa bermaydi. Shuning uchun AI joriy qilishda menejerning haftalik uchrashuvlar rejasini ham oshiring.

## Maxfiylik

Brifda mijozning ichki raqamlari, shartnoma shartlari va kontaktlari bo‘ladi. Ularni shaxsiy bepul AI akkauntiga qo‘yishdan oldin xizmatning ma’lumotlardan foydalanish sozlamalarini tekshiring, iloji bo‘lsa biznes tarifidan foydalaning va telefon raqamlarini promptga qo‘shmang — KP uchun ular kerak emas. Huquqiy tomoni haqida [AI va qonun](/blog/ai-va-qonun/) maqolasida.

## Ko‘p uchraydigan xatolar

- **Bir prompt — hamma mijoz uchun.** Natijada 20 ta bir xil KP, faqat nomi boshqa.
- **AI yozgan narx tekshirilmaydi.** Mijoz pastroq narxni ko‘rsa, uni talab qiladi.
- **Juda uzun KP.** AI ko‘p yozishni yaxshi ko‘radi; bir sahifa chegarasini qo‘ying.
- **Umumiy maqtov.** «Bozorda yetakchi», «yuqori sifat» — AI matnining belgisi. Ularni dalillar bilan almashtiring.
- **Follow-up’lar AI uslubida bir xil.** Har bir xat yangi fikr bilan bo‘lishi kerak.

## Savol-javob

### Mijoz KP AI bilan yozilganini sezadimi?

Agar matn umumiy va maqtovga to‘la bo‘lsa — ha. Agar unda mijozning o‘z so‘zlari, raqamlari va aniq keyingi qadam bo‘lsa, kim yozgani muhim emas. Sezilmaslik brif sifatiga bog‘liq.

### Rus va o‘zbek tilidagi KP’ni AI teng yaxshi yozadimi?

Rus tilida odatda silliqroq chiqadi. O‘zbek tilidagi matnda imlo, atamalar va rasmiy uslubni alohida tekshiring; kerak bo‘lsa avval rus tilida yozdirib, keyin tahrir bilan tarjima qiling.

### KP shablonini AI’ga bir marta o‘rgatsa bo‘ladimi?

Ko‘p xizmatlarda doimiy ko‘rsatmalar yoki loyiha papkasi bor: u yerga tuzilma, uslub qoidalari va paketlar tavsifini bir marta yuklaysiz. Narx ro‘yxatini u yerga qo‘ysangiz ham, narxni baribir qo‘lda tekshiring.

### Follow-up xatlarni avtomatik yuborish mumkinmi?

Texnik jihatdan mumkin, lekin B2B’da xavfli: mijoz javob bergan bo‘lsa ham eslatma ketishi mumkin. Qoralamani AI yozsin, yuborish tugmasini esa menejer bossin.

## Xulosa

AI tijorat taklifi bilan ishlashni tezlashtiradi, lekin uning sifati brifga va tekshiruvga bog‘liq. So‘zni AI yozadi, narx, muddat va va’dani inson yozadi va tekshiradi. Arizadan KP’gacha bo‘lgan yo‘lingizda qayerda mijozlar yo‘qolayotganini ko‘rmoqchi bo‘lsangiz, Level Marketing’ning bepul auditiga yoziling.

## Shu mavzuda yana

- [Tijorat taklifi namunasi: sotadigan KP tuzilmasi va shablon](/blog/tijorat-taklifi-namuna/)
- [B2B taklifdan keyingi aloqa: KP yuborilgandan keyin nima qilish](/blog/b2b-taklifdan-keyingi-aloqa/)
- [AI bilan sotuv skripti va e’tirozlarga javob](/blog/ai-bilan-sotuv-skripti/)
