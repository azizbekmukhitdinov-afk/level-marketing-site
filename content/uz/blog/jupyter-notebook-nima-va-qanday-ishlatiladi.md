---
title: Jupyter Notebook nima va qanday ishlatiladi: o‘rnatish
description: Jupyter Notebook — kod, natija va izohni bitta hujjatda yozadigan vosita: o‘rnatish, birinchi katak, savdo tahlili misoli, JupyterLab va Colab farqi.
date: 2026-12-26
slug: jupyter-notebook-nima-va-qanday-ishlatiladi
type: article
tags: Jupyter Notebook, Python, ma’lumot tahlili, Colab
key: jupyter-notebook-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Jupyter Notebook — brauzerda ishlaydigan ochiq kodli vosita: kod kataklarda yoziladi, natija, jadval va grafik shu yerning o‘zida chiqadi, yoniga matnli izoh qo‘shiladi. Uni ma’lumot tahlili, o‘rganish va hisobot tayyorlashda, ko‘pincha Python bilan ishlatadilar.

## Jupyter Notebook nima uchun kerak

Kodni bo‘laklab bajarib, har qadam natijasini ko‘rish uchun. Oddiy dasturda butun fayl ishga tushadi; daftarda esa katak-katak sinaysiz. Tahlilchi fayl yuklaydi, tozalaydi, grafik chizadi va xulosani izoh qilib yozadi — hujjatning o‘zi hisobotga aylanadi. [Project Jupyter](https://jupyter.org/) 40 dan ortiq tilni qo‘llab-quvvatlashini yozadi, Python eng mashhuri.

## Qanday o‘rnatiladi

[Rasmiy sahifa](https://jupyter.org/install) pip orqali o‘rnatishni ko‘rsatadi. Avval Python kerak ([Python nima](/blog/python-nima/)).

```
pip install notebook
jupyter notebook
```

Buyruqdan keyin brauzerda fayllar ro‘yxati ochiladi, u yerda yangi daftar yaratasiz. O‘rnatmasdan sinash uchun [jupyter.org/try](https://jupyter.org/try) bor. Ishchi kompyuterda virtual muhit ochish foydali: loyihalar kutubxonalari aralashmaydi.

## Birinchi daftar: kataklar

Daftarda ikki asosiy katak turi bor: kod va Markdown (matn). Kod katagini Shift+Enter bilan bajarasiz. Misol:

```
prices = [120000, 95000, 180000]
total = sum(prices)
print(total)
```

Natija 395000 bo‘ladi. Kataklarni tartibsiz bajarsangiz, o‘zgaruvchi eski qiymatda qolishi mumkin; yakunda «hammasini qayta ishga tushirish» bilan tekshiring.

## Savdo tahlili misoli

Shartli misol: do‘konning `sales.csv` faylida `sana`, `mahsulot`, `summa` ustunlari bor. pandas bilan:

```
import pandas as pd
df = pd.read_csv("sales.csv", parse_dates=["sana"])
by_product = df.groupby("mahsulot")["summa"].sum().sort_values(ascending=False)
by_product.head(5)
```

Natija eng ko‘p tushum bergan besh mahsulotni beradi. Yonidagi Markdown katagiga xulosani yozing: «birinchi uch mahsulot tushumning katta qismini beradi» degan gapni faqat raqam tasdiqlasa yozing.

## Kutubxonalar: nima bilan ishlanadi

Daftarning o‘zi faqat kod bajaradi, asosiy ishni kutubxonalar qiladi. Eng ko‘p uchraydiganlari quyidagicha.

| Kutubxona | Vazifasi |
|---|---|
| pandas | Jadvallarni o‘qish va guruhlash |
| matplotlib | Grafik chizish |
| openpyxl | Excel faylini o‘qish |
| requests | API’dan ma’lumot olish |

O‘rnatish uchun `pip install pandas matplotlib` yetarli. Grafik qo‘shish uchun savdo misoliga `by_product.head(5).plot(kind="bar")` qatorini yozing: ustunli diagramma katak ostida chiqadi.

## Xatolar bilan qanday ishlash

Xato xabarini pastidan o‘qing: oxirgi qatorda sababi yozilgan. Ko‘p uchraydigani — fayl nomi noto‘g‘ri, ustun nomida ortiqcha bo‘shliq yoki raqam matn sifatida o‘qilgani. `df.dtypes` bilan ustun turlarini tekshiring va `df.head()` bilan dastlabki qatorlarga qarang. Natija g‘alati bo‘lsa, avval manba faylni ko‘ring.

## Takrorlanadigan hisobot tartibi

Har hafta bir xil hisobot qilsangiz, fayl nomini birinchi katakda o‘zgaruvchiga yozing, qolgan kataklar o‘zgarmasin. Ishga tushirgach, jami summani kassa hisoboti bilan solishtiring. Mos kelmasa, natijani rahbarga yubormang, farq sababini toping.

## Level Marketing tajribasi: raqamlarni bir joyda ko‘rish

Level Marketing — Toshkentdagi marketing agentligi; 25 dan ortiq mutaxassisimiz bor. 3 000 ga yaqin reklama videomizni transkripsiya qilib, hook rate, hold rate va lid narxini solishtirganmiz — hook va video davomiyligi bo‘yicha qoidalarimiz shundan kelgan. Bunday tahlil takrorlanadigan bo‘lishi kerak: daftar aynan shunga qulay.

Maslahat: har bir reklama tahlilida bir xil ustunlar saqlang va xulosani kod yonida yozing. Mebel va interyerda reklama kabinetlarimizda o‘rtacha lid narxi taxminan $4,39, elektronika do‘konlarida $0,39 bo‘lgan: sohalarni bitta o‘lchovda solishtirib bo‘lmaydi, shuning uchun tarmoq ustunini ham kiriting. Raqamlaringizni tushunishda yordam kerakmi — [bepul auditga ariza](/ariza/) qoldiring.

Har bir daftar oxiriga uchta qator yozing: nima tekshirildi, nima topildi va keyingi hafta nimani o‘zgartirasiz. Shunda tahlil qarorga aylanadi. Xulosani hamkasbingizga ovoz chiqarib tushuntirib bering: tushunmasa, hisobot hali tayyor emas.

## Jupyter Notebook, JupyterLab va Google Colab

| Vosita | Qayerda ishlaydi | Qachon qulay |
|---|---|---|
| Jupyter Notebook | Kompyuteringizda | Oddiy, bitta daftar |
| JupyterLab | Kompyuteringizda | Bir nechta fayl va oynalar |
| Google Colab | Bulutda | O‘rnatishsiz, ulashish oson |

[Colab savol-javobi](https://research.google.com/colaboratory/faq.html) uni o‘rnatish talab qilmaydigan, bepul foydalanish mumkin bo‘lgan Jupyter xizmati deb ta’riflaydi; resurslar cheklangan. Mijoz ma’lumotini bulutga yuklashdan oldin ruxsat va kompaniya qoidasini tekshiring.

## Daftarni ulashish va tartib

Daftar fayli `.ipynb` kengaytmasida saqlanadi. Uni yuborishdan oldin parollar, API kalitlari va telefon raqamlari kataklarda yoki natijalarda qolmaganini tekshiring. Katta natijalarni tozalang. Boshida maqsad, ma’lumot manbasi va sanasini yozing: bir oydan keyin o‘zingizga ham kerak bo‘ladi.

## Qachon Excel yaxshiroq

Bir martalik kichik hisobda jadval tezroq. Takroriy hisobot, katta fayl va bir nechta manba bo‘lsa, daftar ustun. [Data analitik](/blog/data-analitik-kim/) kasbi ham shunday vositalardan foydalanadi; [SQL](/blog/sql-nima/) bilan birga o‘rganish foydali.

## Bir haftalik o‘rganish rejasi

Birinchi kuni o‘rnating va oddiy hisob bajaring. Ikkinchi va uchinchi kuni ro‘yxat, lug‘at va sikl bilan tanishing. To‘rtinchi kuni CSV o‘qing, beshinchi kuni guruhlash va saralashni sinang. Oltinchi kuni bitta grafik chizing, yettinchi kuni topganingizni Markdown katagida uch jumla bilan yozing. Har kuni 30–40 daqiqa yetarli.

## Jamoada ishlaganda

Daftarlarni umumiy papkada saqlang va nomiga sana bilan mavzuni yozing: `2026-12-savdo-tahlili.ipynb`. Kim yozgani va qaysi fayldan olingani birinchi katakda tursin. Ikki kishi bitta faylni bir vaqtda tahrirlamasin — o‘zgarishlar yo‘qolishi mumkin. Kod takrorlana boshlasa, uni dasturchi alohida skriptga o‘tkazsin: daftar tahlil uchun, avtomatik har kunlik ish uchun esa skript qulayroq. Mijoz ma’lumoti bo‘lsa, telefon va ismlarni o‘chirib, identifikator qoldiring.

## Nimadan ehtiyot bo‘lish kerak

Internetdan olingan daftarni tushunmasdan ishga tushirmang: undagi kod kompyuteringizdagi fayllarga kira oladi. Notanish kutubxonani o‘rnatishdan oldin nomini tekshiring. Jupyter serverini parolsiz tashqi tarmoqqa ochmang. Bu oddiy qoidalar ma’lumotingizni himoya qiladi.

Birinchi daftaringiz mukammal bo‘lishi shart emas: muhimi, uni kelasi haftada ham qayta ishga tushira olishingiz.

Biznes egasi uchun savol oddiy: bir xil fayllarni har hafta qo‘lda birlashtirasizmi? Ha bo‘lsa, daftar vaqtni tejashi mumkin.

## Savol-javob

### Jupyter bepulmi

Ha, Project Jupyter ochiq kodli.

### Dasturlashni bilmasam ham ishlataymi

Python asoslarini o‘rganish kerak, lekin bir necha haftada sodda tahlilga yetasiz.

### Telefonda ishlaydimi

Bulutli xizmatni brauzerda ochish mumkin, lekin kompyuter qulayroq.

### AI yordam bera oladimi

Kodni tushuntirishda yordam beradi, natijani o‘zingiz tekshiring.

## Xulosa

Jupyter Notebook kod, natija va izohni birga saqlaydi. O‘rnatib, kichik CSV bilan boshlang; ulashishda maxfiy ma’lumotni olib tashlang.

## Shu mavzuda yana

- [Python nima: nima uchun ishlatiladi va qanday o‘rganiladi](/blog/python-nima/)
- [Data analitik kim: vazifalari, SQL misoli va o‘rganish](/blog/data-analitik-kim/)
- [SQL nima: buyruqlari, misollari va kimga kerak](/blog/sql-nima/)
