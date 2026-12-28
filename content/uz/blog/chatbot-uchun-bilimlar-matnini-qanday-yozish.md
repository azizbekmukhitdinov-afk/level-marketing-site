---
title: Chatbot uchun bilimlar matnini qanday yozish: namuna
description: Chatbot uchun bilimlar matnini qanday yozish: tuzilma, savol-javob formati, tayyor shablon, yozilmasligi kerak bo‘lgan ma’lumot va yangilash tartibi.
date: 2026-12-27
slug: chatbot-uchun-bilimlar-matnini-qanday-yozish
type: article
tags: chatbot, bilimlar bazasi, sun’iy intellekt, mijozlarga xizmat
key: chatbot-uchun-bilimlar-matnini-qanday-yozish
rubric: sotuv
cohort: biz3
---

Chatbot uchun bilimlar matni — bot javob oladigan yagona tasdiqlangan hujjat: xizmatlar, narxlar, shartlar va ko‘p so‘raladigan savollar qisqa, bir ma’noli bo‘laklarga bo‘lib yoziladi. Yaxshi matnda har bo‘lak bitta savolga to‘liq javob beradi, sana va mas’ul ko‘rsatiladi, bilmagan narsasini esa bot operatorga beradi.

## Bot uchun matn oddiy sayt matnidan nimasi bilan farq qiladi

Sayt matni odamni ishontirish uchun, bot matni esa aniq javob topish uchun yoziladi. Bot uzun hujjatdan mos parchani qidiradi, shu sabab «yuqorida aytilganidek» yoki «shu narx» kabi iboralar parcha ajralganda ma’nosini yo‘qotadi.

| Yomon yozuv | Yaxshi yozuv |
|---|---|
| «Narxlarimiz hamyonbop» | «Manikyur 120 000 so‘m, 60 daqiqa (shartli misol)» |
| «Tez yetkazamiz» | «Toshkent ichida 1–2 ish kuni, buyurtma 15:00 gacha bo‘lsa» |
| «Kafolat bor» | «Mexanik qismga 12 oy kafolat, ekranga kafolat yo‘q» |
| «Aloqaga chiqing» | «Operatorga o‘tish: “operator” deb yozing» |

## Matnni qaysi bo‘limlardan tuzish kerak

Sakkizta bo‘lim ko‘p biznesga yetadi. Har birini alohida sarlavha bilan yozing.

1. Kompaniya kimligi va manzillar, ish vaqti.
2. Xizmat yoki mahsulotlar ro‘yxati, har biri alohida.
3. Narxlar va ularni nima o‘zgartirishi.
4. Buyurtma, to‘lov va yetkazish tartibi.
5. Qaytarish, almashtirish va kafolat.
6. Ko‘p so‘raladigan savollar.
7. Bot gapirmaydigan mavzular.
8. Operatorga o‘tkazish qoidasi.

Manba sifatida yozishmalar va qo‘ng‘iroq yozuvlari eng foydali: mijoz savolni qanday so‘zlar bilan berayotganini o‘sha yerdan olasiz. Ichki hujjatlarni kengroq tartibga solish uchun [AI bilan bilimlar bazasi](/blog/ai-bilan-bilimlar-bazasi-yaratish/) maqolasi bor.

## Nusxalash uchun tayyor shablon

Har bo‘lakni quyidagi qolipda yozing:

> **Savol:** kurs narxi qancha?
> **Boshqa yozilishi:** narxi, qancha turadi, oylik to‘lov
> **Javob:** Ingliz tili boshlang‘ich guruhi oyiga 600 000 so‘m, haftada 3 dars (shartli misol). Birinchi dars bepul.
> **Shart:** to‘lov oy boshida.
> **Bot qilmaydi:** chegirma va’da qilmaydi.
> **Yangilangan:** 2026-12-27, mas’ul: administrator.

«Boshqa yozilishi» qatorini tashlab ketmang: mijozlar rus va o‘zbek so‘zlarini aralashtiradi, lotin va kirill yozuvida yozadi. Ikki tilda ishlasangiz, har bir javobni ikkala tilda ham yozib, bir xil raqamlarni tekshiring.

## Bilimlar matniga nima yozilmaydi

Mijoz ko‘rishi mumkin bo‘lmagan narsa matnda ham turmasin. Modeldan «buni aytma» deb so‘rash ishonchli himoya emas, shuning uchun sirni umuman yuklamang.

- tannarx, ustama va ichki chegirma chegarasi;
- xodimlarning shaxsiy raqamlari va mijozlar ro‘yxati;
- parollar, kirish kodlari, API kalitlar;
- tasdiqlanmagan aksiya va eski narx;
- tashxis, huquqiy yoki moliyaviy maslahat.

Eski narxni o‘chirmasdan yangisini qo‘shsangiz, bot ikkalasidan birini tasodifan tanlaydi. Bitta narx — bitta joy tamoyiliga amal qiling.

## Qayta yozilgan paragraf misoli

Oldin: «Kompaniyamiz ko‘p yillardan beri bozorda va hamyonbop narxlarda keng xizmat ko‘rsatadi, batafsil menejerdan so‘rang». Botga bundan oladigan narsa yo‘q. Keyin: «Gilam yuvish kvadrat metri 25 000 so‘mdan (shartli misol). Toshkent ichida 10 metrdan olib ketish bepul. Muddat 3 kun. Aniq narxni operator rasm ko‘rgach aytadi». Ikkinchi variant narx, yetkazish va muddatga darhol javob beradi va bot qayerda to‘xtashini ko‘rsatadi.

## Bo‘lak hajmi va sarlavhalar

Har bo‘lak mustaqil o‘qilsin: ichida xizmat nomi, shart va narx birga tursin. Bitta bo‘lakka ikkita xizmatni qo‘shmang, aks holda bot birining narxini ikkinchisiga biriktirishi mumkin. Sarlavhani mijoz so‘raydigan savol shaklida yozing: «To‘lovni bo‘lib qilsa bo‘ladimi?». Uzun tarix, reklama shiorlari va ichki tushuntirishlarni olib tashlang, ular qidiruvga xalaqit beradi.

Raqamlarni bir xil yozing: valyuta, birlik va amal qilish muddati har joyda ko‘rsatilsin. Aksiya bo‘lsa, «2027-yil 10-yanvargacha» kabi aniq sana qo‘ying va sana o‘tgach bo‘lakni o‘chirish vazifasini CRM ga yozib qo‘ying. Mavsumiy xizmatlar uchun alohida bo‘lim oching, shunda kerak paytda uni butunlay almashtirasiz.

## Ikki tilda ishlash

O‘zbek va rus tilidagi javoblarni bir jadvalda yonma-yon yuriting: bitta qator, ikkita ustun. Narx o‘zgarganda ikkalasini ham tahrirlaganingiz shu yerda ko‘rinadi. Tarjimani mashinaga topshirsangiz, xizmat nomlari va qisqartmalarni odam tekshirsin.

## Level Marketing tajribasi: mijozning tilida yozing

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha qilganmiz, asoschimizning marketingdagi tajribasi 6 yil.

Qoidalarimizni biz o‘z materiallarimizdan chiqaramiz: taxminan 3 000 ta reklama videomizni matnga o‘girib, birinchi soniyalarda ushlab qolish, oxirigacha ko‘rish va lid narxini solishtirganmiz. Bot matniga ham shu yondashuvni maslahat beramiz: ichki atamalar bilan emas, mijoz haqiqatan yozgan so‘zlar bilan boshlang.

Reklamadan keladigan savollar sohaga qarab farq qiladi. Kabinetlarimiz bo‘yicha o‘rtacha til maktablarida lid odatda $2–4 turadi, bepul birinchi qadam (sinov darsi, master-klass) esa lidni bir necha barobar arzonlashtiradi. Demak, o‘quv markazi botining eng birinchi bo‘lagi sinov darsiga yozilish bo‘lsin. Reklama va javoblar mosligini tekshirish uchun [bepul auditga yoziling](/ariza/).

Har oy e’londagi taklif matn bilan mosligini ham solishtiring: farqni mijoz darhol sezadi.

## Tayyor matnni qanday tekshirish

Matnni botga yuklashdan oldin uni yozmagan odamga bering. U 20 ta haqiqiy savolga faqat shu hujjatdan javob topishga urinsin. Topolmagan savollar — bo‘shliq, ikki xil javob topilganlar — ziddiyat.

So‘ng botni sinov rejimida ishga tushiring va narx, muddat, manzil kabi raqamli javoblarni asl manba bilan solishtiring. Model bazada yo‘q narsani to‘qisa, ko‘rsatmaga «bazada bo‘lmasa, operatorga o‘tkaz» qoidasini aniq yozing. Bu xavf haqida [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) da.

## Matnni kim va qachon yangilaydi

Bitta mas’ul bo‘lsin. U narx yoki shart o‘zgarganda shu kuni tahrirlaydi, haftada bir marta esa javobsiz qolgan savollarni ko‘rib, yangi bo‘lak qo‘shadi. Har o‘zgarish sanasini yozing va eski nusxani saqlang, shunda xato paydo bo‘lsa, qaysi tahrirdan keyin ekanini topasiz.

## Savol-javob

### Matn qancha uzun bo‘lishi kerak?

Uzunlik emas, qamrov muhim. Kichik biznesda bir necha o‘nlab aniq savol-javob bilan boshlash mumkin.

### PDF yuklasa bo‘ladimi?

Ko‘p platforma qabul qiladi, lekin jadval va skanlar noto‘g‘ri o‘qilishi mumkin. Toza matn ishonchliroq.

### AI matnni o‘zi yozib bera oladimi?

Yozishmalardan qoralama tuzib beradi, faktlarni esa odam tasdiqlashi shart.

### Narxni matnda saqlash kerakmi?

Tez o‘zgarsa, jadval yoki CRM dan olgan ma’qul.

## Xulosa

Yaxshi bot yaxshi hujjatdan boshlanadi: qisqa bo‘laklar, mijoz so‘zlari, aniq raqam, sana va mas’ul. Mijozdan keladigan savollar oqimini tahlil qilishda yordam kerak bo‘lsa, bepul auditdan boshlang.

## Shu mavzuda yana

- [AI bilan bilimlar bazasi yaratish: tuzilma va qadamlar](/blog/ai-bilan-bilimlar-bazasi-yaratish/)
- [Saytga AI chatbot: qachon foyda beradi va qanday sozlash kerak](/blog/sayt-uchun-ai-chatbot/)
- [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/)
