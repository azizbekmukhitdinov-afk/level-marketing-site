---
title: AI yozgan kodda qanday xavflar bo‘ladi: ro‘yxat va himoya
description: AI yozgan kodda qanday xavflar bo‘ladi: ochiq kalit, kirish nazorati, inyeksiya, soxta paketlar, misollar, tekshirish tartibi va buyurtmachiga savollar.
date: 2026-12-27
slug: ai-yozgan-kodda-qanday-xavflar-boladi
type: article
tags: AI kod, kiberxavfsizlik, vibe coding, dasturlash
key: ai-yozgan-kodda-qanday-xavflar-boladi
rubric: biznes
cohort: biz3
---

AI yozgan kodda asosiy xavflar: kod ichida qolgan kalit va parollar, foydalanuvchi huquqlarini tekshirmaslik, kiritilgan matnni tozalamaslik (inyeksiya), eskirgan yoki mavjud bo‘lmagan kutubxonalar va noto‘g‘ri server sozlamalari. Kod ishlashi mumkin, lekin xavfsiz degani emas: har birini alohida tekshirish kerak.

## Nega AI kodi xavfli bo‘lishi mumkin

Model so‘rovingizni bajaradigan kod yozadi, «begona bo‘lsa nima qiladi» degan savolni o‘zi qo‘ymasligi mumkin. Javob ishonchli yoziladi, xato esa ko‘rinmaydi. Dasturlashni bilmagan odam natijani faqat tashqi ko‘rinishiga qarab baholaydi. [OWASP Top 10:2025](https://top10.owasp.org/2025/) ro‘yxati aynan shunday kamchiliklarni toifalarga ajratadi: kirish nazorati, noto‘g‘ri sozlama, ta’minot zanjiri, inyeksiya va boshqalar.

## Asosiy xavflar jadvali

| Xavf | Belgisi | Nima qilish kerak |
|---|---|---|
| Kod ichidagi kalit | `apiKey = "..."` matn ko‘rinishida | Server o‘zgaruvchisiga ko‘chirish, kalitni almashtirish |
| Kirish nazorati yo‘q | Manzildagi raqam o‘zgarsa begona yozuv ochiladi | Har so‘rovda serverda egalikni tekshirish |
| Inyeksiya | Matn to‘g‘ridan-to‘g‘ri so‘rovga qo‘shiladi | Parametrli so‘rov, kiritishni tekshirish |
| Shubhali kutubxona | Noma’lum yoki yozilishi o‘xshash nom | Rasmiy registrda muallif va yuklanishlarni ko‘rish |
| Ortiqcha ruxsat | Baza hammaga ochiq | Eng kam ruxsat, qoidalarni sinash |
| Batafsil xato | Foydalanuvchiga ichki xabar chiqadi | Umumiy xabar, tafsilot logda |

## Oddiy misol: ochiq kalit

Shartli holat: AI sahifadagi chatbot uchun AI xizmati kalitini brauzerda ishlaydigan faylga yozib qo‘ydi. Sayt ochilgach, istagan odam «View source» orqali kalitni olib, sizning hisobingizdan so‘rov yuboradi va to‘lov sizga keladi. Yechim: kalit faqat serverda tursin, brauzer o‘z serveringizga murojaat qilsin, serverda so‘rovlar soni cheklansin. Kalit haqida: [API kalit nima](/blog/api-kalit-nima/).

## Soxta va eskirgan paketlar

AI mavjud bo‘lmagan yoki eskirgan kutubxona nomini taklif qilishi mumkin. Kimdir shu nom bilan zararli paket e’lon qilgan bo‘lishi ehtimoli ham bor. O‘rnatishdan oldin nomni rasmiy registrda tekshiring, rasmiy hujjat havolasini toping, versiyani qayd eting va keraksizini o‘rnatmang.

## Kirish nazorati misoli (shartli)

Buyurtmalar kabineti AI bilan yozilgan. Mijoz o‘z buyurtmasini `/order/1042` manzilida ko‘radi. Manzildagi raqamni 1041 ga o‘zgartirsa va begona odamning ismi, telefoni va manzili ochilsa, bu jiddiy teshik. Sababi: kod «foydalanuvchi kirganmi» degan savolni tekshirgan, «bu buyurtma shu foydalanuvchinikimi» deganini esa tekshirmagan. Yechim serverda: har so‘rovda yozuv egasi solishtiriladi. Tugmani yashirish yetarli emas, chunki manzilni qo‘lda yozish mumkin. Bunday sinovni ikki sinov akkaunti bilan o‘zingiz o‘tkaza olasiz. Haqiqiy mijoz ma’lumoti bilan emas, o‘ylab topilgan yozuvlar bilan sinang.

## Level Marketing tajribasi: mijoz ma’lumoti bor kodga alohida e’tibor

Level Marketing — Toshkentdagi marketing agentligi, o‘z CRM tizimimizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz lidlarni eslatadigan AI yordamchi bor. CRM’da mijoz ismi va raqami turadi, shu sababli bunday tizimda xavfsizlik bezak emas. Maslahatimiz: AI bilan ichki vosita yasasangiz, avval uni soxta ma’lumot bilan sinang, haqiqiy bazani faqat kirish huquqlari tekshirilgandan keyin yuklang.

Xodimlarga kirishni rol bo‘yicha bering: sotuvchi faqat o‘z mijozini ko‘rsin, o‘chirish huquqi kamroq odamda bo‘lsin. Ishdan ketgan xodim akkauntini o‘sha kuni yoping. Bular marketing emas, lekin reklamadan kelgan arizalar ham shu yerda saqlanadi.

Bunday vositada kim nimani ko‘rishi yozma jadval bilan belgilansa, keyin tekshirish ancha oson bo‘ladi.

Arizalar oqimini tartibga solishni muhokama qilish uchun [bepul auditga yoziling](/ariza/).

## Kodni tekshirish tartibi

1. Barcha kalitlarni kod va repozitoriydan qidiring; [secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning) kabi vositalarni ko‘ring (ochiq repozitoriylar uchun bepul).
2. Ikki akkaunt ochib, biri ikkinchisining ma’lumotini ocha oladimi sinang.
3. Kiritish maydonlariga g‘alati belgilar va juda uzun matn yozing.
4. Bog‘liqliklar ro‘yxatini tekshiring va yangilang.
5. Zaxira va tiklashni sinang.
6. Muhim tizimni dasturchiga ko‘rsating.

AI’dan auditor sifatida ham so‘rang: «Bu kodni xavfsizlik nuqtai nazaridan tekshir: kirish nazorati, inyeksiya, sirlar. Har bir topilma uchun fayl, qator va tuzatish yoz». Javob to‘liq emas: u xatoni o‘tkazib yuborishi mumkin.

## Pudratchi yoki dasturchiga savollar

Ishni buyurtma qilsangiz, qaytarib so‘rang: kalitlar qayerda saqlanadi, huquqlar qanday tekshiriladi, zaxira qanchada bir olinadi, kod kimning nomida, xato bo‘lsa kim tuzatadi. Javoblar yozma bo‘lsin. To‘lov yoki shaxsiy ma’lumot bor tizimda mustaqil tekshiruvni rejaga qo‘shing.

## Qachon AI kodiga tayanmaslik kerak

Pul o‘tkazmasi, tibbiy yozuvlar, pasport ma’lumoti yoki katta mijoz bazasi bilan ishlaydigan tizimni mutaxassissiz ishga tushirmang. Kichik prototip va ichki kalkulyator esa o‘rganish uchun yaxshi joy. Shaxsga doir ma’lumot bo‘lsa, [qonun talablarini](https://lex.uz/docs/4396419) ham tekshiring.

## Muammo topilsa nima qilish

Avval zararni to‘xtating: kalitni bekor qiling, xavfli sahifani vaqtincha yoping. Keyin nima sizib chiqqanini va qaysi davrda ekanini aniqlashga harakat qiling. Shaxsga doir ma’lumot bo‘lsa, yurist bilan qonunga muvofiq keyingi qadamni hal qiling. So‘ng tuzating, qayta sinang va qisqa yozuv qoldiring: nima bo‘ldi, qanday topildi, nima o‘zgardi. Shu yozuv keyingi loyihada tekshiruv ro‘yxatiga aylanadi. Aybdor izlashdan ko‘ra jarayonni mustahkamlash foydaliroq.

## Har yangilanishda qisqa nazorat

AI bilan kodni o‘zgartirgan har safar uchta savol bering: yangi kalit qo‘shildimi, huquqlar tekshiruvi buzilmadimi, yangi kutubxona paydo bo‘ldimi.

## Qoidani yozib qo‘ying

Kim kodni o‘zgartiradi, kim tekshiradi va kim e’lon qiladi — uch rolni yozma belgilang. Kichik jamoada bu ikki kishi bo‘lishi mumkin, lekin o‘z kodini faqat o‘zi tekshirmasin.

## Savol-javob

### AI kodi odam kodidan yomonroqmi?

Har qanday kod tekshirilmasa xavfli. Farqi shuki, AI bilan ko‘p kod tez paydo bo‘ladi va uni kamroq o‘qishadi.

### Antivirus yetadimi?

Yo‘q. Antivirus sayt mantiqidagi huquq xatosini topmaydi.

### Kalit sizib chiqqanini qanday bilaman?

Xizmat hisobida g‘alati xarajat va so‘rovlarni kuzating; shubha bo‘lsa kalitni almashtiring.

### Sayt kichik bo‘lsa ham xavf bormi?

Ha, avtomatik botlar kichik saytlarni ham tekshiradi.

## Xulosa

Kod ishlayotgani xavfsizlik isboti emas. Kalit, huquq, kiritish, paket va zaxira — besh narsani har safar tekshiring, muhim tizimda dasturchi yollang. Ishga tushirish ro‘yxati: [saytni tekshirish](/blog/vibe-coding-bilan-qilingan-saytni-ishga-tushirishdan-oldin/).

## Shu mavzuda yana

- [Vibe coding bilan qilingan saytni ishga tushirishdan oldin](/blog/vibe-coding-bilan-qilingan-saytni-ishga-tushirishdan-oldin/)
- [API kalit nima: qayerdan olinadi va qanday himoyalanadi](/blog/api-kalit-nima/)
- [Vibe coding nima: ma’nosi, vositalari va misol](/blog/vibe-coding-nima/)
