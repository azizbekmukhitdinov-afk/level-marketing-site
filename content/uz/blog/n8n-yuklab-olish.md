---
title: n8n yuklab olish: Windows, Mac, Docker va telefon
description: n8n yuklab olish (2026-yil dekabr): desktop ilova yo‘q, 3.0 dan Docker orqali o‘rnatiladi. Buyruqlar, 2.x uchun npm, bulut, shablonlar va soxtalar.
date: 2026-12-24
slug: n8n-yuklab-olish
type: article
tags: n8n yuklab olish, Docker, self-hosted, avtomatlashtirish
key: n8n-yuklab-olish
rubric: biznes
cohort: reach
---

n8n’ni oddiy dastur sifatida yuklab olib bo‘lmaydi: desktop ilova to‘xtatilgan, 3.0 versiyadan boshlab n8n Docker orqali tarqatiladi. Rasmiy manzil — [n8n.io](https://n8n.io/), ko‘rsatmalar — [docs.n8n.io](https://docs.n8n.io/deploy/host-n8n/install-options). Eng tez yo‘l bulutda o‘rnatishsiz boshlash; o‘z kompyuteringizda esa Docker va bitta buyruq kerak.

Bu mustaqil qo‘llanma, n8n sayti emas.

## Qaysi variant kerak

| Vazifa | Variant | Nima kerak |
|---|---|---|
| 10 daqiqada sinab ko‘rish | n8n Cloud | brauzer va email |
| O‘z kompyuterda o‘rganish | Docker | Docker Desktop |
| Jarayonlar kecha-kunduz ishlashi | Docker’li server | administrator biladigan odam |
| Allaqachon npm orqali o‘rnatilgan | 2.x bo‘lib qoladi | Docker’ga o‘tish rejasi |

## Windows va Mac’da Docker orqali o‘rnatish

1. [Docker](https://docs.docker.com/get-docker/)ni rasmiy saytdan o‘rnatib, ishga tushiring.
2. Terminalni oching.
3. Rasmiy [bir qatorli o‘rnatishni](https://docs.n8n.io/deploy/host-n8n/install-options/one-line-setup) bajaring: `curl -fsSL https://get.n8n.io | sh`
4. Yuklanishini kuting va http://localhost:5678 manzilini oching.
5. O‘z kompyuteringizda egasi (owner) akkauntini yarating.

Buyruq `sh` qobig‘i uchun: Mac va Linux’da terminalda ishlaydi. Windows’da [Docker Compose ko‘rsatmasi](https://docs.n8n.io/deploy/host-n8n/install-options/install-using-docker-compose) bo‘yicha borish yoki buyruqni WSL’da bajarish ishonchliroq. Internetdan olingan buyruqni ishga tushirishdan oldin manzil aynan get.n8n.io ekanini tekshiring.

To‘xtatish: `docker compose -f ./n8n/compose.yml down`. Yangilash: `curl -fsSL https://get.n8n.io | sh -s -- --upgrade`. Konteyner nima va Docker Desktop qachon pullik ekani [Docker biznes uchun](/blog/docker-biznes-uchun/) maqolasida.

## npm orqali: faqat 2.x tarmog‘i

`npm install -g n8n` va `npx n8n` oxirgi 2.x versiyasini o‘rnatadi: [n8n 3.0 va yangisi npm’da chiqarilmaydi](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-npm). Node.js kerak (hujjat bo‘yicha 20.19–24.x; joriy paket 24 talab qiladi). Tanishish uchun yaraydi, yangi loyiha uchun emas.

## n8n desktop va telefon

GitHub’dagi n8n Desktop App repozitoriysi [arxivlangan](https://github.com/n8n-io/n8n-desktop-app), oxirgi o‘zgarishlar 2023-yilda. Begona kataloglardan «n8n Desktop» yuklamang.

Rasmiy mobil ilovani topmadik: App Store’dagi nomida «n8n» bor ilovalar boshqa ishlab chiquvchilarniki. Telefondan o‘z bulut yoki server manzilingizni brauzerda oching; sxemalarni katta ekranda tahrirlash qulayroq.

## Bepulmi

Community versiyasi o‘z serveringizda bepul va [Sustainable Use litsenziyasi](https://docs.n8n.io/n8n-community-license/community-license) bo‘yicha ichki biznes vazifalariga yaraydi; uni o‘z xostingingiz sifatida qayta sotib bo‘lmaydi. Bulutda 14 kunlik sinov bor: 1 000 ishga tushirish, tariflar sahifasiga ko‘ra karta talab qilinmaydi; keyin pullik tariflar, Starter yillik to‘lovda oyiga €20. Lidlar bo‘yicha hisob [n8n biznes uchun](/blog/n8n-biznes-uchun/) maqolasida.

## Level Marketing tajribasi: avval lid yo‘li, keyin o‘rnatish

Level Marketing — Toshkentdagi marketing agentligi: 3 yil, 25 dan ortiq mutaxassis va 200 dan ko‘p loyiha. Biror narsa yuklab olishdan oldin uchta raqamni yozing: oyiga nechta ariza keladi, ularga necha daqiqada javob beriladi va nechtasi qo‘ng‘iroqqa yetadi. O‘zimiz 30 daqiqada javob berish qoidasiga amal qilamiz, avtomatlashtirish esa bu qoida menejer xotirasiga bog‘liq bo‘lib qolmasligi uchun kerak.

Ikkinchi maslahat: faqat jadvalda yotgan ariza oson yo‘qoladi. «Lid-forma → CRM → menejerga xabar» degan oddiy birinchi sxema o‘nta chiroyli jarayondan foydaliroq. Ish avtomatizatsiyasini xodim noutbukiga qo‘ymang: noutbuk o‘chsa, ariza yetib bormaydi. Reklama bor, ariza yo‘li tushunarsiz bo‘lsa, [bepul auditga ariza qoldiring](/ariza/).

## Shablonlar va hujjatlar

Shablonlar [rasmiy kutubxonadan](https://n8n.io/workflows/) olinadi — u yerda minglab tayyor jarayon bor. Faylni jarayon menyusidagi **Import JSON** orqali kiritasiz, **Export JSON** orqali chiqarasiz ([ko‘rsatma](https://docs.n8n.io/build/manage-workflows/export-and-import)). 3.0 versiyada havoladan import olib tashlangan. Faylni ulashishdan oldin undan kalitlar va hisob ma’lumotlari nomlarini o‘chiring.

Hujjatlarni docs.n8n.io’da o‘qish qulay: sahifalarning Markdown ko‘rinishi bor (manzilga `.md` qo‘shing). Rasmiy PDF topmadik.

## Muammo va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| Buyruq Docker topilmadi deydi | Docker o‘rnatilmagan yoki yoqilmagan | Docker Desktop’ni oching |
| localhost:5678 ochilmaydi | konteyner yuklanyapti yoki to‘xtagan | kuting, `docker ps` bilan tekshiring |
| npm eski versiya qo‘yadi | 3.x npm’da yo‘q | Docker’ga o‘ting |
| Webhook ishlamaydi | lokal manzil tashqaridan ko‘rinmaydi | domenli server kerak |
| Jarayon tunda ishlamaydi | kompyuter uyquda | serverga yoki bulutga ko‘chiring |

## Soxtalardan ehtiyot bo‘ling

- Faqat n8n.io, docs.n8n.io va n8n’ning rasmiy repozitoriylaridan foydalaning.
- «n8n crack», «umrbod litsenziya», APK va tayyor akkauntlarni sotib olmang.
- Begona shablon mijoz ma’lumotini qayerga yuborayotganini tekshiring.
- O‘z n8n’ingizni parol va HTTPS’siz internetga ochmang.

Keyingi qadam — [AI agent yaratish](/blog/ai-agent-yaratish/) yoki [lid formani CRM’ga ulash](/blog/lid-formani-crmga-ulash/).

## Savol-javob

### Kompyuterga n8n o‘rnatuvchisi bormi?

Windows uchun o‘rnatuvchi yo‘q. Docker o‘rnatilib, n8n uning ichida ishga tushiriladi.

### n8n bepul yuklab olinadimi?

Ha, Community versiyasi o‘z server yoki kompyuteringizda.

### Mac uchun nima yuklab olish kerak?

Docker Desktop, keyin bir qatorli o‘rnatish.

### Telefonda n8n bormi?

Rasmiy ilova topmadik; brauzerda oching.

## Shu mavzuda yana

- [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/)
- [Docker nima: tadbirkor uchun konteyner, litsenziya va n8n](/blog/docker-biznes-uchun/)
- [AI agent yaratish: biznes uchun kodsiz birinchi agent](/blog/ai-agent-yaratish/)
