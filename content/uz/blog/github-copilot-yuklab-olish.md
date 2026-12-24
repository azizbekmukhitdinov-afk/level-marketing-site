---
title: GitHub Copilot yuklab olish: VS Code, kompyuter va telefon
description: GitHub Copilot yuklab olish: VS Code, JetBrains va boshqa muharrirlar, kompyuter ilovasi, terminal va telefondagi GitHub Mobile uchun rasmiy yo‘llar, muammolar jadvali.
date: 2026-12-24
slug: github-copilot-yuklab-olish
type: article
tags: GitHub Copilot, VS Code, yuklab olish, dasturlash
key: github-copilot-yuklab-olish
rubric: biznes
cohort: reach
---

GitHub Copilot’ni rasmiy [github.com/features/copilot](https://github.com/features/copilot) sahifasidan boshlang. VS Code’da alohida fayl kerak emas: muharrirni oching, **Sign In** tugmasi orqali GitHub akkauntingiz bilan kiring. Telefonda Copilot GitHub Mobile ilovasi ichida ishlaydi (Android va iPhone).

Biz GitHub emasmiz: bu mustaqil qo‘llanma. Parol va kodlarni faqat GitHub’ning o‘z sahifasida kiriting.

## Qaysi variant sizga kerak

| Qayerda ishlaysiz | Nima o‘rnatiladi |
|---|---|
| VS Code | muharrirning o‘zi, keyin kirish |
| Visual Studio | muharrir ichida mavjud, kirish yetarli |
| IntelliJ, PyCharm, PhpStorm | Plugins bo‘limidagi GitHub Copilot plagini |
| Xcode yoki Eclipse | GitHub’ning tegishli kengaytmasi |
| Alohida ilova | GitHub Copilot app (Windows, macOS, Linux) |
| Terminal | Copilot CLI |
| Telefon | GitHub Mobile |

## VS Code’da o‘rnatish

1. [code.visualstudio.com](https://code.visualstudio.com/download) dan VS Code’ni yuklab oling va o‘rnating.
2. Dasturni oching, yuqoridagi **Sign In** tugmasini yoki pastdagi holat qatoridagi Copilot belgisini bosing.
3. Kirish usulini tanlang (GitHub, Google yoki Apple) va brauzerda tasdiqlang.
4. Loyiha papkasi haqida so‘ralsa, o‘zingizniki va ishonchli bo‘lsagina ruxsat bering.
5. Holat qatoridagi Copilot belgisi faol bo‘lganini tekshiring.

Obunangiz bo‘lmasa, kirish paytida bepul Copilot Free rejasiga yozilishingiz mumkin ([VS Code qo‘llanmasi](https://code.visualstudio.com/docs/setup/copilot)). Muharrirning o‘zi haqida: [VS Code nima: bepul muharrir, vscode.dev va Copilot narxi](/blog/vs-code-biznes-uchun/).

### Birinchi 5 daqiqada tekshiring

Kichik sinov fayli oching va izohda nima kerakligini yozing, masalan “narxga 12 foiz qo‘shadigan funksiya”. Kulrang taklif chiqsa, **Tab** bilan qabul qiling. Keyin chatni ochib, shu kodni tushuntirib berishni so‘rang: savolni o‘zbekcha yoki ruscha yozib ko‘ring. Taklifni ko‘r-ko‘rona qabul qilmang: hisob-kitobni o‘zingiz bir misolda tekshiring.

## JetBrains, Xcode, Eclipse

JetBrains muharririda **Settings → Plugins → Marketplace** ni oching, “GitHub Copilot” deb qidiring, o‘rnating va qayta ishga tushiring. Xcode va Eclipse uchun havolalar [GitHub’ning o‘rnatish sahifasida](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/set-up-copilot/install-copilot-extension).

## Kompyuter ilovasi va terminal

GitHub Copilot app — agentlar bilan ishlash uchun alohida ish stoli dasturi, barcha Copilot rejalarida mavjud va Windows, macOS, Linux’ni qo‘llaydi ([rasmiy tavsif](https://docs.github.com/en/copilot/concepts/agents/github-copilot-app)). Yuklash tugmasi Copilot sahifasida.

Terminal uchun Copilot CLI: Windows’da `winget install GitHub.Copilot`, macOS va Linux’da `brew install --cask copilot-cli`, yoki Node.js 22 va undan yuqorida `npm install -g @github/copilot` ([o‘rnatish sahifasi](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli)).

## Telefonga: GitHub Mobile

1. Android’da [Google Play](https://play.google.com/store/apps/details?id=com.github.android), iPhone’da [App Store](https://apps.apple.com/app/github/id1477376905) sahifasini oching. Ishlab chiqaruvchi GitHub ekanini tekshiring.
2. Ilovani o‘rnating va GitHub akkauntingizga kiring.
3. Pastki o‘ng burchakdagi Copilot belgisini bosing va **Ask Copilot** maydoniga savol yozing. Belgi hamma sahifada ko‘rinmaydi, boshqa bo‘limga o‘tib ko‘ring.

Telefonda savol berish va kodni tushuntirib olish qulay, lekin to‘liq dasturlash muharriri emas. Kompaniya akkauntida chat administrator siyosatiga bog‘liq ([GitHub Mobile’da Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/chat-with-copilot/chat-in-mobile)). “GitHub Copilot telefon raqami” deb qidirsangiz: biz qo‘llab-quvvatlash telefonini rasmiy sahifalarda topmadik, murojaat [support.github.com](https://support.github.com) orqali.

## Bepulmi?

2026-yil dekabr holatiga Copilot Free’da oyiga 2 000 ta kod to‘ldirish bor, karta so‘ralmaydi; chat va agent imkoniyati cheklangan ([tariflar](https://github.com/features/copilot/plans)). Batafsil: [GitHub Copilot bepul: Free, Student va limitlar](/blog/github-copilot-bepul/). O‘zbekiston uchun alohida tasdiq topmadik, shuning uchun to‘lashdan oldin bepul rejani sinang.

## Level Marketing tajribasi: o‘rnatishdan oldin egalikni hal qiling

Level Marketing — Toshkentdagi marketing agentligi, jamoada 25 dan ortiq mutaxassis. O‘zimizning CRM’imizda qo‘ng‘iroqlar sifatini tekshiradigan AI yordamchi ishlaydi, ya’ni AI vositasi ish jarayoniga ulansa foyda beradi.

Saytni yoki botni tashqi dasturchi yozayotgan bo‘lsa ham bu savollar o‘rinli. Kompaniya egasiga umumiy qoida: dasturchi Copilot’ni shaxsiy akkauntga ulab, ish kodini unga yuborishidan oldin uchta savolga javob oling — akkaunt kimniki, obunani kim to‘laydi, kodning qaysi qismini tashqariga yuborish mumkin. Xodim ketganda kirish huquqini yopish kerak. Reklama va sayt ishlaringizda AI’ni qayerda qo‘llashni birga ko‘rib chiqmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/). Sinash tartibi oddiy: bitta dasturchi bepul rejada maxfiy bo‘lmagan vazifada bir hafta ishlaydi, keyin sarflangan vaqt oldingi usul bilan solishtiriladi va faqat shundan so‘ng pullik reja muhokama qilinadi.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Copilot belgisi chiqmayapti | eski VS Code yoki kirilmagan | VS Code’ni yangilang va qayta kiring |
| Sozlash bloklangan | papka Restricted Mode’da | o‘z loyihangizga Trust bering |
| Takliflar to‘xtadi | oylik limit tugagan | holat oynasida sarfni ko‘ring |
| Ilovada chat yo‘q | tashkilot siyosati o‘chirgan | administratordan so‘rang |
| npm o‘rnatmayapti | Node.js eski | 22 yoki yangiroq versiya o‘rnating |

## Soxta yuklab olishdan ehtiyot bo‘ling

“GitHub Copilot APK”, “crack” yoki “bepul Pro” degan fayl va botlarni o‘rnatmang. Rasmiy manbalar: github.com, code.visualstudio.com, Google Play, App Store va muharrirning rasmiy marketi. Kengaytmada nashriyot GitHub bo‘lishi kerak. Akkaunt parolini yoki tokenni begona saytga kiritmang: kod omboringizga kirish ochiladi.

## Savol-javob

### GitHub Copilot’ni bepul yuklab olsa bo‘ladimi?

Ha, muharrir va ilova bepul yuklanadi; Copilot Free rejasi limit bilan ishlaydi.

### Android’ga GitHub Copilot bormi?

Alohida ilova sifatida emas: GitHub Mobile ichidagi chat sifatida.

### Copilot Chat’ni alohida o‘rnatish kerakmi?

VS Code’da Copilot chat muharrirga kiritilgan; boshqa muharrirlarda plagin orqali keladi.

### Microsoft Copilot bilan bir xilmi?

Yo‘q. GitHub Copilot kod uchun. Umumiy yordamchi haqida: [Copilot yuklab olish](/blog/copilot-yuklab-olish/).

## Shu mavzuda yana

- [GitHub Copilot nima: tariflar, narxi va foydasini hisoblash](/blog/github-copilot-biznes-uchun/)
- [GitHub yuklab olish: Desktop, telefon va ZIP fayl](/blog/github-yuklab-olish/)
- [GitHub Copilot bepul: Free, Student va limitlar 2026](/blog/github-copilot-bepul/)
