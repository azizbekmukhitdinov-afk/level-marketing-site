---
title: Excel da saqlanmagan faylni tiklash: qadamlar
description: Excel da saqlanmagan faylni tiklash yo‘llari: Recover Unsaved Workbooks, AutoRecover, OneDrive versiyalari, vaqtinchalik papka va oldini olish.
date: 2026-12-27
slug: excel-da-saqlanmagan-faylni-tiklash
type: article
tags: excel, tiklash, autorecover, onedrive
key: excel-da-saqlanmagan-faylni-tiklash
rubric: biznes
cohort: biz3
---

Excel da saqlanmagan faylni tiklash uchun dasturni ochib, File → Info → Manage Workbook → Recover Unsaved Workbooks bandini tanlang va ro‘yxatdan kerakli faylni ochib, darhol Save As qiling. Fayl oldin saqlangan bo‘lsa, Info oynasidagi versiyalarni, OneDrive’da turgan bo‘lsa, versiya tarixini tekshiring.

## Vaziyatga qarab yo‘l tanlang

| Nima bo‘ldi | Qayerdan qidirish | Imkoniyat |
|---|---|---|
| Yangi fayl saqlanmay yopildi | Recover Unsaved Workbooks | AutoRecover yoqiq bo‘lsa yaxshi |
| Dastur yoki kompyuter o‘chib qoldi | Excelni qayta ochish → Document Recovery paneli | Yuqori |
| Saqlangan faylga o‘zgartirish yo‘qoldi | File → Info → Manage Workbook | O‘rtacha |
| Ustidan noto‘g‘ri saqlandi | OneDrive yoki SharePoint versiya tarixi | Bulutda bo‘lsa yuqori |
| Fayl o‘chirildi | Savat (Recycle Bin), OneDrive savati | Savat tozalanmagan bo‘lsa |

## Yangi, hech saqlanmagan faylni qaytarish

1. Excelni oching, File → Open → Recent ro‘yxatining pastida Recover Unsaved Workbooks tugmasini yoki Info oynasidagi Manage Workbook bandini tanlang.
2. Ochilgan papkadan sana va vaqtga qarab faylni tanlang.
3. Sariq tasmada Save As bosib, yangi nom bilan saqlang.

Windows’da bu nusxalar odatda %LocalAppData%\Microsoft\Office\UnsavedFiles papkasida turadi. Ular vaqtinchalik, shuning uchun qidiruvni kechiktirmang va topilguncha Excelni qayta-qayta ochib-yopmang.

## Saqlangan faylning oldingi holati

Fayl OneDrive yoki SharePoint’da bo‘lsa, File → Info → Version History orqali eski nusxani ochib, tiklashingiz mumkin ([Microsoft: oldingi versiyani tiklash](https://support.microsoft.com/en-us/office/collab-files/view-previous-versions-of-office-files)). Tiklashdan oldin hozirgi nusxani ham alohida saqlab qo‘ying. Google Sheets’da esa o‘xshash vosita «Version history» deb ataladi ([Google yordami](https://support.google.com/docs/answer/190843?hl=en)).

## AutoRecover’ni hozir sozlang

File → Options → Save bo‘limida ikki belgini tekshiring: «Save AutoRecover information every … minutes» va «Keep the last AutoRecovered version if I close without saving» ([Microsoft qo‘llanmasi](https://support.microsoft.com/en-us/office/collab-files/help-protect-your-files-in-case-of-a-crash)). Muhim ish bo‘lsa, oraliqni 1–5 daqiqa qiling. AutoRecover zaxira nusxa emas: qutqaruv vositasi, asosiy himoya — Ctrl+S va bulutdagi AutoSave.

## Level Marketing tajribasi: mijoz ma’lumoti bitta kompyuterda qolmasin

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, 30 dan ortiq brend bizga ishonadi. Arizalar ro‘yxati, narxlar yoki reklama hisoboti bitta noutbukdagi saqlanmagan faylda bo‘lsa, bitta o‘chib qolish haftalik ishni yo‘qotadi. Bizning o‘z CRM tizimimizda AI yordamchi qo‘ng‘iroqsiz qolgan lidlarni eslatib turadi.

Yo‘qolgan ariza arzon emas: reklama kabinetlarimiz bo‘yicha mebel va interyerda lid formasidagi bitta lid o‘rtacha 4,39 dollar. Yuzlab arizali fayl yo‘qolsa, to‘lov qilingan reklama natijasi ham ketadi.

Maslahatimiz: ish fayllarini umumiy bulut papkasida saqlang, mas’ulni belgilang va haftada bir marta nusxa oling. Arizalar saqlanishi va ular bilan ishlashni ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Kim, qayerda va qanday nomlashini bir marta kelishib olish kifoya.

## Tiklashdan keyin nima qilish

Topilgan nusxa to‘liq bo‘lmasligi mumkin: oxirgi AutoRecover’dan keyingi o‘zgarishlar yo‘q bo‘ladi. Oxirgi qatorlar, jami summalar va formulalarni tekshiring. Yetishmayotganini chek, chat yoki CRM yozuvlaridan to‘ldiring. Keyin faylni mazmunli nom bilan saqlang, masalan «Sotuv_2026-12-27».

Fayl juda og‘irligidan qotib, o‘chib qolayotgan bo‘lsa, [sekin fayl sabablari](/blog/excel-fayl-juda-sekin-ochilsa-nima-qilish-kerak/) maqolasini o‘qing.

## Nimalarni qilmaslik kerak

Noma’lum «fayl tiklovchi» dasturlarni yuklab o‘rnatmang va maxfiy jadvalni notanish saytga yubormang. Diskdan o‘chirilgan muhim fayl uchun yangi ma’lumot yozishni to‘xtatib, IT mutaxassisiga murojaat qiling.

## Jamoa uchun oldini olish qoidalari

Bir martalik qutqaruvdan ko‘ra tartib muhimroq. Ofisda quyidagi qoidalarni yozib qo‘ying:

1. Yangi fayl ochilishi bilan darrov nom berib saqlanadi, «Kitob1» holida ishlanmaydi.
2. Ish fayllari umumiy bulut papkasida turadi, shaxsiy ish stolida emas.
3. Muhim o‘zgarishdan oldin nusxa: «Narxlar_2026-12-27».
4. Haftada bir marta mas’ul xodim arxiv nusxasini boshqa joyga ko‘chiradi.
5. Umumiy kompyuterda har kim o‘z hisobi bilan kiradi.

## Fayl ochiladi, lekin buzilgan bo‘lsa

Saqlanmagan emas, shikastlangan fayl boshqa holat. File → Open → Browse orqali faylni tanlang, Open tugmasi yonidagi strelkani bosib, «Open and Repair» ni tanlang. Avval Repair, natija bo‘lmasa Extract Data. Asl faylni o‘zgartirmang, uning nusxasida ishlang. Tiklangan kitobda formulalar qiymatga aylanib qolgan bo‘lishi mumkin, shuni tekshiring.

## Elektron pochta va messenjer nusxalari

Faylni oldin kimgadir yuborgan bo‘lsangiz, Telegram yoki pochtadan oxirgi nusxasini qidiring. Unda hammasi bo‘lmasligi mumkin, lekin tuzilma va eski ma’lumot qayta yozishdan qutqaradi. Yuborilgan fayllarda maxfiy ma’lumot bo‘lsa, bunday «zaxira»ga tayanmang.

## Macintosh va veb-versiya haqida

Yuqoridagi menyu yo‘llari Windows dasturi uchun yozilgan. Mac’da nomlar farq qilishi mumkin, shuning uchun AutoRecover va versiya tarixini Microsoft yordam sahifasidan o‘z versiyangiz bo‘yicha tekshiring. Excel’ning veb-versiyasi o‘zgarishlarni bulutga o‘zi saqlaydi: u yerda «saqlanmagan fayl» emas, versiya tarixini qidirasiz.

## Qidirish bo‘yicha oxirgi chora

Fayl nomining bir qismini eslasangiz, Windows qidiruvida *.xlsx va *.asd kengaytmalarini o‘zgartirilgan sana bo‘yicha saralab ko‘ring. .asd — AutoRecover fayli; uni Excelda File → Open → Browse orqali ochib ko‘rish mumkin. Topilmasa, ma’lumotni cheklar va yozishmalardan qayta tiklashni boshlang.

Yangi xodimga bu tartibni birinchi ish kunida ko‘rsating: odat shakllansa, qidirishga hojat kam qoladi. Muhim faylni yopishdan oldin nomi va joyini bir qarab tekshirib qo‘ying.

Bu ikki daqiqalik tekshiruv soatlab qayta yozishdan qutqaradi.

Bir faylda bir necha kishi ishlasa, [Google Sheets huquqlari](/blog/google-sheets-da-jadvalni-birgalikda-tahrirlash-huquqlari/) bilan tanishib chiqing: u yerda versiyalar tarixi doim yuritiladi.

## Savol-javob

### Don’t Save bosdim, fayl qaytadimi?

Yuqoridagi AutoRecover belgisi yoqilgan bo‘lsa, Recover Unsaved Workbooks ichida bo‘lishi mumkin. Kafolat yo‘q.

### Telefondagi Excel’da saqlanmagan faylni tiklasa bo‘ladimi?

Mobil ilova odatda bulutga o‘zi saqlaydi. OneDrive ilovasida faylni va uning versiyalarini tekshiring.

### AutoSave va AutoRecover farqi nima?

AutoSave bulutdagi faylni ishlash davomida saqlaydi, AutoRecover esa nosozlik uchun vaqtinchalik nusxa oladi.

### Parolli fayl ham tiklanadimi?

Nusxa topilsa, ochish uchun parol baribir so‘raladi.

## Xulosa

Avval Recover Unsaved Workbooks va versiya tarixini tekshiring, topilgan faylni darhol yangi nom bilan saqlang. Keyin AutoRecover’ni yoqib, ishni bulutga o‘tkazing.

## Shu mavzuda yana

- [Excel fayl juda sekin ochilsa nima qilish kerak](/blog/excel-fayl-juda-sekin-ochilsa-nima-qilish-kerak/)
- [Excel ishlamayapti: nusxalash, formula va protyagivaniye](/blog/excel-ishlamayapti/)
- [Google Sheets’da birgalikda tahrirlash huquqlari](/blog/google-sheets-da-jadvalni-birgalikda-tahrirlash-huquqlari/)
