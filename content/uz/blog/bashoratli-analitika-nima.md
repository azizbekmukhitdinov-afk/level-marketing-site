---
title: Bashoratli analitika nima: misol va usullari
description: Bashoratli analitika nima, qanday savollarga javob beradi, Excel’da o‘rtacha va mavsum bilan prognoz, so‘mda hisob misoli va xatolar ro‘yxati.
date: 2026-12-25
slug: bashoratli-analitika-nima
type: article
tags: bashoratli analitika, prognoz, ma’lumot tahlili, AI
key: bashoratli-analitika-nima
rubric: biznes
cohort: biz
---

Bashoratli analitika — bu o‘tgan ma’lumotlar asosida kelajakda nima bo‘lishi ehtimolini hisoblash. U «keyingi oyda qancha sotamiz?», «qaysi mijoz ketib qolishi mumkin?», «qaysi lid sotib oladi?» kabi savollarga taxminiy, lekin asoslangan javob beradi.

## Tahlil turlari orasidagi farq

Bashorat analitikaning bir bosqichi.

| Tur | Savol | Misol |
|---|---|---|
| Tavsiflovchi | Nima bo‘ldi? | O‘tgan oy sotuv |
| Diagnostik | Nega? | Lid kamaydi — sabab |
| Bashoratli | Nima bo‘ladi? | Kelasi oy talabi |
| Ko‘rsatmali | Nima qilamiz? | Byudjet taqsimoti |

## Asosiy usullar

Oddiyidan boshlang: o‘rtacha va sirpanuvchi o‘rtacha, mavsumiy koeffitsient, regressiya (narx yoki reklama byudjeti va sotuv bog‘liqligi), toifalash (lid sotib oladimi). Murakkab AI modellar faqat ma’lumot ko‘p bo‘lganda foyda beradi. Excel yoki Google Sheets’dagi FORECAST funksiyasi ko‘p holatda yetarli.

## So‘mdagi hisob misoli

Shartli misol: kurs markazida so‘nggi 3 oyda 120, 130 va 140 ta lid bo‘lgan. O‘rtacha o‘sish 10 ta, shunda keyingi oy taxminan 150 lid. Lidning 8 foizi to‘lov qilsa va kurs 1 200 000 so‘m bo‘lsa:

| Ko‘rsatkich | Hisob | Natija |
|---|---|---|
| Lidlar | 140 + 10 | 150 |
| To‘lovchilar | 150 × 8% | 12 |
| Tushum | 12 × 1 200 000 | 14 400 000 so‘m |

Mavsum (sentabr, ta’tillar) bu chiziqni buzishi mumkin, shuning uchun bashoratni har oy haqiqiy natija bilan solishtiring — buni [plan-fakt tahlili](/blog/plan-fakt-tahlili/) ko‘rsatadi.

## Biznesda qayerda qo‘llaniladi

Talab va zaxira rejasi, kassa oqimi, mijozning ketib qolishi, lidlarni saralash, reklama byudjeti. Mijozlar qaytishini o‘qish uchun [kogorta tahlili](/blog/kogorta-tahlili/) yaxshi boshlanish: u bashorat uchun baza beradi.

## Ma’lumot sifati nimani belgilaydi

Model ma’lumotdan yaxshiroq bo‘la olmaydi. CRM’da bosqichlar to‘ldirilmasa yoki menejerlar lidni turlicha belgilasa, bashorat chalkashadi. Boshlashdan oldin bir necha qoida kiriting: har lidning manbasi, sana va natijasi yozilsin, rad etish sababi tanlovdan olinsin, takroriy yozuvlar birlashtirilsin. Bir oy shunday tartib bilan ishlang, so‘ng hisobni qayta qiling — ko‘pincha aynan shu bosqich modeldan ham ko‘proq foyda beradi.

## Level Marketing tajribasi: raqam bilan reja tuzish

Biz Toshkentda 3 yildan beri ishlaydigan marketing agentligimiz va 50 dan ortiq loyihada qatnashganmiz. 6 bosqichli jarayonimizda strategiya «reja va haqiqat» ko‘rinishida tuziladi: avval taxmin yoziladi, keyin natija bilan solishtiriladi.

Reklama kabinetlarimizda B2B va ishlab chiqarishda lid narxi o‘rtacha 1,89 dollar, viloyatlarda 1,33, Toshkentda 2,18. Bunday raqamlar byudjet bashorati uchun boshlang‘ich nuqta bo‘lishi mumkin, lekin kafolat emas: sizning mahsulot, narx va sotuv bo‘limingiz natijani o‘zgartiradi. Maslahatimiz: birinchi oyni kichik sinov deb qabul qiling va keyin prognozni yangilang. [Bepul auditga yoziling](/ariza/).

Prognozni jamoaga ko‘rsating: sotuv bo‘limi o‘z kuzatuvlarini qo‘shsa, taxmin aniqroq bo‘ladi.

Har oy prognoz bilan haqiqat farqini yozib boring va sababini bir jumlada izohlang.

## Vosita tanlash

Jadvaldan boshlang. Katta fayllar uchun AI tahlil vositalari, masalan [Julius AI](/blog/julius-ai-biznes-uchun/), Excel va CSV bilan savol-javob qilishga imkon beradi; natijani baribir tekshiring va shaxsiy ma’lumotni yuklashdan oldin o‘chiring.

## Bashorat qilishdagi xatolar

1. Ma’lumot kam bo‘lsa ham aniq son aytish.
2. Mavsum va bayramni hisobga olmaslik.
3. Bitta aksiyani odatiy oy deb olish.
4. Natijani keyin tekshirmaslik.
5. Ehtimolni kafolat deb tushunish.

Har bashoratga oraliq bering: «140–160 lid», bitta son emas. Shunda qaror xavfi ko‘rinadi.

## Uch xil stsenariy

Bitta raqam o‘rniga uch variant tuzing.

| Stsenariy | Lid | To‘lov ulushi | Tushum (kurs 1,2 mln) |
|---|---|---|---|
| Ehtiyotkor | 130 | 7% | 10 920 000 so‘m |
| O‘rtacha | 150 | 8% | 14 400 000 so‘m |
| Yaxshi | 165 | 9% | 17 820 000 so‘m |

Bu shartli sonlar. Byudjet va xodim rejasini ehtiyotkor variant bo‘yicha qiling, yaxshi variant esa qo‘shimcha imkoniyat bo‘lsin. Har oy qaysi stsenariyga yaqin ketayotganingizni belgilang.

## Qaysi savoldan boshlash kerak

Har qanday biznesda eng qimmat noaniqlikni tanlang. Do‘konda bu zaxira: qaysi mahsulot tugaydi. Xizmat kompaniyasida bu lid oqimi: menejerlar bandmi yoki bo‘shmi. Kurs markazida bu guruhlar to‘lishi. Savolni bitta jumlada yozing, keyin unga javob berish uchun qaysi ma’lumot kerakligini sanang. Ma’lumot yo‘q bo‘lsa, avval uni yig‘ishni boshlang.

## Natijani qarorga bog‘lash

Prognoz o‘zicha pul olib kelmaydi, u qarorni o‘zgartirsa foydali. Oldindan yozib qo‘ying: agar lid 130 dan kam bo‘lsa, reklama matnini almashtiramiz; 165 dan oshsa, qo‘shimcha menejer jalb qilamiz. Bunday qoidalar muhokamani qisqartiradi va natijani hissiyot bilan emas, raqam bilan boshqarish imkonini beradi.

## Kimni jalb qilish kerak

Prognoz faqat marketologning ishi emas. Sotuv bo‘limi lid sifatini, buxgalter tushum vaqtini, ombor mas’uli qoldiqni biladi. Oyda bir marta yarim soatlik uchrashuvda raqamlarni birga ko‘rib chiqish prognozni ancha aniqlashtiradi.

## Natijani yozib borish

Har bashorat yonida taxminni, sanani va manbani yozing: keyin qaysi taxmin noto‘g‘ri bo‘lganini topish oson bo‘ladi. Bu odat jamoaga o‘rganish imkonini beradi.

## Savol-javob

### Buning uchun dasturchi kerakmi?

Oddiy prognoz uchun yo‘q; Excel va toza ma’lumot kifoya.

### Qancha tarix kerak?

Mavsumni ko‘rish uchun kamida bir yil yaxshi, lekin 3–6 oy ham boshlang‘ich nuqta beradi.

### Bashorat doim to‘g‘rimi?

Yo‘q. U ehtimol; sharoit o‘zgarsa, adashadi.

### Qaysi ma’lumotdan boshlayman?

Sana, lid manbasi, sotuv summasi va holatidan.

## Xulosa

Bashoratli analitika qarorni taxmindan ma’lumotga ko‘chiradi. Bitta savolni tanlang, oddiy hisob qiling va natijani har oy tekshiring.

## Shu mavzuda yana

- [Kogorta tahlili: Google Sheets’da mijozlar qaytishini o‘qish](/blog/kogorta-tahlili/)
- [Plan-fakt tahlili: marketingda og‘ishni pulda va foizda o‘qish](/blog/plan-fakt-tahlili/)
- [Julius AI nima: Excel va CSV tahlili, narx va xavfsizlik](/blog/julius-ai-biznes-uchun/)
