---
title: Google Analytics 4 da o‘z tashrifingizni chiqarib tashlash
description: Google Analytics 4 da o‘z tashrifingizni chiqarib tashlash: ichki trafik qoidasi, ma’lumot filtri, sinov holati, IP o‘zgarishi va jamoa uchun ro‘yxat.
date: 2026-12-27
slug: google-analytics-4-da-oz-tashrifingizni-chiqarib-tashlash
type: article
tags: google analytics 4, ichki trafik, IP filtr, sayt analitikasi
key: google-analytics-4-da-oz-tashrifingizni-chiqarib-tashlash
rubric: sotuv
cohort: biz3
---

Google Analytics 4 da o‘z tashrifingizni chiqarib tashlash ikki qadamda bo‘ladi: avval ichki trafikni IP-manzil bo‘yicha aniqlaydigan qoida yaratasiz, keyin «Internal Traffic» turidagi ma’lumot filtrini Exclude bilan yoqasiz. Filtrni avval sinov holatida tekshiring, chunki faol filtr ma’lumotni qaytarib bo‘lmas tarzda o‘chiradi.

## Nega o‘z tashrifingiz hisobotni buzadi

Xodimlar saytni tekshiradi, narxlarni ko‘radi, formani sinaydi. Kichik saytda bu tashriflarning sezilarli qismi bo‘lishi mumkin: konversiya pasayadi yoki aksincha sinov arizalari tufayli ko‘tarilib ketadi. [Google yordam maqolasi](https://support.google.com/analytics/answer/10104470) IP-manzil yoki diapazon bo‘yicha sayt faoliyatini filtrlash mumkinligini, ilova foydalanuvchilarini esa bu usulda ajratib bo‘lmasligini yozadi.

## 1-qadam: ichki trafik qoidasi

Maqoladagi tartib (tahrirlash uchun resurs darajasida Editor huquqi kerak):

1. Admin → Data collection and modification → Data streams.
2. Veb oqimini tanlang → Configure tag settings → Show more.
3. Define internal traffic → Create.
4. Qoidaga nom bering, traffic_type qiymati sifatida internal qoldiring.
5. IP-manzil moslik turini tanlang va ofis manzilini kiriting. «What’s my IP address?» bosib ko‘rish mumkin.
6. Bir nechta shart qo‘shsangiz, ular «yoki» tarzida ishlaydi. Create bosing.

## 2-qadam: ma’lumot filtri

1. Admin → Data collection and modification → Data filters.
2. Create Filter → Internal Traffic.
3. Nom bering (40 belgigacha) va Exclude tanlang.
4. Holatni Testing qiling va saqlang.

Uch holat bor: **Testing** (ma’lumot belgilanadi, o‘chirilmaydi), **Active** (doimiy ta’sir), **Inactive** (ishlamaydi). Maqolaga ko‘ra filtr qo‘llanishi 24–36 soat olishi mumkin; bitta resursda eng ko‘pi bilan 10 ta ma’lumot filtri yaratiladi (2026-yil dekabr holatiga).

## Level Marketing tajribasi: hisobotdagi raqam toza bo‘lsin

Level Marketing — Toshkentdagi marketing agentligi, 200 dan ortiq loyihada qatnashganmiz. Oylik hisobotni mijozning ofisida shaxsan taqdim etamiz va rejani haqiqat bilan solishtiramiz.

Bunday suhbatda eng foydali narsa — raqam qayerdan kelganini tushuntira olish. Maslahatimiz: filtr yoqilgan sanani hisobotga yozing, o‘zingiz va pudratchilar sinov arizasini qachon yuborganini belgilang. Shunda «konversiya nega o‘zgardi?» degan savolga javob bor. Sinov arizalarini CRM yoki jadvalda «test» deb belgilang va sotuv hisobidan chiqaring. O‘lchov tizimingizni ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

Ishimiz brifdan boshlanadi: avval hozirgi holatni, ya’ni boshlang‘ich nuqtani yozib olamiz. O‘lchov filtrini ham shu paytda yoqsangiz, keyingi oylar bir xil qoida bilan sanaladi. Filtrdan oldingi oyni keyingi oy bilan solishtirganda bu farqni alohida eslatib o‘ting va raqamlarni bitta qatorga qo‘shib yubormang.

## IP o‘zgarsa va mobil internet

Uy va mobil internetda IP ko‘pincha o‘zgaradi, shuning uchun IP filtri ofis uchun yaxshi ishlaydi, sayyor xodimlar uchun emas. Ofis internet provayderidan doimiy IP bor-yo‘qligini so‘rang. Jamoa uchun boshqa variant — dasturchi sinov vaqtida debug rejimini ishlatsa, [dasturchi trafigi filtri](https://support.google.com/analytics/answer/13296662) debug rejimi yoqilgan foydalanuvchilar ma’lumotini chiqaradi.

| Holat | Yechim |
|---|---|
| Doimiy IP li ofis | Ichki trafik qoidasi |
| Uyda ishlovchilar | Ularning IP’sini vaqtincha qo‘shish yoki hisobotda ajratish |
| Dasturchi sinovi | Developer Traffic filtri |
| O‘tgan davr | Filtr orqaga ta’sir qilmaydi, hisobot filtri ishlating |

## Tekshirish

Testing holatida Explore’da erkin shakl hisobot tuzing: qatorda «Test data filter name» va hodisa nomi, qiymatda hodisa soni. Ofisdan saytga kiring va belgilangan hodisalar chiqayotganini ko‘ring. To‘g‘ri bo‘lsa, filtrni Active qiling. Qaytarish mumkin emasligini yodda tuting: agar faqat ko‘rinishdan yashirmoqchi bo‘lsangiz, hisobot filtridan foydalaning.

## Ko‘p uchraydigan xatolar

- Sinamasdan Active qilish.
- Umumiy internet (masalan, biznes markaz) IP’sini kiritib, mijozlarni ham chiqarib yuborish.
- Qoida yaratib, filtrni yoqmaslik.
- traffic_type nomini qoidada va filtrda har xil yozish.
- IP o‘zgarganini sezmaslik — har chorakda tekshiring.

Asosiy sozlash bo‘yicha: [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/).

## Jamoa uchun ro‘yxat: kimning manzilini qo‘shish kerak

Filtr faqat siz ko‘rsatgan manzillarga ishlaydi. Boshlashdan oldin jadval tuzing:

| Kim | Qayerdan kiradi | Qaror |
|---|---|---|
| Ofis xodimlari | Ofis internet | Qoidaga ofis IP |
| Uydan ishlovchi menejer | Uy interneti | IP o‘zgarsa, hisobotda hisobga olish |
| Agentlik | O‘z ofisi | IP so‘rab qo‘shish |
| Dasturchi | Turli joy | Debug rejimi filtri |

IP ro‘yxatini sana bilan saqlang. Ofis internet provayderi almashsa yoki router yangilansa, manzil o‘zgarishi mumkin, shuni kalendarga eslatma qilib qo‘ying.

## Filtr ishlamayotgandek tuyulsa

Avval holatni tekshiring: Testing holatida ma’lumot o‘chirilmaydi, faqat belgilanadi, shuning uchun hisobotda tashriflar ko‘rinishda qoladi. Keyin qoida va filtr bir xil traffic_type qiymatidan foydalanayotganini solishtiring. O‘zingizning haqiqiy tashqi IP’ingizni ofisdan qayta tekshiring — ichki tarmoq manzili (masalan, 192.168 bilan boshlanadigan) emas, aynan tashqi manzil kerak. VPN yoki mobil internet orqali kirsangiz, manzil boshqa bo‘ladi. Oxirida, 24–36 soat o‘tmagan bo‘lsa, kuting.

## Sinov arizalari haqida

Analytics filtri CRM’dagi sinov arizasini o‘chirmaydi va Meta piksel hodisalariga ta’sir qilmaydi. Shuning uchun sinov paytida ismga «test» deb yozing va sotuv hisobotidan chiqaring. Reklama kabinetida test uchun Events Manager’dagi sinov vositasidan foydalaning: [Piksel hodisalari ikki marta sanalsa nima qilish kerak](/blog/piksel-hodisalari-ikki-marta-sanalsa-nima-qilish/).

## Filtrdan keyin nima kutiladi

Tashriflar soni biroz kamayishi mumkin — bu yo‘qotish emas, tozalash. Solishtirish uchun filtr yoqilgan sanadan oldingi va keyingi davrni alohida ko‘ring va farqni rahbarga shu sana bilan tushuntiring.

## Har chorakda qayta tekshirish

Filtr bir marta sozlanib unutiladi, ofis esa o‘zgaradi: yangi provayder, yangi filial, yangi pudratchi. Har chorakda IP ro‘yxatini yangilang, sinov tashrifi qiling va filtr holatini ko‘ring. Yangi filial ochilsa, uning manzilini qoidaga alohida shart qilib qo‘shing va sanasini yozing.

## Savol-javob

### Eski ma’lumotdan ham o‘chadimi?

Yo‘q. Filtr yoqilgandan keyingi ma’lumotga ta’sir qiladi.

### IPv6 manzilni yozsa bo‘ladimi?

Ha, yordam maqolasida IPv4 va IPv6 ikkalasi ham ko‘rsatilgan.

### Meta piksel hisobidan ham chiqaradimi?

Yo‘q, bu faqat Analytics sozlamasi.

## Xulosa

Qoida yarating, filtrni Testing’da tekshiring, keyin Active qiling va sanani yozib qo‘ying. Yordam kerak bo‘lsa, [bepul audit](/ariza/) mavjud.

## Shu mavzuda yana

- [Google Analytics 4: kichik biznes sayti uchun sozlash qo‘llanmasi](/blog/google-analytics-4/)
- [WordPress saytiga Google Analytics o‘rnatish: Site Kit](/blog/wordpress-saytiga-google-analytics-ornatish/)
- [UTM-belgilar: har bir mijoz qayerdan kelganini qanday bilish](/blog/utm-belgilar/)
