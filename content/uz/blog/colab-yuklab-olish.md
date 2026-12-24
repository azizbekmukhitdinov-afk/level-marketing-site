---
title: Colab yuklab olish: ilova bormi, fayl qanday olinadi
description: Colab yuklab olish shart emas: u brauzerda ishlaydi. Telefonda qanday ochish, daftarni .ipynb yoki .py qilib va natija fayllarini kompyuterga olish.
date: 2026-12-25
slug: colab-yuklab-olish
type: article
tags: Google Colab, yuklab olish, ipynb, fayl, python
key: colab-yuklab-olish
rubric: biznes
cohort: reach
---

Colab yuklab olish shart emas: Google Colab brauzerda [colab.research.google.com](https://colab.research.google.com) manzilida ishlaydi, Google hisobi bilan kirasiz va darhol kod yozasiz. Kompyuterga dastur o‘rnatilmaydi, telefon uchun ham rasmiy ilovani topmadik. Fayllarni esa **File** menyusidan yuklab olasiz.

Sahifa Google’niki emas, mustaqil qo‘llanma; ma’lumot 2026-yil dekabrida tekshirilgan. [Rasmiy savol-javobda](https://research.google.com/colaboratory/faq.html) Colab sozlash talab qilmaydigan xizmat deb ta’riflangan.

## Kompyuterda qanday ochiladi

1. Chrome, Firefox yoki Safari’ning yangi versiyasini oching (Colab shularda eng ko‘p sinovdan o‘tgan).
2. colab.research.google.com ga kiring.
3. Google hisobingiz bilan kiring.
4. Yangi daftar (notebook) yarating yoki mavjudini oching.

Yorliq kerak bo‘lsa, sahifani brauzerda xatcho‘plarga qo‘shing.

## Telefonda: Android va iPhone

Telefonda ham brauzerdan ochiladi. Android’da yorliq qo‘yish:

1. Chrome’da Colab’ni oching.
2. **More** (uch nuqta) → **Install and create shortcut → Create shortcut**.
3. Bosh ekrandagi belgi orqali kiring.

Manba: [Chrome yordami](https://support.google.com/chrome/answer/15085120). Kichik ekranda kodni o‘qish va natijani ko‘rish mumkin, uzoq yozish noqulay.

## Daftarni yuklab olish

1. Daftarni oching.
2. Yuqoridagi **File** menyusini bosing.
3. **Download** ni tanlang.
4. Formatni belgilang: **.ipynb** (matn, kod va natijalar bilan daftar) yoki **.py** (faqat Python kodi). Nomlar versiyaga qarab biroz farq qilishi mumkin.

Daftarlar Google Drive’da saqlanadi, shuning uchun ularni Drive’dan ham yuklab olsa bo‘ladi. `.ipynb` — ochiq Jupyter formati, uni boshqa Jupyter muhitida ham ochish mumkin.

## Kod yaratgan fayllarni yuklab olish

Hisoblash natijasi (masalan, `hisobot.csv`) Google’ning virtual mashinasida turadi va u mashina o‘chirilsa, fayl yo‘qoladi. Ikki usul:

**Kod bilan:**

```python
from google.colab import files
files.download('hisobot.csv')
```

**Panel orqali:** chapdagi fayllar belgisini oching, fayl ustida menyuni chaqiring va **Download** ni tanlang.

Aksincha, kompyuterdan fayl yuklash uchun:

```python
from google.colab import files
files.upload()
```

## Teskari yo‘l: o‘z daftaringizni Colab’ga olib kirish

Kompyuterda `.ipynb` fayl bo‘lsa, **File → Upload notebook** orqali oching: Jupyter daftarlarini Colab qabul qiladi. Daftarlarni GitHub’dan ham ochish mumkin. Ochilgan fayl Drive’ga saqlanadi.

Muhim nuqta: daftar ko‘chadi, lekin muhit ko‘chmaydi. O‘rnatgan kutubxonalaringiz va yuklagan ma’lumot fayllaringiz ulashilgan yoki yuklab olingan daftar ichida bo‘lmaydi. Shuning uchun boshida o‘rnatish buyruqlari yozilgan katak qoldiring (masalan, `!pip install kutubxona-nomi`) va qaysi fayl kerakligini matnli katakda ayting.

## Kodni o‘z kompyuteringizda ishlatish kerakmi

Colab’ning o‘zini o‘rnatib bo‘lmaydi, ammo sayt interfeysini saqlab, kodni o‘z kompyuteringizda bajarish mumkin: bu [local runtime](https://research.google.com/colaboratory/local-runtimes.html), unga Jupyter o‘rnatiladi. Bu tajribali foydalanuvchilar uchun: ulangan daftar kompyuteringizdagi fayllarni o‘qishi va o‘chirishi mumkin. Faqat muallifiga ishonadigan daftarni ulang. Yangi boshlovchiga oddiy brauzer yo‘li yetarli.

## Level Marketing tajribasi: hisobot uchun kichik jadval

Level Marketing — Toshkentdagi marketing agentligi; 30 dan ortiq brend bizga ishonadi va Meta reklama kabinetlarida 600 000 dollardan ortiq byudjet boshqarganmiz. Colab’da sinab ko‘rish uchun qulay vazifa — lid narxini hisoblash: xarajatni lidlar soniga bo‘lasiz.

Bizning kabinetlar bo‘yicha o‘rtacha lid narxi (lead-form reklama, sotuv emas):

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | $1,59 |
| Ko‘chmas mulk va qurilish | $2,02 |
| Mebel va interyer | $4,39 |

Amaliy qoida: o‘z raqamingizni faqat o‘xshash soha bilan solishtiring, mebelni ta’lim bilan emas. Jadvalda xarajat, lid va sana ustunlari bo‘lsin, mijoz ismi va telefoni esa kerak emas.

Raqamlaringizni tahlil qildirmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

## Drive’ga saqlash va ulashish

Katta natijani har safar yuklamaslik uchun uni Drive’ga yozing: fayllar panelidagi **Mount Drive** yoki `drive.mount()` buyrug‘i. E’tibor bering: ulangan daftardagi kod Drive fayllaringizni ko‘ra oladi, shuning uchun begona daftarga ruxsat bermang.

**Share** tugmasi bilan daftarni ulashsangiz, matn, kod, natija va izohlar hammasi ko‘rinadi. Natijalarni yashirish uchun **Edit → Notebook settings → Omit code cell output when saving this notebook** ni yoqing.

## Ko‘p uchraydigan muammolar

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Fayl yo‘qolib qoldi | virtual mashina o‘chgan | qayta hisoblang, Drive’ga saqlang |
| `files.download` ishlamayapti | fayl nomi yoki yo‘li xato | panelda fayl borligini tekshiring |
| Yuklash sekin | fayl juda katta | zip qilib yoki Drive orqali oling |
| Drive xatosi | kvota yoki juda ko‘p fayl | papkalarga bo‘ling, keyinroq urining |
| Telefonda menyu ko‘rinmaydi | ekran tor | brauzerda kompyuter versiyasini so‘rang |

## Soxta ilovalardan saqlaning

«Google Colab APK», «Colab Pro crack» yoki tayyor hisob sotuvchi takliflarga ishonmang. Rasmiy manzil bitta. VS Code’da ishlashni xohlasangiz, Google’ning [rasmiy Colab kengaytmasi](https://developers.googleblog.com/google-colab-is-coming-to-vs-code/) bor; uni faqat rasmiy bozordan o‘rnating.

## Savol-javob

### Google Colab’ni yuklab olsa bo‘ladimi?

Xizmatning o‘zi brauzerda ishlaydi, o‘rnatiladigan dastur kerak emas. Daftar va fayllarni yuklab olish mumkin.

### Colab Android ilovasi bormi?

Rasmiy ilovani topmadik. Brauzerdan foydalaning va bosh ekranga yorliq qo‘ying.

### Colab’dan faylni qanday yuklab olaman?

Daftar uchun **File → Download**, natija fayli uchun `files.download()` yoki fayllar paneli.

Limit va pullik tariflar: [Colab bepul](/blog/colab-bepul/).

## Shu mavzuda yana

- [Colab bepul: GPU, limitlar va pullik tarif farqi](/blog/colab-bepul/)
- [Google AI Studio: biznes uchun nima va qanday foydalanish](/blog/google-ai-studio/)
- [Gemini o‘zbekcha: tilni sozlash, promptlar va cheklovlar](/blog/gemini-ozbekcha/)
