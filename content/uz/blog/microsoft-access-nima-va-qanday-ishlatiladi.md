---
title: Microsoft Access nima va qanday ishlatiladi: baza tuzish
description: Microsoft Access nima va qanday ishlatiladi: jadval, forma, so‘rov va hisobot, rasmiy limitlar, Excel’dan farqi va mijozlar bazasi misoli.
date: 2026-12-26
slug: microsoft-access-nima-va-qanday-ishlatiladi
type: article
tags: Microsoft Access, ma’lumotlar bazasi, Excel, biznes
key: microsoft-access-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Microsoft Access — bu Windows kompyuterida ishlaydigan ma’lumotlar bazasi dasturi: jadvallarda ma’lumot saqlanadi, formalar orqali kiritiladi, so‘rovlar bilan tanlanadi va hisobot shaklida chiqariladi. U Excel’dan farqli ravishda bir-biriga bog‘langan jadvallar bilan ishlash uchun yaratilgan.

## Microsoft Access nima uchun kerak

Ma’lumot takrorlana boshlaganda va bitta jadval chalkashganda kerak bo‘ladi. Masalan, mijoz, buyurtma va tovar alohida jadvalda turib, kod orqali bog‘lanadi: mijoz telefoni bir joyda o‘zgartiriladi, hamma buyurtmada yangilanadi.

U kichik ichki tizim uchun mos, internet do‘kon yoki ko‘p filialli onlayn tizim uchun emas.

## Access turlari: obyektlari

| Obyekt | Vazifasi | Misol |
|---|---|---|
| Jadval (table) | ma’lumot saqlaydi | Mijozlar |
| Forma (form) | qulay kiritish oynasi | yangi buyurtma |
| So‘rov (query) | tanlab, hisoblaydi | oyda 1 mln so‘mdan ko‘p xarid qilganlar |
| Hisobot (report) | chop etishga tayyor | oylik sotuv |
| Makro va modul | takroriy amallar | tugma bilan eksport |

## Qayerdan olinadi va narxi

[Microsoft yordam sahifasiga](https://support.microsoft.com/en-US/Access/access-included-as-part-of-microsoft-365-and-office-365-subscriptions) ko‘ra, Access ayrim Microsoft 365 obunalariga kiradi, jumladan Business Standard va Premium. Bir martalik xarid varianti Access 2024 nomi bilan bor. Dastur faqat Windows uchun; Mac’da o‘rnatilmaydi. Narxni Microsoft sahifasidan 2026-yil dekabr holatiga qarab tekshiring va [Microsoft 365 biznes tariflari](/blog/microsoft-365-biznes-uchun/) bilan solishtiring.

## Access limitlari

[Rasmiy spetsifikatsiyaga](https://support.microsoft.com/en-us/access/access-specifications) ko‘ra, bitta .accdb fayl hajmi 2 GB bilan cheklangan, bir vaqtda ishlaydigan foydalanuvchilar soni esa 255 tagacha. Amalda ko‘p foydalanuvchi bir faylni tarmoq papkasida ochsa, sekinlashish va buzilish xavfi limitdan ancha oldin seziladi. Muntazam zaxira nusxa oling.

## Qanday boshlanadi: mijozlar bazasi

1. Qog‘ozda jadvallarni chizing: Mijozlar, Tovarlar, Buyurtmalar, Buyurtma qatorlari.
2. Har jadvalga takrorlanmas ID qo‘shing.
3. Access’da jadvallarni yarating va maydon turlarini tanlang (matn, son, sana, valyuta).
4. «Relationships» oynasida bog‘lang.
5. Kiritish formasini va oylik hisobotni yarating.
6. Sinov yozuvlari bilan tekshiring.

Namunaviy tuzilma:

| Jadval | Maydonlar |
|---|---|
| Mijozlar | ID, ism, telefon, tuman |
| Buyurtmalar | ID, mijoz_ID, sana, holat |
| Qatorlar | ID, buyurtma_ID, tovar_ID, soni, narx |

## Level Marketing tajribasi: baza reklama natijasini ko‘rsatadi

Level Marketing — Toshkentdagi marketing agentligi; jamoamizda 25 dan ortiq mutaxassis bor va 30 dan ortiq brend bizga ishonadi. Ish jarayonimizda natija reja va fakt bilan solishtiriladi, buning uchun mijoz bazasida manba va holat maydoni kerak. Kabinetlarimiz bo‘yicha mebel va interyerda o‘rtacha lid 4,39 dollar; bunday lidni yo‘qotish qimmat.

Maslahatimiz: Mijozlar jadvaliga «qaysi reklamadan keldi», «birinchi javob sanasi» va «sabab (nega olmadi)» ustunlarini qo‘shing. Shunda reklama qanchalik sotuvga yaqinlashayotgani ko‘rinadi. Kichik jamoada CRM ham yaxshi tanlov — ikkalasini solishtirib oling. Reklama va baza bog‘lanishini tekshirmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/). Oy oxirida har manba bo‘yicha nechta lid kelib, nechtasi xaridorga aylanganini bitta so‘rov bilan chiqarsangiz, qaysi reklamaga byudjet qo‘shish kerakligi ancha aniq bo‘ladi.

## Access va Excel farqi

| Mezon | Excel | Access |
|---|---|---|
| Vazifa | hisob-kitob, tahlil | bog‘langan yozuvlar |
| Takrorlanish | oson paydo bo‘ladi | bog‘lanish bilan kamayadi |
| Kiritish | katakka | forma orqali |
| O‘rganish | tez | biroz vaqt oladi |

Kichik ro‘yxat uchun [Excel va Google Sheets taqqoslovi](/blog/excel-yoki-google-sheets-farqi/) yetarli. Bir vaqtda ko‘p odam brauzerdan ishlashi kerak bo‘lsa, [CRM yoki mijozlar bazasi](/blog/mijozlar-bazasi-nima/) va veb-tizimni ko‘rib chiqing.

## So‘rov namunasi

Shu oyda buyurtma bermagan, lekin oldin xarid qilgan mijozlarni topish — eng foydali so‘rovlardan biri. Uni Access’ning so‘rov konstruktorida: Mijozlar va Buyurtmalar jadvalini qo‘shing, «oxirgi buyurtma sanasi» bo‘yicha shart qo‘ying. Natijani ro‘yxat qilib, qayta aloqa qiling.

## Shaxsiy ma’lumotlar va xavfsizlik

Bazada ism va telefon saqlasangiz, kimga kirish berishni cheklang va faylni parollang. Qoidalarni [mijozlar bazasi va shaxsiy ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/) maqolasidan o‘qing. Ortiqcha ma’lumot yig‘mang.

## Access qachon mos emas

- Mac kompyuterlardan ishlansa.
- Saytdagi buyurtmalar avtomatik tushishi kerak bo‘lsa.
- Bir necha filial internet orqali bir bazada ishlasa.
- Telefondan to‘liq ishlash kerak bo‘lsa.

Bunday holda veb-CRM, MySQL yoki boshqa server bazasini dasturchi bilan rejalashtiring.

## So‘rov va hisobotni tekshirish

So‘rov natijasini qo‘lda ham tekshiring: uchta mijozni tanlab, ularning buyurtmalarini sanang va hisobot bilan solishtiring. Farq chiqsa, odatda bog‘lanish noto‘g‘ri qo‘yilgan yoki bir mijoz ikki marta kiritilgan bo‘ladi. Takrorlarni kamaytirish uchun telefon raqami maydonini yagona (unique) qilib belgilang va formada majburiy maydonlarni ko‘rsating.

## Foydali odatlar

- Har hafta faylning nusxasini boshqa diskda saqlang.
- Jadval va maydonlarga tushunarli nom bering: `Mijozlar.Telefon`, `Buyurtmalar.Sana`.
- Faylni bo‘lib, ma’lumotlar bir joyda, forma va hisobotlar boshqasida turishini o‘ylab ko‘ring.
- Kirish huquqini lavozimga qarab bering.
- Qaysi maydon nima uchun kerakligini yozib qo‘ying — xodim almashsa ham baza tushunarli qoladi.

## Kichik misol: ustaxona (shartli)

Toshkentdagi konditsioner ta’mirlash ustaxonasida 400 ta mijoz bor deylik. Excelda bir mijoz uch xil yozilgan. Access’da mijoz bir marta kiritiladi, har chaqiruv alohida yozuv bo‘ladi va «oxirgi servisdan 12 oy o‘tganlar» ro‘yxati bitta so‘rov bilan chiqadi. Ularga eslatma yuborish orqali takroriy buyurtma olish mumkin — natijani o‘zingiz hisoblab boring.

Bazani yaratishdan oldin kim uni har kuni to‘ldirishini kelishib oling: to‘ldirilmagan jadval eng yaxshi tuzilmada ham foyda bermaydi.

## Savol-javob

### Access Mac’da ishlaydimi?

Yo‘q, Microsoft uni faqat Windows uchun beradi.

### Excel faylini import qilsa bo‘ladimi?

Ha, Access tashqi ma’lumotni import qiladi; ustun nomlarini oldindan tartibga keltiring.

### Access o‘rganish qiyinmi?

Jadval va forma darajasi bir necha kunda o‘rganiladi; murakkab so‘rovlar ko‘proq mashq talab qiladi.

### Bitta bazada nechta odam ishlaydi?

Rasmiy chegara yuqori, ammo tarmoq papkasida ko‘p odam ishlasa muammo bo‘lishi mumkin — sinab ko‘ring.

## Xulosa

Access bitta ofisdagi kichik bazaga mos, internet orqali ishlaydigan tizimga emas. Avval jadvallarni qog‘ozda chizing. Reklamadan kelgan mijozlar bazada yo‘qolayotgan bo‘lsa, [bepul audit](/ariza/) yordam beradi.

## Shu mavzuda yana

- [Mijozlar bazasi nima: tuzish, maydonlar va foyda](/blog/mijozlar-bazasi-nima/)
- [Excel yoki Google Sheets farqi: biznesga qaysi biri](/blog/excel-yoki-google-sheets-farqi/)
- [Microsoft 365 nima: biznes tariflari, bepul veb va Copilot](/blog/microsoft-365-biznes-uchun/)
