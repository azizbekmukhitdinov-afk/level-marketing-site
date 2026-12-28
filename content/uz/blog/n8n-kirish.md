---
title: n8n kirish: bulutga va o‘z serveringizga qanday kiriladi
description: n8n kirish: bulut uchun app.n8n.cloud, self-hosted uchun o‘z manzilingiz. Pochtadagi havola, parolni tiklash, 2FA, muammolar jadvali va soxta saytlar.
date: 2026-12-25
slug: n8n-kirish
type: article
tags: n8n kirish, n8n cloud, self-hosted, avtomatlashtirish
key: n8n-kirish
rubric: biznes
cohort: reach
---

n8n kirish yo‘li n8n qayerda turganiga bog‘liq. Bulutdagisi [app.n8n.cloud](https://app.n8n.cloud) orqali ochiladi: nusxangiz (instance) nomini yozasiz, keyin pochta va parol bilan kirasiz. O‘z serveringizdagisi o‘zingizning manzilda ochiladi, kompyuterda bu odatda http://localhost:5678.

Bu mustaqil qo‘llanma, n8n sahifasi emas. Parol, kod va kalitlarni bizga yubormang.

## Kompyuterdan n8n Cloud’ga kirish

1. app.n8n.cloud manzilini qatorga o‘zingiz yozing.
2. Nusxa nomini kiriting. U muharrir manzilining boshida turadi: `nom.app.n8n.cloud`.
3. Ochilgan sahifada pochta va parolni yozing.
4. Ikki bosqichli himoya yoqilgan bo‘lsa, autentifikator ilovasidagi kodni kiriting.

Nom esdan chiqqan bo‘lsa, kirish sahifasida **Don't know your instance name?**, so‘ng **Sign in to the Cloud console** havolasi bor. Nusxa egasi xatdagi havola bilan ham kira oladi: [app.n8n.cloud/magic-link](https://app.n8n.cloud/magic-link) sahifasini ochib, ega pochtasini yozing va **Send magic link** tugmasini bosing ([n8n ko‘rsatmasi](https://docs.n8n.io/deploy/use-n8n-cloud/use-the-cloud-console)).

Bulut konsoli (tarif, to‘lov, qayta ishga tushirish) faqat egaga ochiq. Boshqa xodimlar nusxa manzilidagi muharrirda ishlaydi, konsolga kirmaydi.

## Telefondan kirish

Xuddi shu manzilni mobil brauzerda oching. Ishga tushirishlarni ko‘rish va jarayonni yoqish mumkin, sxema tuzish esa katta ekranda qulay. Rasmiy ilovani topmadik, shuning uchun do‘konlardagi n8n nomli dasturlarni rasmiy deb hisoblamang.

## O‘z serveringizga (self-hosted) kirish

1. O‘rnatishda belgilangan manzilni oching: server domeni yoki http://localhost:5678.
2. Eng birinchi ishga tushirishda n8n ega akkauntini yaratishni so‘raydi. Parol kamida 8 belgi, ichida raqam va bosh harf bo‘lsin.
3. Keyin shu pochta va parol bilan kirasiz.

Yangi versiyalarda kirish oynasini o‘chirib bo‘lmaydi, mahalliy ishlatishda ham: [hujjatda](https://docs.n8n.io/deploy/host-n8n/configure-n8n/user-management) shunday yozilgan. O‘rnatish tartibi [n8n yuklab olish](/blog/n8n-yuklab-olish/) maqolasida.

## n8n Cloud’da ro‘yxatdan o‘tish

Yangi bulut akkaunti [n8n.io](https://n8n.io/) orqali ochiladi. Sinov muddati 14 kun: Pro tarifi funksiyalari va 1 000 ta ishga tushirish chegarasi bilan ([sinov shartlari](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial)). Keyin nima bepul qolishi [n8n bepul](/blog/n8n-bepul/) maqolasida yozilgan.

## Level Marketing tajribasi: kirishning egasi bo‘lsin

Level Marketing Toshkentdagi marketing agentligi: 3 yoshdamiz, 200 dan ortiq loyiha qilganmiz. Reklamadan keladigan arizalar n8n orqali o‘tsa, unga kirish dasturchining emas, rahbarning masalasi. Biz lidga 30 daqiqa ichida javob berish qoidasiga amal qilamiz, bunday tezlikda uzilgan zanjirni mijoz sizdan oldin sezadi.

Uch narsani yozib qo‘yishni maslahat beramiz: ega akkaunti kimning pochtasida, tiklash kodlari qayerda va o‘sha odam ta’tilda bo‘lsa, nosozlikda kim kiradi. Ega pochtasi pudratchining shaxsiy qutisi emas, kompaniyaning ish pochtasi bo‘lsin. Ariza yo‘lini qanday qurish [lidlarga AI bilan javob berish](/blog/lidlarga-ai-bilan-javob-berish/) maqolasida ko‘rsatilgan. Arizalar menejerga yetib borayotganiga ishonchingiz bo‘lmasa, [bepul auditga yoziling](/ariza/).

## Parol esdan chiqsa

**Bulut.** Nusxangiz kirish sahifasidagi tiklash havolasini bosing va pochtani, «Spam» papkasini ham tekshiring. Ega yuqorida aytilgan xatdagi havola bilan konsolga kira oladi.

**Pochta (SMTP) sozlangan o‘z serveringiz.** Xuddi shu tiklash havolasidan foydalaning.

**SMTP’siz server.** Xat kelmaydi. Administrator [CLI hujjatidagi](https://docs.n8n.io/deploy/host-n8n/configure-n8n/use-the-command-line) buyruqni bajarishi mumkin:

```
n8n user-management:reset
```

Docker’da buyruq konteyner ichida ishlaydi: `docker exec -u node -it konteyner_nomi n8n user-management:reset`. Ehtiyot bo‘ling: u egadan boshqa barcha foydalanuvchilarni o‘chiradi, eganing pochtasi, ismi va parolini tozalaydi. Jarayonlar va kalitlar saqlanib qoladi, buyruqdan keyin n8n’ni qayta ishga tushirib, egani qayta yarating. Avval zaxira nusxa oling.

Faqat 2FA kodli telefon yo‘qolgan va tiklash kodlari bo‘lmasa, o‘z serveringiz administratori `n8n mfa:disable --email=manzil` buyrug‘ini bajarishi mumkin.

## Muammo, sabab, yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Nusxa nomini bilmaysiz | manzil saqlanmagan | n8n’dan kelgan xatni toping yoki konsolga kirishdan foydalaning |
| Parol mos kelmaydi | boshqa pochta yoki klaviatura tili | parolni tiklang |
| Bulutdagi nusxa ochilmaydi | nosozlik yoki nusxa qotib qolgan | [status.n8n.cloud](https://status.n8n.cloud/) ni tekshiring, ega konsoldan qayta ishga tushiradi |
| localhost:5678 ochilmaydi | n8n yoki Docker ishlamayapti | konteynerni yoqib, portni tekshiring |
| Hamkasb konsolni ko‘rmayapti | u ega emas | unga muharrirga taklifnoma kerak |
| Users bo‘limi yo‘q | tarif yoki huquq | rolni tekshiring: taklifni ega va administrator yuboradi |

Xodim qo‘shish uchun ega **Instance settings**, keyin **Users** va **Invite** bo‘limlarini ochadi. Hammaga bitta umumiy parol bermang: kim nimani o‘zgartirganini bilmay qolasiz.

## Soxta saytni qanday tanish mumkin

- Haqiqiy manzillar: n8n.io, docs.n8n.io, app.n8n.cloud va `nom.app.n8n.cloud` ko‘rinishidagi nusxalar. `app-n8n-cloud.com` kabi manzil begona.
- Qo‘llab-quvvatlash xizmati parol, 2FA kodi yoki ulangan xizmatlar tokenini so‘ramasligi kerak.
- «Buzilgan n8n», «umrbod Pro» va sotiladigan tayyor akkauntlar xavfli: ular bilan xizmatlaringiz kalitini ham berib qo‘yasiz.

## Savol-javob

### Bulut uchun n8n kirish sahifasi qayerda?

app.n8n.cloud’da. U yerga nusxa nomi yoziladi, keyin o‘z kirish sahifangiz ochiladi.

### n8n cloud’da qanday ro‘yxatdan o‘tiladi?

n8n.io orqali: akkaunt yaratasiz va 14 kunlik sinov olasiz.

### O‘z serverida ro‘yxatdan o‘tish kerakmi?

Ha, birinchi ishga tushirishda ega yaratiladi. Bu nusxangizning mahalliy akkaunti, bulut akkaunti emas.

## Keyingi qadam

Kirgach, [n8n qanday ishlatiladi](/blog/n8n-qanday-ishlatiladi/) maqolasi bo‘yicha birinchi jarayonni tuzing, so‘ng **Personal settings** bo‘limida ikki bosqichli himoyani yoqib, tiklash kodlarini saqlang ([tartibi](https://docs.n8n.io/administer/manage-users-and-access/verify-user-identity/require-two-factor-auth)). Sotuvda aynan nimani avtomatlashtirishni aniqlash kerak bo‘lsa, [bepul auditga keling](/ariza/).

## Shu mavzuda yana

- [n8n qanday ishlatiladi: birinchi workflow qadamma-qadam](/blog/n8n-qanday-ishlatiladi/)
- [n8n bepul: nimasi tekin, qachon pul to‘lanadi](/blog/n8n-bepul/)
- [n8n yuklab olish: Windows, Mac, Docker va telefon](/blog/n8n-yuklab-olish/)
