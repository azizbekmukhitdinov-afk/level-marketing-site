---
title: SKU nima va artikul qanday tuziladi: tayyor sxema
description: SKU nima va artikul qanday tuziladi: ta’rif, shtrix-koddan farqi, tayyor kod sxemasi, qoidalar va Google Sheets uchun formula.
date: 2026-12-27
slug: sku-nima-va-artikul-qanday-tuziladi
type: article
tags: SKU, artikul, ombor hisobi, assortiment, onlayn do‘kon
key: sku-nima-va-artikul-qanday-tuziladi
rubric: sotuv
cohort: biz3
---

SKU — bu savdoda alohida hisoblanadigan bitta tovar varianti va unga berilgan ichki kod: model, rang, o‘lcham yoki hajm o‘zgarsa, SKU ham o‘zgaradi. Artikul shu kodning yozilishi bo‘lib, uni qisqa, o‘qiladigan bo‘laklardan (toifa, model, rang, o‘lcham) o‘zingiz tuzasiz.

## SKU nima degani

SKU inglizcha «stock keeping unit» — zaxirada yuritiladigan hisob birligi. Bitta futbolka modeli emas, «qora, M o‘lcham» varianti alohida SKU. Shu sababli 3 ta model, 4 ta rang va 5 ta o‘lcham 3 × 4 × 5 = 60 ta SKU beradi. Assortimentni toifalarga bo‘lish va kam sotiladiganini aniqlash haqida [SKU va assortiment boshqaruvi: ABC/XYZ tahlil va o‘lik zaxira](/blog/sku-assortiment-boshqaruvi/) sahifasida yozilgan; bu maqola kodni yaratishga bag‘ishlangan.

## SKU, artikul va shtrix-kod farqi

| Belgi | Kim beradi | Vazifasi | Misol |
|---|---|---|---|
| SKU / artikul | Siz o‘zingiz | Ombor va hisobot ichida tanish | FUT-KL-QR-M |
| Ishlab chiqaruvchi artikuli | Zavod | Zavodga buyurtma berish | TS-204B |
| Shtrix-kod (GTIN) | Ro‘yxat tashkiloti orqali | Skanerda tanish, do‘konlararo | 13 xonali raqam |

Yetkazib beruvchining kodini o‘z kodingiz bilan almashtirmang: ikkalasini ham jadvalda saqlang, shunda qayta buyurtma oson bo‘ladi. Shtrix-kodni o‘zingizdan o‘ylab topmang: rasmiy kod talab qilinsa, u tegishli tashkilotdan olinadi.

## Artikul sxemasi qanday tuziladi

Kod chapdan o‘ngga umumiydan xususiyga boradi: toifa, model, rang, o‘lcham.

| Bo‘lak | Belgi soni | Qiymatlar |
|---|---|---|
| Toifa | 3 | FUT — futbolka, KOS — kostyum, KUR — kurtka |
| Model | 2 | KL — klassik, OV — keng bichim |
| Rang | 2 | QR — qora, OQ — oq, KK — ko‘k |
| O‘lcham | 1–3 | S, M, L, XL yoki 46, 48 |

Natija: FUT-KL-QR-M. Uni ko‘rgan omborchi futbolka, klassik model, qora, M ekanini jadvalsiz tushunadi.

## Kod tuzish qoidalari

1. Kod qisqa bo‘lsin: odatda 8–16 belgi yetadi.
2. O va 0, I va 1 kabi chalkash belgilarni yonma-yon ishlatmang.
3. Bo‘sh joy va maxsus belgilar o‘rniga chiziqcha qo‘ying.
4. Narx, yetkazib beruvchi yoki sana kabi o‘zgaradigan narsani kodga kiritmang.
5. Sotuvdan chiqqan kodni boshqa tovarga qayta bermang.
6. Qoidani bir sahifaga yozib, hamma xodimga bering.

## Google Sheets’da kodni avtomatik yig‘ish

Ustunlar: A — toifa kodi, B — model, C — rang, D — o‘lcham. E ustuniga quyidagini yozing:

```
=UPPER(TEXTJOIN("-"; TRUE; A2; B2; C2; D2))
```

Takrorlangan kodni topish uchun F ustuniga:

```
=IF(COUNTIF(E:E; E2)>1; "TAKROR"; "")
```

Jadval tili sozlamasiga qarab, ajratuvchi vergul yoki nuqtali vergul bo‘ladi. Kirim-chiqim hisobi uchun tayyor tuzilma [Ombor hisobi jadvali namuna: kirim, chiqim, qoldiq](/blog/ombor-hisobi-jadvali-namuna/) sahifasida.

## Level Marketing tajribasi: tovar kodi reklamada ham kerak

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassis. Reklama kabinetlarimiz bo‘yicha elektronika va asbob do‘konlarida o‘rtacha lid narxi 0,39 dollar, mebel va uy tovarlarida 4,39 dollar. Arizalar ko‘p kelganda, xaridor «videodagi anovi modelni» so‘raydi.

Maslahatimiz: har bir reklama videosida yoki izohida artikulni yozing, sotuvchi esa javobda shu kodni ishlatsin. Shunda qaysi model so‘rov keltirayotganini ko‘rasiz. Biz 3 000 ga yaqin o‘z reklama videomizni o‘rganib chiqqanmiz; har bir videoni tovar kodi bilan bog‘lab saqlash keyingi tahlilni yengillashtiradi. Elektronika do‘koniga oid ochiq keys: [iComfort keysi](/blog/keys-icomfort/). Reklama va savdo hisobini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

## Eski tovarlarga kodni qanday berish

Avval ombordagi barcha variantlarni sanab chiqing, takrorlarni birlashtiring, sxemani 10–15 ta tovarda sinang. Keyin kodni yorliqqa bosib, tovarga yopishtiring va jadvalga qoldiqni yozing. Hammasini bir kunda o‘zgartirmang: eski nomni vaqtincha qo‘shimcha ustunda saqlang, sotuvchilar adashmaydi. Kodlash tugagach, tovar javondagi manzil bilan bog‘lansa, qidiruv yanada tezlashadi — [Omborda manzilli saqlash: qanday tashkil etiladi](/blog/omborda-manzilli-saqlash-qanday-tashkil-etiladi/) maqolasini o‘qing.

## Ko‘p uchraydigan xatolar

Bitta tovarga ikki kod berish qoldiqni buzadi. Kodga narx qo‘shish har narx o‘zgarishida qayta yorliqlashga olib keladi. Juda uzun kodni sotuvchi noto‘g‘ri yozadi. Ranglarni har xil qisqartirish (QR, QORA, BLK) filtrni ishlatmaydi. Marketpleysdagi kodni ichki koddan ajratib qo‘ysangiz, lekin moslik jadvalini yuritmasangiz, buyurtmalar aralashadi.

## To‘liq misol: kiyim do‘koni jadvali

Sxema jadvalda shunday ko‘rinadi. Qatorlar shartli misol.

| SKU | Tovar | Rang | O‘lcham | Zavod artikuli | Qoldiq |
|---|---|---|---|---|---|
| FUT-KL-QR-M | Klassik futbolka | qora | M | TS-204B | 14 |
| FUT-KL-QR-L | Klassik futbolka | qora | L | TS-204B | 3 |
| FUT-KL-OQ-M | Klassik futbolka | oq | M | TS-204W | 22 |
| KUR-OV-KK-L | Keng kurtka | ko‘k | L | JK-77 | 5 |

Jadvaldan darhol ko‘rinadiki, qora L deyarli tugagan, oq M esa ko‘p. «Futbolka bor» degan umumiy hisob bu farqni yashiradi va xaridorga noto‘g‘ri javob berishga olib keladi.

## Qoidani jamoaga qanday o‘rgatish

Bir sahifalik lug‘at tuzing: toifa, model va rang kodlari, ikki-uch misol va yangi kod kim tomonidan ochilishi. Yangi tovarni ro‘yxatga faqat bitta mas’ul kiritsin, aks holda bir xil narsaga ikki xil kod paydo bo‘ladi. Haftada bir marta takrorlar formulasini tekshiring. Qabul qilishda xodim yorliqdagi kod bilan hujjatdagi kodni solishtirsin: xato tovar javonga kirmasdan turib topiladi. Yangi xodim uchun eng yaxshi sinov — unga beshta kodni ko‘rsatib, qaysi tovar ekanini aytdirish.

Sxema o‘zgarsa, eski kodlarni darhol o‘chirmang: moslik jadvalini saqlang.

Kodlash tugagach, bir xodimga tasodifiy beshta tovarni kod bo‘yicha toptirib ko‘ring: topilmagan har bir holat sxema yoki yorliqdagi kamchilikni ko‘rsatadi.

## Savol-javob

### Bitta tovar, lekin ikki xil qadoq — bitta SKUmi?
Alohida sotilsa va alohida sanalsa — ikki SKU. Masalan, 1 dona va 6 talik to‘plam.

### Xizmatlarga ham SKU beriladimi?
Hisobot uchun qulay bo‘lsa, ichki kod berish mumkin, lekin bu majburiyat emas.

### Artikulni qancha vaqtda yaratsa bo‘ladi?
Variantlar soniga bog‘liq. Avval sxemani tasdiqlang, keyin formula bilan ommaviy to‘ldiring.

### Rang ko‘p bo‘lsa nima qilaman?
Ranglar lug‘atini tuzing va har biriga bitta 2 belgili kod bering.

## Xulosa

Yaxshi artikul qisqa, o‘zgarmas va tushunarli. Sxemani yozib qo‘ying, takrorni formula bilan tekshiring va har reklama hamda hisobotda shu kodni ishlating.

## Shu mavzuda yana

- [SKU va assortiment boshqaruvi: ABC/XYZ tahlil va o‘lik zaxira](/blog/sku-assortiment-boshqaruvi/)
- [Omborda manzilli saqlash: qanday tashkil etiladi](/blog/omborda-manzilli-saqlash-qanday-tashkil-etiladi/)
- [Ombor hisobi jadvali namuna: kirim, chiqim, qoldiq](/blog/ombor-hisobi-jadvali-namuna/)
