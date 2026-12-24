---
title: GitHub kirish: parol, passkey, 2FA va tiklash
description: GitHub kirish: github.com/login sahifasi, Google yoki Apple, passkey, qurilmani tasdiqlash kodi, 2FA, parolni tiklash va GitHub Mobile orqali kirish.
date: 2026-12-24
slug: github-kirish
type: article
tags: GitHub kirish, GitHub login, 2FA, passkey
key: github-kirish
rubric: biznes
cohort: reach
---

GitHub kirish uchun rasmiy [github.com/login](https://github.com/login) sahifasini oching, foydalanuvchi nomi yoki email va parolni yozib **Sign in** ni bosing. Akkaunt Google yoki Apple bilan ochilgan bo‘lsa, o‘sha tugmadan kiring. Passkey qo‘shgan bo‘lsangiz, **Sign in with a passkey** tugmasi parolsiz kiritadi.

Bu mustaqil qo‘llanma, GitHub sahifasi emas: bu yerda kirish shakli yo‘q, parol va kodni faqat rasmiy saytga kiriting.

## Kompyuter yoki telefon brauzerida

1. Manzil qatoriga github.com/login deb o‘zingiz yozing.
2. Ma’lumotlarni kiriting va **Sign in** ni bosing.
3. Qo‘shimcha kod so‘ralsa, quyidagi bo‘limga qarang.
4. Begona kompyuterda ish tugagach, profil menyusidan **Sign out** qiling.

Akkauntingiz hali yo‘qmi: [GitHub ro‘yxatdan o‘tish](/blog/github-royxatdan-otish/).

## Kod so‘rayapti: ikki xil holat

**Qurilmani tasdiqlash.** 2FA yoqilmagan bo‘lsa va siz yangi qurilma yoki brauzerdan kirsangiz, GitHub akkaunt emailiga kod yuboradi; u [bir soat amal qiladi](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/verifying-new-devices-when-signing-in). GitHub Mobile o‘rnatilgan bo‘lsa, so‘rov ilovaga keladi.

**Ikki bosqichli himoya (2FA).** Autentifikator ilovasidagi kod, SMS, xavfsizlik kaliti, passkey yoki GitHub Mobile tasdig‘idan biri so‘raladi ([hujjat](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/accessing-github-using-two-factor-authentication)).

## Telefonda GitHub Mobile

1. Rasmiy do‘kondan GitHub ilovasini o‘rnating: [GitHub yuklab olish](/blog/github-yuklab-olish/).
2. Ilovani ochib, akkauntga kiring.
3. Akkaunt Google yoki Apple bilan yaratilgan bo‘lsa, shu usulni tanlang.

## Level Marketing tajribasi: kod kimning akkauntida turibdi

Level Marketing — Toshkentdagi marketing agentligi, 3 yillik, 25 dan ortiq mutaxassis. Tadbirkor uchun GitHub ko‘pincha sayt, bot yoki landing kodi saqlanadigan joy. Maslahatimiz: loyiha dasturchining shaxsiy akkauntida emas, kompaniya egasi boshqaradigan akkaunt yoki tashkilotda tursin; har bir odam o‘z logini bilan kirsin, parol ulashilmasin.

Dasturchi bilan ish tugaganda uning huquqini o‘chirish, ochiq qolgan token va kalitlarni bekor qilish ham shu ro‘yxatga kiradi.

Loyiha qabul qilayotganda uchta narsani so‘rang: kod qaysi akkauntda, kim egasi (owner) huquqiga ega va zaxira kodlar kimda saqlanadi.

Shartnomaga kodni topshirish va kirish huquqlarini yozib qo‘ying. Sayt ishlamay qolsa, reklama pullari bo‘sh sahifaga ketadi, shuning uchun landing manzilini har hafta telefondan ochib tekshiring. Reklama va ariza yo‘lingizni ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Parol esdan chiqsa

1. [github.com/password_reset](https://github.com/password_reset) sahifasini oching.
2. Akkauntdagi asosiy yoki zaxira email manzilini yozib, tiklash xatini so‘rang.
3. Xatdagi havolani 3 soat ichida bosing; kelmasa, spam papkasini tekshiring.
4. 2FA yoqilgan bo‘lsa, kod yoki passkey bilan tasdiqlang va yangi parol qo‘ying.

## 2FA telefoni yo‘qolsa

Kirish oynasida **More options → 2FA recovery code** orqali saqlab qo‘ygan zaxira kodni ishlating. Kod ham bo‘lmasa, [tiklash hujjatidagi](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/recovering-your-account-if-you-lose-your-2fa-credentials) passkey, xavfsizlik kaliti, oldin ishlatilgan qurilma yoki SSH kalit bilan tekshiruvga so‘rov yuboriladi; u bir necha ish kuni olishi mumkin. GitHub ogohlantiradi: barcha usullar yo‘qolsa, yordam xizmati akkauntni qaytarmaydi.

## Muammo va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| «Incorrect username or password» | xato email yoki klaviatura tili | til va email’ni tekshiring, parolni tiklang |
| Tasdiqlash kodi kelmaydi | boshqa email yoki spam | zaxira email va spam papkasi |
| 2FA kodi qabul qilinmaydi | telefon vaqti noto‘g‘ri yoki boshqa yozuv tanlangan | vaqtni avtomatik qiling |
| CAPTCHA ochilmaydi | JavaScript o‘chiq yoki kengaytma to‘syapti | kengaytmalarni vaqtincha o‘chiring |
| Terminalda parol o‘tmaydi | HTTPS’da token kerak | personal access token yoki SSH |
| Ish tarmog‘ida ochilmaydi | firewall | tarmoq administratoriga yozing |

## Kod bilan ishlaganda: terminal va muharrir

Saytga kirish bilan terminaldan kirish bir xil emas. HTTPS orqali `git push` qilganda parol o‘rniga personal access token so‘raladi, SSH manzilida esa kalit ishlatiladi ([autentifikatsiya hujjati](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github)). Parolni har safar termaslik uchun Git Credential Manager yoki GitHub CLI’ni ulash mumkin: brauzer ochiladi va kirishni o‘sha yerda tasdiqlaysiz.

Token parol kabi maxfiy: uni kod ichiga, chatga yoki skrinshotga qo‘ymang. Sizib chiqsa, Settings’dan darhol bekor qiling va yangisini yarating.

## GitHub Pages, Copilot va talabalar

GitHub Pages uchun alohida login yo‘q: shu akkaunt ishlatiladi. Copilot ham GitHub akkaunti orqali ulanadi, qadamlar [GitHub Copilot kirish](/blog/github-copilot-kirish/) maqolasida. Talaba imtiyozlari GitHub Education orqali alohida tasdiqdan o‘tadi.

## Keyingi safar qiynalmaslik uchun

1. Ikkinchi email manzilini zaxira sifatida qo‘shing.
2. 2FA yoqing va kamida ikki usul tanlang: autentifikator va passkey.
3. Zaxira kodlar faylini telefondan alohida joyda saqlang.
4. Parol menejerida noyob parol yarating.
5. Telefonni almashtirishdan oldin yangi qurilmada kirishni tekshirib ko‘ring.

## Soxta sahifadan saqlaning

Domen aynan **github.com** bo‘lsin. «Loyihangizda xavfsizlik muammosi, shu yerdan kiring» degan xat yoki notanish havoladan kirmang. So‘ramagan tasdiqlash kodi kelsa, parolni darhol almashtiring.

## Savol-javob

### GitHub’ga telefon raqami bilan kirsa bo‘ladimi?

Kirish foydalanuvchi nomi yoki email bilan bo‘ladi; telefon faqat 2FA uchun SMS qabul qilishda ishlatiladi.

### GitHub kirish pullikmi?

Yo‘q, shaxsiy akkaunt uchun bepul reja bor.

### Bir kompyuterda ikki akkaunt bo‘lsa-chi?

Saytda profil menyusidan akkaunt qo‘shish mumkin; adashmaslik uchun ish va shaxsiy akkauntga alohida brauzer profili ochish qulay.

## Shu mavzuda yana

- [GitHub ro‘yxatdan o‘tish: akkaunt ochish qadamlari](/blog/github-royxatdan-otish/)
- [GitHub yuklab olish: Desktop, telefon va ZIP fayl](/blog/github-yuklab-olish/)
- [GitHub Copilot kirish: VS Code, JetBrains, sayt va telefon](/blog/github-copilot-kirish/)
