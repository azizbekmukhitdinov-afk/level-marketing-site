---
title: Excel ishlamayapti: nusxalash, formula va protyagivaniye
description: Excel ishlamayapti: tortib to‘ldirish, nusxa qo‘yish (Ctrl+V), formula hisoblanmasligi yoki dastur ochilmasa. Sabab, sozlama joyi va yechim qadamlari.
date: 2026-12-24
slug: excel-ishlamayapti
type: article
tags: Excel, formula, Microsoft Office, nosozlik
key: excel-ishlamayapti
rubric: biznes
cohort: reach
---

Excel ishlamasa, avval muammoni aniqlang: tortib to‘ldirish, nusxalash, formula yoki dasturning o‘zi. Ko‘pincha sabab bitta o‘chirilgan sozlama yoki varaq himoyasi. Veb-versiyani [excel.cloud.microsoft](https://excel.cloud.microsoft) da ochib, faylning o‘zi ishlayotganini tekshirish mumkin: u yerda ishlasa, muammo kompyuterdagi dasturda.

Bu Microsoft sahifasi emas, mustaqil qo‘llanma. Menyu nomlari Excel versiyasi va interfeys tiliga qarab farq qiladi.

## Tortib to‘ldirish (protyagivaniye) ishlamayapti

Katakning pastki o‘ng burchagidagi kichik kvadrat chiqmasa yoki tortilmasa:

1. **File → Options → Advanced** ni oching.
2. «Editing options» ostida **Enable fill handle and cell drag-and-drop** belgisini qo‘ying ([Microsoft yo‘riqnomasi](https://support.microsoft.com/en-us/office/display-or-hide-the-fill-handle-80918200-9ae9-4615-93c9-13d4f1496f81)).
3. Mac’da: Excel → Preferences → Edit → «Allow fill handle and cell drag-and-drop».
4. Varaq himoyalanganini tekshiring: **Review → Unprotect Sheet**.

Raqamlar ketma-ket o‘smay, bir xil son takrorlansa: ikkita katakka 1 va 2 yozib, ikkalasini birga belgilab torting. Faqat bitta katak bo‘lsa, Ctrl bosib tortish ketma-ketlikni beradi. Keyin chiqadigan «Auto Fill Options» tugmasidan «Fill Series» ni tanlash ham mumkin.

## Formula hisoblanmayapti yoki matn bo‘lib turibdi

- **Qiymat yangilanmaydi.** File → Options → Formulas → «Workbook Calculation» → **Automatic**. Tez tekshirish uchun F9 bosing.
- **Katakda formulaning o‘zi ko‘rinadi.** **Formulas → Show Formulas** yoqilgan bo‘lishi mumkin (Ctrl + `). O‘chiring ([Microsoft](https://support.microsoft.com/en-us/excel/display-or-hide-formulas)).
- **Katak «Text» formatida.** Formatni **General** qiling, F2 bosib, Enter qiling.
- **«=» belgisi yo‘q** yoki boshida bo‘sh joy bor. Uni olib tashlang.
- Argumentlar ajratgichi kompyuter mintaqa sozlamasiga qarab «,» yoki «;» bo‘lishi mumkin.

## Nusxalash va Ctrl+V ishlamayapti

1. Boshqa dasturga (masalan, Bloknot) nusxa olib, qo‘yib ko‘ring. U yerda ham ishlamasa, muammo klaviatura yoki tizimda.
2. **Paste Special** (Ctrl+Alt+V) bilan faqat qiymatni qo‘yib ko‘ring.
3. Varaq himoyasi va birlashtirilgan (merged) kataklarni tekshiring: o‘lcham mos kelmasa, qo‘yish rad etiladi.
4. Nusxa maydoni bir xil shaklda bo‘lsin yoki faqat yuqori chap katakni belgilang.
5. Ikkita Excel oynasi alohida ochilgan bo‘lsa, ikkala faylni bitta oynada oching.
6. Buferni bo‘shatish uchun Excel’ni yopib qayta oching.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Kvadrat (marker) yo‘q | sozlama o‘chirilgan | Options → Advanced → Editing options |
| Formula yangilanmaydi | hisoblash qo‘lda | Calculation → Automatic |
| Qo‘yish rad etiladi | maydon o‘lchami yoki himoya | bitta katakni belgilang, himoyani oching |
| Dastur qotib qoladi | qo‘shimcha (add-in) | Safe Mode’da sinang |
| «Unlicensed Product» | aktivatsiya o‘tmagan | litsenziya akkauntiga kiring |

## Level Marketing tajribasi: hisobot jadvali buzilmasin

Level Marketing Toshkentda 3 yildan beri reklama bilan shug‘ullanadi. Biz mijozlarga oylik hisobotni shaxsan ofisida taqdim etamiz, shuning uchun jadval bilan bog‘liq amaliy xulosamiz bor: hisobot fayli bitta odamning kompyuterida emas, umumiy diskda tursin va formulali kataklar qo‘lda o‘zgartirilmasin.

Maslahat: xom ma’lumot (arizalar) alohida varaqda, hisob-kitob boshqasida bo‘lsin, ariza narxi formulasini bitta joyda yozing. Shunda nimadir buzilsa, sababini bir daqiqada topasiz. Reklama kabinetlarimiz bo‘yicha ta’lim sohasida lid formasi arizasi o‘rtacha $1,59, mebel va interyerda $4,39 turadi. Bu reklama raqami, sotuv emas, lekin jadvalda soha va manbani alohida ustunga yozsangiz, qaysi e’lon qimmatga tushayotgani ko‘rinadi. Reklama arizalari hisobini birga tartiblashni istasangiz, [bepul auditga yoziling](/ariza/).

## Filtr yoqilgan jadvalda muammo

Filtrlangan ro‘yxatda tortib to‘ldirish yoki qo‘yish kutilmagan natija berishi mumkin: yashirin qatorlar ham o‘zgaradi yoki qo‘yish rad etiladi. Avval **Data → Clear** bilan filtrni olib tashlang, ishni bajaring, keyin filtrni qaytaring. Muhim fayl bilan ishlashdan oldin nusxa saqlang, xato qilgan bo‘lsangiz, Ctrl+Z bilan bekor qiling.

## Telefon va veb-versiya

Telefon ilovasida ayrim funksiyalar yo‘q yoki boshqacha joylashgan: tortib to‘ldirish o‘rniga menyudagi «Fill» buyrug‘ini qidiring. Veb-versiyada ishlayotgan formula kompyuterda ishlamasa, dasturni yangilang: yangi funksiyalar eski Excel’da bo‘lmasligi mumkin.

## Excel ochilmaydi yoki qotib qoladi

- **Safe Mode:** Ctrl bosib Excel yorlig‘ini ikki marta bosing va «Yes» deng, yoki Win+R → `excel /safe` ([Microsoft](https://support.microsoft.com/en-us/office/lifecycle/open-office-apps-in-safe-mode-on-a-windows-pc)). Safe Mode’da ishlasa, sababi qo‘shimchalarda.
- **Ta’mirlash:** Start tugmasi ustida o‘ng tugma → Installed apps → Microsoft 365 → Modify → Quick Repair, keyin Online Repair ([Microsoft](https://support.microsoft.com/en-us/office/lifecycle/repair-an-office-application)).
- **Bitta fayl ochilmasa:** File → Open → Browse, faylni tanlang, «Open» yonidagi strelka → Open and Repair.
- Avval faylning nusxasini saqlab qo‘ying.

## Litsenziya xatosi va pirat dastur

«Unlicensed Product» yozuvi chiqsa, faylni ko‘rish va chop etish mumkin, lekin tahrirlash cheklanadi. Obunangiz bog‘langan akkauntga kiring. «Aktivator» va crack dasturlarini ishlatmang: ular virus olib kiradi. Rasmiy yo‘l: [Excel yuklab olish](/blog/excel-yuklab-olish/) va [Excel kirish](/blog/excel-kirish/).

## Formulani tekshirib olish

Formulani noto‘g‘ri yozgan bo‘lsangiz, sun’iy intellektga matnini va xato kodini berib so‘rang, javobini test varaqda tekshiring: [Excel uchun promptlar](/blog/excel-uchun-promptlar/). Mijoz ma’lumotini yubormang.

## Savol-javob

### Excel’da protyagivaniye nega ishlamaydi?

Ko‘pincha «Enable fill handle and cell drag-and-drop» sozlamasi o‘chirilgan yoki varaq himoyalangan.

### Excel formulani hisoblamasa nima qilaman?

Hisoblashni Automatic qiling va katak formati Text emasligini tekshiring.

### Ctrl+V ishlamasa, klaviatura aybdormi?

Bloknotda sinang: u yerda ishlasa, muammo Excel faylida.

## Shu mavzuda yana

- [Excel kirish: onlayn, kompyuter va telefonda Excel’ga kirish](/blog/excel-kirish/)
- [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
