---
title: IRR nima: ichki daromad normasi va hisoblash misoli
description: IRR nima: ichki daromad normasining ta’rifi, qo‘lda va Excel’da hisoblash, kredit foizi bilan solishtirish, NPV’dan farqi va xato qiladigan holatlar.
date: 2026-12-25
slug: irr-nima
type: article
tags: IRR, ichki daromad normasi, investitsiya, moliya
key: irr-nima
rubric: biznes
cohort: biz
---

IRR (ichki daromad normasi) — loyihaning sof joriy qiymati (NPV) nolga teng bo‘ladigan yillik diskont stavkasi. Oddiy aytganda, u sarmoyangiz loyiha ichida necha foizga ishlayotganini ko‘rsatadi. IRR kredit foizi yoki talab qilingan daromaddan yuqori bo‘lsa, loyiha ko‘rib chiqishga arziydi.

## IRR formulasi

IRR uchun alohida tayyor formula yo‘q: quyidagi tenglamadagi r noma’lum qidiriladi.

0 = −I0 + CF1 / (1 + r) + CF2 / (1 + r)² + … + CFn / (1 + r)ⁿ

Bu yerda I0 — boshlang‘ich sarmoya, CF — yillik sof pul oqimi. Tenglama odatda sinov usuli yoki dastur yordamida yechiladi. Qiymatni bugungi kunga keltirish mantig‘i [diskontlash](/blog/diskontlash-nima/) maqolasida.

## IRR hisoblash misoli so‘mda

Shartli misol: kofe nuqtasiga 150 mln so‘m kiritiladi va uch yilda 60, 80 va 90 mln so‘m sof pul kutiladi. Ikki stavkada NPV hisoblaymiz.

| Stavka | 1-yil | 2-yil | 3-yil | NPV, mln so‘m |
|---|---|---|---|---|
| 20% | 50,0 | 55,6 | 52,1 | +7,6 |
| 25% | 48,0 | 51,2 | 46,1 | −4,7 |

NPV musbatdan manfiyga o‘tgani uchun IRR 20% va 25% orasida. Taxminiy chiziqli hisob: 20 + 5 × 7,6 / (7,6 + 4,7) ≈ 23%. Dastur ham taxminan 23% beradi.

Demak, pul 18% li kredit bilan olinsa, zaxira bor; 28% li qarz bilan esa loyiha zarar keltiradi.

## IRR’ni Excel’da qanday hisoblash mumkin

Excel va Google Sheets’da IRR funksiyasi sarmoyani manfiy son sifatida talab qiladi. A1:D1 kataklariga −150, 60, 80, 90 yozing va quyidagini kiriting:

=IRR(A1:D1)

Oqimlar notekis sanalarda bo‘lsa, XIRR funksiyasidan foydalaning: u har bir summaning aniq sanasini hisobga oladi. Oylik oqimlar kiritilsa, IRR oylik chiqadi, uni yillik natija bilan adashtirmang.

## Level Marketing tajribasi: reklamaga kiritilgan pulni qanday o‘lchash

IRR uzoq muddatli loyiha uchun qulay, reklama esa odatda haftalar ichida qaytishi kutiladi. Shu sababli reklamani foizli stavka bilan emas, zanjir bilan tekshirish foydali: xarajat → lid → sotuv → marja. Level Marketing — 25 dan ortiq mutaxassisi bor Toshkent agentligi; biz Meta’da 600 000 dollardan ortiq reklama byudjetini boshqarganmiz.

Kabinetlarimiz bo‘yicha o‘rtacha lid narxi ta’limda 1,59 dollar, ko‘chmas mulk va qurilishda 2,02 dollar atrofida. Bu lid narxi, sotuv narxi emas. Yangi filial yoki yo‘nalish IRR’ini hisoblayotganda lid narxini shunday taxmin sifatida olib, konversiyani o‘zingizning sotuv bo‘limingiz ma’lumotidan qo‘ying. Bizning ish tartibimizda strategiya reja va haqiqatni solishtirish bilan boshlanadi — IRR jadvalida ham har oy reja yoniga fakt ustuni qo‘shishni maslahat beramiz. Raqamlaringizni birga ko‘rish uchun [bepul audit](/ariza/) bor.

## IRR va NPV farqi

IRR foizni, [NPV](/blog/npv-nima/) esa pulni ko‘rsatadi, va ular ikki loyihani turlicha tartiblashi mumkin.

| Loyiha | Sarmoya | 1-yil | 2-yil | IRR | NPV (20%) |
|---|---|---|---|---|---|
| A: kichik | 50 mln | 40 mln | 35 mln | ≈ 33% | 7,6 mln |
| B: katta (3 yil: 160, 170, 150) | 300 mln | 160 mln | 170 mln | ≈ 28% | 38,2 mln |

A loyihasining foizi yuqori, ammo B besh barobar ko‘p qiymat qo‘shadi. Pulingiz yetsa va boshqa variant bo‘lmasa, B foydaliroq bo‘lishi mumkin.

## IRR qachon adashtiradi

IRR uch holatda ehtiyotkorlik talab qiladi:

1. Oqim ishorasi bir necha marta o‘zgarsa (masalan, o‘rtada katta ta’mir), bir nechta IRR chiqishi mumkin.
2. Loyiha hajmlari juda farqli bo‘lsa, yuqori foiz kichik summani yashiradi.
3. Funksiya oraliq daromadni ham shu IRR stavkasida qayta kiritiladi deb faraz qiladi; yuqori IRR’larda bu haqiqatdan uzoq.

Qaror uchun IRR yonida NPV va qoplanish muddatini ham qo‘ying. Sarmoya turlari va oddiy rentabellik uchun [investitsiya nima](/blog/investitsiya-nima/) maqolasiga qarang.

## IRR asosida qaror qabul qilish jadvali

Foizning o‘zi yetarli emas, uni taqqoslash nuqtasi bilan o‘qing.

| Vaziyat | Ma’nosi | Harakat |
|---|---|---|
| IRR kredit foizidan ancha yuqori | Zaxira bor | NPV va likvidlikni tekshiring |
| IRR kredit foiziga yaqin | Zaxira yo‘q | Shartlarni qayta muzokara qiling |
| IRR kredit foizidan past | Loyiha qiymat yo‘qotadi | Rad eting yoki modelni o‘zgartiring |
| Ikki xil IRR chiqdi | Oqim ishorasi o‘zgargan | NPV bilan baholang |

## Hisobga tushadigan sof pul oqimini qanday tayyorlash

IRR natijasi kiritilgan raqamlar sifatiga bog‘liq. Avval sotuvni oylik yoki choraklik ko‘rinishda taxmin qiling, so‘ng xomashyo, ijara, ish haqi, reklama va soliqlarni ayiring. Uskunani sotish mumkin bo‘lsa, qoldiq qiymatni oxirgi davrga qo‘shing, aylanma mablag‘ qaytsa, uni ham shu yerda qaytarib yozing.

Eng katta xavf — sotuvning kechikishi. Shartli misol: kofe nuqtasi birinchi yilda 60 emas, 40 mln so‘m bersa, butun IRR keskin pasayadi, chunki erta pullar hisobda eng og‘ir vaznga ega. Shuning uchun birinchi yil taxminini alohida tekshiring: joyni kuzating, o‘xshash nuqtalar narxini o‘rganing, kichik oldindan buyurtma yoki sinov savdosi o‘tkazing. Loyiha kechikib ochilish xavfini ham hisobga oling: ijara to‘lanaveradi, tushum esa hali yo‘q. Bunday davrni jadvalga manfiy oqim sifatida kiriting.

## Qisqa tekshiruv ro‘yxati

1. Sarmoyaga ta’mir, uskuna va boshlang‘ich zaxira kiritilganmi?
2. Oqimlar sof pul bo‘yichami, foyda bo‘yicha emasmi?
3. Kredit foizi bilan IRR bir xil davr (yillik) bo‘yicha solishtirilyaptimi?
4. Pessimistik ssenariyda IRR qanchaga tushadi?

## Kichik biznes uchun IRR qachon kerak emas

Agar sarmoya bir-ikki oyda qaytadigan bo‘lsa, masalan mavsumiy tovar partiyasi, yillik IRR juda katta va chalg‘ituvchi son beradi. Bunday holatda oddiyroq hisob foydaliroq: partiya uchun sof foyda, pul necha kunda qaytishi va sotilmay qolgan tovar ulushi. IRR esa uskuna, yangi filial, ta’mir yoki franshiza kabi bir necha yil pul keltiradigan qarorlarga mos keladi. Ikki holatda ham natijani qog‘ozga yozing va olti oydan keyin fakt bilan solishtiring: keyingi prognozingiz shunda aniqroq bo‘ladi.

## Savol-javob

### IRR qancha bo‘lsa yaxshi?
Universal chegara yo‘q. U kredit foizingiz, muqobil daromad va loyiha tavakkalidan yuqori bo‘lishi kerak.

### IRR va ROI bir narsami?
Yo‘q. ROI umumiy foydani sarmoyaga bo‘ladi va vaqtni hisobga olmaydi; IRR esa pul qachon kelishini inobatga oladi.

### IRR manfiy bo‘lishi mumkinmi?
Ha, agar tushumlar yig‘indisi sarmoyani ham qaytarmasa. Bunday loyihada stavkani tanlash emas, biznes modelni o‘zgartirish kerak.

## Xulosa

IRR loyihaning «ichki foizi»ni tez ko‘rsatadi va kredit narxi bilan solishtirishga qulay. Ammo yakuniy qarorni NPV, qoplanish muddati va sotuv taxminining asosliligi bilan birga chiqaring.

## Shu mavzuda yana

- [Investitsiya nima: turlari, ROI formulasi va misol](/blog/investitsiya-nima/)
- [Investorga pitch: tuzilma, slaydlar va biznesni baholash](/blog/investorga-pitch/)
- [Unit-ekonomika: reklamaga qancha to‘lash mumkinligini qanday bilish](/blog/unit-ekonomika/)
