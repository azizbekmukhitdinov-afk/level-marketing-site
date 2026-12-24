---
title: Claude Code bepul: qachon mumkin va qachon pullik
description: Claude Code bepul emas: Free tarifga kirmaydi. Qachon to‘lamasdan sinash mumkin, o‘rnatish, telefon, GitHub va soxta «bepul» versiyalardan saqlanish.
date: 2026-12-24
slug: claude-code-bepul
type: article
tags: Claude Code, Claude bepul, AI dasturlash, obuna, GitHub
key: claude-code-bepul
rubric: biznes
cohort: reach
---

Claude Code’ning doimiy bepul tarifi yo‘q: [claude.com/pricing](https://claude.com/pricing) da Free tarifga u kirmaydi, eng arzon yo‘l Pro (oyiga 20 dollar, taxminan 241 000 so‘m). Dasturni o‘rnatish bepul, lekin ishlatish uchun pullik obuna yoki Claude Console’da oldindan to‘langan API krediti kerak.

Bu Anthropic sahifasi emas, mustaqil qo‘llanma. Login, kod yoki to‘lov so‘ramaymiz. Ma’lumotlar 2026-yil 24-dekabr holatiga.

## Claude Code bepul yoki pullikmi: aniq javob

| Yo‘l | Pul kerakmi | Izoh |
|---|---|---|
| claude.ai Free tarifi | Claude Code yo‘q | Chat ishlaydi, kod agenti emas |
| Pro / Max / Ultra / Team | Obuna | Claude Code shu tariflarga kiradi |
| API (Claude Console) | Oldindan kredit | Bepul tarif va sinov krediti yo‘q |
| Do‘stdan mehmon taklifi | Sinov davri bepul | Faqat mos hisobdan, keyin avtomatik uzayadi |
| Ochiq manba dasturi | 6 oy bepul | Faqat shartga mos loyiha egalari uchun |

API haqida: [rasmiy narxlar hujjati](https://platform.claude.com/docs/en/about-claude/pricing) bo‘yicha Claude API’da bepul daraja va o‘zi ochiladigan sinov yo‘q, yangi hisoblarga kredit berilmaydi.

## Qanday qilib to‘lamasdan sinash mumkin

1. **Mehmon taklifi (guest pass).** Claude Code’dan foydalanayotgan tanishingiz `/passes` buyrug‘i bilan bir haftalik bepul taklif ulashishi mumkin. Buyruq faqat mos hisobda ko‘rinadi.
2. **Muddatli aksiya.** 2026-yil 21-dekabrdan 2027-yil 3-yanvargacha Max obunachilariga bitta, Ultra’ga ikkita qo‘shimcha taklif berilgan (31 kunlik obuna va boshqa shartlar bilan). Har biri pullik Claude’ga yangi bo‘lgan do‘stga 7 kunlik Pro beradi, keyin u odatdagi Pro narxida yangilanadi. [Aksiya shartlari](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion).
3. **Ochiq manba loyihalari.** [Claude for Open Source](https://claude.com/contact-sales/claude-for-oss) mos ishtirokchilarga 6 oy bepul Claude Ultra beradi: masalan, paketi oyiga 200 000 dan ortiq yuklanadigan yoki oxirgi 12 oyda boshqalarning repozitoriylariga 100 dan ortiq pull request qabul qilingan ishlab chiquvchilar.

Sinov taklifini olsangiz, kalendarga tugash sanasini yozing: bekor qilmasangiz, to‘lov boshlanadi.

## Claude Code bepul yuklab olish va o‘rnatish

Dasturning o‘zi uchun pul olinmaydi. Kompyuterda terminalda rasmiy buyruq: macOS va Linux’da `curl -fsSL https://claude.ai/install.sh | bash`, Windows PowerShell’da `irm https://claude.ai/install.ps1 | iex`. Keyin `claude` deb ishga tushirasiz va brauzerda hisobingizga kirasiz. Barcha tizimlar va xatolar: [Claude Code yuklab olish](/blog/claude-code-yuklab-olish/). GitHub’dagi `anthropics/claude-code` rasmiy repozitoriyi kodni bepul ishlatish huquqini bermaydi: hisobingizsiz va obunasiz ishlamaydi.

## Claude Code telefonda va onlayn bepulmi

Telefonda Claude ilovasining **Code** bo‘limi orqali vazifa berish mumkin, lekin u ham pullik tarifda ko‘rinadi. Brauzerdagi (claude.ai/code) bulut versiyasi uchun ham obuna kerak. Bepul «onlayn Claude Code» deb chiqadigan saytlar Anthropic’ning xizmati emas.

## Level Marketing tajribasi: avval vazifani yozing, keyin to‘lang

Level Marketing — Toshkentdagi marketing agentligi, 25 dan ortiq mutaxassis. Bizning CRM’da AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni eslatadi. Bunday avtomatlashtirishdan olgan saboqimiz oddiy: qoida odamga tushunarli bo‘lmasa, agent ham uni to‘g‘ri bajarmaydi.

Shuning uchun Pro’ga 241 000 so‘m to‘lashdan oldin bitta qog‘ozga yozing: qaysi ish takrorlanadi, necha soat oladi, natijani kim tekshiradi. Shu uchta savolga javob bo‘lmasa, obuna foydasini o‘lchab bo‘lmaydi.

Boshlash uchun xavfsiz vazifa tanlang: reklama kabinetidan yuklangan jadvalni tozalash yoki haftalik hisobotni bir xil ko‘rinishga keltirish. Mijoz bazasi va kalitlarni birinchi sinovga qo‘shmang, fayllarning nusxasini oling va o‘zgarishlarni ko‘rib tasdiqlang. Reklamangiz va ariza oqimingizni bepul tahlil qilishimizni istasangiz, [ariza qoldiring](/ariza/).

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Free hisobda Claude Code ochilmaydi | Tarifga kirmaydi | Pro olish yoki taklif kutish |
| `/passes` chiqmaydi | Hisob mos emas | Tanishingizning hisobida tekshiring |
| API kalit bilan xarajat paydo bo‘ldi | Token bo‘yicha hisoblanadi | `unset ANTHROPIC_API_KEY`, `/status` bilan tekshiring |
| Obuna bor, limit tez tugadi | Chat va Code limiti umumiy | [Claude Code narxi](/blog/claude-code-narxi/) bo‘yicha tarif tanlang |
| Login ishlamaydi | Brauzer oynasi yopilgan yoki boshqa hisob | [Claude Code kirish](/blog/claude-code-kirish/) |

## Pro bir oy: arzishini qanday bilish mumkin

Shartli hisob: hisobotni qo‘lda tayyorlash haftasiga 3 soat oladi, xodimning bir soati 40 000 so‘m. Bir oyda bu taxminan 12 soat, ya’ni 480 000 so‘m. Agar agent bilan shu ish 3 soatga tushsa, 9 soat, ya’ni 360 000 so‘m tejaladi, obuna esa 241 000 so‘m. Tekshirish vaqtini ham qo‘shing: natijani ko‘rmasdan qabul qilish mumkin emas. Bu raqamlarni o‘zingiznikiga almashtiring.

## Soxta «bepul Claude Code»’dan qanday saqlanish

- **«Cracked», «no limits», «lifetime»** degan versiyalarni o‘rnatmang: ichida kalit o‘g‘irlaydigan kod bo‘lishi mumkin.
- Faqat `claude.ai` domenidagi buyruqdan yoki rasmiy hujjatdan ([code.claude.com](https://code.claude.com/docs/en/setup)) o‘rnating.
- Arzon «umumiy akkaunt» yoki sotilayotgan API kalit olmang: hisob yopilishi va ma’lumotingiz boshqaning qo‘liga o‘tishi mumkin.
- Anthropic modellaridan boshqasiga ulaydigan shlyuzlar rasmiy qo‘llab-quvvatlanmaydi ([hujjat](https://code.claude.com/docs/en/gateways)).
- Mamlakatingiz [qo‘llab-quvvatlanadigan ro‘yxatda](https://www.anthropic.com/supported-countries) bo‘lsin: O‘zbekiston bor. Cheklovni VPN bilan aylanib o‘tishni maslahat bermaymiz.

## Claude Code o‘rniga bepul nima qilish mumkin

Kod o‘rganayotgan bo‘lsangiz, avval bepul [Claude](/blog/claude-bepul/) chatida kodni tushuntirishni so‘rang: u fayllarni o‘zi o‘zgartirmaydi, lekin mantiqni o‘rganishga yetadi. Keyin haqiqiy loyiha paydo bo‘lganda bir oylik Pro bilan sinang.

## Savol-javob

### Claude Code bepul butunlay bormi?
Yo‘q. Doimiy bepul variant e’lon qilinmagan.

### Claude Code bepul skachat qilsa bo‘ladimi?
O‘rnatish bepul, ishlatish uchun obuna yoki API krediti kerak.

### GitHub’dan bepul Claude Code olsam bo‘ladimi?
Rasmiy repozitoriy obunasiz ishlash huquqini bermaydi. Noma’lum «bepul» forklardan saqlaning.

### Claude Code telefonda bepulmi?
Yo‘q, Code bo‘limi pullik tarifda ishlaydi.

## Shu mavzuda yana

- [Claude Code narxi: Pro, Max, Team va API so‘mda](/blog/claude-code-narxi/)
- [Claude Code yuklab olish: Windows, Mac va telefon](/blog/claude-code-yuklab-olish/)
- [Claude bepul: Free tarif nima beradi va limitlari qanday](/blog/claude-bepul/)
