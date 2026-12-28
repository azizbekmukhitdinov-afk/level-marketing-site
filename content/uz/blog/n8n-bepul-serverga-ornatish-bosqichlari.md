---
title: n8n bepul serverga o‘rnatish bosqichlari: Docker bilan
description: n8n bepul serverga o‘rnatish bosqichlari: Oracle Always Free serveri, domen, Docker Compose, HTTPS, zaxira nusxa va yangilash. Buyruqlar va cheklovlar.
date: 2026-12-27
slug: n8n-bepul-serverga-ornatish-bosqichlari
type: article
tags: n8n, server, Docker, avtomatlashtirish
key: n8n-bepul-serverga-ornatish-bosqichlari
rubric: biznes
cohort: biz3
---

n8n bepul serverga o‘rnatish uchun bulut provayderining bepul virtual serverini (masalan, Oracle Cloud Always Free) ochasiz, domen yozuvini server IP’siga yo‘naltirasiz, Docker o‘rnatasiz va n8n’ni Traefik bilan Docker Compose orqali ishga tushirasiz. Dastur bepul, lekin domen, vaqt va mas’uliyat sizda qoladi.

## Bepul server nimani anglatadi

Bepul degani cheklangan resurs va kafolatsiz xizmat degani. Oracle’ning [rasmiy hujjatiga](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) ko‘ra, 2026-yil dekabr holatiga Always Free doirasida Arm (Ampere A1) uchun jami 2 OCPU va 12 GB xotira hamda 2 tagacha kichik AMD mashina (1 GB dan) beriladi.

- Server uy mintaqangizda ochiladi, joy bo‘lmasa «out of host capacity» xatosi chiqishi mumkin.
- 7 kun davomida protsessor, tarmoq (A1 da xotira ham) 20 foizdan kam ishlatilsa, server qaytarib olinishi mumkin.
- [Oracle hujjatiga](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm) ko‘ra ro‘yxatdan o‘tish uchun odatda mobil telefon va bank kartasi kerak; pullik tarifga o‘tmaguningizcha kartadan pul yechilmaydi. Kartangiz qabul qilinishini ro‘yxatdan o‘tishda tekshiring.

n8n’ning kichik oqimlari serverni deyarli band qilmaydi, shuning uchun qaytarib olish xavfini hisobga oling va zaxira nusxasiz ishonmang. Muqobil — arzon pullik server, masalan [Hetzner](/blog/hetzner-biznes-uchun/).

## Kerakli narsalar

| Narsa | Nima uchun | Xarajat |
|---|---|---|
| Linux server (Ubuntu) | n8n ishlaydi | bepul yoki pullik |
| Domen yoki subdomen | HTTPS va webhook | odatda pullik |
| Docker va Compose | o‘rnatish | bepul |
| Email | TLS sertifikati uchun | bepul |
| Zaxira joyi | tiklash | hajmga qarab |

[n8n hujjati](https://docs.n8n.io/deploy/host-n8n/install-options/use-a-cloud-provider/use-docker-compose) o‘z serverida ishlatishni tajribali foydalanuvchilarga tavsiya qiladi. Server bilan ishlamagan bo‘lsangiz, [n8n bepulmi](/blog/n8n-bepul/) maqolasidagi bulut variantini ham ko‘ring. Docker tushunchasi haqida [Docker nima](/blog/docker-biznes-uchun/).

## O‘rnatish bosqichlari

Quyidagi tartib n8n’ning Docker Compose qo‘llanmasiga mos keladi.

1. Serverni ochib, SSH kaliti bilan kiring. Parol bilan kirishni o‘chiring.
2. Bulut panelida va server faervolida faqat 22, 80 va 443 portlarni oching.
3. Docker Engine va Compose’ni o‘rnating, so‘ng `docker --version` va `docker compose version` bilan tekshiring.
4. Domen boshqaruvida `n8n` nomli A yozuv yarating va server IP’sini ko‘rsating.
5. Papka oching: `mkdir n8n-compose`, ichida `mkdir local-files`.
6. `.env` faylini yozing: `DOMAIN_NAME`, `SUBDOMAIN`, `GENERIC_TIMEZONE=Asia/Tashkent`, `SSL_EMAIL`.
7. `compose.yaml` faylini rasmiy qo‘llanmadan ko‘chiring: unda `traefik` va `n8n` xizmatlari bor.
8. `sudo docker compose up -d` buyrug‘ini bering.
9. Brauzerda `https://n8n.sizningdomen.uz` ni ochib, egasi hisobini darhol yarating.

n8n porti 5678 faqat serverning o‘ziga (127.0.0.1) ochiladi, tashqaridan kirish Traefik orqali HTTPS bilan bo‘ladi. Compose faylini o‘zingiz qayta yozmang: eskirgan namuna nosozlik keltiradi.

## Ishlamasa nimani tekshirish

Ko‘p muammo DNS va portlarda bo‘ladi. A yozuvi to‘g‘ri IP’ga qaraganini, 80 va 443 bulut panelida ham, server ichida ham ochiqligini tekshiring. Sertifikat chiqmasa, `sudo docker compose logs traefik` jurnalini o‘qing. Webhook manzili noto‘g‘ri chiqsa, compose’dagi `N8N_WEBHOOK_URL` qiymatini (eski versiyalarda `WEBHOOK_URL`) tekshiring.

## O‘rnatishdan oldin qaror qilinadigan savollar

Serverni ochishdan oldin uch narsani hal qiling. Birinchisi — bu n8n nima uchun kerak: o‘rganishmi yoki har kuni ishlaydigan jarayonmi. O‘rganish uchun bepul mashina yetadi, ish jarayoni uchun esa to‘xtab qolish narxini hisoblang. Ikkinchisi — qaysi ma’lumot o‘tadi: mijoz telefoni bo‘lsa, kirish huquqi va zaxirani oldindan o‘ylang. Uchinchisi — kim qaraydi: server o‘zini o‘zi yangilamaydi, oyiga kamida bir necha soat vaqt ajratiladi.

Shartli hisob: bulut obunasi o‘rniga o‘z serveringizni tanlasangiz, tejalgan pulni sarflangan soatlar narxi bilan solishtiring. Soatingiz qimmat bo‘lsa, tayyor bulut arzonroq chiqishi mumkin.

## O‘rnatilgandan keyingi birinchi kun

Egasi hisobini yaratgach, sinov workflow yig‘ing: jadval bo‘yicha ishga tushib, o‘zingizga Telegram xabar yuborsin. Server qayta yuklangandan keyin u o‘zi tiklanishini tekshiring. Keyin xato bo‘lganda xabar beradigan alohida error workflow sozlang, shunda muammoni mijozdan emas, o‘zingiz birinchi bilasiz.

## Level Marketing tajribasi: server emas, jarayon muhim

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassisimiz bor, Meta kabinetlarida $700 000 dan ortiq reklama byudjetini boshqarganmiz.

Lid bilan bog‘liq avtomatlashtirishda eng qimmat xato — bildirishnoma jimgina to‘xtab qolishi. Bizning me’yorimizda lidga 30 daqiqada javob beriladi; bepul server o‘chib qolsa, buni hech kim bajara olmaydi. Shuning uchun maslahat: reklamadan keladigan arizalar oqimini sinovdan o‘tmagan serverga ulab qo‘ymang, ikkinchi nusxa kanal (masalan, Meta’ning o‘zidan lidlarni ko‘rib turish) qoldiring.

Reklama kabinetlarimiz bo‘yicha o‘rtacha ta’limda lid $1,59: yo‘qolgan o‘nta lid server ijarasidan qimmatroq tushishi mumkin. Lid yo‘lingizni tekshirib olish uchun [bepul auditga yoziling](/ariza/).

Yana bir amaliy maslahat: serverga kim kirishi, kim to‘lashi va kim yangilashi yozib qo‘yilsin. Bitta odam ketganda oqim to‘xtab qolmasin.

## Zaxira nusxa va yangilash

n8n ma’lumoti va shifrlash kaliti `n8n_data` hajmida turadi. Kalit yo‘qolsa, saqlangan credential’larni ocha olmaysiz, shuning uchun hajmni muntazam zaxiralang va nusxani boshqa joyda saqlang. Tiklashni bir marta sinab ko‘ring.

Yangilashdan oldin relizlar ro‘yxatini o‘qing, nusxa oling, so‘ng rasmiy yo‘riqnomadagi tartibda yangi image’ni tortib, qayta ishga tushiring. Haftada bir marta xato bilan tugagan ishga tushirishlarni ko‘ring.

## Xavfsizlik qoidalari

- Egasi hisobida kuchli parol va ikki bosqichli tasdiq.
- SSH faqat kalit bilan.
- Operatsion tizim yangilanishlarini o‘rnatib turing.
- Workflow’ga faqat kerakli ruxsatli kalitlar ulang.
- Tanimagan odamdan olingan workflow’ni o‘qimasdan import qilmang.

Avtomatlashtirishga berib bo‘lmaydigan ruxsatlar haqida [AI agent ruxsatlari](/blog/ai-agentga-qaysi-ruxsatlarni-bermaslik-kerak/) maqolasi bor.

## Savol-javob

### Domen bo‘lmasa bo‘ladimi?

Sinov uchun lokal o‘rnatish mumkin, lekin webhook va Telegram uchun ochiq HTTPS manzil kerak.

### Bepul server yetadimi?

Kichik oqimlar uchun resurs yetishi mumkin, ammo kafolat yo‘q va server qaytarib olinishi mumkin.

### Kompyuterga o‘rnatish bilan farqi nima?

Server kecha-kunduz ishlaydi. Kompyuter uchun [n8n yuklab olish](/blog/n8n-yuklab-olish/) maqolasi.

### O‘rnatishdan keyin Telegram bot qanday ulanadi?

[n8n orqali Telegram bot qurish](/blog/n8n-yordamida-telegram-bot-qurish/) maqolasida bosqichlar bor.

## Xulosa

Bepul server o‘rganish va kichik ichki vazifalar uchun yaxshi boshlanish. Sotuvga bog‘liq oqimlar uchun zaxira, nazorat va barqaror server rejalashtiring. Arizalar qayerda yo‘qolayotganini bilish uchun bepul auditdan boshlang.

## Shu mavzuda yana

- [n8n yuklab olish: Windows, Mac, Docker va telefon](/blog/n8n-yuklab-olish/)
- [n8n bepul: nimasi tekin, qachon pul to‘lanadi](/blog/n8n-bepul/)
- [Docker nima: tadbirkor uchun konteyner, litsenziya va n8n](/blog/docker-biznes-uchun/)
