---
title: A/B test natijasini ChatGPT bilan hisoblash
description: A/B test natijasini ChatGPT bilan hisoblash: tayyor prompt, konversiya va p-qiymat misoli, namuna hajmi, tekshiruv va ko‘p uchraydigan xatolar.
date: 2026-12-27
slug: a-b-test-natijasini-chatgpt-bilan-hisoblash
type: article
tags: A/B test, ChatGPT, statistika, konversiya
key: a-b-test-natijasini-chatgpt-bilan-hisoblash
rubric: target
cohort: biz3
---

A/B test natijasini ChatGPT bilan hisoblash uchun ikki variantning tashrif (yoki ko‘rsatish) va harakat sonini bering, konversiya, farq, p-qiymat va ishonch oralig‘ini formulalari bilan so‘rang. Keyin bitta qatorni o‘zingiz tekshiring. ChatGPT hisoblaydi, lekin test to‘g‘ri o‘tkazilganmi, buni siz baholaysiz.

## Hisobdan oldin nimani aniqlash kerak

Uch narsani testni boshlashdan oldin yozing: asosiy ko‘rsatkich (masalan ariza konversiyasi), qancha farq sizga muhim va test qachon tugaydi. Natijani har kuni ko‘rib, «yoqqan paytda» to‘xtatish soxta g‘olib chiqarishga olib keladi. Atamalar oddiy tilda [Statistik ahamiyatlilik: p-value oddiy tilda va soxta g‘oliblar](/blog/statistik-ahamiyatlilik/) maqolasida.

## Tayyor prompt

> A/B test natijasini hisobla. A: [tashrif] tashrif, [ariza] ariza. B: [tashrif] tashrif, [ariza] ariza. Har birining konversiyasini, mutlaq va nisbiy farqni, ikki proporsiyali z-testning z va ikki tomonlama p-qiymatini, farqning 95 % ishonch oralig‘ini formula bilan ko‘rsat. Kod bilan hisobla. 80 % quvvat va 5 % daraja uchun shu farqni aniqlashga kerakli hajmni ham ber. Xulosani «g‘olib bor / hali yetarli emas» ko‘rinishida yoz va farazlaringni ayt.

## Misol hisob

Quyidagi raqamlar shartli misol.

| Variant | Tashrif | Ariza | Konversiya |
|---|---|---|---|
| A (eski sarlavha) | 2 000 | 80 | 4,0 % |
| B (yangi sarlavha) | 2 000 | 104 | 5,2 % |

Mutlaq farq 1,2 foiz punkti, nisbiy farq 30 %. Birlashgan ulush 184 / 4 000 = 4,6 %. Standart xato taxminan 0,00662, z ≈ 1,81, ikki tomonlama p ≈ 0,07. Farqning 95 % oralig‘i taxminan −0,1 dan +2,5 foiz punktigacha. Xulosa: 30 % o‘sish katta ko‘rinsa ham, 5 % darajada hali isbot yo‘q. Shu farqni 80 % quvvat bilan aniqlash uchun har variantga taxminan 4 800 tashrif kerak bo‘ladi, bizda esa 2 000 ta.

Demak, qaror: testni oldindan belgilangan hajmgacha davom ettirish, shartni o‘zgartirmaslik.

## Level Marketing tajribasi: reklama testida nimani o‘lchaymiz

Level Marketing — Toshkentdagi marketing agentligi. Biz o‘z reklama videolarimizdan taxminan 3 000 tasini transkripsiya qilib, birinchi soniyalarda ushlab qolish, oxirigacha ko‘rish va lid narxini solishtirganmiz. Shundan amaliy maslahat: bitta ko‘rsatkichga (masalan ko‘rishga) emas, pul bilan bog‘liq natijaga qarang. Kreativ ko‘p ko‘rilgan, ammo arizasi qimmat bo‘lishi mumkin.

Meta reklama kabinetlarida 600 000 dollardan ortiq byudjetni boshqarganmiz, shuning uchun kichik testda «g‘olib»ga darhol byudjet ko‘chirmaslikni maslahat beramiz. Lid narxi sohaga bog‘liq: klinikalarda reklama kabinetlarimiz bo‘yicha o‘rtacha 0,49 dollar, ko‘chmas mulkda 2,02 dollar, demak kerakli test byudjeti ham turlicha. Bu reklama ko‘rsatkichlari, sotuv emas. Yana bir qoidamiz: arizaga 30 daqiqa ichida javob beramiz. Test davomida qo‘ng‘iroq tartibini variantlar orasida o‘zgartirmang, aks holda farq kreativdan emas, sotuvchidan chiqadi. Testlaringizni birga rejalashtirish uchun [bepul auditga yoziling](/ariza/).

## Sinovdan oldin ma’lumotni tozalash

ChatGPT axlatni ham ehtiyotkorlik bilan hisoblab beradi, shuning uchun avval ma’lumotni ko‘ring. O‘z arizalaringizni va xodimlarning sinov kliklarini chiqaring. Bir odamning ikki marta yuborgan arizasini bitta deb sanang. Ikki variant bir xil kunlarda va bir xil auditoriyaga ko‘rsatilganini tekshiring. Trafik taxminan teng bo‘lingan bo‘lishi kerak: 2 000 va 900 kabi katta nomutanosiblik texnik xato belgisi.

So‘rovga bitta qator qo‘shing: «Avval guruhlar hajmi teng taqsimlanganini tekshir va shubhali joyni ayt, keyin hisobla». Model hisobga tashlanmasdan oldin savol bergani foydaliroq.

## Ko‘rsatkich tanlash

Lending testida odatda ariza konversiyasi, reklama kreativida esa bosish yoki ariza narxi asosiy bo‘ladi. Bosish ko‘payib, ariza kamayishi mumkin. Shuning uchun yakuniy qaror sotuvga yaqin ko‘rsatkichga qarab chiqsin: sifatli lid yoki sotuv. Bunday ko‘rsatkichda hajm kichik bo‘ladi, demak test uzoqroq davom etadi. Oldindan hisoblang va sabr qilishga tayyor bo‘ling.

## Natijani qanday tekshirish

ChatGPT javobidagi raqamlarni uch yo‘l bilan tekshiring. Konversiyani qo‘lda hisoblang: 104 / 2 000 = 5,2 %. Modeldan ishlatgan kodini ko‘rsatishni so‘rang. Bir xil hisobni jadvalda qaytaring yoki boshqa kalkulyatorda solishtiring. p-qiymat «g‘olib ehtimoli» emas: 0,07 bu «B 93 % yaxshiroq» degani emas. Bu farq bo‘lmagan holda shunday yoki kattaroq natija chiqish ehtimoli.

## Ko‘p uchraydigan xatolar

| Xato | Nega yomon | To‘g‘risi |
|---|---|---|
| Har kuni qarab to‘xtatish | soxta g‘olib ko‘payadi | hajmni oldindan belgilash |
| Ikki narsani birga o‘zgartirish | sabab noma’lum | bitta o‘zgarish |
| Hafta kunlarini yopmaslik | dam olish kuni boshqacha | to‘liq haftalar |
| Ko‘p ko‘rsatkichdan qulayini tanlash | tasodif | asosiysi bittadan |
| Kam arizada xulosa | tasodifiy tebranish | ma’lumot yig‘ish |

Reklama kreativlari testi alohida xususiyatga ega: [Reklama kreativlari uchun A/B test: qanday o‘tkaziladi](/blog/kreativlar-ab-test/).

## Rahbarga qanday hisobot berish

Uch qator yozing: nimani sinadik, raqamlar (konversiya va farq oralig‘i), keyingi qadam. «B yutdi» demang, agar p-qiymat chegaradan yuqori bo‘lsa. ChatGPT’dan shu uch qatorni sodda tilda yozishni so‘rang, keyin o‘zingiz o‘qib chiqing. Mijozlar ro‘yxati yoki shaxsiy ma’lumotni yuklamang: yig‘indilar yetarli.

## Testlar daftari

Har testni bitta jadvalga yozing: sana, faraz, variantlar, hajm, natija va qaror. Yutqazgan variantlar ham qimmatli: ular qayta sinalmaydi. Yangi xodim ham shu jadvaldan nimani sinab bo‘lganingizni biladi. Har chorakda ko‘rib chiqing: qaysi turdagi o‘zgarish ko‘proq natija bergani ko‘rinadi.

Yozuv yoniga kreativ yoki sahifa skrinshotini ham qo‘ying: bir necha oydan keyin «A variant» nima bo‘lganini eslab bo‘lmaydi.

Daftarni bitta mas’ul xodim yuritsin.

## Savol-javob

### ChatGPT statistikada xato qiladimi?

Qilishi mumkin, shuning uchun formula va kodni so‘rang hamda bitta natijani o‘zingiz tekshiring.

### Trafik kam bo‘lsa nima qilish kerak?

Katta farq beradigan o‘zgarishlarni sinang yoki testni uzoqroq yuriting.

### 95 % ishonch nima degani?

Takroriy namunalarda shu usulda tuzilgan oraliqlarning taxminan 95 foizi haqiqiy qiymatni qamraydi.

### Uchta variant bo‘lsa-chi?

Ko‘p taqqoslash soxta g‘olib ehtimolini oshiradi; tuzatish qo‘llang yoki variantlarni kamaytiring.

## Xulosa

ChatGPT ga sonlar va qoida bering, formulani so‘rang va bitta natijani qo‘lda tekshiring. Kam ma’lumotda shoshilmang. Nimani sinashni bilmasangiz, bepul auditdan boshlang.

## Shu mavzuda yana

- [A/B test nima: misol, formula va o‘tkazish tartibi](/blog/a-b-test-nima/)
- [Statistik ahamiyatlilik: p-value oddiy tilda va soxta g‘oliblar](/blog/statistik-ahamiyatlilik/)
- [A/B va multivariant test: qaysi birini qachon tanlash kerak](/blog/ab-va-multivariant-test/)
