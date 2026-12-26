---
title: Excel VLOOKUP funksiyasi qanday ishlatiladi: misol
description: VLOOKUP funksiyasi nima qiladi, sintaksisi, narx ro‘yxatidan narx tortish misoli, #N/A xatosi sabablari va Google Sheets’dagi farqlar.
date: 2026-12-27
slug: excel-vlookup-funksiyasi-qanday-ishlatiladi
type: article
tags: excel, vlookup, formulalar, google sheets
key: excel-vlookup-funksiyasi-qanday-ishlatiladi
rubric: biznes
cohort: biz3
---

VLOOKUP — bu jadvalning birinchi ustunidan kerakli qiymatni topib, shu qatordagi boshqa ustun ma’lumotini qaytaradigan funksiya. Formula: `=VLOOKUP(nimani; qayerdan; nechanchi_ustun; FALSE)`. Masalan, mahsulot kodini yozasiz — Excel narxni o‘zi qo‘yadi. Ruscha interfeysda funksiya nomi tarjima qilingan; aniq moslik uchun oxirgi argumentga FALSE yoki 0 yoziladi.

## VLOOKUP sintaksisi: to‘rtta argument

Funksiya to‘rt savolga javob oladi: nimani izlash, qaysi diapazondan, qaysi ustundagi javobni qaytarish va moslik qanchalik aniq bo‘lishi kerak.

| Argument | Ma’nosi | Misol |
|---|---|---|
| lookup_value | izlanayotgan qiymat | `E2` |
| table_array | qidiruv jadvali, birinchi ustunida kalit | `$A$2:$C$5` |
| col_index_num | jadval ichidagi ustun raqami | `3` |
| range_lookup | FALSE — aniq, TRUE — taxminiy | `FALSE` |

Oxirgi argument yozilmasa, Excel uni TRUE deb oladi. Bu eng ko‘p uchraydigan xato: ro‘yxat saralanmagan bo‘lsa, boshqa mahsulotning narxi chiqib qolishi mumkin. Rasmiy tavsif [Microsoft yordam sahifasida](https://support.microsoft.com/en-us/excel/functions/vlookup-function) berilgan.

## VLOOKUP misoli: kod bo‘yicha narx tortish

Quyidagi shartli narx ro‘yxati A1:C5 katakchalarida turibdi.

| Kod (A) | Mahsulot (B) | Narx, so‘m (C) |
|---|---|---|
| K-101 | Ofis stuli | 450 000 |
| K-102 | Yozuv stoli | 1 200 000 |
| K-103 | Javon | 890 000 |
| K-104 | Lampa | 160 000 |

E2 katakka buyurtmadagi kodni yozing, masalan K-103. Keyin F2 ga:

`=VLOOKUP(E2;$A$2:$C$5;3;FALSE)`

Natija: 890 000. Mahsulot nomi kerak bo‘lsa, ustun raqami o‘rniga 2 yoziladi. Miqdor G2 da tursa, summa `=F2*G2` bo‘ladi. Dollar belgilari diapazonni mahkamlaydi: formulani pastga tortganda jadval siljib ketmaydi. Katak tanlangan holda F4 tugmasi bosilsa, belgilar avtomatik qo‘yiladi.

## Vergul yoki nuqtali vergul: ajratgich qaysi

Argumentlar orasidagi belgi kompyuterning mintaqaviy sozlamasiga bog‘liq. O‘zbekistonda ko‘p kompyuterlarda ruscha format turadi va u yerda `;` ishlatiladi, inglizcha sozlamada esa `,`. Formula “xato bor” deb qabul qilinmasa, avval shu belgini almashtirib ko‘ring. Ruscha interfeysda funksiya nomi va FALSE so‘zi ruscha ko‘rsatiladi.

## Level Marketing tajribasi: narx va ariza jadvallari tartibi

Biz Toshkentdagi marketing agentlikmiz: jamoada 25 dan ortiq mutaxassis bor, Meta reklama kabinetlarida $600 000 dan ortiq byudjet boshqarilgan. Reklama hisobotida ham kalit bo‘yicha ma’lumot ulash zarur: kampaniya nomiga qarab xarajatni arizalar ro‘yxatiga qo‘shmasangiz, qaysi e’lon qimmatligini ko‘rmaysiz.

Masalan, reklama kabinetlarimiz bo‘yicha elektronika va asbob do‘konlarida lid-formadan bir ariza o‘rtacha $0.39 turadi, mebel va interyerda esa $4.39. Bunday farqni bitta umumiy o‘rtacha yashirib yuboradi. Shuning uchun maslahatimiz: har bir qatorda soha yoki mahsulot kodini saqlang va narxni, marjani VLOOKUP bilan shu koddan torting. Qo‘lda ko‘chirilgan raqam bir haftada eskiradi.

Bir sohadagi amaliy misol: [iComfort elektronika do‘koni keysi](/blog/keys-icomfort/). Reklama xarajati va sotuv jadvalini birgalikda ko‘rib chiqish uchun [bepul audit so‘rang](/ariza/).

Yana bir amaliy qoida: narx ro‘yxatini alohida varaqda saqlang va uni faqat bitta odam tahrirlasin. Buyurtma varag‘i faqat formula bilan o‘qisa, ikki menejer bir mijozga ikki xil narx aytmaydi.

## #N/A nega chiqadi va qanday tuzatiladi

#N/A — qiymat topilmadi degani. To‘rtta sabab ko‘p uchraydi:

1. Kod ro‘yxatda haqiqatan yo‘q.
2. Ortiqcha bo‘sh joy bor: `=VLOOKUP(TRIM(E2);$A$2:$C$5;3;FALSE)` yordam beradi.
3. Bir tomonda son, ikkinchisida matn ko‘rinishidagi son turibdi.
4. Izlanayotgan ustun jadvalning birinchi ustuni emas.

Mijozga tushunarli yozuv chiqarish uchun `=IFNA(VLOOKUP(E2;$A$2:$C$5;3;FALSE);"Kod topilmadi")` dan foydalaning. Ustun raqami jadval kengligidan katta bo‘lsa, #REF! chiqadi. Batafsil: [#N/A va #REF! xatolarini tuzatish](/blog/excel-da-formulalar-xatolarini-tuzatish/).

## VLOOKUP cheklovlari va muqobillari

VLOOKUP faqat o‘ngga qaraydi: javob ustuni kalitdan chapda bo‘lsa, ishlamaydi. Jadval o‘rtasiga yangi ustun qo‘shilsa, raqam eskirib, noto‘g‘ri ma’lumot qaytadi.

| Vaziyat | Nimani tanlash |
|---|---|
| Eski Excel, oddiy narx ro‘yxati | VLOOKUP |
| Javob kalitdan chapda | INDEX va MATCH |
| Yangi Excel yoki Google Sheets | XLOOKUP |

Ikkinchi variant [INDEX va MATCH formulasi](/blog/excel-da-index-match-formulasi/) maqolasida, uchinchisi [XLOOKUP va VLOOKUP farqi](/blog/excel-xlookup-funksiyasi-vlookup-dan-farqi/) haqidagi maqolada ko‘rsatilgan.

Google Sheets’da VLOOKUP xuddi shu tartibda ishlaydi. Boshqa varaqdan olish uchun diapazon oldiga varaq nomi yoziladi: `=VLOOKUP(E2;Narxlar!$A$2:$C$500;3;FALSE)`.

## Formulani tekshirish tartibi

Ishga tushirishdan oldin uchta sinov qiling: ro‘yxatning birinchi kodi, oxirgi kodi va mavjud bo‘lmagan kod. Birinchi ikkitasi to‘g‘ri narx, uchinchisi ogohlantirish qaytarishi kerak. Keyin narx ro‘yxatida takror kod yo‘qligini tekshiring: VLOOKUP faqat birinchi uchraganini oladi. Takrorni [COUNTIF bilan sanash](/blog/excel-countif-bilan-takrorlanishni-sanash/) mumkin.

## VLOOKUP bilan chegirma shkalasi: TRUE qanday ishlaydi

Taxminiy qidiruv buyurtma summasiga qarab chegirma foizini topadi. H1:I5 da shartli shkala tursin:

| Summadan boshlab, so‘m (H) | Chegirma (I) |
|---|---|
| 0 | 0% |
| 1 000 000 | 3% |
| 3 000 000 | 5% |
| 5 000 000 | 8% |

Buyurtma summasi F2 da bo‘lsa: `=VLOOKUP(F2;$H$2:$I$5;2;TRUE)`. 3 450 000 so‘mlik buyurtmaga 5% chiqadi, chunki funksiya summadan oshmaydigan eng katta chegarani oladi. To‘lanadigan summa: `=F2*(1-G2)`, bu yerda G2 — topilgan foiz. Shkala o‘zgarsa, formulalarga tegmasdan jadvaldagi ikki ustunni tahrirlaysiz. Birinchi ustun o‘sish tartibida bo‘lmasa, natija xato chiqadi.

## Narx yangilanganda eski buyurtmalar

Formula har doim joriy narxni ko‘rsatadi. Demak narx ro‘yxati o‘zgarsa, o‘tgan oy buyurtmalarining summasi ham o‘zgaradi va hisobot buziladi. Buyurtma tasdiqlangach, narx ustunini nusxalab, “faqat qiymat” sifatida qo‘ying (Ctrl+Alt+V, keyin Values). Yoki narx ro‘yxatiga amal qilish sanasini qo‘shib, eski yozuvlarni saqlang.

Katta ro‘yxatda diapazonni biroz zaxira bilan bering yoki jadvalni Ctrl+T bilan “Excel jadvali”ga aylantiring: yangi mahsulot qo‘shilganda u qidiruvga o‘zi kiradi. Butun ustunni (`A:C`) berish ham ishlaydi, lekin sarlavha va boshqa yozuvlar aralashib ketmasligini tekshiring.

## Savol-javob

### VLOOKUP ikki shart bo‘yicha izlay oladimi?

To‘g‘ridan-to‘g‘ri yo‘q. Yordamchi ustunda ikki qiymatni birlashtiring, masalan `=A2&"|"&B2`, va shu ustunni jadvalning birinchi ustuni qiling.

### Katta va kichik harf farqlanadimi?

Yo‘q, VLOOKUP “k-103” va “K-103” ni bir xil deb biladi.

### Nega formula pastga tortilganda buziladi?

Diapazonda dollar belgisi yo‘q. `$A$2:$C$5` ko‘rinishida yozing.

### TRUE qachon kerak?

Oraliqli shkalada, masalan summa bo‘yicha chegirma foizini topishda. Birinchi ustun o‘sish tartibida saralangan bo‘lishi shart.

## Xulosa

VLOOKUP uchun uch qoida yetarli: kalit birinchi ustunda, diapazon dollar bilan mahkamlangan, oxirgi argument FALSE. Jadvallar o‘sib, reklama xarajati va sotuvni bog‘lash qiyinlashsa, [bepul audit](/ariza/) orqali hisob tizimini birga ko‘rib chiqamiz.

## Shu mavzuda yana

- [Excel XLOOKUP funksiyasi: VLOOKUP dan farqi va tanlash](/blog/excel-xlookup-funksiyasi-vlookup-dan-farqi/)
- [Excel da INDEX MATCH formulasi: misol va tushuntirish](/blog/excel-da-index-match-formulasi/)
- [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/)
