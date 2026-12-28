---
title: Qog‘ozdagi jadvalni AI bilan Excelga o‘tkazish
description: Qog‘ozdagi jadvalni AI bilan Excelga o‘tkazish: suratga olish qoidalari, Excel “Data from Picture” va chatbot usuli, prompt va raqamlarni tekshirish.
date: 2026-12-27
slug: qogozdagi-jadvalni-ai-bilan-excelga-otkazish
type: article
tags: Excel, OCR, sun’iy intellekt, jadval
key: qogozdagi-jadvalni-ai-bilan-excelga-otkazish
rubric: biznes
cohort: biz3
---

Qog‘ozdagi jadvalni AI bilan Excelga o‘tkazish uchun uni yorug‘ joyda to‘g‘ridan suratga oling, so‘ng Microsoft 365 dagi “Data from Picture” funksiyasi yoki rasm qabul qiladigan chatbot orqali jadvalga aylantiring. Eng muhimi — jami summa va raqamlarni qog‘oz bilan solishtirish: AI raqamni noto‘g‘ri o‘qishi mumkin.

## Suratni qanday olish kerak

Natija sifati suratga bog‘liq. Qog‘ozni tekis joyga qo‘ying, telefonni varaqqa parallel tuting va soyani oldini oling. [Microsoft qo‘llanmasi](https://support.microsoft.com/en-us/excel/insert-data-from-picture) rasmda faqat kerakli jadval qolishini, burchak ostida olinmasligini va aniq bo‘lishini tavsiya qiladi.

- Bir surat — bir jadval; chetdagi yozuvlarni kesib tashlang.
- Buklangan varaqni tekislang, yaltiroq qog‘ozda chaqnoqni o‘chiring.
- Katta jadvalni qismlarga bo‘lib oling va har qismda sarlavha qatorini qoldiring.
- Ruchka bilan o‘chirilgan yoki ustidan yozilgan sonlarni oldindan aniqlashtiring.

## Qaysi usulni tanlash kerak

| Usul | Qachon mos | Cheklov (2026-yil dekabr) |
|---|---|---|
| Excel “Data from Picture” | Bosma, lotin yozuvidagi jadval, Microsoft 365 bor | Qo‘llab-quvvatlanadigan tillar ro‘yxatida o‘zbek va rus tili yo‘q |
| Rasm qabul qiladigan chatbot | Kirill, aralash til, qo‘lyozma izohlar | Xato va “to‘qib qo‘yilgan” katak ehtimoli bor |
| Qo‘lda kiritish | 10–20 qator, juda muhim summalar | Sekin |

Excel funksiyasi Windows, Mac, web va telefonlarda bor. Kompyuterda Data → From Picture, telefonda Insert → Data from Picture orqali ochiladi, keyin shubhali kataklarni ko‘rib chiqib “Insert” bosasiz. Ruscha yoki o‘zbekcha kirill matnli jadvalda natijani ayniqsa sinchiklab tekshiring. Rasmdan matn olishning umumiy usullari [neyroset bilan matn tanish](/blog/rasmdan-matn-olish-neyroset/) maqolasida.

## Chatbot uchun tayyor promptlar

1. `Rasmdagi jadvalni CSV ko‘rinishida ko‘chir. Ustun tartibini o‘zgartirma. O‘qib bo‘lmagan katakka “???” yoz, taxmin qilma.`
2. `Har bir qator uchun soni × narxi = summa tengligini tekshir va mos kelmagan qatorlarni sanab ber.`
3. `Sonlarni bo‘shliqsiz, so‘m belgisiz yoz. Sanalarni KK.OO.YYYY formatida ber.`
4. `Ishonching past bo‘lgan kataklar ro‘yxatini alohida ko‘rsat.`

Birinchi promptdagi “taxmin qilma” talabi muhim: aks holda model bo‘sh joyni mantiqan to‘g‘ri ko‘ringan son bilan to‘ldirishi mumkin.

## Misol: ombor daftaridan jadval (shartli misol)

| Tovar | Soni | Narxi, so‘m | Summa, so‘m |
|---|---|---|---|
| Lampa LED | 40 | 18 000 | 720 000 |
| Rozetka | 25 | 22 000 | 550 000 |
| Kabel, metr | 100 | 6 500 | 650 000 |
| Jami | — | — | 1 920 000 |

Daftarda jami 1 920 000 so‘m yozilgan bo‘lsin. Excelda summa ustunini formula bilan qayta hisoblang: `=B2*C2` va `=SUM(D2:D4)`. Agar AI 25 ni 26 deb o‘qisa, rozetka summasi 572 000, jami esa 1 942 000 bo‘ladi va farq darhol ko‘rinadi.

## Level Marketing tajribasi: raqam yozilgan joyi muhim

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Biz mijozga hisobotni har oy ofisida shaxsan taqdim etamiz, shuning uchun raqamning qayerdan olingani savoliga javob bo‘lishi kerak. Qog‘ozdan ko‘chirilgan jadvalda ham shu savol turadi.

Maslahatimiz: Excel faylida asl surat nomini, sanani va kim tekshirganini alohida ustunda saqlang. Qo‘ng‘iroqlar yoki arizalar daftarda yuritilsa, ko‘chirish bilan cheklanmang: lidga 30 daqiqa ichida javob berish uchun yozuv darhol elektron jadvalga tushishi kerak — kechqurun suratga olish kech bo‘ladi. Arizalarni reklamadan sotuvgacha kuzatishni yo‘lga qo‘ymoqchi bo‘lsangiz, [bepul auditga yozilishingiz mumkin](/ariza/). Kichik biznes uchun eng arzon yechim ko‘pincha yangi dastur emas, balki daftar o‘rniga telefonda ochiladigan bitta umumiy jadval va uni kim, qachon to‘ldirishi haqidagi aniq kelishuvdir.

## Ko‘chirilgan jadvalni tekshirish

Tekshiruvsiz jadval hisobot uchun yaroqsiz. Quyidagi tartib ko‘p vaqt olmaydi.

1. Qatorlar va ustunlar sonini qog‘oz bilan solishtiring.
2. Jami summani formula bilan qayta hisoblang.
3. Tasodifiy 10 ta katakni ko‘z bilan tekshiring.
4. 1 va 7, 0 va 6, 3 va 8 kabi o‘xshash raqamlarga e’tibor bering.
5. Telefon va hisob raqamlarini matn formatida saqlang, aks holda boshidagi nol yo‘qoladi.

Keyingi tozalash uchun [AI bilan ma’lumotlar jadvalini tozalash](/blog/ai-bilan-malumotlar-jadvalini-tozalash/) maqolasidan foydalaning.

## Qaysi hujjatni yuklamaslik kerak

Pasport nusxasi, mijozlar telefoni, xodimlar maoshi yozilgan varaqni ochiq chatbotga yubormang. Bunday holda qurilma ichida yoki kompaniya ruxsat bergan vositadan foydalaning, yoxud ustunni suratga olishdan oldin qog‘oz bilan yopib qo‘ying.

## Ko‘p uchraydigan o‘qish xatolari va ularni topish

AI xatosi ko‘pincha ko‘zga tashlanmaydi, chunki natija tartibli jadval bo‘lib chiqadi. Qaysi xatoni qanday ushlashni oldindan biling.

| Xato | Qanday ko‘rinadi | Qanday topiladi |
|---|---|---|
| Qator tushib qolgan | Jami qog‘ozdagidan kichik | Qatorlar sonini sanash |
| Ustunlar siljigan | Narx soni ustunida turadi | Har ustunning eng katta va kichik qiymatini ko‘rish |
| Nol qo‘shilgan yoki yo‘qolgan | 18 000 o‘rniga 180 000 | Saralab, chetdagi qiymatlarni tekshirish |
| Matn son o‘rniga | Formula jamlamaydi | `=ISNUMBER()` bilan tekshirish |
| Bo‘sh katak to‘ldirilgan | Qog‘ozda chiziqcha, faylda son | Bo‘sh joylarni asl surat bilan solishtirish |

Excelda shartli formatlash yoqib, kutilgan oraliqdan tashqaridagi sonlarni rang bilan belgilash mumkin. Masalan, narx ustunida 1 000 so‘mdan kichik yoki 10 000 000 so‘mdan katta qiymat bo‘lsa, uni qog‘ozdan qayta ko‘ring; chegaralarni o‘z tovaringizga moslang.

## Doimiy ish bo‘lsa, jarayonni o‘zgartiring

Har kuni qog‘ozdan ko‘chirayotgan bo‘lsangiz, muammo tanib olishda emas, yozish usulida. Sotuvchi yoki omborchi ma’lumotni telefonda forma orqali kiritsa, ko‘chirish bosqichi yo‘qoladi. Qog‘oz shart bo‘lsa, blankani soddalashtiring: katta kataklar, bosma ustun nomlari, har katakda bitta qiymat va varaq raqami. Bunday blanka AI uchun ham, odam uchun ham o‘qishga oson. Bir oy davomida xato chiqqan joylarni yozib boring — blankaning qaysi qismini o‘zgartirish kerakligi ko‘rinadi.

## Savol-javob

### Qo‘lyozmani o‘qiydimi?

Ba’zan yaxshi o‘qiydi, ba’zan yo‘q: yozuv sifatiga bog‘liq. Qo‘lyozma sonlarni to‘liq tekshiring.

### Excelda “From Picture” tugmasi yo‘q, nega?

Funksiya Microsoft 365 uchun. Versiyangiz va obunangizni tekshiring, Windowsda WebView2 komponenti ham kerak.

### PDF skan bo‘lsa-chi?

Jadval sahifasini rasm qilib oling yoki PDF ni qabul qiladigan vositaga yuklang va xuddi shu tekshiruvni bajaring.

### Bir necha varaqni birdaniga qilsa bo‘ladimi?

Varaqma-varaq ishlash ishonchliroq: xato qaysi betdaligi aniq bo‘ladi. Oxirida bitta jadvalga birlashtiring.

## Xulosa

Tekis va yorug‘ surat, “taxmin qilma” degan talab va jami summani qayta hisoblash — ishonchli natijaning uch sharti. Tayyor faylni tahlil qilmoqchi bo‘lsangiz, [ChatGPT ga Excel fayl yuklash](/blog/chatgpt-ga-excel-fayl-yuklab-tahlil-qildirish/) maqolasiga o‘ting.

## Shu mavzuda yana

- [Rasmdan matn olish: neyroset, tekshiruv va jadvalga o‘tkazish](/blog/rasmdan-matn-olish-neyroset/)
- [AI bilan ma’lumotlar jadvalini tozalash: usul va promptlar](/blog/ai-bilan-malumotlar-jadvalini-tozalash/)
- [ChatGPT ga Excel fayl yuklab tahlil qildirish: yo‘riqnoma](/blog/chatgpt-ga-excel-fayl-yuklab-tahlil-qildirish/)
