---
title: Colab bepul: GPU, limitlar va pullik tarif farqi
description: Google Colab bepul tarifi: Google akkaunt bilan notebook va GPU, 12 soatgacha ish, o‘zgaruvchan limit. Ishga tushirish, taqiqlar, xatolar va tejash yo‘llari.
date: 2026-12-24
slug: colab-bepul
type: article
tags: Colab, Google Colab, bepul GPU, Python, notebook
key: colab-bepul
rubric: biznes
cohort: reach
---

Colab bepul: rasmiy [colab.research.google.com](https://colab.research.google.com) manzilida Google akkaunt bilan kirib, Python notebook’ni o‘rnatishsiz ishlatasiz. GPU va TPU ham bor, lekin kafolatlanmagan va qattiq cheklangan. Aniq limit e’lon qilinmaydi, bepul tarifda bir sessiya ko‘pi bilan 12 soat ishlaydi.

Bu mustaqil qo‘llanma, Google sahifasi emas. Parol va kalitlarni notebook ichiga yozmang va bizga yubormang.

## Bepul tarifda nima bor

[Rasmiy savol-javob](https://research.google.com/colaboratory/faq.html) bo‘yicha (2026-yil dekabr):

| Narsa | Bepul tarifda |
|---|---|
| Notebook | cheksiz saqlanadi Google Drive’da (Drive hajmi doirasida) |
| CPU | standart xotira profili |
| GPU, TPU | bor, lekin qattiq cheklangan va navbatga bog‘liq |
| Sessiya davomiyligi | ko‘pi bilan 12 soat, bo‘sh tursa uziladi |
| AI yordamchi (Gemini) | 18 yoshdan, qo‘llab-quvvatlanadigan hududda |
| Limit raqami | e’lon qilinmaydi, o‘zgarib turadi |

## Birinchi notebook: qadamlar

1. colab.research.google.com manziliga o‘ting.
2. Google akkauntingiz bilan kiring.
3. **File** → yangi notebook yarating yoki `.ipynb` faylni yuklang.
4. Kod katagiga yozing va yonidagi ishga tushirish tugmasini bosing.
5. GPU kerak bo‘lsa: **Runtime** → **Change runtime type** → hardware accelerator’ni tanlang.
6. Ishni tugatgach, **Runtime** → **Disconnect and delete runtime**.

Menyu nomlari vaqt o‘tishi bilan o‘zgarishi mumkin.

## Telefonda

Colab brauzer xizmati, alohida rasmiy telefon ilovasi tasdiqlanmagan. Telefon brauzerida notebook ko‘rish mumkin, kod yozish uchun kompyuter qulay. «Colab APK» fayllarini o‘rnatmang.

## GPU berilganini tekshirish

Runtime turini o‘zgartirgach, katakka quyidagini yozib ishga tushiring:

```
!nvidia-smi
```

Jadval chiqsa, GPU ulangan; xato chiqsa, sessiya CPU’da ishlayapti. GPU tanlash uni avtomatik ishlatmaydi: kutubxona kodi ham GPU’ga mo‘ljallangan bo‘lishi kerak. Model o‘qitishdan oldin kichik ma’lumot bo‘lagida sinab, vaqtni o‘lchang.

## Notebook’ni ulashish

Notebook’lar Google Drive’da saqlanadi va **Share** tugmasi bilan hujjat kabi ulashiladi. Ulashilganda matn, kod, natija va izohlar ko‘rinadi, virtual mashinadagi fayllar esa o‘tmaydi. Shuning uchun natija katagida mijoz ma’lumoti qolmaganini tekshiring: **Edit → Notebook settings** orqali natijani saqlamaslik mumkin. Ishxona (Workspace) akkauntida Colab’ni administrator o‘chirgan bo‘lishi mumkin.

## Bepul tarifda nima taqiqlangan

Rasmiy qoidada quyidagilar man etilgan: fayl yoki veb-xizmat tarqatish, torrent, kripto qazish, parol buzish, deepfake yaratish, bir necha akkaunt bilan limitni chetlab o‘tish. Balanssiz bepul tarifda SSH, masofaviy ish stoli va veb-interfeys orqali foydalanish ham ogohlantirishsiz to‘xtatilishi mumkin.

## Pullik tarif farqi

Colab Pro, Pro+ va Pay As You Go ko‘proq hisoblash birligi (compute units) va kuchli GPU’ga ustuvor kirish beradi, lekin mavjudlik kafolatlanmaydi. Pro+ yetarli birlik bo‘lsa 24 soatgacha uzluksiz ishlaydi. Narxlarni [rasmiy ro‘yxatdan o‘tish sahifasida](https://colab.research.google.com/signup) ko‘ring. AQSh oliy ta’lim muassasalari talabalari va o‘qituvchilariga bir yillik [bepul Colab Pro](https://blog.google/products-and-platforms/products/education/colab-higher-education/) taklifi e’lon qilingan; O‘zbekistonliklar uchun bunday taklifni tasdiqlay olmadik.

## Level Marketing tajribasi: hisobot uchun kichik notebook

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, Meta reklama kabinetlarida $600 000 dan ortiq byudjet boshqarganmiz. Biz o‘z reklama videolarimizdan taxminan 3 000 tasini tahlil qilganmiz.

Maslahat: biznes uchun Colab’ni reklama eksportini (CSV) jamlashda ishlating: kampaniya bo‘yicha sarf va ariza sonini qo‘shib, bitta ariza narxini hisoblang. Mijoz telefoni va ismi bor ustunlarni yuklashdan oldin o‘chiring. Formula to‘g‘riligini bitta kampaniyada qo‘lda tekshirmaguncha natijaga ishonmang. Reklama raqamlaringizni birga ko‘rib chiqish uchun [bepul audit so‘rang](/ariza/).

Boshlash uchun oddiy vazifa yetarli: bitta CSV faylni yuklang, pandas bilan kampaniya bo‘yicha guruhlang va sarfni ariza soniga bo‘ling. Shartli misol: sarf $300, ariza 150 ta bo‘lsa, bitta ariza $2 turadi. Buning uchun GPU kerak emas, demak limit sarflanmaydi. Har oy shu notebook’ni yangi fayl bilan qayta ishga tushirsangiz, hisob tartibi bir xil qoladi va xato kamayadi.

## Limitni tejash

- GPU ishlatilmasa, hardware accelerator’ni **None** qiling.
- Tayyor bo‘lgach, sessiyani uzing.
- Natijani har bosqichda Drive’ga saqlang: sessiya uzilsa, virtual mashinadagi fayllar yo‘qoladi.
- Ko‘p mayda faylni Drive’dan o‘qimang, arxiv qilib mashinaga ko‘chiring.
- Drive ulash (mount) notebook’dagi kodga barcha fayllaringizga ruxsat berishini unutmang.

## Muammo, sabab, yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| GPU berilmadi | talab yuqori yoki limit | keyinroq urining yoki CPU’da ishlang |
| Sessiya uzildi | bo‘sh turgan yoki 12 soat tugagan | natijani saqlang, qayta ishga tushiring |
| drive.mount() timeout | papkada fayl ko‘p | fayllarni pastki papkalarga bo‘ling |
| AI tugmalari yo‘q | yosh yoki hudud | akkaunt yoshi 18+ ekanini tekshiring |
| Kutubxona yo‘q | yangi sessiya | o‘rnatish katagini boshida yozing |

## Soxta saytlar

- Manzil colab.research.google.com bo‘lishi kerak.
- «Cheksiz GPU» va sotiladigan akkauntlarga ishonmang.
- Begona notebook’ni ishga tushirishdan oldin kodini o‘qing: u Drive’ingizga kirish so‘rashi mumkin.

Muqobil bepul muhit haqida: [Kaggle bepul](/blog/kaggle-bepul/). AI yordamchisi uchun: [Gemini bepul](/blog/gemini-bepul/).

## Savol-javob

### Colab bepul GPU limiti qancha?

Google aniq raqam bermaydi; limit talabga qarab o‘zgaradi.

### Colab bepul tarifda qancha ishlaydi?

Ko‘pi bilan 12 soat, amalda undan qisqaroq bo‘lishi mumkin.

### Colab talabalar uchun bepulmi?

Oddiy tarif hammaga bepul; bepul Pro taklifi AQSh talabalari uchun e’lon qilingan.

### Fayllarim qayerda saqlanadi?

Notebook’lar Google Drive’da, virtual mashinadagi fayllar vaqtinchalik.

## Shu mavzuda yana

- [Kaggle bepul: GPU limiti, kurslar va datasetlar](/blog/kaggle-bepul/)
- [Gemini bepul: nimalar tekin, limitlari va talabalar uchun](/blog/gemini-bepul/)
- [Khan Academy bepul: nima tekin va nima pullik](/blog/khan-academy-bepul/)
