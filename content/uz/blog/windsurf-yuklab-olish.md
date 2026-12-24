---
title: Windsurf yuklab olish: Windows, Mac va Linux (Devin Desktop)
description: Windsurf yuklab olish: dastur endi Devin Desktop. Rasmiy havola, Windows, Mac va Linux uchun fayl tanlash, o‘rnatish, eskisidan yangilash va soxtalar.
date: 2026-12-25
slug: windsurf-yuklab-olish
type: article
tags: windsurf yuklab olish, Devin Desktop, AI kod muharriri, o‘rnatish
key: windsurf-yuklab-olish
rubric: biznes
cohort: reach
---

Windsurf yuklab olish uchun rasmiy [devin.ai/download](https://devin.ai/download) sahifasini oching: dastur endi **Devin Desktop** deb ataladi, eski windsurf.com/download manzili ham shu yerga olib boradi. Windows, macOS yoki Linux faylini tanlang, o‘rnating va Devin akkaunti bilan kiring. Telefonga bu muharrir yuklanmaydi.

Bu mustaqil qo‘llanma, Cognition yoki Windsurf sahifasi emas; parol yoki karta so‘ramaymiz va fayl tarqatmaymiz.

## Qaysi faylni tanlash kerak

| Kompyuter | Fayl | Talab |
|---|---|---|
| Mac (M1 va keyingi) | Apple Silicon | Apple xavfsizlik yangilanishi beradigan macOS |
| Mac (Intel protsessor) | Intel | shu |
| Windows, oddiy kompyuter | x64 | Windows 10, 64-bit |
| Windows, ARM protsessor | arm64 | Windows 10, 64-bit |
| Linux | deb, rpm yoki arxiv | glibc 2.28 va yuqori |

Mac turini bilmasangiz: chap yuqoridagi olma belgisi → **About This Mac**. «Chip Apple» yozuvi bo‘lsa, Apple Silicon; «Processor Intel» bo‘lsa, Intel. Windows’da **Settings → System → About** ichidagi «System type» qatori x64 yoki ARM ekanini ko‘rsatadi.

## Windows’ga o‘rnatish

1. Brauzerda devin.ai/download manzilini o‘zingiz yozing.
2. Windows bo‘limida **Download for x64** yoki **arm64** tugmasini bosing.
3. Yuklangan faylni ishga tushiring va ko‘rsatmalarga amal qiling.
4. Dasturni oching, mavzuni tanlang.
5. **Log in** yoki ro‘yxatdan o‘tish orqali Devin akkauntiga kiring.

## Mac’ga o‘rnatish

1. O‘sha sahifadan protsessoringizga mos variantni oling.
2. Faylni oching va ilovani **Applications** papkasiga o‘tkazing.
3. Birinchi ochishda tizim so‘rasa, rasmiy saytdan yuklaganingizga ishonch hosil qilib tasdiqlang.
4. Akkauntga kiring.

## Linux’ga o‘rnatish

[Rasmiy o‘rnatish qo‘llanmasida](https://docs.devin.ai/desktop/getting-started) deb va rpm omborlari qo‘shish buyruqlari berilgan. Paket nomi endi `devin-desktop`, lekin ombor manzillarida eski `windsurf` nomi qolgan: bu soxta emas. Omborni qo‘shgach, deb asosida `sudo apt update`, keyin `sudo apt install devin-desktop`, rpm asosida `sudo dnf install -y devin-desktop`. Arxiv (tar) varianti o‘zi yangilanmaydi.

## Eski Windsurf turgan bo‘lsa

Qayta o‘rnatish shart emas: [rasmiy savol-javobga](https://devin.ai/desktop) ko‘ra Devin Desktop oddiy yangilanish bo‘lib keladi, tarif, kengaytmalar va sozlamalar saqlanadi. Yangilanish chiqmasa, yuklash sahifasidan yangi versiyani o‘rnating. Eski versiyalar [relizlar sahifasida](https://docs.devin.ai/desktop/releases) ko‘rsatilgan.

JetBrains (IntelliJ, PyCharm, WebStorm) ishlatsangiz, alohida **Windsurf plaginini** yuklash sahifasidan olasiz. Terminal uchun Devin CLI ham bor, lekin u grafik muharrir emas.

## VS Code yoki Cursor sozlamalarini ko‘chirish

Onboarding paytida sozlama va klavish birikmalarini VS Code yoki Cursor’dan import qilish taklif qilinadi. O‘sha payt o‘tkazib yuborsangiz, keyin buyruqlar palitrasini (Windows va Linux’da Ctrl+Shift+P) ochib, import buyrug‘ini tanlang. Ikki cheklov bor: boshqa AI to‘ldirish kengaytmalari mos emas, ayrim xususiy kengaytmalar ham o‘rnatilmaydi. Shuning uchun ko‘chirgandan keyin o‘zingiz har kuni ishlatadigan 3–4 ta kengaytma joyida ekanini tekshiring.

## Devin Desktop Next: beta versiya

Yuklash sahifasida **Devin Next (Beta)** varianti ham bor: yangi funksiyalar avval unga chiqadi, lekin ular to‘liq silliqlanmagan bo‘lishi mumkin. Ish loyihasi uchun oddiy barqaror versiyani oling. Sinab ko‘rmoqchi bo‘lsangiz, avval muhim fayllarning nusxasini qiling va Next’ni alohida sinov loyihasida ishlating.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Fayl ishga tushmaydi | noto‘g‘ri arxitektura | x64 va arm64 ni tekshiring |
| Eski Mac’da o‘rnatilmaydi | tizim juda eski | macOS’ni yangilang |
| «Account unavailable» | mintaqa yoki akkaunt cheklovi | rasmiy yordamga yozing, VPN bilan aylanib o‘tmang |
| Kengaytma o‘rnatilmaydi | ba’zi AI va xususiy kengaytmalar mos emas | muqobilini tanlang |
| Sozlamalar yo‘q | VS Code import qilinmagan | Ctrl+Shift+P → import buyrug‘i |

Mac’da import buyrug‘i uchun ⌘+⇧+P bosiladi. O‘zbekistondan akkaunt ochilishi bo‘yicha alohida rasmiy tasdiq topmadik.

## O‘chirish

Dasturni yoping, keyin Mac’da ilovani savatga tashlang, Windows’da **Apps** ro‘yxatidan yoki `AppData\Local\Programs\Devin` papkasidan o‘chiring. Nom o‘zgarishidan oldingi o‘rnatishlar `Windsurf` papkasida qolgan bo‘lishi mumkin.

## Soxta fayllarni tanish

- Faqat devin.ai dagi yuklash sahifasi yoki rasmiy ombor. Torrent va «APK» katalogidagi «Windsurf» ni ochmang.
- «Pro crack», «trial reset», «bepul premium» arxivlari qoidani buzadi va zararli bo‘lishi mumkin.
- Tayyor akkaunt sotib olmang: kodingiz begonaga o‘tadi.

## Level Marketing tajribasi: o‘rnatishdan oldin vazifani yozing

Biz Level Marketing’miz: agentligimiz Toshkentda 3 yildan beri ishlaydi, mutaxassislar soni 25 dan oshgan. Dasturchi vositalari bo‘yicha maslahatimiz oddiy: vosita o‘rnatishdan avval bitta aniq vazifani yozib qo‘ying, masalan, saytdagi ariza formasini tuzatish yoki jadvallarni birlashtirish. Vazifa bo‘lmasa, muharrir shunchaki yana bitta dastur bo‘lib qoladi.

Vazifa reklama sahifasiga tegsa, natijani ariza bo‘yicha o‘lchang. Reklama kabinetlarimiz bo‘yicha B2B va ishlab chiqarishda lid-forma arizasi o‘rtacha $1,89 (bu reklama raqami, sotuv emas), ya’ni yo‘qolgan har bir ariza pul turadi. AI bilan tuzatgandan keyin formani o‘zingiz to‘ldirib, ariza CRM yoki chatga kelganini tekshiring. Loyihaning nusxasida ishlang va parol hamda kalitlarni chatga qo‘ymang. Sahifa va reklamani birga ko‘rish uchun [bepul auditga ariza qoldiring](/ariza/).

## O‘rnatgandan keyin birinchi qadamlar

Onboarding paytida «terminal buyrug‘ini o‘rnatish» belgisini qoldirsangiz, loyiha papkasini terminaldan `devin-desktop` buyrug‘i bilan ochasiz. Real loyihaning nusxasida ishlang, keyin o‘zgarishlarni ko‘rib chiqing. Free tarif va kvota haqida [Windsurf bepulmi](/blog/windsurf-bepul/) maqolasida, dasturning o‘zi va xavflari [Windsurf AI nima](/blog/windsurf-ai-biznes-uchun/)da.

## Savol-javob

### Windsurf kompyuterga qanday yuklab olinadi?

devin.ai/download sahifasidan tizimingizga mos faylni tanlaysiz.

### Windsurf Mac uchun bormi?

Ha, Apple Silicon va Intel variantlari bor.

### Codeium Windsurf yuklab olish kerakmi?

Yo‘q, eski nomlar ostidagi fayl izlamang: hozirgi dastur Devin Desktop.

### Windsurf telefonga bormi?

Muharrir kompyuter uchun. Telefon uchun APK taklif qilingan fayllarni o‘rnatmang.

## Shu mavzuda yana

- [Windsurf bepulmi: Free tarif, limitlar va yuklab olish](/blog/windsurf-bepul/)
- [Windsurf AI nima: Devin Desktop, narxi va xavflari (2026)](/blog/windsurf-ai-biznes-uchun/)
- [Cursor yuklab olish: endi u Grok Build, rasmiy havola](/blog/cursor-yuklab-olish/)
