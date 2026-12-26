---
title: Excel da matnni ustunlarga ajratish: 3 usul
description: Excel’da matnni ustunlarga ajratish: Text to Columns, TEXTSPLIT va formulalar, ism-telefon misoli, Google Sheets usuli va xatolar.
date: 2026-12-27
slug: excel-da-matnni-ustunlarga-ajratish
type: article
tags: excel, matnni ajratish, text to columns, ma’lumot tozalash
key: excel-da-matnni-ustunlarga-ajratish
rubric: biznes
cohort: biz3
---

Matnni ustunlarga ajratish uchun ustunni belgilang va Data → Text to Columns ni bosing, “Delimited” ni tanlab ajratgichni (vergul, bo‘sh joy, nuqtali vergul) ko‘rsating. Yangi versiyalarda `=TEXTSPLIT()` formulasi ham bor. Natija o‘ngdagi kataklarni ustidan yozadi, shuning uchun avval bo‘sh ustunlar qoldiring.

## Text to Columns: qadamlar

Bu usul bir martalik ajratish uchun eng tezi.

1. O‘ng tomonda yetarli bo‘sh ustun borligini tekshiring.
2. Ajratiladigan ustunni belgilang.
3. Data → Data Tools → Text to Columns.
4. “Delimited” ni tanlang va Next bosing.
5. Ajratgich belgisini qo‘ying, pastdagi oldindan ko‘rishni tekshiring.
6. Telefon ustuni uchun “Text” formatini tanlab Finish bosing.

Oxirgi qadam muhim: aks holda raqam boshidagi nol yo‘qolishi yoki uzun son g‘alati ko‘rinishga o‘tishi mumkin. Excel veb-versiyasida oyna boshqacha ko‘rinishi mumkin.

## Misol: bitta katakdagi ism, telefon, shahar

Shartli ma’lumot A2:A4 da:

| Asl matn (A) | Ism (B) | Telefon (C) | Shahar (D) |
|---|---|---|---|
| Aziza Karimova;901112233;Toshkent | Aziza Karimova | 901112233 | Toshkent |
| Bekzod Aliyev;935556677;Samarqand | Bekzod Aliyev | 935556677 | Samarqand |
| Madina Yusupova;977778899;Farg‘ona | Madina Yusupova | 977778899 | Farg‘ona |

B2 da formula: `=TEXTSPLIT(A2;";")` — uch qiymat B, C, D ustunlariga o‘zi tushadi va manba o‘zgarsa yangilanadi. Argument ajratgichi inglizcha sozlamada `,`: `=TEXTSPLIT(A2,";")`. Funksiya tavsifi [Microsoft sahifasida](https://support.microsoft.com/en-us/excel/functions/textsplit-function).

## Eski Excel uchun formulalar

TEXTSPLIT bo‘lmasa, ism va familiyani bo‘sh joy bo‘yicha ajratish:

- Ism: `=LEFT(A2;FIND(" ";A2)-1)`
- Familiya: `=MID(A2;FIND(" ";A2)+1;100)`

Bo‘sh joy topilmasa xato chiqadi, shuning uchun `=IFERROR(LEFT(A2;FIND(" ";A2)-1);A2)` ko‘rinishi xavfsizroq. Avval `TRIM` bilan ortiqcha bo‘shliqlarni olib tashlang.

## Level Marketing tajribasi: reklama arizalari ko‘pincha “bir qatorda” keladi

Biz Toshkentdagi marketing agentlikmiz va ko‘p loyihalarda Meta lid-formalari bilan ishlaymiz. Kabinetlarimiz bo‘yicha parda va uy tekstili yo‘nalishida lid-forma arizasi o‘rtacha $1.17, Toshkentda $0.81. Shunday arizalarni jadvalga olib, qo‘lda bo‘lib chiqish vaqt oladi va raqamda xato paydo bo‘ladi.

Maslahatimiz: formada ism, telefon va hududni alohida savol qilib so‘rang — shunda ajratishga hojat qolmaydi. Agar manba baribir bitta matn bo‘lsa, asl ustunni o‘chirmang, ajratilgan natijani yoniga chiqaring. Telefonni har doim matn formatida saqlang, chunki menejer noto‘g‘ri raqamga qo‘ng‘iroq qilsa, to‘langan ariza yo‘qoladi.

Arizadan qo‘ng‘iroqqacha yo‘lni [bepul auditda](/ariza/) tekshirib beramiz.

Yana bir maslahat: ajratishdan oldin asl varaqdan nusxa oling. Noto‘g‘ri ajratgich tanlansa, asl matnni qayta yig‘ishdan ko‘ra nusxaga qaytish ancha oson.

Ajratilgan ustunlarga darhol aniq sarlavha bering.

Asl faylni alohida saqlab qo‘ying.

Tekshirilgan sanani yozib qo‘ying.

## Google Sheets’da ajratish

Kataklarni belgilang va Data → Split text to columns ni bosing, so‘ng “Separator” ro‘yxatidan belgini tanlang. Formula usuli: `=SPLIT(A2;";")`. Batafsil [Google yordam markazida](https://support.google.com/docs/answer/6325535?hl=en).

## Ko‘p uchraydigan muammolar

Qiymatlar ustma-ust yozilib ketdi — o‘ngda joy qoldirmagansiz; Ctrl+Z bosing. TEXTSPLIT #SPILL! bersa, natija tushadigan kataklar band. Kirill-lotin yoki ikki xil ajratgich aralash bo‘lsa, avval Ctrl+H bilan bir xil belgiga keltiring. Ajratilgandan keyin takrorlarni [dublikatlar usuli](/blog/excel-da-takroriy-qiymatlarni-topish-va-ochirish/) bilan tekshiring.

## Manzil va buyurtma satrlarini ajratish

Hamma ma’lumot bir xil ajratgich bilan kelmaydi. Shartli misol: “K-103 | Shkaf | 2 dona”. Bu yerda ajratgich ` | `, ya’ni bo‘sh joy bilan vertikal chiziq:

`=TEXTSPLIT(A2;" | ")`

Uchinchi ustunda “2 dona” qoladi. Sonni ajratib olish uchun `=VALUE(LEFT(D2;FIND(" ";D2)-1))` yozing — natija hisobda ishlatiladigan haqiqiy son bo‘ladi.

## Oxirgi so‘zni olish

Uch so‘zli ism yoki manzilda faqat oxirgi bo‘lak kerak bo‘lsa, yangi versiyalarda TEXTAFTER bor: `=TEXTAFTER(A2;" ";-1)`. Birinchi bo‘lak uchun `=TEXTBEFORE(A2;" ")`. Eski versiyalarda Flash Fill (Ctrl+E) qulayroq: ikki namuna yozib, qolganini to‘ldirtiring va tekshiring.

## Qaysi usulni tanlash

| Vaziyat | Usul |
|---|---|
| Bir marta, aniq ajratgich | Text to Columns |
| Manba tez-tez yangilanadi | TEXTSPLIT |
| Eski Excel | LEFT, MID, FIND |
| Tartib har xil, lekin namuna tushunarli | Flash Fill |
| Har hafta bir xil fayl keladi | Power Query |

Oxirgi holatda qadamlar bir marta sozlanadi va keyingi faylda “Refresh” bilan takrorlanadi: [Power Query haqida qo‘llanma](/blog/power-query-nima-va-qanday-ishlatiladi/).

## Ajratishdan keyingi tekshiruv

Bo‘sh kataklar sonini va har ustundagi qiymat turini ko‘rib chiqing. Ism ustuniga telefon tushib qolgan qator odatda manbada ajratgich yetishmaganini bildiradi.

## Telefon raqamini to‘g‘ri ko‘rinishda saqlash

Ajratishdan keyin telefon ustunida eng ko‘p muammo chiqadi: ba’zi raqam `+998` bilan, ba’zisi probel va tire bilan, ba’zisi faqat to‘qqiz xonali. Menejer izlaganda topolmaydi, takrorlar ham sezilmaydi.

Bitta ko‘rinishga keltirish formulasi:

`="+998"&RIGHT(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(C2;" ";"");"-";"");"+";"");9)`

Shartli misol: “90 111-22-33” qiymati `+998901112233` ko‘rinishiga keladi, “+998 93 555 66 77” esa `+998935556677` bo‘ladi. Faqat O‘zbekiston raqamlari uchun mos: boshqa davlat kodi bo‘lsa, natija noto‘g‘ri chiqadi, shuning uchun bunday qatorlarni alohida ko‘ring. To‘qqizdan kam raqamli qatorlarni `=LEN(...)` bilan topib, qo‘lda tekshiring. Tayyor natijani qiymat sifatida qo‘ying va keyin [takrorlarni sanang](/blog/excel-countif-bilan-takrorlanishni-sanash/).

## Har hafta takrorlanadigan fayl uchun tartib

Bir xil ko‘rinishdagi fayl tez-tez kelsa, shablon varaq tayyorlang: birinchi ustunga matn qo‘yiladi, yonidagi ustunlarda formulalar tayyor turadi. Kirituvchi odam faqat qo‘yadi va natijani tekshiradi.

## Ma’lumotni ulashishdan oldin

Ajratilgan jadvalda endi telefon va ism alohida ustunlarda turibdi, demak uni nusxalash ham oson. Faylni faqat ishlaydigan odamlarga bering va keraksiz ustunlarni olib tashlang.

## Savol-javob

### Teskarisi, ustunlarni birlashtirsa bo‘ladimi?

Ha: `=A2&" "&B2` yoki TEXTJOIN funksiyasi.

### Bir nechta ajratgich bilan bo‘ladimi?

TEXTSPLIT da `{",";";"}` massivini berish mumkin.

### Flash Fill nima?

B2 ga namunani yozib Ctrl+E bossangiz, Excel qolganini o‘xshatib to‘ldiradi; natijani albatta tekshiring.

### Ketma-ket ikki belgi bo‘sh katak beradimi?

Ha, TEXTSPLIT da ignore_empty argumentini TRUE qiling.

## Xulosa

Bir martalik ishga Text to Columns, yangilanadigan ma’lumotga TEXTSPLIT. Lid ma’lumotlari tartibsiz bo‘lsa, [bepul audit](/ariza/) bilan boshlang.

## Shu mavzuda yana

- [Excel da takroriy qiymatlarni topish va o‘chirish](/blog/excel-da-takroriy-qiymatlarni-topish-va-ochirish/)
- [AI bilan ma’lumotlar jadvalini tozalash: usul va promptlar](/blog/ai-bilan-malumotlar-jadvalini-tozalash/)
- [Mijozlar bazasi jadvali namuna: ustunlar va status](/blog/mijozlar-bazasi-jadvali-namuna/)
