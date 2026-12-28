---
title: GitHub Copilot kirish: VS Code, JetBrains, sayt va telefon
description: GitHub Copilot kirish tartibi: VS Code, Visual Studio va JetBrains’da GitHub akkaunti bilan login, Pro tarifiga nima kiradi va kirmay qolsa nima qilish.
date: 2026-12-24
slug: github-copilot-kirish
type: article
cohort: reach
tags: github copilot kirish, copilot login, vs code, github akkaunt, dasturlash
key: github-copilot-kirish
rubric: biznes
---

GitHub Copilot’ning alohida logini yo‘q: unga oddiy GitHub akkaunti bilan kiriladi. Rasmiy sahifa: [github.com/features/copilot](https://github.com/features/copilot). Eng qisqa yo‘l: VS Code’ni oching, holat qatoridagi Copilot belgisini bosing, **Sign In** ni tanlang va brauzerda tasdiqlang.

Bu mustaqil yo‘riqnoma, GitHub sahifasi emas. Parol va kodlarni bu yerda so‘ramaymiz. Akkauntingiz hali bo‘lmasa, avval [GitHub ro‘yxatdan o‘tish](/blog/github-royxatdan-otish/) ni bajaring.

## VS Code’da GitHub Copilot’ga kirish

[VS Code qo‘llanmasi](https://code.visualstudio.com/docs/setup/copilot) bo‘yicha:

1. VS Code’ni kompyuterda oching. Loyiha papkasiga ishonch so‘ralsa, o‘z loyihangiz bo‘lsagina tasdiqlang: cheklangan rejim Copilot sozlanishiga to‘sqinlik qiladi.
2. Yuqoridagi **Sign In** tugmasini, **Accounts** menyusini yoki pastdagi Copilot belgisini bosing.
3. Kirish usulini tanlang: **GitHub**, **Google**, **Apple** yoki **GHE.com**.
4. Ochilgan brauzer oynasida kirishni yakunlang va VS Code’ga qayting.
5. Holat qatoridagi Copilot belgisi faol ko‘rinayotganini tekshiring.

Akkauntda Copilot tarifi bo‘lmasa, kirishda bepul **Copilot Free** rejasiga ulanasiz.

## JetBrains va Visual Studio’da login

JetBrains (IntelliJ IDEA, PyCharm, WebStorm va boshqalar), [GitHub hujjati](https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-extension) bo‘yicha:

1. Plugins bo‘limidan **GitHub Copilot** plaginini o‘rnating va IDE’ni qayta ishga tushiring.
2. **Tools → GitHub Copilot → Login to GitHub** ni bosing.
3. **Copy and Open** tugmasi qurilma kodini nusxalaydi va brauzerni ochadi.
4. Kodni kiriting, **Continue**, so‘ng **Authorize GitHub Copilot Plugin**.

**Visual Studio**’da Copilot 2022 yilgi versiyaning 17.8 va undan yangilarida mavjud: akkauntga kirmagan bo‘lsangiz, dastur o‘zi so‘raydi.

## Kirgandan keyin ishlayotganini qanday tekshirish mumkin

Loyiha faylini oching va funksiya nomi yoki qisqa izoh yozing: kulrang taklif chiqsa, **Tab** bilan qabul qilinadi. So‘ng chat oynasida kodning bir qismini tanlab, «Bu nima qiladi?» deb so‘rang. Ikkalasi ham javob bersa, kirish muvaffaqiyatli. Limit qancha sarflanganini VS Code holat qatoridagi Copilot oynasidan ko‘rasiz: u oylik ruxsat etilgan hajmning foizini ko‘rsatadi.

## Saytda va telefonda

Brauzerda [github.com](https://github.com) ga kirib, Copilot chatini ochishingiz mumkin. Telefonda **GitHub Mobile** ilovasida ham Copilot Chat bor, ilova manzili [GitHub yuklab olish](/blog/github-yuklab-olish/) sahifasida. Telefonda kod yozish qulay emas, ko‘proq savol berish uchun.

## GitHub Copilot Pro nimalarni o‘z ichiga oladi

| Tarif | Oyiga | Asosiy farq |
|---|---|---|
| Free | $0 | 2 000 ta kod taklifi, cheklangan chat va agent |
| Pro | $10 | cheksiz takliflar, bulutdagi agent, kod ko‘rigi, model tanlash, $15 lik AI kredit |
| Pro+ | $39 | premium modellar, $70 lik kredit |
| Business | o‘rin uchun $19 | kompaniya boshqaruvi va siyosatlar |

Ma’lumot [tariflar sahifasidan](https://github.com/features/copilot/plans), 2026-yil dekabr. 2026-yil aprelida yangi individual obunalar vaqtincha to‘xtatilgan, 17-iyundan [bosqichma-bosqich qayta ochilgan](https://github.blog/changelog/2026-06-17-copilot-individual-plan-sign-ups-are-reopening/). Tugma ko‘rinmasa, keyinroq tekshiring. Bepul imkoniyatlar alohida yozilgan: [GitHub Copilot bepul](/blog/github-copilot-bepul/).

## Level Marketing tajribasi: kirish kimning akkauntida

Toshkentdagi agentligimiz 3 yildan beri ishlaydi va 200 dan ortiq loyiha qilgan. Sayt yoki bot buyurtma qilgan tadbirkorlarga amaliy maslahat: kod saqlanadigan akkaunt va Copilot o‘rni kimning nomida ekanini yozib qo‘ying. Dasturchi shaxsiy akkauntidan ishlasa, u ketganda kirishni qaytarish qiyinlashadi. Kompaniya tashkiloti (organization) oching, o‘rinni undan bering va ish tugagach huquqni olib qo‘ying. Ikki bosqichli himoyani yoqing. O‘z tajribamizdan boshqa bir qoida ham shu yerda ishlaydi: CRM’imizdagi AI yordamchi qo‘ng‘iroqlarni tekshiradi, ammo qaror odamda qoladi. Copilot yozgan kodni ham odam ko‘rib chiqsin. Saytingiz ariza keltirmayotgan bo‘lsa, [bepul audit so‘rang](/ariza/).

## GitHub Copilot’ga kira olmasangiz

| Muammo | Sabab | Yechim |
|---|---|---|
| Copilot taklif bermayapti | Boshqa akkaunt bilan kirilgan | **Accounts** menyusidan chiqib, tarifli akkaunt bilan kiring |
| Kirish oynasi ochilmayapti | Brauzer bloklagan yoki papka cheklangan rejimda | Brauzerni tekshiring, papkaga ishonch bering |
| Kirildi, lekin ishlamaydi | Plagin eskirgan | Plagin va IDE’ni yangilang |
| Ayrim fayllarda taklif yo‘q | Tashkilot faylni istisno qilgan | Administrator bilan tekshiring |
| Hamma joyda ishlamayapti | Xizmatda nosozlik | [githubstatus.com](https://www.githubstatus.com) ni ko‘ring |

Manba: [GitHub nosozlik qo‘llanmasi](https://docs.github.com/en/copilot/how-tos/troubleshoot-copilot/troubleshoot-common-issues). O‘zbekistonda to‘lov o‘tishini rasmiy tasdiqlovchi sahifa topmadik, shuning uchun bepul rejadan boshlang.

## Boshqa akkauntga o‘tish va kompaniya o‘rni

Ko‘p adashish shu yerda: ish akkauntiga o‘rin berilgan, muharrir esa shaxsiy akkauntda qolgan. VS Code’da **Accounts** menyusidan joriy GitHub akkauntidan chiqing, keyin o‘rin berilgan login bilan qayta kiring. Kompaniya GHE.com ishlatsa, kirish oynasida **Continue with GHE.com** ni tanlab, tashkilot manzilini yozing. O‘rinni kompaniya bergan bo‘lsa, shaxsiy karta bilan Pro sotib olishdan oldin administratordan so‘rang.

## Maxfiylik: kirgandan keyin bir sozlamani tekshiring

VS Code hujjatiga ko‘ra, Copilot Free’ga yozilganda ochiq kodga mos takliflar va mahsulotni yaxshilash uchun ma’lumot ishlatish sukut bo‘yicha yoqiladi. Mijoz kodi bilan ishlasangiz, **Copilot Settings** ichida buni ko‘rib chiqing.

## Soxta sayt va akkauntlardan saqlaning

Manzil aynan **github.com** bo‘lishini tekshiring. «Arzon Copilot Pro akkaunti», kalit yoki crack taklif qiluvchilarga parol va kod bermang. Plaginni faqat VS Code, Visual Studio yoki JetBrains’ning rasmiy katalogidan o‘rnating.

## Savol-javob

### GitHub Copilot ro‘yxatdan o‘tish qanday?

GitHub akkaunti oching, so‘ng VS Code orqali kiring: tarifingiz bo‘lmasa, Free rejaga ulanasiz. Karta talab qilinmaydi.

### Google akkaunti bilan kirsa bo‘ladimi?

Ha, VS Code va JetBrains oynalarida Google va Apple orqali davom etish taklif qilinadi.

### GitHub Copilot Pro nimalarni beradi?

Cheksiz kod takliflari, bulutdagi agent, kod ko‘rigi, model tanlash va oyiga $15 lik AI kredit. Narxi $10.

## Shu mavzuda yana

- [GitHub Copilot nima: tariflar, narxi va foydasini hisoblash](/blog/github-copilot-biznes-uchun/)
- [GitHub Copilot bepul: Free, Student va limitlar 2026](/blog/github-copilot-bepul/)
- [GitHub ro‘yxatdan o‘tish: akkaunt ochish qadamlari](/blog/github-royxatdan-otish/)
