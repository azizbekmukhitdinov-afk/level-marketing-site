---
title: Model distillyatsiyasi nima: katta modeldan kichigiga
description: Model distillyatsiyasi nima, o‘qituvchi va o‘quvchi modellar, fine-tuning’dan farqi, qachon tejamli, so‘mda hisob misoli va litsenziya shartlari.
date: 2026-12-25
slug: model-distillyatsiyasi-nima
type: article
tags: distillyatsiya, kichik model, AI xarajati, o‘qitish
key: model-distillyatsiyasi-nima
rubric: biznes
cohort: biz
---

Model distillyatsiyasi — bu katta va qimmat AI modelning («o‘qituvchi») javoblaridan foydalanib, kichikroq va arzonroq modelni («o‘quvchi») o‘qitish. Maqsad — ma’lum vazifada sifatni imkon qadar saqlab, tezlik va xarajatni yaxshilash. Natijada javob tezroq va arzonroq chiqadi, lekin model torroq ishlarga moslashadi.

## Distillyatsiya qanday ishlaydi

G‘oya [2015-yilgi ilmiy ishda](https://arxiv.org/abs/1503.02531) Hinton va hamkasblari tomonidan keng yoritilgan: o‘quvchi faqat to‘g‘ri javobni emas, o‘qituvchining har variantga bergan ehtimollarini ham o‘rganadi. Zamonaviy amaliyotda ko‘pincha katta modelning tayyor javoblari to‘planadi va kichik model shu juftliklarda moslanadi.

| Bosqich | Nima qilinadi |
|---|---|
| 1. Vazifa | Aniq ishni tanlash |
| 2. Namunalar | Katta modelga savollar berish |
| 3. Tekshiruv | Xato javoblarni olib tashlash |
| 4. O‘qitish | Kichik modelni moslash |
| 5. Sinov | Alohida savollarda solishtirish |

## Fine-tuning, LoRA va distillyatsiya farqi

Fine-tuning — modelni o‘z ma’lumotingizga moslash. LoRA — buni kichik adapter bilan tejamli qilish. Distillyatsiya esa ma’lumot manbasi katta model ekanini bildiradi va maqsad kichik model olish. Uchchovi birga ishlatilishi ham mumkin.

| Usul | Ma’lumot manbasi | Natija |
|---|---|---|
| Fine-tuning | Sizning namunalaringiz | Moslashgan model |
| Distillyatsiya | Katta model javoblari | Kichik, arzon model |
| RAG | Hujjatlar | Fakt bilan javob |

## Nega kichik model kerak

Javob tezroq keladi, har so‘rov arzonroq, o‘z serveringizda ishlatish imkoni kengayadi va ma’lumot tashqariga chiqmasligi mumkin. Kamchiligi: kichik model tor vazifada yaxshi, umumiy savollarda zaif.

## Shartli hisob: qachon o‘zini oqlaydi

Faraz qilaylik, oyiga 200 000 so‘rov bor. Katta modelda bir so‘rov 100 so‘m, kichigida 20 so‘m tursin (shartli).

| Ko‘rsatkich | Hisob | Oyiga |
|---|---|---|
| Katta model | 200 000 × 100 | 20 000 000 so‘m |
| Kichik model | 200 000 × 20 | 4 000 000 so‘m |
| Farq | | 16 000 000 so‘m |

Endi tayyorlash va qo‘llab-quvvatlash xarajatini ayiring: u bir martalik 40 000 000 so‘m bo‘lsa, taxminan 2,5 oyda qoplanadi. So‘rov kam bo‘lsa, distillyatsiya foyda bermaydi. Narxlarni rasmiy sahifadan oling: [AI API bo‘yicha](/blog/ai-api-biznes-uchun/) qanday hisoblanishi tushuntirilgan.

## Litsenziya va qoidalar

Ko‘p xizmat shartlari o‘z modeli javoblaridan raqobatchi model o‘qitishni cheklaydi. Boshlashdan oldin foydalanish shartlari va ochiq model litsenziyasini o‘qing. Mijoz ma’lumoti o‘qitish to‘plamiga tushmasligi ham muhim.

## Boshlashdan oldin nimani hisoblash kerak

To‘rt raqamni yozing: oylik so‘rov soni, hozirgi bir so‘rov narxi, bir martalik tayyorlash xarajati va oylik qo‘llab-quvvatlash. Shartli misol: oyiga 16 000 000 so‘m tejaldi, qo‘llab-quvvatlash 4 000 000 so‘m bo‘lsa, sof foyda 12 000 000 so‘m, 40 000 000 so‘mlik bir martalik xarajat esa 2,5 emas, taxminan 3,3 oyda qoplanadi. Hajm barqaror bo‘lmasa, yarim yuklama bilan ham hisoblab ko‘ring.

## Level Marketing tajribasi: avval xarajatni o‘lchang

Biz Toshkentda 3 yildan beri ishlaydigan marketing agentligimiz, 600 000 dollardan ortiq reklama byudjetini boshqarganmiz. Reklamada har so‘mni hisoblash odatimiz bor va AI xarajatiga ham shunday qarashni maslahat beramiz: avval bir oylik so‘rovlar soni, har biri qiymati va natijasini yozing.

Ko‘p kichik biznesda so‘rov hajmi kichik bo‘lgani uchun distillyatsiya emas, oddiy prompt va hujjat bazasi yetadi. Masalan, ko‘p savol-javob uchun [Dify AI](/blog/dify-ai-biznes-uchun/) kabi vositalar kod yozmasdan boshlash imkonini beradi. Marketingingizdagi takroriy ishlarni ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Yana bir maslahat: arzon modelga o‘tishdan oldin javob sifati tushsa, qaysi xato sizga qimmatga tushishini yozib qo‘ying. Narx noto‘g‘ri aytilgan bitta javob tejalgan so‘rov pulidan qimmat bo‘lishi mumkin. Boshlashdan oldin kutilgan natijani bir gap bilan yozib qo‘yish ham foydali.

## Qachon tanlash kerak

1. So‘rovlar ko‘p va bir xil turda.
2. Tezlik muhim.
3. Ma’lumot kompaniyadan chiqmasligi kerak.
4. Sifatni o‘lchaydigan sinov bor.
5. Texnik mutaxassis mavjud.

Shu shartlardan biri bo‘lmasa, avval tayyor modellarning arzon variantini sinab ko‘ring.

## Ko‘p uchraydigan xatolar

O‘qituvchi xatosini tekshirmay o‘tkazib yuborish, sinov savollarini o‘qitish to‘plamiga qo‘shib yuborish, narxni faqat so‘rov bo‘yicha hisoblab, mutaxassis va serverni unutish. Model yangilanganda jarayonni qaytadan baholang.

## Misol: murojaatlarni toifalash

Shartli kompaniya har kuni 1 000 ta mijoz xabarini to‘rt toifaga ajratadi: narx, yetkazib berish, shikoyat va boshqa. Hozir buni katta model bajaradi. Distillyatsiya rejasi quyidagicha.

1. Turli kunlardan 5 000 ta xabar yig‘iladi va shaxsiy ma’lumot o‘chiriladi.
2. Katta model har biriga toifa qo‘yadi.
3. Xodim tasodifiy 500 tasini tekshirib, xatolarni tuzatadi.
4. Kichik model shu juftliklarda moslanadi.
5. Oldin ko‘rilmagan 500 ta xabarda ikkala model solishtiriladi.

| Ko‘rsatkich (shartli) | Katta model | Kichik model |
|---|---|---|
| To‘g‘ri toifa | 470 / 500 | 455 / 500 |
| Topilgan shikoyatlar | 48 / 50 | 41 / 50 |
| Javob vaqti | 3 soniya | 1 soniya |

Umumiy farq atigi 3 foiz, lekin shikoyatlarning yettitasi ko‘proq o‘tib ketyapti. Bu holatda yechim: shikoyatga oid namunalarni ko‘paytirish yoki shubhali xabarlarni katta modelga yuborish. Yakuniy qarorni bitta umumiy foizga qarab emas, biznes uchun qimmat toifaga qarab chiqaring.

## Aralash sxema: ikkalasi birga

Ko‘p holda hammasini kichik modelga o‘tkazish shart emas. Oddiy so‘rovlar kichik modelga, ishonch past yoki mavzu nozik bo‘lsa, katta modelga yoki odamga boradi. Shartli misol: so‘rovlarning 80 foizi kichik modelda (20 so‘m), 20 foizi kattasida (100 so‘m) bo‘lsa, o‘rtacha narx 36 so‘m chiqadi. Bu to‘liq katta modeldan ancha arzon va xavfi pastroq.

## Savol-javob

### Distillyatsiya sifatni yo‘qotadimi?

Odatda qisman; qancha yo‘qolishini o‘z sinovingizda o‘lchang.

### Uni kompyuterda qilsa bo‘ladimi?

Kichik modellar uchun ba’zan mumkin, lekin grafik protsessor kerak bo‘ladi.

### Ochiq modellar distillyatsiya qilinganmi?

Ayrimlari shunday e’lon qilinadi; har bir model kartasini tekshiring.

### O‘zbek tilida ishlaydimi?

O‘zbekcha namunalar sifatiga bog‘liq; alohida sinang.

## Xulosa

Distillyatsiya katta modelning bilimini kichik va tejamli modelga ko‘chirish usuli. U faqat hajm katta va vazifa tor bo‘lganda o‘zini oqlaydi.

## Shu mavzuda yana

- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [Dify AI nima: narxi, self-host va xodimlar uchun bilim bazasi](/blog/dify-ai-biznes-uchun/)
- [Sun’iy intellekt nima: tadbirkor uchun oddiy tilda](/blog/suniy-intellekt-nima/)
