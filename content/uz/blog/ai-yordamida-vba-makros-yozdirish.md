---
title: AI yordamida VBA makros yozdirish: usul va promptlar
description: AI yordamida VBA makros yozdirish: aniq topshiriq, tayyor promptlar, ishlaydigan kod misoli, Excelga joylash, sinash va xavfsizlik qoidalari bilan.
date: 2026-12-27
slug: ai-yordamida-vba-makros-yozdirish
type: article
tags: VBA, Excel, makros, sun’iy intellekt
key: ai-yordamida-vba-makros-yozdirish
rubric: biznes
cohort: biz3
---

AI yordamida VBA makros yozdirish uchun ChatGPT, Gemini yoki boshqa yordamchiga jadval tuzilishi, boshlang‘ich va yakuniy ko‘rinishni aniq tasvirlang, qisqa izohli kod so‘rang, uni faylning nusxasida sinang va faqat keyin asl hisobotda ishlating. Kodni tushunmasdan ishga tushirmang.

## Qaysi ishlarni makrosga berish foydali

Har hafta bir xil tugmalar ketma-ketligi takrorlansa, makros vaqtni tejaydi.

| Vazifa | Makros kerakmi |
|---|---|
| Bir necha varaqni bitta varaqqa yig‘ish | Ha |
| Har oy bir xil formatlash va chop etishga tayyorlash | Ha |
| Bitta ustunni hisoblash | Yo‘q, formula yetadi |
| Bir martalik tozalash | Ko‘pincha yo‘q |

Formula yoki pivot bilan hal bo‘ladigan ish uchun kod yozdirish shart emas. Qarang: [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/).

## AI ga topshiriqni qanday yozish kerak

Yaxshi topshiriqda to‘rt narsa bor: varaq va ustunlar, amal, natija joyi, xato holatlari.

1. `Excel 365, Windows. "Savdo" varag‘ida A — sana, B — filial, C — summa, sarlavha 1-qatorda. Har bir filial uchun alohida varaq yaratib, qatorlarni ko‘chiradigan VBA makros yoz. Asl varaqqa tegma. Har qatorga qisqa izoh ber.`
2. `Makros ishga tushishidan oldin varaq borligini tekshirsin, bo‘lmasa tushunarli xabar chiqarsin.`
3. `Shu kod qaysi ma’lumotni o‘chirishi yoki ustidan yozishi mumkin? Har bir shunday qatorni ko‘rsat.`
4. `Quyidagi xato chiqdi: [xato matni], sariq bo‘lib turgan qator: [qator]. Sababi nima va qanday tuzatiladi?`

## Tayyor misol: bo‘sh qatorlarni o‘chirmasdan belgilash

Quyidagi kod “Savdo” varag‘ida C ustuni bo‘sh bo‘lgan qatorlarni sariq rangga bo‘yaydi. O‘chirmaydi, shuning uchun sinash xavfsizroq.

```
Sub BoshSummalarniBelgilash()
    Dim ws As Worksheet, r As Long, oxirgi As Long, soni As Long
    Set ws = ThisWorkbook.Worksheets("Savdo")
    oxirgi = ws.Cells(ws.Rows.Count, "A").End(xlUp).Row
    For r = 2 To oxirgi
        If ws.Cells(r, "C").Value = "" Then
            ws.Rows(r).Interior.Color = vbYellow
            soni = soni + 1
        End If
    Next r
    MsgBox "Belgilangan qatorlar: " & soni
End Sub
```

Shartli misol: 240 qatorli hisobotda 7 ta summa bo‘sh qolgan bo‘lsa, makros 7 ta qatorni bo‘yaydi va “7” deb xabar beradi. Shu sonni filtr bilan solishtiring.

## Level Marketing tajribasi: avtomatlashtirishdan oldin tartib

Level Marketing Toshkentda 3 yildan beri ishlaydi; jamoada 25 dan ortiq mutaxassis bor, 200 dan ortiq loyiha qilingan. Jarayonimiz olti bosqichdan iborat: boshlang‘ich nuqta, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish va hisobot. Makros mavzusiga bu tartib ham mos keladi: avval hozirgi holatni yozib oling, keyin o‘zgartiring.

Amaliy maslahat: AI dan kod so‘rashdan oldin ishni qo‘lda bir marta bajarib, har bir qadamni ro‘yxat qilib yozing. Shu ro‘yxat eng yaxshi prompt bo‘ladi. “Reja va fakt” ko‘rinishidagi hisobot uchun makros faqat ko‘chirish va formatlashni bajarsin, raqamlarni esa manbadagi formulalar hisoblasin — tekshirish oson bo‘ladi. Reklama va sotuv hisobotingizni tartibga solish kerakmi, [bepul auditga ariza qoldiring](/ariza/). Makros natijasi birinchi oyda qo‘lda tayyorlangan hisobot bilan yonma-yon tursa, farq darhol ko‘rinadi.

## Kodni Excelga qanday joylash va ishga tushirish

1. Faylning nusxasini yarating.
2. Alt + F11 bilan Visual Basic Editor ni oching.
3. Insert → Module ni tanlab, kodni qo‘ying.
4. Kursorni protsedura ichiga qo‘yib F5 ni bosing.
5. Faylni makros qo‘llaydigan `.xlsm` formatida saqlang: [oddiy xlsx da kod saqlanmaydi](https://support.microsoft.com/en-us/excel/save-a-macro).

Makros natijasini Ctrl + Z bilan qaytarib bo‘lmasligi mumkin, shuning uchun nusxa majburiy. Internetdan yoki pochtadan olingan faylda Excel makroslarni bloklashi mumkin; [xavfsizlik sozlamalari](https://support.microsoft.com/en-us/office/enable-or-disable-macros-in-microsoft-365-files-12b036fd-d140-4e74-b45e-16fed1a7e5c6) haqida rasmiy sahifani o‘qing va barcha makroslarni yoppasiga yoqib qo‘ymang.

## Kodni ishlatishdan oldin nimani tekshirish kerak

AI mavjud bo‘lmagan metodni yozishi yoki varaq nomini taxmin qilishi mumkin. Quyidagilarni qidiring.

- `Delete`, `Clear`, `Kill`, `SaveAs` kabi buyruqlar: ular ma’lumot yoki faylga ta’sir qiladi.
- `Shell`, internet manzillari yoki pochta yuborish: hisobot makrosida odatda kerak emas.
- Varaq va ustun nomlari haqiqiy fayl bilan mos kelishi.
- Bo‘sh jadval, bitta qator va juda katta jadvalda xatti-harakati.

Tushunmagan qatorni AI dan oddiy tilda tushuntirishni so‘rang. Kompaniya ma’lumotlarini namunaga qo‘shmang: ustun nomlari va 5 ta o‘ylab topilgan qator yetarli.

## Namunaviy topshiriq: filiallar hisoboti

Quyida to‘liq topshiriqni nusxalab, o‘z ustunlaringizga moslashingiz mumkin. Undagi nomlar shartli.

`Menda Excel 365, Windows. “Savdo” varag‘ida ustunlar: A — sana, B — filial (Chilonzor, Yunusobod, Samarqand), C — tovar, D — soni, E — summa (so‘m). Sarlavha 1-qatorda, ma’lumot 2-qatordan. “Jamlanma” nomli yangi varaqda har filial uchun soni va summa jami chiqsin. Varaq avvaldan bo‘lsa, o‘chirmasdan oldin mendan so‘rasin. Asl varaq o‘zgarmasin. Kodga o‘zbekcha izoh yoz va ishga tushirish tartibini tushuntir.`

Javobni olgach, uchta narsani tekshiring: jami summa asl varaqdagi `=SUM(E:E)` bilan teng, filiallar soni to‘liq, qayta ishga tushirganda raqamlar ikki barobar bo‘lib ketmaydi. Oxirgi xato ko‘p uchraydi, chunki kod eski natija ustiga yana qo‘shib yuboradi.

Agar natija kutilganidan farq qilsa, “noto‘g‘ri ishlayapti” deyish o‘rniga aniq misol bering: “Chilonzor bo‘yicha 3 500 000 chiqishi kerak, 7 000 000 chiqdi”. Shunda AI sababni tezroq topadi. Ishlagan kodni sana va vazifa izohi bilan alohida matn faylda ham saqlang: bir necha oydan keyin nima qilganini eslash oson bo‘ladi.

## Savol-javob

### VBA bilmasam ham makros yozdira olamanmi?

Kichik vazifalar uchun ha, lekin har bir qadamni nusxada tekshirishingiz kerak. Muhim moliyaviy hisobot bo‘lsa, kodni biladigan odamga ko‘rsating.

### Makros Excel ning web versiyasida ishlaydimi?

VBA ish stoli ilovasi uchun mo‘ljallangan. Brauzerda ishlasangiz, Office Scripts yoki boshqa vositani rasmiy hujjatdan tekshiring.

### Xato chiqsa nima qilaman?

Xato matni va to‘xtagan qatorni AI ga yuboring, butun faylni emas. Har tuzatishdan keyin yana nusxada sinang.

### Google Sheets da VBA ishlaydimi?

Yo‘q, u yerda Apps Script ishlatiladi. Bu haqda [AI bilan Apps Script yozish](/blog/suniy-intellekt-bilan-google-apps-script-yozish/) maqolasida.

## Xulosa

Aniq topshiriq, nusxada sinov va kodni o‘qib chiqish — xavfsiz makrosning asosi. Eng kichik vazifadan boshlang, natijani qo‘lda solishtiring va ishlagan kodni izohi bilan saqlab qo‘ying.

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [ChatGPT ga Excel fayl yuklab tahlil qildirish: yo‘riqnoma](/blog/chatgpt-ga-excel-fayl-yuklab-tahlil-qildirish/)
- [Sun’iy intellekt bilan Google Apps Script yozish usuli](/blog/suniy-intellekt-bilan-google-apps-script-yozish/)
