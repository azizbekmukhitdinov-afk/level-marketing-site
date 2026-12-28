---
title: Excel da kredit to‘lov jadvali hisoblash: PMT formulasi
description: Excel da kredit to‘lov jadvali hisoblash: PMT, IPMT formulalari, annuitet va differensial usul, 100 million so‘mlik kredit misoli, ortiqcha to‘lov taqqoslashi.
date: 2026-12-27
slug: excel-da-kredit-tolov-jadvali-hisoblash
type: article
tags: kredit, Excel, PMT, moliya
key: excel-da-kredit-tolov-jadvali-hisoblash
rubric: biznes
cohort: biz3
---

Excel da kredit to‘lov jadvali hisoblash uchun oylik annuitet to‘lovni PMT funksiyasi bilan toping: =PMT(yillik stavka/12; oylar soni; -kredit summasi). So‘ng har oy foizni (qoldiq × oylik stavka), asosiy qarz qismini (to‘lov − foiz) va yangi qoldiqni hisoblab, jadvalni oxirgi oygacha torting.

## Kerakli ma’lumotlar

Jadvalni boshlashdan oldin to‘rt narsani aniqlang: kredit summasi, yillik foiz stavkasi, muddati (oyda) va to‘lov turi (annuitet yoki differensial). Komissiya, sug‘urta va boshqa to‘lovlar stavkadan tashqarida bo‘lishi mumkin, ularni shartnomadan oling. Quyida hamma raqam shartli misol: 100 000 000 so‘m, yillik 24%, 12 oy. Bankning haqiqiy shartlarini uning rasmiy taklifidan oling, bu yerda hech qanday taklif tavsiya qilinmaydi.

B1 = 100000000 (summa), B2 = 24% (yillik stavka), B3 = 12 (oy), B4 = oylik stavka =B2/12.

## PMT formulasi

=PMT(B4; B3; -B1). Summa oldiga minus qo‘yilsa, natija musbat chiqadi. Funksiya tavsifi [Microsoft sahifasida](https://support.microsoft.com/en-us/office/pmt-function-0214da64-9a63-4996-bc20-214433fa6441): stavka va davr birligi mos bo‘lishi shart, ya’ni oylik to‘lov uchun stavka 12 ga bo‘linadi. Ajratgich kompyuter sozlamasiga qarab ; yoki , bo‘ladi; rus tilidagi Excel da funksiya nomi tarjima qilingan.

Misolda oylik to‘lov 9 455 960 so‘m chiqadi. 12 oyda jami 113 471 516 so‘m, foiz uchun 13 471 516 so‘m.

## Jadvalni qurish

A7 dan boshlab ustunlar: oy, to‘lov, foiz, asosiy qarz, qoldiq. Birinchi qator formulalari: B8 =PMT($B$4;$B$3;-$B$1), C8 =$B$1*$B$4, D8 =B8-C8, E8 =$B$1-D8. Ikkinchi qatordan C9 =E8*$B$4, E9 =E8-D9, qolganlari avvalgidek. Pastga 12 qator torting.

| Oy | To‘lov | Foiz | Asosiy qarz | Qoldiq |
|---|---|---|---|---|
| 1 | 9 455 960 | 2 000 000 | 7 455 960 | 92 544 040 |
| 2 | 9 455 960 | 1 850 881 | 7 605 079 | 84 938 961 |
| 3 | 9 455 960 | 1 698 779 | 7 757 180 | 77 181 781 |
| 6 | 9 455 960 | 1 223 978 | 8 231 982 | 52 966 905 |
| 12 | 9 455 960 | 185 411 | 9 270 549 | 0 |

Har bir foizni alohida tekshirish uchun IPMT ham bor: =IPMT($B$4;1;$B$3;-$B$1) birinchi oy foizini beradi, tavsifi [shu yerda](https://support.microsoft.com/en-us/office/ipmt-function-5cce0ad6-8402-4a41-8d29-61a0b054cb6f). Yaxlitlash tufayli oxirgi qoldiq bir necha so‘mga farq qilishi mumkin; bank grafigi ustun turadi.

## Level Marketing tajribasi: to‘lovni reklama rejasi bilan birga ko‘ring

Level Marketing — 3 yildan beri ishlayotgan Toshkent marketing agentligi; 200 dan ortiq loyihada qatnashganmiz. Kredit olib reklama yoki uskuna sotib olayotgan biznesga maslahatimiz: oylik to‘lovni rejalashtirilgan sotuv bilan yonma-yon qo‘ying va eng sust oyni ham hisobga kiriting. Reklama orqali kelgan arizaning narxi sohaga qarab farq qiladi: kabinetlarimizda mebelda o‘rtacha $4,39, ko‘chmas mulk va qurilishda $2,02.

Bu ariza narxi, sotuv emas. Undan sotuvgacha bo‘lgan konversiyani o‘z hisobingizdan oling, keyin qarzni ko‘tara olishingizni hisoblang. Reklama qismini tahlil qilish uchun [bepul audit](/ariza/) mavjud.

Yana bir amaliy qoida: kredit hisobidan boshlangan reklama kampaniyasini kichik byudjetdan sinab ko‘ring va ariza narxi hamda sotuvga aylanishi ma’lum bo‘lgach kengaytiring. Shunda qarz tekshirilmagan taxminga sarflanmaydi va to‘lov jadvali real raqamlarga tayanadi.

## Annuitet va differensial farqi

Differensial usulda asosiy qarz teng bo‘linadi: =$B$1/$B$3, foiz esa qoldiqdan. Misolda asosiy qism 8 333 333 so‘m, birinchi to‘lov 10 333 333, oxirgisi 8 500 000 so‘m, foiz jami 13 000 000 so‘m.

| Ko‘rsatkich | Annuitet | Differensial |
|---|---|---|
| Birinchi oy to‘lovi | 9 455 960 | 10 333 333 |
| Oxirgi oy to‘lovi | 9 455 960 | 8 500 000 |
| Jami foiz | 13 471 516 | 13 000 000 |

Annuitet boshida yengilroq va rejalash oson, differensialda jami foiz kamroq, lekin birinchi oylarda og‘irroq. Atamalar: [Annuitet to‘lov nima: formulasi va hisoblash misoli](/blog/annuitet-tolov-nima/).

## Muddatidan oldin to‘lash

Jadvalga «qo‘shimcha to‘lov» ustunini qo‘shing va qoldiqdan uni ham ayiring: E9 =E8-D9-F9. Bunda keyingi foizlar kamayadi. Bank qoidalari (muddat qisqaradimi yoki oylik to‘lov kamayadimi, komissiya bormi) shartnomada yoziladi, shuni tekshiring. Umumiy tushunchalar: [Bank krediti nima: turlari, hisoblash va shartlari](/blog/bank-krediti-nima/).

## Tekshirish ro‘yxati

Stavka yillikmi yoki oylikmi; muddat oyda kiritilganmi; komissiya va sug‘urta qo‘shilganmi; asosiy qarz ustuni yig‘indisi kredit summasiga tengmi. Oxirgi tekshiruv eng ishonchlisi: =SUM(D8:D19) 100 000 000 bo‘lishi kerak. Oylik to‘lovlarni [To‘lov kalendari nima va qanday tuziladi: jadval namunasi](/blog/tolov-kalendari-nima-va-qanday-tuziladi/) ga ham ko‘chiring.

## Muddat ortiqcha to‘lovga qanday ta’sir qiladi

Muddat uzaysa oylik to‘lov kamayadi, lekin jami foiz oshadi. Buni jadvalda B3 katagini 12, 24 va 36 ga almashtirib ko‘ring: =PMT($B$4;B3;-$B$1) va jami foiz =B3*to‘lov−$B$1. Uch variantni yonma-yon qo‘ysangiz, «qulay to‘lov» qancha turishini ko‘rasiz. Ko‘pincha eng qisqa, lekin biznes pul oqimi bemalol ko‘taradigan muddat maqbul bo‘ladi.

Stavkaning ta’sirini ham shu usulda tekshiring: 24% o‘rniga 28% yozing va farqni yozib qo‘ying. Shartnomada stavka o‘zgaruvchan bo‘lsa, bu sinov ayniqsa muhim.

## Jadvalni saqlash

Har bir kredit uchun alohida varaq yuriting va faylni bankdan olingan grafik bilan bir papkada saqlang. Har oy to‘lovdan keyin «to‘landi» ustuniga sana qo‘ying.

## Savol-javob

### PMT natijasi nega manfiy chiqadi?

Excel chiqim va kirimni ishora bilan farqlaydi. Kredit summasi oldiga minus qo‘ying yoki natijani ABS bilan oling.

### Stavka 24% bo‘lsa, oylikka qanday o‘tkaziladi?

Oylik to‘lov uchun 24%/12 = 2% olinadi. Bu nominal stavka; shartnomadagi samarali stavka komissiyalar bilan yuqori bo‘lishi mumkin.

### Jadval bankning grafigi bilan bir xil chiqadimi?

Har doim emas: bank kunlar soni bo‘yicha hisoblashi mumkin. Yakuniy raqam sifatida bank grafigini oling.

## Xulosa

PMT bilan oylik to‘lovni, uch formula bilan har oy taqsimotini olasiz. Qaror qabul qilishdan oldin eng sust oydagi tushum shu to‘lovni ko‘tarishini tekshiring va shartnomani o‘qing.

## Shu mavzuda yana

- [Annuitet to‘lov nima: formulasi va hisoblash misoli](/blog/annuitet-tolov-nima/)
- [Bank krediti nima: turlari, hisoblash va shartlari](/blog/bank-krediti-nima/)
- [To‘lov kalendari nima va qanday tuziladi: jadval namunasi](/blog/tolov-kalendari-nima-va-qanday-tuziladi/)
