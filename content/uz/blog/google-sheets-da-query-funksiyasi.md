---
title: Google Sheets da QUERY funksiyasi: tayyor misollar
description: Google Sheets da QUERY funksiyasi: sintaksis, select, where, group by, order by, sana bilan filtr va do‘kon savdosi jadvalida tayyor formulalar misoli.
date: 2026-12-27
slug: google-sheets-da-query-funksiyasi
type: article
tags: Google Sheets, QUERY, formulalar, savdo hisoboti
key: google-sheets-da-query-funksiyasi
rubric: biznes
cohort: biz3
---

Google Sheets da QUERY funksiyasi — jadvaldan kerakli qator va ustunlarni bitta formula bilan tanlab, jamlab va saralab beradigan funksiya: =QUERY(A1:E100; "select B, sum(E) group by B"; 1). So‘rov tili SQL ga o‘xshaydi, lekin ustunlar nomi bilan emas, harfi (A, B) bilan yoziladi.

## Sintaksis

QUERY uchta argument oladi: ma’lumot diapazoni, qo‘shtirnoq ichidagi so‘rov matni va sarlavha qatorlari soni (ixtiyoriy). Uchinchisi ko‘rsatilmasa, Google uni taxmin qiladi, shu sabab 1 yoki 0 deb aniq yozgan ma’qul. Rasmiy tavsif [Google yordam sahifasida](https://support.google.com/docs/answer/3093343). Argumentlar ajratgichi hududiy sozlamaga qarab vergul yoki nuqtali vergul bo‘ladi; so‘rov matni ichidagi ustunlar esa har doim vergul bilan ajratiladi.

Bitta ustunda son va matn aralashsa, ustun turi ko‘pchilikka qarab aniqlanadi, qolgani bo‘sh deb olinadi. Shuning uchun «summa» ustuniga «kelishilgan» kabi so‘z yozmang.

## Namuna jadval

Quyidagi shartli do‘kon savdosi A1:E7 oralig‘ida turibdi (A — sana, B — menejer, C — mahsulot, D — soni, E — summa so‘m):

| A: Sana | B: Menejer | C: Mahsulot | D: Soni | E: Summa |
|---|---|---|---|---|
| 01.12 | Aziza | Gilam | 2 | 3 200 000 |
| 01.12 | Bekzod | Parda | 5 | 2 500 000 |
| 02.12 | Aziza | Parda | 3 | 1 500 000 |
| 03.12 | Dilnoza | Gilam | 1 | 1 600 000 |
| 04.12 | Bekzod | Gilam | 4 | 6 400 000 |
| 05.12 | Aziza | Ko‘rpa | 6 | 2 400 000 |

## Tayyor formulalar

| Vazifa | Formula |
|---|---|
| Faqat Azizaning savdolari | =QUERY(A1:E7;"select * where B = 'Aziza'";1) |
| 2 mln so‘mdan katta | =QUERY(A1:E7;"select B, C, E where E > 2000000";1) |
| Menejer bo‘yicha jami | =QUERY(A1:E7;"select B, sum(E) group by B order by sum(E) desc";1) |
| Eng katta 3 ta sotuv | =QUERY(A1:E7;"select * order by E desc limit 3";1) |
| Sarlavhani o‘zgartirish | =QUERY(A1:E7;"select B, sum(E) group by B label sum(E) 'Jami'";1) |

Menejer bo‘yicha jamlashda natija: Bekzod — 8 900 000, Aziza — 7 100 000, Dilnoza — 1 600 000. Jami 17 600 000 so‘m.

## Sana bilan filtrlash

Sana matn ko‘rinishida emas, date 'yyyy-mm-dd' shaklida yoziladi. Masalan, 3-dekabrdan boshlab: =QUERY(A1:E7;"select * where A >= date '2026-12-03'";1). Sana katakdan olinsa, matnni birlashtirib yozing: ="select * where A >= date '"&TEXT(G1;"yyyy-mm-dd")&"'". Bunda G1 katakda boshlanish sanasi turadi va menejer faqat shu katakni o‘zgartiradi.

Matn bo‘yicha filtrda bir tirnoq ishlatiladi: where C = 'Parda'. Qisman moslik uchun contains: where C contains 'Gil'.

## Level Marketing tajribasi: avval savolni yozing, keyin formulani

Level Marketing — 3 yildan beri ishlayotgan Toshkent marketing agentligi; Meta reklama kabinetlarida 700 ming dollardan ortiq byudjet boshqarganmiz. Bunday hajmda jadval savolga javob bermasa, u shunchaki ro‘yxat bo‘lib qoladi. Shuning uchun so‘rovni yozishdan oldin savolni bir gapda yozishni maslahat beramiz: «qaysi manbadan eng arzon ariza keldi?» yoki «qaysi menejer javobsiz qolgan arizaga ega?».

Misol uchun, kabinetlarimizda ariza narxi Toshkentda ko‘p sohada butun mamlakat auditoriyasidan qimmat: asbob-uskuna do‘koni uchun $0,68 va $0,45. Shu kabi farqni ko‘rish uchun jadvalda hudud ustuni bo‘lsin va QUERY ni group by hudud bilan yozing. Hisobotingizni birga tahlil qilish uchun [bepul audit so‘rang](/ariza/).

Ikkinchi maslahat: hisobot varag‘ida har bir formula tepasiga o‘sha savolni yozib qo‘ying. Bir oydan keyin ham hamkasbingiz jadval nima uchun qurilganini tushunadi va raqamni noto‘g‘ri talqin qilmaydi.

## Ko‘p uchraydigan xatolar

- «Unable to parse query string» — tirnoqlar aralashgan: tashqarida qo‘shtirnoq, ichkarida bir tirnoq bo‘lishi kerak.
- Natija bo‘sh — sana matn sifatida kiritilgan; katak formatini sanaga o‘tkazing.
- #REF! — natija yoziladigan joyda boshqa ma’lumot bor, bo‘shating.
- Ustun harfi ishlamaydi — diapazon IMPORTRANGE yoki {} massiv bo‘lsa, Col1, Col2 yozing.
- Kichik-katta harf — where B = 'aziza' Aziza ni topmaydi; where lower(B) = 'aziza' yozing.

## Qachon QUERY, qachon boshqa vosita

Bitta shart bo‘yicha yig‘ish uchun SUMIFS yetadi. Bir necha ustunli hisobot, saralash va guruhlash kerak bo‘lsa, QUERY qisqaroq. Bir nechta faylni birlashtirish uchun [Google Sheets da IMPORTRANGE formulasi: misol va xatolar](/blog/google-sheets-da-importrange-formulasi/) qo‘llanmasini ko‘ring. Grafik va filtrli boshqaruv paneli kerak bo‘lsa, [Looker Studio’da biznes egasi uchun hisobot: qadamma-qadam](/blog/looker-studio-hisobot/) usuli qulayroq. Jadval tuzilishi bo‘yicha asos uchun [Excel da kassa daftari yuritish: shablon va formulalar](/blog/excel-da-kassa-daftari-yuritish/) maqolasidagi ustun tartibi ham yordam beradi.

## Oylik hisobot va bir necha shart

Bir so‘rovda bir nechta shartni and va or bilan birlashtirish mumkin: =QUERY(A1:E7;"select A, B, E where C = 'Gilam' and E > 2000000";1). Natijada faqat ikkita qator qoladi: Aziza (3 200 000) va Bekzod (6 400 000).

Mahsulot kesimida menejerlarni yonma-yon ko‘rish uchun pivot ishlatiladi: =QUERY(A1:E7;"select C, sum(E) group by C pivot B";1). Qatorlarda mahsulot, ustunlarda menejer, kesishmada summa chiqadi. Bo‘sh katak — o‘sha menejer bu mahsulotni sotmagan degani.

O‘rtacha chek uchun avg, sotuvlar soni uchun count qo‘llanadi: =QUERY(A1:E7;"select B, count(E), avg(E) group by B";1). Aziza uchta sotuv qilgan, o‘rtachasi taxminan 2 366 667 so‘m; Bekzodda ikkita sotuv, o‘rtacha 4 450 000 so‘m. Faqat jami summaga qarasangiz, bu farq ko‘rinmaydi.

## Savol-javob

### QUERY da ustun nomi bilan yozsa bo‘ladimi?

Oddiy diapazonda ustun harflari (A, B) ishlatiladi. Sarlavha nomi so‘rovda identifikator sifatida ishlamaydi.

### Natijani boshqa varaqqa chiqarsa bo‘ladimi?

Ha: =QUERY(Savdo!A1:E500; "select B, sum(E) group by B"; 1) formulasini istalgan varaqqa yozing.

### QUERY bilan ma’lumotni o‘zgartirsa bo‘ladimi?

Yo‘q. U faqat o‘qiydi va natijani alohida chiqaradi, manba saqlanib qoladi.

## Xulosa

Beshta kalit so‘z — select, where, group by, order by, label — ko‘p hisobotlarni yopadi. Avval savolni yozing, keyin shu namunalardan bittasini o‘zingizning diapazoningizga moslang va natijani qo‘lda bir qatorda tekshiring.

## Shu mavzuda yana

- [Google Sheets da IMPORTRANGE formulasi: misol va xatolar](/blog/google-sheets-da-importrange-formulasi/)
- [Google Sheets’da CRM shablon: ustunlar, formulalar va tartib](/blog/google-sheetsda-crm-shablon/)
- [Excel uchun promptlar: 22 ta tayyor prompt va formula tekshiruvi](/blog/excel-uchun-promptlar/)
