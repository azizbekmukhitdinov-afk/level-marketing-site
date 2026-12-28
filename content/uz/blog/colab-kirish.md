---
title: Colab kirish: Google Colab’ga qanday kiriladi
description: Colab kirish: colab.research.google.com ga Google akkaunti bilan kirish, birinchi notebook, telefonda ochish, xatolar jadvali, bepul limitlar va xavfsizlik.
date: 2026-12-24
slug: colab-kirish
type: article
tags: Google Colab, Colab kirish, Python, notebook, Google akkaunt
key: colab-kirish
rubric: biznes
cohort: reach
---

Google Colab’ga kirish uchun [colab.research.google.com](https://colab.research.google.com/) manzilini oching, o‘ng yuqoridagi **Sign in** tugmasini bosing va Google akkauntingizni tanlang. Alohida ro‘yxatdan o‘tish yoki dastur o‘rnatish kerak emas: Python kodi brauzerda, Google serverida ishlaydi. Xizmatning bepul darajasi bor, ammo resurslar cheklangan.

Bu mustaqil qo‘llanma, Google sahifasi emas; parolingizni faqat Google’ning o‘z kirish oynasiga yozing.

## Kompyuterda kirish va birinchi notebook

1. Chrome, Firefox yoki Safari’ni yangilang. [Colab FAQ](https://research.google.com/colaboratory/faq.html) shu brauzerlarda eng ko‘p sinalganini yozadi.
2. colab.research.google.com ga o‘ting va **Sign in** ni bosing.
3. **File → New notebook in Drive** orqali yangi daftar oching.
4. Katakka `print("Salom")` yozing va ▶ tugmasini bosing.
5. Natija katak ostida chiqsa, hammasi ishlayapti.

Daftarlar Google Drive’da .ipynb fayl sifatida saqlanadi. Mavjud Jupyter faylini **File → Upload notebook** bilan yuklaysiz.

## Telefonda kirish

Rasmiy FAQ’da mobil ilova tilga olinmaydi, shuning uchun telefonda brauzerdan shu manzilni oching. Kodni ko‘rish va kichik tuzatish mumkin, uzoq ishlash uchun kompyuter qulayroq. Do‘konda «Colab» nomli noma’lum ilovaga Google parolingizni bermang.

## GPU yoqish

**Runtime → Change runtime type** bo‘limida tezlatgich tanlanadi. Bepul darajada GPU kafolatlanmagan va hamma vaqt bo‘lmaydi. Kerak bo‘lmasa, oddiy rejimda qoling: limit tejaladi.

## Kirgandan keyin sinab ko‘ring: reklama jadvalidan ariza narxi

Kompyuteringizda uch ustunli CSV tayyorlang: `elon`, `xarajat`, `ariza`. Colab’da chapdagi papka belgisidan faylni yuklang va katakka quyidagini yozing:

```
import pandas as pd

df = pd.read_csv("reklama.csv")
df["ariza_narxi"] = df["xarajat"] / df["ariza"]
print(df.sort_values("ariza_narxi"))
```

Eng arzon e’lon ro‘yxat boshida chiqadi. Ariza soni nol bo‘lgan qatorda natija «inf» bo‘ladi: bunday e’lonni alohida ko‘ring. Yuklangan fayl vaqtinchalik mashinada turadi va sessiya tugagach yo‘qoladi, asl nusxani o‘zingizda saqlang.

Xato chiqsa, avval fayl nomi va ustun nomlari koddagi bilan bir xilligini tekshiring. **KeyError** odatda ustun nomi farq qilganini, **FileNotFoundError** fayl yuklanmaganini bildiradi.

## Daftarni saqlash va ulashish

Daftar Drive’da turadi. **Share** tugmasi Google Docs’dagi kabi ishlaydi: matn, kod, natija va izohlar ko‘rinadi, virtual mashinadagi fayllar esa o‘tmaydi. Ulashishdan oldin natijalarda mijoz ma’lumoti qolmaganini tekshiring. Nusxani kompyuterga **File** menyusidan yuklab olasiz.

## Qaysi Google akkaunti bilan kirish kerak

Kirishdan oldin buni hal qiling, chunki daftarlar aynan shu akkauntning Drive’ida qoladi.

| Vaziyat | Akkaunt | Sababi |
|---|---|---|
| O‘qish va mashq | shaxsiy | fayllar sizda qoladi |
| Kompaniya ma’lumoti bilan ish | ish akkaunti (Workspace) | kirishni kompaniya boshqaradi |
| Umumiy kompyuter | o‘zingizniki, ish oxirida chiqing | keyingi odam daftarlaringizni ko‘rmasin |

Brauzerda bir nechta akkaunt ochiq bo‘lsa, Colab’ning o‘ng yuqorisidagi belgini bosib, to‘g‘risi tanlanganini tekshiring. «Daftarim yo‘qoldi» holatida ko‘pincha boshqa akkaunt ochiq bo‘ladi: akkauntni almashtirib, **File → Open notebook** orqali qidiring. Limitni aylanib o‘tish uchun ikkinchi akkaunt ochish esa taqiqlangan.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Ishxona akkaunti bilan ochilmaydi | Workspace administratori o‘chirgan | administratordan so‘rang yoki shaxsiy akkaunt siyosatini aniqlang |
| Natija oynasi bo‘sh | uchinchi tomon cookie’lari bloklangan | ruxsat bering yoki googleusercontent.com ga istisno qo‘shing |
| Sessiya uzildi | uzoq harakatsizlik yoki muddat tugagan | qayta ulaning, kataklarni boshidan ishga tushiring |
| GPU berilmadi | talab yuqori yoki limit | keyinroq urining yoki oddiy rejim |
| Gemini tugmalari yo‘q | AI imkoniyatlari 18+ va hududga bog‘liq | yosh va akkauntni tekshiring |
| Drive fayli topilmaydi | ulanmagan | Drive’ni ulang va fayl yo‘lini tekshiring |

## Bepul daraja nimaga yetadi

FAQ’ga ko‘ra bepul Colab’da daftar ko‘pi bilan 12 soat ishlashi mumkin, limitlar o‘zgaruvchan va e’lon qilinmaydi. Pullik tariflar va Google AI rejalari ko‘proq hisoblash resursi beradi. O‘rganish va kichik tahlil uchun bepul variant bilan boshlash mantiqan to‘g‘ri.

## Level Marketing tajribasi: avval savol, keyin kod

Level Marketing Toshkentdagi marketing agentligi: jamoamizda target, SMM, video va analitika bo‘yicha 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. Marketing ma’lumotini Colab’da tahlil qilmoqchi bo‘lgan biznesga maslahatimiz: koddan oldin bitta savol yozing.

Masalan: «Qaysi e’londan kelgan ariza sifatliroq?» Reklama kabinetidan sana, e’lon nomi, xarajat va ariza sonini, CRM’dan esa natijani oling. Shartli misol: 500 000 so‘mga 40 ariza kelsa, bitta ariza 12 500 so‘m; ulardan 4 tasi sotuvga aylansa, bitta sotuv 125 000 so‘m. Faylga mijoz ismi va telefonini qo‘shmang: tahlil uchun ular kerak emas. Jadval kichik bo‘lsa, Colab shart emas, [AI bilan Excel va Sheets](/blog/ai-bilan-excel-jadvallar/) yetadi. Reklama raqamlaringizni birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

## Xavfsizlik va soxta sahifa

- Manzil aynan colab.research.google.com bo‘lsin.
- Begona daftarni o‘qimasdan ishga tushirmang. Drive ulansa, undagi kod fayllaringizga kira oladi.
- Kodga parol va API kalit yozib ulashmang: ulashilgan daftarda matn va natijalar ko‘rinadi.
- Mayning qilish, torrent va cheklovni bir necha akkaunt bilan aylanib o‘tish taqiqlangan.
- Colab AI’ga maxfiy ma’lumot bermang: Google’ga ko‘ra so‘rovlarni inson ko‘rib chiqishi mumkin.

## Savol-javob

### Colab’da ro‘yxatdan o‘tish kerakmi?

Yo‘q, Google akkaunti yetadi. Akkaunt bo‘lmasa, [Gmail ro‘yxatdan o‘tish](/blog/gmail-royxatdan-otish/) orqali oching.

### Google Colab bepulmi?

Bepul daraja bor, resurslar kafolatlanmagan.

### Python o‘rnatish kerakmi?

Yo‘q, kod bulutda bajariladi. Kutubxona yetmasa, katakda o‘rnatiladi va yangi sessiyada qayta kerak bo‘ladi.

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Ma’lumotlar tahlili uchun sun’iy intellekt: jadval va tekshiruv](/blog/analitik-uchun-suniy-intellekt/)
- [Gmail kirish: pochtaga telefon va kompyuterdan kirish](/blog/gmail-kirish/)
