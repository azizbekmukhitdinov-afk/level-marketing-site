---
title: Data analitik bo‘lishni qayerdan boshlash: 4 bosqich
description: Data analitik bo‘lishni qayerdan boshlash: o‘rganish tartibi, jadval va SQL misoli, portfolio loyihasi, birinchi vakansiyaga tayyorlanish va xatolar.
date: 2026-12-27
slug: data-analitik-bolishni-qayerdan-boshlash
type: article
tags: data analitika, SQL, karyera, o‘qish
key: data-analitik-bolishni-qayerdan-boshlash
rubric: biznes
cohort: biz3
---

Data analitik bo‘lishni elektron jadvaldan boshlang: ma’lumotni tozalash, filtrlash va jamlashni o‘rganing. Keyin SQL so‘rovlari, so‘ng vizualizatsiya vositasi va asosiy statistikaga o‘ting. Har bosqichda bitta haqiqiy savolga javob beradigan kichik loyiha qiling, chunki ish beruvchi kursdan ko‘ra tahlilingizni ko‘rmoqchi bo‘ladi.

## Qaysi tartibda o‘rganish kerak?

Vositalarni tartibsiz o‘rganmang. Har bosqich oldingisiga tayanadi.

| Bosqich | Mavzu | Tekshirish mezoni |
|---|---|---|
| 1 | Jadval: formula, filtr, jamlanma jadval | 1 000 qatorli ro‘yxatdan xulosa chiqara olasiz |
| 2 | SQL: SELECT, WHERE, GROUP BY, JOIN | Ikki jadvalni bog‘lab savolga javob berasiz |
| 3 | Vizualizatsiya: Power BI yoki Data Studio | Bir betlik dashbord tuzasiz |
| 4 | Statistika va taqdimot | Xulosani rahbarga sodda aytasiz |

Python keyinroq, takrorlanadigan ishlarni avtomatlashtirish uchun foydali. Kasb mazmuni va ko‘proq SQL misoli: [Data analitik kim: vazifalari, SQL misoli va o‘rganish](/blog/data-analitik-kim/).

## Jadvalda nimani mashq qilish kerak?

Mahalliy misol bilan mashq qiling. Quyidagi mazmun shartli: do‘kon oylik sotuvlari.

| Sana | Mahsulot | Soni | Narxi, so‘m | Kanal |
|---|---|---|---|---|
| 01.12 | Choynak | 4 | 85 000 | Instagram |
| 01.12 | Piyola | 12 | 18 000 | Do‘kon |
| 02.12 | Choynak | 2 | 85 000 | Telegram |

Savollar: qaysi kanal ko‘p tushum berdi, o‘rtacha chek qancha, qaysi mahsulot takror sotib olinmoqda? Javobni formula bilan oling, so‘ng bitta gapda yozing. Tushum = soni × narx: birinchi qatorda 4 × 85 000 = 340 000 so‘m, ikkinchisida 12 × 18 000 = 216 000 so‘m.

## SQL’ni qanday boshlash kerak?

Bepul muhitda bitta jadval bilan ishlang. Yuqoridagi jadval uchun so‘rov namunasi:

> SELECT kanal, SUM(soni * narx) AS tushum
> FROM sotuvlar
> GROUP BY kanal
> ORDER BY tushum DESC;

So‘rov har kanaldagi tushumni jamlaydi va kattasidan boshlab tartiblaydi. Avval natijani qo‘lda taxmin qiling, keyin tekshiring. Bu odat noto‘g‘ri so‘rovni erta ushlaydi.

## Vizualizatsiya vositasini qanday tanlash kerak?

Ko‘p vakansiya Power BI ni so‘raydi, o‘quv materiallari [Microsoft Learn’da](https://learn.microsoft.com/training/powerplatform/power-bi) bor. Google tomonida Data Studio ishlatiladi. Bittasini tanlang va bitta savolga bitta dashbord yasang. Grafiklar ko‘pligi emas, rahbar bir qarashda qarorni ko‘rishi muhim. Umumiy tushunchalar: [Data analitika nima: turlari, vositalari va oddiy misol](/blog/data-analitika-nima/).

## Level Marketing tajribasi: raqamlar qarorga aylanganda

Level Marketing Toshkentdagi 3 yillik agentlik, 25 dan ortiq mutaxassis ishlaydi, Meta kabinetlarida 600 000 AQSh dollaridan ortiq reklama byudjeti boshqarilgan. Tahlilimizga misol: 3 000 ga yaqin o‘z reklama rolikimiz matnga o‘girilib, hook rate, hold rate va lid narxi yonma-yon qo‘yilgan.

Boshlovchi analitik uchun bu yaxshi mashq namunasi: xom ma’lumot (videolar) → matn → o‘lchov → solishtirish → qoida. O‘z loyihangizda ham shu zanjirni ko‘rsating: savol qo‘ying, ma’lumotni tozalang, ko‘rsatkichni ta’riflang, solishtiring va cheklovni ayting. Korrelyatsiya ko‘rsangiz, uni sabab deb e’lon qilmang. Reklama yoki sotuv raqamlaringizni tushunishda yordam kerak bo‘lsa, [bepul auditga yoziling](/ariza/).

Yana bir odat: har solishtirishda ikkala guruh bir xil sharoitda ekanini tekshiring, masalan davr, byudjet va auditoriya. Shunday bo‘lmasa, farqni ko‘rsating va xulosani ehtiyotkorlik bilan ayting. Ma’lumot kam bo‘lsa, «hozircha bilmaymiz» deyish ham to‘g‘ri javob.

## Portfolio loyihasi qanday tuziladi?

Bitta to‘liq loyiha uch darsdan yaxshiroq. Savoldan boshlang: «qaysi kun buyurtma kam va nega?» Ochiq yoki o‘zingiz yasagan shartli ma’lumot oling, tozalash qadamlarini yozing, uch-to‘rtta grafik chizing va xulosada nima qilishni tavsiya qilganingizni yozing. Kompaniya yoki mijoz ma’lumotini ruxsatsiz portfelga joylamang, shaxsiy ma’lumotni albatta olib tashlang.

## Sun’iy intellekt qayerda yordam beradi?

U so‘rovni tushuntiradi, xatoni topishga yordam beradi va mashq savollari beradi. Lekin yozgan SQL’i noto‘g‘ri bo‘lishi mumkin, shuning uchun natijani kichik namunada qo‘lda tekshiring. O‘quv rejasi va promptlar [AI bilan dasturlash o‘rganish: reja, prompt va xatolar](/blog/ai-bilan-dasturlash-organish/) sahifasida. Maxfiy jadvalni ochiq xizmatga yuklamang.

## Birinchi ishni qanday topish mumkin?

[Milliy vakansiyalar bazasida](https://ish.mehnat.uz/) «analitik» va «hisobot» so‘zlari bo‘yicha qidiring, talablarni yozib chiqing. Boshlovchi uchun hisobot mutaxassisi, sotuv tahlilchisi yoki operator-analitik kabi lavozimlar kirish pog‘onasi bo‘lishi mumkin. Hozirgi ish joyingizda ham bitta hisobotni yaxshilashni taklif qiling.

## Qaysi xatolar ko‘p uchraydi?

Ma’lumotni tekshirmasdan grafik chizish, o‘rtachani mediana o‘rniga har joyda ishlatish, foizni kichik tanlamada e’lon qilish va xulosasiz jadval yuborish. Har hisobot oxirida «shu raqamdan nima qilamiz?» degan savolga javob yozing.

## Ma’lumotni tozalash nimadan iborat?

Tahlil ko‘pincha tozalashdan boshlanadi. Do‘kon jadvalida tipik nuqsonlar va yechimlar (shartli misol):

| Nuqson | Misol | Nima qilinadi |
|---|---|---|
| Bir narsa har xil yozilgan | «Choynak», «choynak », «Chaynik» | Yagona nomlar ro‘yxatiga keltiriladi |
| Takror qator | Bitta buyurtma ikki marta | Buyurtma raqami bo‘yicha tekshiriladi |
| Bo‘sh katak | Kanal yozilmagan | «Noma’lum» deb belgilanadi, o‘chirilmaydi |
| Noto‘g‘ri tur | Narx matn sifatida | Songa aylantiriladi |
| G‘ayrioddiy qiymat | Soni 1 000 | Manbadan so‘raladi |

Har o‘zgarishni alohida varaqqa yozing: nima edi, nima qildingiz, nega. Keyin boshqa odam natijani takrorlay oladi, bu analitikning asosiy halolligi.

## To‘rt haftalik o‘quv rejasi

1. 1-hafta: jadvalda saralash, filtr, shartli formatlash va sodda formulalar; bitta toza ro‘yxat yarating.
2. 2-hafta: jamlanma jadval va grafiklar; «qaysi kanal ko‘p sotdi» savoliga javob bering.
3. 3-hafta: SQL asoslari, SELECT va WHERE; bir xil savolni so‘rov bilan yeching.
4. 4-hafta: GROUP BY va JOIN; natijani bir betlik hisobotda tushuntiring.

Kuniga bir soat mashq yetmasa, muddatni cho‘zing. Muhimi, har hafta tugallangan narsa qolsin.

## Xulosani rahbarga qanday aytasiz?

Uch gapli shakl ishlaydi: nima kuzatdingiz, nimaga ishonchingiz qancha va nima qilishni taklif qilasiz. Misol (shartli): «Instagramdan kelgan buyurtmalar choynakda ko‘proq. Ma’lumot ikki haftalik, xulosa dastlabki. Keyingi ikki haftada shu mahsulot postini takrorlab solishtiraylik». Ishonch darajasini yashirmaslik xatodan saqlaydi.

## Ko‘rsatkichni qanday ta’riflash kerak?

Har bir raqamning aniq ta’rifi bo‘lsin, aks holda ikki xodim ikki xil natija oladi. Masalan, «mijoz» kim: ariza qoldirganmi yoki to‘lov qilganmi? «Oylik» qaysi sanadan hisoblanadi: buyurtma kunimi yoki yetkazish kunimi? Bekor qilingan buyurtma tushumga kiradimi? Bu javoblarni hisobot boshida uch qatorda yozing. Shunda raqam o‘sgan yoki tushganida bahs ta’rif ustida emas, sabab ustida bo‘ladi. Boshlovchi analitik uchun to‘g‘ri savol berish ko‘pincha murakkab formuladan qimmatroq.

## Savol-javob

### Matematika qancha kerak?

Foiz, nisbat, o‘rtacha va mediana boshlash uchun yetarli, keyin statistikani chuqurlashtirasiz.

### Qancha vaqtda o‘rgansa bo‘ladi?

Kafolatlangan muddat yo‘q. Kuniga muntazam mashq va tugallangan loyihalar sur’atni belgilaydi.

### Ingliz tili kerakmi?

SQL kalit so‘zlari va ko‘p hujjatlar ingliz tilida, shuning uchun o‘qiy olish foydali.

## Xulosa

Jadval, SQL, vizualizatsiya va tushuntirish — shu tartibda boring. Har bosqichni bitta loyiha bilan yoping, shunda portfel o‘zi yig‘iladi.

## Shu mavzuda yana

- [Data analitik kim: vazifalari, SQL misoli va o‘rganish](/blog/data-analitik-kim/)
- [Data analitika nima: turlari, vositalari va oddiy misol](/blog/data-analitika-nima/)
- [AI bilan dasturlash o‘rganish: reja, prompt va xatolar](/blog/ai-bilan-dasturlash-organish/)
