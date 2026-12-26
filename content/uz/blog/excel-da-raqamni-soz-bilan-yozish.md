---
title: Excel da raqamni so‘z bilan yozish: tayyor VBA funksiya
description: Excel da raqamni so‘z bilan yozish uchun tayyor VBA kodi: =SonSoz() funksiyasi summani o‘zbekcha so‘mda yozadi. O‘rnatish, misollar va xatolar.
date: 2026-12-27
slug: excel-da-raqamni-soz-bilan-yozish
type: article
tags: excel, summa so‘z bilan, vba, hisobvaraq
key: excel-da-raqamni-soz-bilan-yozish
rubric: biznes
cohort: biz3
---

Excel da raqamni so‘z bilan yozish uchun tayyor ichki funksiya yo‘q: VBA muharririga kichik kod qo‘shiladi va katakda =SonSoz(A1) deb yoziladi. Quyidagi kod 1 250 000 sonini «Bir million ikki yuz ellik ming so‘m» ko‘rinishida chiqaradi. Fayl .xlsm formatida saqlanadi.

## Nega oddiy formula yetmaydi

TEXT funksiyasi sonning ko‘rinishini o‘zgartiradi, lekin so‘zga aylantirmaydi. Shuning uchun alohida VBA funksiyasi kerak. Internetda uchraydigan SpellNumber kabi kodlar odatda inglizcha va dollarda yozadi, o‘zbekcha so‘m uchun quyidagi variantni ko‘chirib oling.

## Tayyor kod: SonSoz

Alt+F11 bosing, Insert → Module ni tanlang va kodni joylang:

```vba
Function SonSoz(ByVal n As Double) As String
    Dim t As String, q As String, s As String
    Dim b, o, r
    Dim i As Integer, g As Integer
    t = ChrW(8216)
    b = Array("", "bir", "ikki", "uch", "to" & t & "rt", "besh", "olti", "yetti", "sakkiz", "to" & t & "qqiz")
    o = Array("", "o" & t & "n", "yigirma", "o" & t & "ttiz", "qirq", "ellik", "oltmish", "yetmish", "sakson", "to" & t & "qson")
    r = Array("milliard", "million", "ming", "")
    If n < 0 Or n >= 1000000000000# Then
        SonSoz = "chegaradan tashqari"
        Exit Function
    End If
    s = Format(Fix(n), "000000000000")
    For i = 0 To 3
        g = CInt(Mid(s, i * 3 + 1, 3))
        If g > 0 Then
            If g \ 100 > 0 Then q = q & b(g \ 100) & " yuz "
            If (g \ 10) Mod 10 > 0 Then q = q & o((g \ 10) Mod 10) & " "
            If g Mod 10 > 0 Then q = q & b(g Mod 10) & " "
            If r(i) <> "" Then q = q & r(i) & " "
        End If
    Next i
    If q = "" Then q = "nol "
    SonSoz = UCase(Left(q, 1)) & Mid(q, 2) & "so" & t & "m"
End Function
```

Excelga qayting va katakka `=SonSoz(B5)` yozing. «‘» belgisi ChrW(8216) bilan berilgan, chunki VBA muharriri uni to‘g‘ridan-to‘g‘ri saqlamasligi mumkin.

## Natijani tekshirish

| Son | Natija |
|---|---|
| 0 | Nol so‘m |
| 405 | To‘rt yuz besh so‘m |
| 1 250 000 | Bir million ikki yuz ellik ming so‘m |
| 5 100 000 | Besh million bir yuz ming so‘m |
| 2 000 000 017 | Ikki milliard o‘n yetti so‘m |

Funksiyani ishlatishdan oldin shu besh qiymat bilan sinab ko‘ring. Kod butun qismni oladi: tiyin kerak bo‘lmasa, `=SonSoz(ROUND(B5;0))` deb yozing (ingliz sozlamasida vergul). Yaxlitlash qoidalari haqida [alohida maqola](/blog/excel-da-yaxlitlash-funksiyalari/) bor.

## Faylni saqlash va makros ogohlantirishi

Save As oynasida «Excel Macro-Enabled Workbook (*.xlsm)» turini tanlang, oddiy .xlsx kodni o‘chirib yuboradi. Faylni boshqa kompyuterda ochganda Excel makrosni bloklashi mumkin — bu himoya. Faqat o‘zingiz yozgan yoki ishonchli odamdan olgan kodni yoqing. Excel’ning veb-versiyasi VBA makroslarini ishga tushirmaydi ([Microsoft qo‘llanmasi](https://support.microsoft.com/en-us/excel/work-with-vba-macros-in-excel-for-the-web)), kompyuterdagi dastur kerak.

Har safar kod qo‘shmaslik uchun funksiyani shablon faylga joylab, yangi hisobvaraqni shu shablondan oching.

## Level Marketing tajribasi: hujjatni kechiktirmaslik

Level Marketing — Toshkentda 3 yildan beri ishlayotgan marketing agentligi, 30 dan ortiq brend bizga ishonadi. Reklama arizani olib keladi, lekin pul mijoz to‘lov hujjatini olgach tushadi. Shuning uchun hisobvaraqni bir necha daqiqada tayyorlash sotuvning bir qismidir: summani qo‘lda so‘zga aylantirish ham vaqt oladi, ham xato tug‘diradi.

Reklama kabinetlarimiz bo‘yicha B2B va ishlab chiqarishda lid formasidagi bitta lid o‘rtacha 1,89 dollar: hududlarda 1,33, Toshkentda 2,18. Bu sohada xaridor rasmiy hujjat so‘rashi tabiiy. Bizning me’yorimiz — arizaga 30 daqiqa ichida javob berish; hujjat bosqichida ham shunga o‘xshash muddat qo‘yishni maslahat beramiz.

Tayyor shablonda rekvizitlar bir marta yoziladi, menejer faqat tovar va sonini kiritadi. Arizadan to‘lovgacha bo‘lgan yo‘lingizni ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Shablonni bir marta tekshirib qo‘yish keyingi har bir hisobda vaqtni tejaydi.

## Hisobvaraqda qanday joylashtirish

Jami summa F12 katagida tursa, ostiga shunday yozing:

`="Jami: "&TEXT(F12;"# ##0")&" ("&SonSoz(F12)&")"`

Natija, masalan: «Jami: 5 100 000 (Besh million bir yuz ming so‘m)». Uzun matn kesilmasligi uchun A14:F14 kataklarini birlashtirib, Wrap Text yoqing. Raqam va so‘z alohida manbadan emas, bitta F12 dan olinadi, shuning uchun ular hech qachon farq qilmaydi. To‘liq shakl uchun [Excel da hisob-faktura tayyorlash](/blog/excel-da-hisob-faktura-shakli-tayyorlash/) va tayyor [hisobvaraq namunasi](/blog/hisobvaraq-namuna/) qo‘llanmalariga qarang.

## Kod qanday ishlaydi

Funksiya sonni 12 xonali matnga aylantiradi va uch xonadan to‘rt guruhga bo‘ladi: milliard, million, ming va birlar. Har bir guruh ichida yuzlik, o‘nlik va birlik alohida o‘qiladi, guruh nol bo‘lsa, uning nomi ham yozilmaydi. Shu sababli 1 000 005 so‘m «Bir million besh so‘m» bo‘lib chiqadi.

O‘zbek tilida son bilan kelgan ot shaklini o‘zgartirmaydi: bir ming, besh ming, yigirma bir ming. Shuning uchun kod ruscha variantdan ancha qisqa. Kod 100 000 ni «bir yuz ming» ko‘rinishida chiqaradi. Korxonangizda «yuz ming» qabul qilingan bo‘lsa, yuzlik qatorini ikkiga ajrating: `If g \ 100 > 1 Then q = q & b(g \ 100) & " "` va `If g \ 100 > 0 Then q = q & "yuz "`.

Chegara 999 999 999 999 so‘m. Manfiy son berilsa, funksiya xato matnini qaytaradi: qaytarim hujjatida summani musbat yozib, «qaytarildi» deb alohida ko‘rsating.

## Yuborishdan oldin o‘qib chiqing

Kod to‘g‘ri ishlasa ham, hujjatni yuborishdan oldin raqam va so‘zni bir marta solishtiring. Katakda xato son turgan bo‘lsa, funksiya uni aniq, lekin noto‘g‘ri yozib beradi.

## Savol-javob

### #NAME? xatosi chiqsa nima qilaman?

Kod boshqa faylda yoki Module o‘rniga varaq oynasiga joylangan. Yangi Module ochib, qayta qo‘ying va makrosni yoqing.

### Telefonda ishlaydimi?

Yo‘q, VBA funksiyalari mobil ilovada hisoblanmaydi. Tayyor faylni PDF qilib yuboring.

### Summani dollarda yozish uchun nima qilish kerak?

Kod oxiridagi «so‘m» so‘zini almashtirish mumkin, lekin sent qismi uchun alohida hisob qo‘shish kerak. Valyutali hujjat talabini buxgalter bilan tekshiring.

### Makrosdan foydalana olmasam?

Kichik hajmda summani qo‘lda yozing va ikkinchi odam tekshirsin. Elektron hisob-faktura tizimlari hujjatni o‘z shaklida tuzadi.

## Xulosa

Module’ga SonSoz kodini qo‘ying, beshta son bilan sinang va faylni .xlsm qilib saqlang. Shundan keyin har bir hisobvaraqda summa so‘z bilan o‘zi yoziladi.

## Shu mavzuda yana

- [Excel da hisob-faktura shakli tayyorlash: formulalar](/blog/excel-da-hisob-faktura-shakli-tayyorlash/)
- [Excel da yaxlitlash funksiyalari: ROUND va boshqalar](/blog/excel-da-yaxlitlash-funksiyalari/)
- [Hisobvaraq namuna: to‘lov uchun tayyor shablon](/blog/hisobvaraq-namuna/)
