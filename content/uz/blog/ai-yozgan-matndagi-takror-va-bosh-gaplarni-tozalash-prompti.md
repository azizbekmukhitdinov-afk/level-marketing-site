---
title: AI yozgan matndagi takror va bo‘sh gaplarni tozalash prompti
description: AI yozgan matndagi takror va bo‘sh gaplarni tozalash prompti: nusxalash uchun tayyor matnlar, bo‘sh iboralar ro‘yxati, oldin-keyin misoli va tekshiruv.
date: 2026-12-27
slug: ai-yozgan-matndagi-takror-va-bosh-gaplarni-tozalash-prompti
type: article
tags: prompt, matn tahriri, sun’iy intellekt, kopirayting
key: ai-yozgan-matndagi-takror-va-bosh-gaplarni-tozalash-prompti
rubric: biznes
cohort: biz3
---

AI yozgan matndagi takror va bo‘sh gaplarni tozalash prompti modelga «matnni yaxshila» demaydi, aniq qoida beradi: bir fikr bir marta aytilsin, isbotsiz maqtov olib tashlansin, har gap yangi ma’lumot bersin, faktlar o‘zgarmasin. Keyin nimani nima uchun o‘chirganini ro‘yxat qilib so‘rang.

## Asosiy prompt

```
Sen qattiqqo‘l muharrirsan. Matnni qisqartir, mazmunini o‘zgartirma.
1. Takrorlangan fikrdan faqat bittasini qoldir.
2. Kirish so‘zlari va umumiy gaplarni o‘chir.
3. Isbotsiz sifatlarni («eng yaxshi», «noyob») o‘chir yoki faktga almashtir.
4. Har gap yangi ma’lumot bersin.
5. Raqam, sana, ism va shartlarga tegma.
6. Yangi fakt qo‘shma. Yetishmasa, [aniqlashtirish] deb belgila.
Avval tozalangan matnni, keyin o‘chirilgan bo‘laklar va sababini ber.
Matn: [matn]
```

O‘chirilganlar ro‘yxati muhim: model kerakli shartni ham olib tashlagan bo‘lsa, shu yerda ko‘rasiz.

## Bo‘sh gaplarning belgilari

| Bo‘sh ibora | Nega bo‘sh | Nima qilish |
|---|---|---|
| «Bugungi kunda hammaga ma’lumki» | Hech narsa demaydi | O‘chiring |
| «Sifatli xizmat ko‘rsatamiz» | Hamma shunday deydi | Sifat nimada ekanini yozing |
| «Individual yondashuv» | Harakat yo‘q | Nimani moslashtirasiz, aniq ayting |
| «Shuni ta’kidlash joizki» | Faqat cho‘zadi | O‘chiring |
| «Keng imkoniyatlar» | O‘lchab bo‘lmaydi | Ikki-uch imkoniyatni sanang |
| Xulosada kirishni qaytarish | Takror | Keyingi qadamni yozing |

## Ikkinchi bosqich promptlari

- «Har abzasning asosiy fikrini bir jumlada yoz. Ikki abzas bir fikrni aytsa, ko‘rsat».
- «O‘quvchi sifatida o‘qi va qaysi gapni o‘tkazib yuborishingni belgila».
- «Matnni uchdan bir qisqartir, faktlarni saqla».
- «Uch marta va undan ko‘p takrorlangan so‘zlarni sanab ber».

Birinchi javobdan keyin bittadan so‘rov bering: bir vaqtda hammasini talab qilsangiz, model bir qismini bajarmaydi.

## Oldin va keyin (shartli misol)

Oldin: «Bugungi kunda har bir biznes uchun ijtimoiy tarmoqlar juda muhim hisoblanadi. Shuni ta’kidlash kerakki, ijtimoiy tarmoqlar orqali mijozlarni jalb qilish mumkin. Bizning jamoamiz sizga sifatli va professional xizmat ko‘rsatadi, chunki biz har bir mijozga individual yondashamiz».

Keyin: «Instagram sahifangizni yuritamiz: oyiga 12 ta post va 8 ta Reels, har hafta bajarilgan ish ro‘yxati. Birinchi qadam — 30 daqiqalik suhbat».

Keyingi variantdagi sonlar faqat namuna: o‘z shartlaringizni yozing. Asosiy farq — va’da o‘rniga tekshiriladigan narsa.

## Qo‘lda o‘qish: uch tekshiruv

Birinchi: har gapdan keyin «xo‘sh, nima bo‘ldi?» deb so‘rang, javob bo‘lmasa, o‘chiring. Ikkinchi: matndan kompaniya nomini olib, raqobatchiniki bilan almashtiring — hech narsa o‘zgarmasa, matn umumiy. Uchinchi: ovoz chiqarib o‘qing, qoqilgan joy odatda ortiqcha so‘z. Jonli ohang haqida [AI matnini tabiiy qilish](/blog/ai-matnini-tabiiy-qilish/) maqolasida.

## Matn turiga qarab qo‘shimcha qoida

Bitta asosiy prompt yoniga matn turiga mos bir-ikki qator qo‘shsangiz, natija ancha aniqlashadi.

| Matn turi | Qo‘shiladigan qator |
|---|---|
| Instagram post | «Birinchi satr 10 so‘zdan oshmasin, bitta chaqiruv qolsin» |
| Tijorat taklifi | «Narx, muddat va shartlarni alohida blokda saqla» |
| Mijozga javob | «Avval savolga javob, keyin tushuntirish» |
| Ichki ko‘rsatma | «Har qadam alohida band, mas’ul ko‘rsatilsin» |
| Sayt matni | «Har bo‘lim bitta savolga javob bersin» |

## Tez-tez uchraydigan uch xil takror

Birinchi turi — bir fikrning ikki xil so‘z bilan aytilishi: «tez va operativ», «sifatli va puxta». Bittasini qoldiring. Ikkinchi turi — abzas oxirida o‘sha abzasni qayta xulosalash: «Shunday qilib, ko‘rib turganimizdek». O‘chirib tashlang, o‘quvchi xulosani hozirgina o‘qidi. Uchinchi turi — sarlavhani birinchi gapda takrorlash: sarlavha «Yetkazib berish shartlari» bo‘lsa, matn «Yetkazib berish shartlari quyidagicha» deb emas, to‘g‘ridan-to‘g‘ri shartdan boshlansin. Uchala turini promptga misoli bilan yozib qo‘ysangiz, model ularni ancha ishonchli topadi.

Yana bir usul: tahrirlangan matnni modelga yangi suhbatda bering va «bu matnda ortiqcha nima qoldi?» deb so‘rang. Oldingi suhbatda u o‘z yozganiga yumshoq qaraydi, yangi suhbatda esa begona matn sifatida o‘qiydi.

## Level Marketing tajribasi: aniq gap tekshiriladi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, jamoada 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. O‘zimizning 3 000 ga yaqin reklama videomiz matnini yozib olib, birinchi soniyalardagi ushlab qolish, ko‘rishda davom etish va lid narxini solishtirganmiz; hook va video uzunligi bo‘yicha qoidalarimiz shundan chiqqan. Boshidagi gap bo‘sh bo‘lsa, tomoshabin davomini kutmaydi.

Har oy mijozga hisobotni shaxsan taqdim etganimiz uchun bitta narsani tavsiya qila olamiz: hisobot matni ham shu qoidadan o‘tsin — avval raqam va qaror, keyin izoh.

Maslahatimiz: matnning birinchi jumlasini alohida tahrirlang va unda o‘quvchining muammosi yoki aniq taklif bo‘lsin. Reklama matnlaringiz nega javob bermayotganini bepul auditda ko‘ramiz: [ariza qoldiring](/ariza/).

Reklama matnida buni sinash oson: ikki variant tayyorlang, birida umumiy kirish, ikkinchisida aniq muammo bo‘lsin, va natijani ariza narxi bo‘yicha solishtiring.

## Prompt o‘rniga o‘z qoidalaringiz

Kompaniyangizda ishlatilmaydigan so‘zlar ro‘yxatini tuzing va promptga qo‘shing: «bu iboralarni ishlatma: ...». Shuningdek, yaxshi chiqqan ikki matnni namuna qilib bering — model ohangni namunadan yaxshiroq tushunadi. Ro‘yxat har oy yangilansin.

## Nimani tozalamaslik kerak

Huquqiy shartlar, ogohlantirishlar, kafolat muddati, narxga kirmaydigan narsalar takrorga o‘xshasa ham zarur bo‘lishi mumkin. Model ularni «bo‘sh» deb o‘chirmasligi uchun «shartlar va ogohlantirishlarga tegma» deb yozing. Tozalangan matnni asl nusxa bilan yonma-yon solishtiring.

## Matn manbasi haqida

Tozalash matnni inson yozgandek ko‘rsatish uchun hiyla emas: maqsad o‘quvchi vaqtini tejash. Faktlar to‘qilgan bo‘lsa, qisqartirish ularni tuzatmaydi — tekshiring. Belgilar haqida [AI matnini qanday aniqlash mumkin](/blog/ai-matnini-qanday-aniqlash-mumkin/).

## Jamoada qo‘llash tartibi

Promptni bitta umumiy hujjatda saqlang va kim o‘zgartirsa, sanasi bilan yozsin. Har bir yozuvchi matnni yuborishdan oldin uni bir marta shu prompt orqali o‘tkazsin, keyin o‘zi o‘qisin. Oyda bir marta yaxshi va yomon chiqqan ikki-uch misolni birga ko‘ring: qaysi qoida ishlayapti, qaysi biri matnni quruq qilib qo‘ygan. Haddan tashqari qisqartirish ham xato: o‘quvchiga qaror uchun zarur tushuntirish qolishi kerak.

## Savol-javob

### Nega model baribir suv qo‘shadi?
Chunki «batafsil yoz» yoki hajm talabi bergansiz. Hajm talabini olib tashlab, har gapda bitta fakt talab qiling.

### Bir prompt hamma matnga yaraydimi?
Asosi yaraydi, lekin post, taklif va ko‘rsatma uchun uzunlik va ohang qoidasi boshqa bo‘lsin.

### Tahrirdan keyin ma’no o‘zgarsa-chi?
O‘chirilganlar ro‘yxatini tekshirib, kerakli bo‘lakni qaytaring va «bu shartni saqla» deb yozing.

## Xulosa

Aniq qoida, o‘chirilganlar ro‘yxati va odam o‘qishi — matndagi suvni kamaytirishning ishonchli yo‘li. Kontentingizni natijaga yo‘naltirish uchun [bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [AI matnini tabiiy qilish: oldin va keyin misollari bilan](/blog/ai-matnini-tabiiy-qilish/)
- [AI matnini qanday aniqlash mumkin: belgilar va tekshiruv](/blog/ai-matnini-qanday-aniqlash-mumkin/)
- [Biznes uchun promptlar: 25 ta tayyor prompt va moslash qoidasi](/blog/biznes-uchun-promptlar/)
