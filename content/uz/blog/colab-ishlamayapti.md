---
title: Colab ishlamayapti: GPU, ulanish va xatolar yechimi
description: Colab ishlamayapti: GPU berilmasa, sessiya uzilsa, natija ko‘rinmasa yoki Drive ulanmasa nima qilish. Cookie sozlamasi, limitlar va sabablar jadvali.
date: 2026-12-25
slug: colab-ishlamayapti
type: article
tags: Colab, Google Colab, GPU, runtime xatosi, Python
key: colab-ishlamayapti
rubric: biznes
cohort: reach
---

Colab ishlamayapti bo‘lsa, [colab.research.google.com](https://colab.research.google.com) ni Chrome, Firefox yoki Safari’ning yangi versiyasida oching, **Runtime** → **Disconnect and delete runtime** bilan sessiyani yangilang va qayta ulaning. GPU berilmasa, sabab odatda limit yoki yuqori talab: aniq limit e’lon qilinmaydi.

Bu mustaqil qo‘llanma, Google sahifasi emas. Ma’lumot [rasmiy savol-javobdan](https://research.google.com/colaboratory/faq.html), 2026-yil dekabr holatiga. Parol va kalitlarni notebook’ka yozmang.

## Avval nimani tekshirish kerak

1. Internet va boshqa brauzerni sinang; kengaytmalarni vaqtincha o‘chiring.
2. Sahifani yangilang va Google akkauntingizni tekshiring.
3. **Runtime** → **Disconnect and delete runtime**, so‘ng qayta ishga tushiring. Bu virtual mashinani boshlang‘ich holatga qaytaradi va undagi fayllarni o‘chiradi; juda tez-tez bajarib bo‘lmaydi.
4. Kataklarni yuqoridan boshlab ketma-ket ishga tushiring.

## Xatolar jadvali

| Belgi | Sabab | Yechim |
|---|---|---|
| GPU’ga ulanib bo‘lmaydi | limit yoki talab yuqori | keyinroq urining, hozircha CPU |
| Sessiya uzildi | bo‘sh turgan yoki muddat tugagan | natijani Drive’ga saqlab boring |
| Natija yoki grafik ko‘rinmaydi | third-party cookie bloklangan | pastdagi sozlama |
| drive.mount() timeout | papkada fayl juda ko‘p | pastki papkalarga bo‘ling |
| Input/output error | Drive kvotasi yoki xotira to‘lgan | joy bo‘shating, savatni tozalang |
| ModuleNotFoundError | yangi mashinada kutubxona yo‘q | o‘rnatish katagini qayta ishga tushiring |
| Session crashed (RAM) | ma’lumot xotiraga sig‘madi | bo‘laklab o‘qing |

## GPU berilmasa

Rasmiy javob aniq: resurslar kafolatlanmagan, bepul tarifda GPU qattiq cheklangan, talab yuqori paytda ma’lum GPU turlari, hatto oddiy CPU mashinasi ham vaqtincha bo‘lmasligi mumkin. Pullik tarif ham kafolat bermaydi.

- GPU kerak bo‘lmasa, **Runtime** → **Change runtime type** da accelerator’ni **None** qiling: limit tejaladi.
- Ulangan GPU ishlayaptimi, `!nvidia-smi` bilan tekshiring.
- Ikkinchi akkaunt ochib limitni aylanib o‘tmang: bu rasmiy qoidada taqiqlangan.

Limit va pullik tarif farqi: [Colab bepul](/blog/colab-bepul/).

## Sessiya uzilib qolsa

Bepul tarifda notebook ko‘pi bilan 12 soat ishlaydi, bo‘sh tursa ertaroq uziladi; amaldagi muddat o‘zgarib turadi. Mashina o‘chgach, undagi fayllar yo‘qoladi, notebook’ning o‘zi esa Drive’da qoladi. Uzoq hisobni bo‘laklarga bo‘lib, har bosqichdan keyin natijani Drive’ga yozing.

Yana bir sabab: bepul tarifda veb-interfeys orqali kontent yaratish, SSH va masofaviy ish stoli ogohlantirishsiz to‘xtatilishi mumkin. Torrent, fayl tarqatish, kripto qazish va deepfake esa barcha boshqariladigan mashinalarda taqiqlangan.

## Grafik yoki natija ko‘rinmasa

Colab natijalarni alohida manzildagi ramkada ko‘rsatadi va brauzer third-party cookie’ga ruxsat berishini talab qiladi. Hammasiga ruxsat bermaslik uchun brauzer sozlamalarida faqat `googleusercontent.com` manziliga istisno qo‘shish mumkin. Yashirin oynada cookie ko‘pincha bloklanadi, oddiy oynada sinang.

## Level Marketing tajribasi: hisobot to‘xtab qolmasin

Level Marketing — Toshkentdagi 3 yillik marketing agentligi, Meta reklama kabinetlarida $600 000 dan ortiq byudjet boshqarganmiz, 25 dan ortiq mutaxassis ishlaydi.

Biznes uchun Colab’da hisobot qilsangiz, maslahatimiz bunday: muhim muddat oldidan yagona vosita bo‘lib qolmasin. Reklama eksportini (CSV) Drive’da saqlang, natijani jadvalga ham yozing, shunda sessiya uzilsa, ish yo‘qolmaydi. Bunday hisobga GPU kerak emas. Mijoz ismi va telefoni bor ustunlarni yuklashdan oldin o‘chiring: notebook ulashilganda natija kataklari ham ko‘rinadi. Bitta kampaniyada ariza narxini qo‘lda qayta hisoblab, kod bilan solishtiring. Raqamlaringizni birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

## Akkaunt va mamlakat bilan bog‘liq sabablar

- **Ish yoki o‘qish akkaunti:** Workspace’da Colab’ni administrator yoqadi yoki o‘chiradi. Undan so‘rang yoki shaxsiy akkauntda oching.
- **Gemini tugmalari yo‘q:** AI imkoniyatlari uchun akkaunt 18 yosh va undan katta bo‘lishi hamda qo‘llab-quvvatlanadigan hududda bo‘lishi kerak. Colab’ning o‘zi ishlayveradi.
- **Pullik imtiyozlar:** Google AI tarifidagi Colab foydasi faqat Colab pullik varianti taklif qilinadigan mamlakatlarda beriladi. Mavjud tariflarni [ro‘yxatdan o‘tish sahifasida](https://colab.research.google.com/signup) tekshiring.
- **Rossiya va boshqa mamlakatlar:** rasmiy savol-javobda bunday taqiq ro‘yxatini topmadik, shuning uchun aniq hukm aytmaymiz. Cheklovni VPN bilan aylanib o‘tishni tavsiya qilmaymiz.

## RAM to‘lib, sessiya qulasa

Katta faylni birdan o‘qimang: pandas’da `chunksize` bilan bo‘laklab o‘qing, keraksiz ustunlarni tashlang (`usecols`), eski o‘zgaruvchilarni `del` qiling. Bu ham yetmasa, yuqori xotirali mashina faqat pullik variantlarda, mavjudlikka qarab beriladi.

```
import pandas as pd
for part in pd.read_csv("hisobot.csv", chunksize=50000):
    print(len(part))
```

## Keyingi safar ish yo‘qolmasligi uchun

Notebook’ning birinchi kataklariga kutubxonalarni o‘rnatish va Drive’ni ulash kodini yozing, shunda yangi sessiyada bir marta yuqoridan ishga tushirish kifoya. Oraliq natijani vaqti-vaqti bilan faylga saqlang, masalan model o‘qitishda har bir davrdan keyin nazorat nuqtasi (checkpoint) yozing. Kichik namunada tekshirilmagan kodni butun ma’lumotga qo‘ymang: xato o‘rtada chiqsa, sarflangan vaqt va limit qaytmaydi.

## Hamkasbdan yordam so‘rasangiz

«Colab ishlamayapti» degan bir gap yetmaydi. Xato matnini to‘liq, katak raqamini, muhit turini (CPU yoki GPU), fayl hajmini va nimalarni sinab ko‘rganingizni yuboring. Notebook havolasini faqat undagi natijalarni ko‘rishi mumkin bo‘lgan odamga bering.

## Hech narsa yordam bermasa

Notebook ichida **Help** → **Send feedback** orqali Google’ga xabar yuboring: xato matni, brauzer va vaqtni yozing. Kod vaqtincha shoshilinch bo‘lsa, `.ipynb` faylni **File** menyusidan yuklab olib, o‘z kompyuteringizdagi Jupyter’da ishlating yoki [Kaggle](/blog/kaggle-bepul/) muhitini sinang.

## Savol-javob

### Google Colab nega ishlamayapti?

Ko‘pincha limit, uzilgan sessiya, bloklangan cookie yoki akkaunt sozlamasi sabab bo‘ladi.

### Colab’da GPU qachon qaytadi?

Aniq vaqt e’lon qilinmaydi: limit talabga qarab o‘zgaradi.

### Fayllarim o‘chib ketdimi?

Notebook Drive’da qoladi, virtual mashinadagi fayllar esa sessiya bilan yo‘qoladi.

### Pullik tarif barcha muammoni hal qiladimi?

Yo‘q, u imkoniyatni oshiradi, lekin resurs kafolatlanmaydi.

## Shu mavzuda yana

- [Colab bepul: GPU, limitlar va pullik tarif farqi](/blog/colab-bepul/)
- [Kaggle bepul: GPU limiti, kurslar va datasetlar](/blog/kaggle-bepul/)
- [Gemini bepul: nimalar tekin, limitlari va talabalar uchun](/blog/gemini-bepul/)
