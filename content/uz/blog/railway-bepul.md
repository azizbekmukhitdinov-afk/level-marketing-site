---
title: Railway bepul tarifi: $5 kredit, limitlar va sinov
description: Railway bepul tarifi: oyiga $5 resurs, 30 kunlik sinov, kartasiz boshlash, uxlab qoladigan servislar, ro‘yxatsiz bepul VM va kichik bot uchun hisob.
date: 2026-12-24
slug: railway-bepul
type: article
tags: Railway bepul, free tier, bepul xosting, deploy, bot joylash
key: railway-bepul
rubric: biznes
cohort: reach
---

Railway’da bepul boshlash uchun [railway.com](https://railway.com/) saytida ro‘yxatdan o‘ting: karta so‘ralmaydi, yangi akkauntga 30 kunlik sinov va bir martalik $5 beriladi, keyin **Free** reja har oy $5 lik resurs bilan davom etadi. Bo‘sh turgan servislar uxlab qoladi.

Bu mustaqil qo‘llanma, Railway sahifasi emas. Raqamlar [rasmiy hujjat](https://docs.railway.com/pricing/free-plan) bo‘yicha 2026-yil dekabr holatiga. Poyezd chiptasi izlayotgan bo‘lsangiz, sizga [railway.uz](https://railway.uz/) kerak.

## Bepul boshlash qadamlari

1. railway.com saytiga kiring va akkaunt oching. GitHub akkauntini ulash tekshiruvdan o‘tishga yordam beradi.
2. Yangi loyiha yarating: GitHub repozitoriysidan, tayyor shablondan yoki ma’lumotlar bazasidan.
3. Deploy tugashini kutib, servisga `*.up.railway.app` manzilini yoqing.
4. Usage bo‘limida sarfni kuzatib boring.

Telefonda ilova orqali holatni ko‘rish mumkin, o‘rnatish yo‘li [Railway yuklab olish](/blog/railway-yuklab-olish/) sahifasida. Loyihani sozlash kompyuterda qulayroq.

## Free rejaning limitlari

| Nima | Bepul chegara |
|---|---|
| Oylik resurs | $5 (yig‘ilib qolmaydi) |
| Loyiha va servis | 1 loyiha, 3 tagacha servis |
| Bitta servis | 1 vCPU va 0,5 GB xotiragacha |
| Disk va fayl ombori | 1 volume (0,5 GB), 1 bucket (10 GB) |
| Baza | Postgres, Redis, MySQL, MongoDB (bitta tugunli) |
| Statik saytlar | bepul, uxlamaydi, trafik cheklanmagan |

$5 tugasa, servislar keyingi oy davri boshlanguncha to‘xtaydi; disk va fayllar saqlanib qoladi.

## Sinov davri va Free rejaning farqi

| | Sinov (yangi akkaunt) | Free |
|---|---|---|
| Kredit | bir marta $5, 30 kun | har oy $5 |
| Karta | kerak emas | kerak emas |
| Servis uxlaydimi | yo‘q | ha |
| Cron va mintaqa tanlash | bor | yo‘q |

Sinov 30 kun o‘tganda yoki $5 tugaganda yakunlanadi. Shundan keyin Free rejaga o‘tib, servislarni qayta deploy qilasiz. Akkaunt tasdiqlanmasa, sinov cheklangan bo‘ladi va tashqi tarmoqqa chiqish yopiladi: bot Telegram API’ga ulana olmasa, sababi shu bo‘lishi mumkin.

## Servis uxlashi nimani anglatadi

Free rejada konteyner tashqariga 5–10 daqiqa trafik yubormasa, uxlaydi va keyingi so‘rovda uyg‘onadi. Kam ochiladigan sahifa uchun bu muammo emas, faqat birinchi javob sekinroq bo‘ladi. Doimiy so‘rov yuboradigan bot esa uyg‘oq qoladi va kreditni tun-kun sarflaydi. Kafolatli uzluksiz ishlash kerak bo‘lsa, Hobby rejasi oyiga $5 (ichida $5 lik resurs bor).

## $5 qanchaga yetadi

Rasmiy tariflar: xotira 1 GB uchun oyiga $10, 1 vCPU $20, chiquvchi trafik $0,05 / GB. $5 taxminan bir oy davomida 0,5 GB xotirani **yoki** 0,25 vCPU’ni **yoki** 100 GB trafikni qoplaydi. Uchalasi birga sarflanadi.

Shartli misol: kichik bot o‘rtacha 0,2 GB xotira va 0,05 vCPU ishlatsa, oyiga 0,2 × 10 + 0,05 × 20 = $3, ya’ni bepul chegaraga sig‘adi. Xotira 0,4 GB ga chiqsa, $4 + $1 = $5 va zaxira qolmaydi. Haqiqiy sarfni bir necha kunlik statistikadan oling.

## Ro‘yxatsiz bepul VM

Rasmiy hujjatda akkauntsiz sinash ham bor: terminalda `ssh railway.new` buyrug‘i 2 vCPU va 2 GB xotirali vaqtinchalik Linux mashinasi beradi. Uni 24 soat ichida akkauntga biriktirmasangiz, fayllari bilan o‘chadi. Talab yuqori paytda vaqtincha yopiq bo‘lishi mumkin. Unga mijoz ma’lumoti va parol qo‘ymang.

## Bepul limitni tejab deploy qilish

- Bitta loyihada faqat kerakli servisni qoldiring: test nusxalari ham kredit yeydi.
- Landing yoki portfolio bo‘lsa, statik sayt sifatida joylang: u $5 hisobidan yechilmaydi.
- Botni doimiy so‘rov (polling) o‘rniga webhook bilan yozing, shunda xabar yo‘q paytda uxlash imkoni bo‘ladi.
- Token va kalitlarni kodga emas, servisning **Variables** bo‘limiga kiriting.
- Birinchi haftada Usage sahifasini har kuni oching va oylik sarfni 4 ga ko‘paytirib chamalang.

Webhook ishlatilganda uyg‘onish birinchi javobni biroz kechiktirishi mumkin, shuning uchun mijoz kutib turadigan jarayonni sinab ko‘ring.

## Level Marketing tajribasi: bepul server va reklama arizasi

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 30 dan ortiq brend bizga ishongan. Ariza qabul qiladigan botni bepul serverda sinab ko‘rish yaxshi, lekin pullik reklama unga yo‘naltirilgan bo‘lsa, hisob boshqacha bo‘ladi.

Maslahatimiz: kredit tugab servis to‘xtasa, reklama puli ketaveradi, ariza esa kelmaydi. Shuning uchun reklamani yoqishdan oldin doim ishlaydigan rejaga o‘ting yoki arizalarni Meta lid-formasiga yig‘ing. Har kuni bitta sinov arizasi yuborib, u menejerga yetib borishini tekshiring: maqsad mijozga 30 daqiqa ichida javob berish bo‘lsa, yo‘lda yo‘qolgan ariza hammasini buzadi. Ariza yo‘lingizni birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

## Muammo, sabab va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| Servis to‘xtadi | oylik yoki sinov krediti tugadi | Usage’ni ko‘ring, rejani tanlang |
| Birinchi ochilish sekin | servis uxlagan | Free uchun odatiy holat |
| Bot tashqi API’ga ulanmaydi | cheklangan sinov | GitHub orqali tekshiruvdan o‘ting |
| 4-servis qo‘shilmaydi | Free limiti | keraksizini o‘chiring yoki Hobby |
| Deploy xato beradi | kod yoki sozlama | build va deploy loglarini o‘qing |

Kredit sotadigan botlar va tayyor akkauntlar taklifiga aldanmang, token va parolni hech kimga bermang. Boshqa variantlar: statik landing uchun [Netlify](/blog/netlify-biznes-uchun/).

## Savol-javob

### Railway butunlay bepulmi?

$5 lik oylik chegarada ha. Undan ortig‘i pullik rejada.

### Railway’ga karta kerakmi?

Sinov va Free reja uchun yo‘q.

### Bepul rejada ma’lumotlar bazasi ishlaydimi?

Ha, bitta tugunli baza, 0,5 GB diskkacha; bo‘sh tursa uxlaydi.

### Kredit keyingi oyga o‘tadimi?

Yo‘q, har davrda yangilanadi.

## Shu mavzuda yana

- [Railway yuklab olish: telefon ilovasi va CLI o‘rnatish](/blog/railway-yuklab-olish/)
- [Netlify nima: AI landingni 10 daqiqada onlayn qilish](/blog/netlify-biznes-uchun/)
- [Domen nima, hosting nima: farqi, .uz olish va yillik xarajat](/blog/domen-va-hosting-nima/)
