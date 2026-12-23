---
title: Antigravity ishlamayapti: xatolar va yechimlar
description: Antigravity ishlamayapti? Bo‘sh oyna, kirish tugamasligi, «Model unavailable», CLI buyrug‘i topilmasligi va limit tugashi: rasmiy yechimlar jadvali va qadamlar.
date: 2026-12-23
slug: antigravity-ishlamayapti
type: article
tags: Antigravity ishlamayapti, Google, AI, xatolar
key: antigravity-ishlamayapti
rubric: biznes
cohort: reach
---

Antigravity ishlamayapti bo‘lsa, avval ilovani oxirgi versiyaga yangilang, to‘liq yopib qayta oching, antivirusda ruxsat bering va diskda joy borligini tekshiring. Rasmiy [muammolar sahifasi](https://antigravity.google/docs/troubleshooting/) aynan shu qadamlardan boshlaydi. Pastda belgiga qarab yechim: ilova, kirish, model, CLI va limit.

Bu mustaqil yo‘riqnoma: biz Google emasmiz, parol, kod yoki to‘lov so‘ramaymiz.

## Avval 3 daqiqada tekshiring

1. **Internet.** Boshqa sayt ochiladimi? Ish tarmog‘ida bo‘lsangiz, telefon interneti bilan solishtiring: proksi yoki fayrvol to‘sayotgan bo‘lishi mumkin.
2. **Versiya.** [Yuklab olish sahifasidan](https://antigravity.google/download) oxirgi o‘rnatgichni oling. Kirish va ishga tushish xatolarining bir qismi yangi versiyalarda tuzatilgan.
3. **Qayta ishga tushirish.** Ilovani to‘liq yoping (fon jarayoni ham), keyin oching.
4. **Akkaunt.** Profilda to‘g‘ri Google pochtasi turganini ko‘ring.

## Muammo, sabab va nima qilish

| Belgi | Ehtimoliy sabab | Nima qilish kerak |
|---|---|---|
| Oynasi bo‘sh chiqadi | antivirus yoki xavfsizlik dasturi | yangilang, Antigravity’ga ruxsat bering, to‘liq yopib qayta oching |
| Ochilishi bilan yopiladi yoki vaqt tugaydi | fon xizmati to‘silgan yoki disk to‘la | joy bo‘shating; 2.39.0 va 2.40.0 versiyalarda to‘la disk xatolari tuzatilgan |
| Yuklash yoki yangilanish uziladi | fayrvol yoki proksi | yuklab olish sahifasidan qo‘lda o‘rnating; ish tarmog‘ida administratorga yozing |
| Brauzer ochilmaydi | tizim havolani ocholmadi | «Copy sign-in link» ni tanlab brauzerga qo‘ying |
| Kirdingiz, ilova hali kutyapti | sessiya uzilgan | «Back», so‘ng qayta kiring |
| «Model unavailable, retrying» | model band yoki ulanish qisqa uzildi | avtomatik urinishni kuting, takrorlansa boshqa model tanlang |
| «Agent execution terminated due to error» | ulanish uzilgan va shunga o‘xshash xato | xabarni qayta yuboring; takrorlansa yangi suhbat oching |

## Antigravity kirmayapti

Kirish mumkin emasligi ko‘pincha dastur buzilganidan emas, akkaunt shartidandir ([rasmiy FAQ](https://antigravity.google/docs/faq/)):

- **Davlat.** O‘zbekiston ro‘yxatda bor. Rossiya ro‘yxatda yo‘q; ro‘yxatda bo‘lmagan davlatda Antigravity hozircha ishlamaydi. Google foydalanish shartlari sahifasida akkauntga biriktirilgan davlatni tekshiring, noto‘g‘ri bo‘lsa o‘zgartirish so‘rovi yuboring.
- **Yosh.** 18 yoshdan kichiklarga yopiq; yosh tasdiqlanmagan bo‘lsa, Google tekshiruvidan o‘ting.
- **Akkaunt turi.** Workspace (ish) akkaunti uchun tashkilot sozlamalari kerak bo‘lishi mumkin.

Proksi ortida bo‘lsangiz, Windows va macOS’da 2.39.0 yoki yangiroq versiya tizim proksi sozlamalaridan foydalanadi; Linux’da `HTTPS_PROXY` o‘rnatib, ilovani o‘sha terminaldan oching. Kirish qadamlari alohida: [Antigravity kirish](/blog/antigravity-kirish/). Ro‘yxatdagi davlat shartini chetlab o‘tish usullarini tavsiya qilmaymiz.

## Level Marketing tajribasi: xatoni qayd qiling

Toshkentdagi Level Marketing agentligida 25 dan ortiq mutaxassis ishlaydi. Bizning 6 qadamli jarayonimiz brif va boshlang‘ich nuqtadan boshlanadi; AI agentdagi muammoni ham xuddi shunday tekshirish foydali.

Tavsiyamiz: nima ishlamaganini bitta qatorga yozing — versiya, tizim, xato matni, vaqt va oxirgi qilingan amal. Keyin bir vaqtda faqat bitta narsani o‘zgartiring: avval yangilang, keyin antivirusni tekshiring, so‘ng tarmoqni. Hammasini birdan o‘zgartirsangiz, nima yordam berganini bilmaysiz. Biznesda agentga bog‘langan vazifa (hisobot, saytdagi tuzatish) uchun qo‘lda bajarish yo‘lini saqlab qo‘ying: asbob ishlamasa, ish to‘xtamaydi.

AI’ni marketing va sotuvga qo‘shishni birga ko‘rish uchun [bepul auditga yozing](/ariza/).

## Antigravity CLI ishlamayapti

| Xato | Yechim |
|---|---|
| `agy: command not found` | macOS/Linux’da `~/.local/bin` papkasini PATH’ga qo‘shing; Windows’da `%LOCALAPPDATA%\agy\bin` |
| Kalit ombori qulflangan yoki qotib qoladi | macOS Keychain Access’da `agy` ruxsatini ko‘ring; Linux’da keyring’ni oching |
| «another background updater process is already active» | `~/.gemini/antigravity-cli/updater/` ichidagi eskirgan `update.lock` faylini o‘chiring |
| Terminalda matn qo‘yilmaydi (SSH) | iTerm2 yoki Ghostty’dan foydalaning, clipboard ruxsatini yoqing |

Manba: [CLI muammolari](https://antigravity.google/docs/cli/troubleshooting/). Buyruqni faqat rasmiy hujjatdan oling, noma’lum manbadan nusxa ko‘chirmang.

## Antigravity IDE va Gemini: javob kelmayapti

Model band bo‘lsa va limit tugasa, bu ikki xil holat. Limit tugaganda ilova alohida xabar ko‘rsatadi. Qoldiqni «Settings → Usage» yoki CLI’da `/usage` buyrug‘i bilan ko‘ring. Bepul va Google AI Plus’da limit haftalik yangilanadi; Google AI Pro va Ultra’da u besh soatda yangilanadi va haftalik chegara ham bor ([tariflar](https://antigravity.google/docs/plans/)). Limit tugasa, kuting; pullik tarif haqida [Google Antigravity biznes uchun](/blog/google-antigravity-biznes-uchun/) maqolasida.

Gemini bilan model tanlovida muammo bo‘lsa, boshqa modelga o‘ting: rasmiy yo‘riqnoma ham shuni maslahat beradi. Terminaldan ishlash kerak bo‘lsa, [Gemini CLI va Antigravity CLI](/blog/gemini-cli-biznes-uchun/) farqini ko‘ring.

## Muammo qolsa: xato haqida xabar bering

Ilovada «Settings → Give Feedback» yoki `/feedback` buyrug‘ini oching, «Attach Antigravity server logs» bandini yoqiq qoldiring va chiqqan Error ID’ni qo‘shing. Ilova umuman ochilmasa, FAQ’dagi qo‘llab-quvvatlash yo‘llaridan foydalaning. Hech kimga parol, tasdiqlash kodi yoki loyiha fayllarini yubormang.

## Soxta yordam va fayllardan saqlaning

Rasmiy manzillar `antigravity.google` va `antigravity.google.com`. «Tuzatib beraman» deb akkaunt parolini so‘ragan Telegram bot, noma’lum `.exe` yoki «crack» — xavf. Ilovani faqat rasmiy sahifa yoki rasmiy do‘kondan oling: [yuklab olish bo‘yicha qo‘llanma](/blog/antigravity-yuklab-olish/).

## Savol-javob

### Antigravity ishlamayapti, serverda nosozlikmi?

Avval o‘zingizdagi versiya, tarmoq va akkauntni tekshiring. Google’ning xizmatlar holati sahifalari Antigravity uchun alohida qator ko‘rsatmasligi mumkin.

### Antigravity Gemini bilan ishlamayapti, nima qilay?

Boshqa modelni tanlab ko‘ring va «Settings → Usage» da limitni tekshiring.

### Antigravity’ni VPN bilan ochish mumkinmi?

Cheklovni chetlab o‘tishni maslahat bermaymiz. Davlatingiz rasmiy ro‘yxatda bo‘lmasa, hozircha kutish kerak.

### Antigravity IDE ochilmayapti, birinchi nima qilaman?

Yangilang, antivirusda ruxsat bering, diskda joy bo‘shating.

## Xulosa

Antigravity ishlamayotganda tartib oddiy: yangilash, qayta ochish, xavfsizlik dasturi va disk, tarmoq, akkaunt sharti, limit. Biznesda AI’ni qayerga qo‘yishni bilmoqchi bo‘lsangiz, bepul auditdan boshlang.

## Shu mavzuda yana

- [Antigravity kirish: Google akkaunti va xatolarni hal qilish](/blog/antigravity-kirish/)
- [Antigravity yuklab olish: kompyuter va telefon uchun](/blog/antigravity-yuklab-olish/)
- [Google Antigravity nima: narxi va tayyor topshiriq](/blog/google-antigravity-biznes-uchun/)
