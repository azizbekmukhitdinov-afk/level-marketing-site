---
title: Excel da sarlavha qatorini muzlatish: qator va ustun
description: Excel va Google Sheets’da sarlavha qatori hamda birinchi ustunni muzlatish, bir nechta qatorni qotirish, bekor qilish va chop etish.
date: 2026-12-27
slug: excel-da-sarlavha-qatorini-muzlatish
type: article
tags: excel, sarlavha muzlatish, freeze panes, google sheets
key: excel-da-sarlavha-qatorini-muzlatish
rubric: biznes
cohort: biz3
---

Sarlavha qatorini muzlatish uchun View → Freeze Panes → Freeze Top Row ni bosing: pastga aylantirsangiz ham birinchi qator ko‘rinib turadi. Qator va ustunni birga qotirish uchun esa ulardan pastdagi va o‘ngdagi katakni tanlab, Freeze Panes ni bosing. Bekor qilish — Unfreeze Panes.

## Birinchi qator yoki birinchi ustunni qotirish

View menyusida tayyor uchta variant bor va katak tanlashning hojati yo‘q.

| Kerakli natija | Buyruq |
|---|---|
| Faqat 1-qator | Freeze Panes → Freeze Top Row |
| Faqat A ustun | Freeze Panes → Freeze First Column |
| Ikkalasi birga | B2 ni tanlang → Freeze Panes |
| Bekor qilish | Unfreeze Panes |

## Bir nechta qator va ustunni muzlatish

Qoida bitta: tanlangan katakdan yuqoridagi qatorlar va chapdagi ustunlar qotadi. Masalan, hisobotda 1–3-qatorlarda sarlavha va filtrlar, A–B ustunlarda sana va mijoz ismi tursa, C4 katakni tanlab Freeze Panes bosiladi.

Shartli misol:

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Dekabr savdosi | | | |
| 2 | Menejer: barchasi | | | |
| 3 | Sana | Mijoz | Mahsulot | Summa, so‘m |
| 4 | 02.12 | Aziz | Stul | 450 000 |

Bu yerda C4 tanlanadi. Muhimi: buyruqni bosishdan oldin varaqni eng boshiga olib boring. Ekranda 1-qator ko‘rinmay turganda qotirsangiz, yuqoridagi qatorlar “yashirinib” qoladi. Qadamlar [Microsoft yordam sahifasida](https://support.microsoft.com/en-us/excel/get-started/freeze-panes-to-lock-rows-and-columns) ko‘rsatilgan.

## Chop etganda sarlavhani har sahifada chiqarish

Muzlatish faqat ekranga ta’sir qiladi. Bosma nusxada sarlavha takrorlanishi uchun Page Layout → Print Titles ni oching va “Rows to repeat at top” maydoniga `$1:$1` yozing. Keyin chop etishdan oldingi ko‘rinishda ikkinchi sahifani tekshiring.

## Freeze va Split farqi

Freeze sarlavhani joyida ushlab turadi. Split esa oynani alohida aylanadigan bo‘laklarga ajratadi: bir varaqning yuqori va pastki qismini solishtirishda qulay. Kundalik jadval uchun Freeze yetarli.

## Level Marketing tajribasi: hisobot mijoz oldida o‘qilishi kerak

Biz Toshkentdagi marketing agentlikmiz va oylik hisobotni mijoz ofisida shaxsan taqdim etamiz. Ekranda 200 qatorlik jadval ochilganda sarlavha ko‘rinmasa, tinglovchi qaysi ustun arizalar, qaysi biri xarajat ekanini yo‘qotib qo‘yadi.

Mebel va interyer bo‘yicha reklama kabinetlarimizda lid-forma arizasi o‘rtacha $4.39, interyer dizayni esa eng qimmat yo‘nalish; tayyor mebel va matraslarda narx ancha past bo‘lishi mumkin. Bunday jadvalda mahsulot nomi turgan birinchi ustun ham qotirilgan bo‘lsa, raqamni o‘ngga surganda qaysi mahsulot haqida gap ketayotgani aniq qoladi. Maslahatimiz: taqdimot oldidan sarlavha qatori va nom ustunini muzlatib, masshtabni bir ekranga moslang.

Hisobot tuzilishini birga ko‘rish uchun [bepul audit](/ariza/) so‘rang.

Yana bir odat: hisobotni yuborishdan oldin faylni eng yuqoriga qaytarib saqlang. Qabul qiluvchi uni sarlavhadan boshlab ochadi.

Hisobot shablonida muzlatishni oldindan sozlab qo‘ying.

Yangi xodimga shablonni ko‘rsatib bering.

Shablonni yangilaganda jamoaga xabar bering.

## Google Sheets’da muzlatish

Google Sheets’da qator yoki ustunni tanlang, View → Freeze menyusini oching va nechta qator yoki ustun qotirilishini belgilang. Bekor qilish uchun shu menyuda “No rows” yoki “No columns” tanlanadi. [Google yordam sahifasi](https://support.google.com/docs/answer/9060449?hl=en) buni batafsil ko‘rsatadi.

## Muzlatish ishlamasa

Katak tahrirlanayotgan bo‘lsa, buyruq faol bo‘lmaydi — Enter yoki Esc bosing. Page Layout ko‘rinishida muzlatish ishlamaydi: View → Normal ga qayting. Varaqning bir qismi aylanmay qolgan bo‘lsa, oldin qo‘yilgan muzlatishni Unfreeze Panes bilan olib tashlang. Har varaq uchun sozlama alohida.

## Qaysi jadvalda nimani qotirish kerak

Muzlatish joyi jadval tuzilishiga bog‘liq. Uch ko‘p uchraydigan holat:

| Jadval turi | Nima ko‘rinib turishi kerak | Tanlanadigan katak |
|---|---|---|
| Arizalar ro‘yxati | sarlavha qatori | Freeze Top Row |
| Ombor qoldig‘i | sarlavha va mahsulot kodi | B2 |
| Oylik hisobot (oylar ustunda) | ikki qator sarlavha va ko‘rsatkich nomi | B3 |

Kenglik bo‘yicha katta hisobotda birinchi ustun qotirilmasa, o‘ngdagi oylarga o‘tganda qaysi ko‘rsatkich o‘qilayotgani yo‘qoladi. Aksincha, juda ko‘p qator yoki ustunni qotirish kichik ekranli noutbukda ishchi maydonni yeb qo‘yadi: aylantirish uchun joy qolmaydi. Uch qatordan ko‘p qotirmaslikka harakat qiling.

## Sarlavha qatorini to‘g‘ri tayyorlash

Muzlatilgan qator foydali bo‘lishi uchun unda qisqa va aniq nomlar tursin: “Sana”, “Mijoz”, “Summa, so‘m”. Uzun nomlarni Wrap Text bilan ikki qatorga o‘tkazing. Birlashtirilgan (Merge) kataklardan saqlaning: ular filtr va saralashga xalaqit beradi. Sarlavha ustiga filtr qo‘ying (Ctrl+Shift+L), shunda qotirilgan qatorning o‘zidan turib ma’lumotni ajratasiz.

## Ikki varaq yonida ishlash

Bir faylning ikki varag‘ini yonma-yon ko‘rish kerak bo‘lsa, View → New Window, keyin Arrange All ni bosing. Har oynada muzlatish o‘z holicha ishlaydi, shuning uchun sarlavhalar ikkala tomonda ham ko‘rinib turadi.

## Telefon va planshetda ko‘rish

Rahbar hisobotni ko‘pincha telefonda ochadi. Kichik ekranda muzlatilgan qatorlar katta joy egallaydi, shuning uchun telefonga mo‘ljallangan varaqda bitta sarlavha qatori va bitta nom ustuni yetarli. Uzun sarlavhalarni qisqartiring, ustun kengligini ma’lumotga moslang.

Amaliy tartib quyidagicha:

1. Asosiy ma’lumot varag‘idan alohida “Xulosa” varag‘ini yarating.
2. Unga eng muhim besh-olti ko‘rsatkichni formula bilan olib keling.
3. Birinchi qatorni muzlating.
4. Faylni telefonda ochib, aylantirib ko‘ring.

Xulosa varag‘i birinchi turishi kerak: fayl ochilganda ko‘rinadigan narsa shu bo‘ladi. Katta jadvalni to‘liq ko‘rsatish shart emas, savol tug‘ilsa, ma’lumot varag‘i yonida turadi. Shunday qilib muzlatish texnik tugmadan hisobotni o‘qishga qulay qiladigan vositaga aylanadi.

## Muzlatish bilan adashtiriladigan vositalar

Hide qator yoki ustunni butunlay yashiradi, Group ularni tugma bilan yig‘ib-ochadi, Freeze esa ko‘rinib turishini ta’minlaydi. Keraksiz ustunlar ko‘p bo‘lsa, muzlatishdan oldin ularni guruhlang: ekran kengayadi va qotirilgan ustun kamroq joy oladi.

## Saqlash

Muzlatishni sozlagach, faylni saqlang va qayta ochib tekshiring.

## Savol-javob

### Jadvalning o‘rtasidagi qatorni qotirsa bo‘ladimi?

Yo‘q. Faqat tanlangan katakdan yuqorida va chapda joylashgan qismlar qotadi.

### Excel jadvali (Ctrl+T) uchun muzlatish kerakmi?

Uzun jadvalda Excel ustun harflari o‘rnida sarlavhalarni ko‘rsatadi, lekin birinchi ustun uchun muzlatish baribir foydali.

### Muzlatish boshqa foydalanuvchilarda ham ko‘rinadimi?

Fayl bilan birga saqlanadi, mobil ilovada ko‘rinishi biroz farq qilishi mumkin.

### Uni qulflash bilan adashtirmaslik kerakmi?

Ha, muzlatish ma’lumotni himoya qilmaydi. Buning uchun [varaqni parol bilan himoyalash](/blog/excel-jadvalni-parol-bilan-himoyalash/) bor.

## Xulosa

Uzun jadvalda birinchi ish — sarlavhani qotirish: B2 ni tanlab, Freeze Panes. Arizalar va reklama hisobini tartibga solishda yordam kerak bo‘lsa, [bepul auditdan](/ariza/) boshlang.

## Shu mavzuda yana

- [Excel jadvalni parol bilan himoyalash: varaq va fayl](/blog/excel-jadvalni-parol-bilan-himoyalash/)
- [Excel klaviatura tezkor tugmalari: kundalik ish uchun](/blog/excel-klaviatura-tezkor-tugmalari/)
- [Xarajatlar jadvali namuna: ustunlar va formulalar](/blog/xarajatlar-jadvali-namuna/)
