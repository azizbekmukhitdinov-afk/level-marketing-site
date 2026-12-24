---
title: Kaggle bepul: GPU limiti, kurslar va datasetlar
description: Kaggle bepul nima beradi: haftasiga taxminan 30 soat GPU, 20 soat TPU, 12 soatlik sessiya, datasetlar va sertifikatli kurslar. Boshlash va limitlar jadvali.
date: 2026-12-24
slug: kaggle-bepul
type: article
tags: Kaggle bepul, Kaggle GPU, Python kursi, dataset
key: kaggle-bepul
rubric: biznes
cohort: reach
---

Kaggle — Google’ga tegishli ma’lumotlar tahlili platformasi va u bepul: [kaggle.com](https://www.kaggle.com/) saytida ro‘yxatdan o‘tib, brauzerda Python yoki R kodini ishga tushirasiz, datasetlarni ochasiz va kurslardan o‘tasiz. GPU va TPU ham pulsiz, ammo haftalik soat limiti bilan. Ilova o‘rnatish shart emas.

Bu mustaqil qo‘llanma, Kaggle’ning sahifasi emas.

## Bepul limitlar

[Notebook hujjati](https://www.kaggle.com/docs/notebooks), [GPU](https://www.kaggle.com/docs/efficient-gpu-usage), [TPU](https://www.kaggle.com/docs/tpu) va [dataset](https://www.kaggle.com/docs/datasets) sahifalari bo‘yicha, 2026-yil dekabr:

| Resurs | Limit |
|---|---|
| GPU | haftasiga 30 soat, talabga qarab ko‘proq bo‘lishi mumkin |
| TPU | haftasiga 20 soat, bir sessiyada 9 soatgacha |
| CPU/GPU sessiyasi | 12 soatgacha |
| Saqlanadigan disk (`/kaggle/working`) | 20 GB |
| CPU sessiyasi resursi | 4 yadro, 30 GB xotira |
| Bitta dataset | 200 GB gacha |
| Yopiq datasetlar jami | 200 GB gacha |

GPU turi vaqt o‘tib o‘zgaradi: hujjatlarda P100 va ikki T4 tilga olinadi. Menyuda qaysi biri chiqsa, o‘shani tanlaysiz. Band vaqtda navbat bo‘lishi mumkin.

## Bepul boshlash

1. kaggle.com da ro‘yxatdan o‘ting.
2. **Create → New Notebook** ni bosing.
3. Kod yozib, katakni ishga tushiring.
4. GPU kerak bo‘lsa, o‘ng paneldagi sozlamalarda **Accelerator** ni tanlang.
5. Natijani saqlash uchun **Save Version** dan foydalaning.

GPU yoki internet bandi yopiq bo‘lsa, akkaunt sozlamalarida telefon raqamini tasdiqlash so‘ralishi mumkin. Telefonda brauzer orqali ko‘rsa bo‘ladi, kod yozish esa kompyuterda qulay.

## Soatni tejash

GPU oddiy jadval ishlarini (pandas, scikit-learn) tezlashtirmaydi, shuning uchun uni faqat neyron tarmoq o‘qitishda yoqing. Ish tugagach sessiyani to‘xtating: ochiq turgan sessiya kvotani sarflayveradi. Kodni avval CPU’da kichik namunada tekshiring.

## Kvotani hisoblash namunasi

Shartli misol. Bitta o‘qitish 1,5 soat GPU oladi. 30 soatlik haftalik kvota 30 / 1,5 = 20 ta urinishga yetadi. Agar har safar sessiyani 30 daqiqa bo‘sh ochiq qoldirsangiz, bitta urinish 2 soatga aylanadi va haftada 15 ta qoladi. Demak, to‘xtatishni unutmaslik beshta qo‘shimcha urinish beradi.

## Birinchi hafta rejasi

1. Ro‘yxatdan o‘ting va Python kursining birinchi darslarini bajaring.
2. Ochiq datasetni notebook’ga ulab, `head()` bilan jadvalni ko‘ring.
3. Bitta ustun bo‘yicha yig‘indi va grafik chiqaring.
4. **Save Version** bilan natijani saqlang.
5. Shundan keyingina o‘z jadvalingizni, shaxsiy ma’lumotsiz, yuklang.

## Level Marketing tajribasi: avval jadval, keyin model

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis, $600 000 dan ortiq reklama byudjeti boshqarilgan. O‘z videolarimizdan 3 000 tasini transkripsiya qilib, ushlab qolish ko‘rsatkichlari va ariza narxini solishtirganmiz. Shu ishdan kelib chiqadigan maslahat: tahlilning asosiy qiyinligi kuchli videokarta emas, toza va bir xil jadval.

Biznes egasi Kaggle’ni o‘rganmoqchi bo‘lsa, reklama hisobotidan boshlasin: sana, kampaniya, xarajat, ariza, sotuv. Ikki ustunni bog‘lash va grafik chizishga bepul CPU bemalol yetadi. Jamoada bir kishi oyiga bir marta shu jadvalni yangilasa, qaysi kampaniya arzon ariza bergani ko‘rinadi.

Mijoz ismi va telefonini yuklamang. Reklama raqamlaringizni birga o‘qib berishimizni istasangiz, [bepul auditga ariza qoldiring](/ariza/).

## Bepul kurslar va sertifikat

[Kaggle Learn](https://www.kaggle.com/learn) kurslari tekin va tugatsangiz sertifikat beriladi. Tartib:

- **Intro to Programming** — kod yozmaganlar uchun;
- **Python** — asosiy til;
- **Pandas** — jadvallar bilan ishlash;
- **Intro to Machine Learning** — birinchi modellar.

Kurslar ingliz tilida. Ayrimlarida (masalan, Intro to SQL va Data Visualization) «Legacy» belgisi bor: ular endi yangilanmaydi va eskirgan kutubxona sabab xato berishi mumkin. Sertifikat o‘rganganingizni ko‘rsatadi, ish kafolati emas.

## Datasetlar

Ochiq datasetlarni qidirib, notebook’ga ulaysiz. O‘zingiz yuklagan dataset sukut bo‘yicha yopiq (Private). Ommaga ochishdan oldin ichida shaxsiy ma’lumot yo‘qligini tekshiring va har bir datasetning litsenziyasini o‘qing: hammasi tijoratda ishlatishga ruxsat bermaydi.

## Muammo, sabab va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| GPU tanlanmaydi | telefon tasdiqlanmagan yoki kvota tugagan | sozlamalar va kvotani tekshiring |
| Sessiya uzildi | vaqt limiti yoki faolsizlik | oraliq natijani saqlang |
| Fayllar yo‘qoldi | `/kaggle/working` dan tashqarida yozilgan | shu papkaga saqlang |
| `pip install` ishlamaydi | notebook’da internet o‘chiq | sozlamadan yoqing |

## Colab bilan farqi

Ikkalasi brauzerda ishlaydi. Kaggle datasetlar, musobaqalar va kurslar bilan bir joyda, Colab esa Google Drive bilan ishlashga qulay: [Colab bepul: GPU, limitlar va pullik tarif farqi](/blog/colab-bepul/). Colab Pro obunachilari akkauntlarni bog‘lab, Kaggle’da qo‘shimcha GPU soati olishi mumkin.

«Bepul GPU akkaunti sotiladi» degan takliflardan uzoq turing va parolni hech kimga bermang.

## Notebook’ni ulashish va maxfiylik

Yangi notebook sukut bo‘yicha yopiq. **Share** orqali hamkasbni qo‘shish yoki ommaga ochish mumkin. Ommaga ochishdan oldin kod ichidagi parol, API kalit va mijozga oid qiymatlarni tekshiring: ochiq notebook’ni hamma o‘qiydi. Dataset va notebook ruxsati alohida sozlanadi, birini ochish ikkinchisini avtomatik ochmaydi.

## Musobaqalar ham bepulmi

Qatnashish uchun pul olinmaydi, ayrim musobaqalarda mukofot bor. Har musobaqaning o‘z qoidasi bo‘ladi: ma’lumotdan qayerda foydalanish mumkin, kuniga nechta javob yuboriladi, internet yoqiladimi. **Join** bosishdan oldin **Rules** bo‘limini o‘qing. Boshlovchiga «Getting Started» turidagi mashq musobaqalari qulay: ularda muddat bosimi kam va boshqalarning ochiq notebook’larini o‘rganish mumkin. Birinchi maqsad o‘rin emas, ishlaydigan bitta yechim bo‘lsin.

## Savol-javob

### Kaggle free GPU limit qancha?

Haftasiga taxminan 30 soat; aniq qoldiq akkauntingizda ko‘rinadi va har hafta yangilanadi.

### Kaggle free courses with certificate bormi?

Ha, Kaggle Learn kurslari bepul va sertifikatli.

### Kaggle pullikmi?

Ro‘yxatdan o‘tish, notebook, kurs va datasetlar bepul. Google Cloud xizmatlarini ulasangiz, ular alohida hisoblanadi.

### Dasturlashni bilmasam bo‘ladimi?

Ha, Intro to Programming kursidan boshlang.

## Shu mavzuda yana

- [Ma’lumotlar tahlili uchun sun’iy intellekt: jadval va tekshiruv](/blog/analitik-uchun-suniy-intellekt/)
- [Bepul sun’iy intellekt saytlari: vazifa bo‘yicha jadval](/blog/bepul-suniy-intellekt-saytlari/)
- [Google Sheets marketolog uchun: bitta lidlar jadvali, 6 vosita](/blog/google-sheets-marketolog-uchun/)
