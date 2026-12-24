---
title: Claude Code tilini o‘zgartirish: /config va settings.json
description: Claude Code tilini o‘zgartirish: /config language buyrug‘i, settings.json’dagi language qatori, CLAUDE.md, ovozli diktovka tillari va ko‘p uchraydigan xatolar.
date: 2026-12-24
slug: claude-code-tilini-ozgartirish
type: article
cohort: reach
tags: Claude Code, til sozlamasi, settings.json, Anthropic
key: claude-code-tilini-ozgartirish
rubric: biznes
---

Claude Code tilini o‘zgartirish uchun sessiya ichida `/config language=uzbek` yozing yoki `~/.claude/settings.json` fayliga `"language": "uzbek"` qatorini qo‘shing. Bu Claude javob beradigan tilni belgilaydi. Menyu va buyruq nomlarini tarjima qiladigan sozlama rasmiy hujjatlarda ko‘rsatilmagan.

Bu mustaqil qo‘llanma, Anthropic sahifasi emas. Ma’lumot 2026-yil dekabr holatiga, [rasmiy sozlamalar ro‘yxati](https://code.claude.com/docs/en/settings-reference#language) bo‘yicha. Parol va API kalitni hech kimga bermang.

## Buyruq bilan almashtirish

1. Loyiha papkasida terminalni oching va `claude` deb ishga tushiring.
2. Kiritish maydoniga `/config language=uzbek` yozib Enter bosing. Rus tili uchun `/config language=russian`, ingliz tili uchun `/config language=english`.
3. Qisqa savol bering, masalan «Bu loyiha nima qiladi?», va javob tilini tekshiring.

`key=value` shaklidagi `/config` buyrug‘i [rasmiy buyruqlar ro‘yxatida](https://code.claude.com/docs/en/commands) bor. Eski versiyada ishlamasa, dasturni yangilang yoki faylni qo‘lda tahrirlang.

## Faylda sozlash

Kompyuterdagi shaxsiy sozlama fayli — `~/.claude/settings.json` (Windows’da foydalanuvchi papkangiz ichidagi `.claude` papkasi).

```json
{
  "language": "russian"
}
```

Fayl oddiy JSON: ortiqcha vergul yoki izoh qo‘yilsa, dastur sozlama xatosi beradi. Faylda boshqa qatorlar bo‘lsa, ularni o‘chirmang, faqat yangi qatorni qo‘shing.

Tilni faqat bitta loyihada o‘zgartirmoqchi bo‘lsangiz, loyiha ichidagi `.claude/settings.local.json` faylidan foydalaning: u umumiy sozlamadan ustun turadi. Jamoa bilan bo‘lishiladigan `.claude/settings.json` ga yozsangiz, hamkasblarga ham shu til tushadi.

Claude Code qiymatni tekshirmaydi: noto‘g‘ri yozilgan nom xato bermasdan modelga o‘sha holicha boradi. Shuning uchun `uzbek`, `russian` kabi aniq inglizcha nom yozing.

## CLAUDE.md orqali qo‘shimcha qoida

`language` faqat til tanlaydi. Alifbo yoki uslubni aytmoqchi bo‘lsangiz, [CLAUDE.md fayliga](https://code.claude.com/docs/en/memory) bir-ikki qator yozing:

> Javoblarni o‘zbek tilida, lotin alifbosida yoz. Fayl nomlari, kod va buyruqlarni tarjima qilma. Commit xabarlari inglizcha bo‘lsin.

Oxirgi qator foydali: sharhlar va commit tilini javob tilidan alohida boshqarasiz.

## Ovozli diktovka tili

`/voice` diktovkasi ham o‘sha `language` qiymatidan foydalanadi, lekin tillar ro‘yxati cheklangan. [Diktovka sahifasi](https://code.claude.com/docs/en/voice-dictation)da rus tili (`ru`) va turk tili bor, o‘zbek tili yo‘q. Ro‘yxatda bo‘lmagan til tanlansa, `/voice` ogohlantiradi va diktovka inglizchaga o‘tadi; matnli javoblar tanlagan tilingizda qoladi. Diktovka uchun claude.ai akkaunti kerak.

## Level Marketing tajribasi: agent bilan til kelishuvi

Level Marketing — Toshkentdagi marketing agentligi, jamoada 25 dan ortiq mutaxassis bor. Bizning CRM’imizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz lidlarni eslatadi.

Maslahatimiz: agent bilan ishlashda tilni ikkiga ajrating. Jamoa o‘qiydigan hisobot va tushuntirishlar jamoa tilida bo‘lsin, fayl nomlari, o‘zgaruvchilar va commit xabarlari inglizcha qolsin. Shunda dasturchi ham, rahbar ham o‘qiy oladi. Yana bir qoida: mijozga ketadigan matnni agent yozgan bo‘lsa, uni tilni yaxshi biladigan odam bir marta o‘qib chiqsin, ayniqsa narx va muddatlarni. Jarayoningizdagi qaysi ishni avtomatlashtirish foydali ekanini [bepul auditda](/ariza/) ko‘rib chiqamiz.

## Bir martalik til, sarlavha va imlo

**Faqat bitta sessiya uchun.** Faylni o‘zgartirmasdan sinash uchun dasturni shunday ishga tushiring:

```
claude --settings '{"language":"russian"}'
```

Sessiya yopilgach, sozlama saqlanib qolmaydi. Windows’da qo‘shtirnoqlar boshqacha talqin qilinishi mumkin, xato chiqsa, fayl yo‘lidan foydalaning.

**Sessiya sarlavhalari.** `language` berilmasa, avtomatik sarlavhalar suhbat tiliga moslashadi; berilsa, ular ham tanlangan tilda bo‘ladi.

**Imlo tekshiruvi.** Bu alohida sozlama: `spellcheck` kiritish maydonida siz yozayotgan xato so‘zlarni belgilaydi. Kompyuterda `aspell`, `hunspell` yoki `ispell` va kerakli lug‘at o‘rnatilgan bo‘lishi kerak. Javob tiliga ta’siri yo‘q ([tavsif](https://code.claude.com/docs/en/settings-reference#spellcheck)).

**VS Code kengaytmasi.** `language` bo‘sh bo‘lsa, diktovka VS Code’dagi `accessibility.voice.speechLanguage` qiymatini oladi, u ham bo‘lmasa, inglizcha ishlaydi.

## Muammo, sabab va yechim

| Muammo | Sababi | Nima qilish |
|---|---|---|
| Javob baribir inglizcha | qiymat saqlanmagan yoki boshqa fayl ustun | `/status`da «Setting sources» qatorini ko‘ring |
| Sozlama xatosi chiqdi | JSON buzilgan | vergul va qavslarni tekshiring |
| Terminal menyusi inglizcha | bu sozlama menyuni tarjima qilmaydi | inglizcha menyuni qoldiring |
| Ovoz inglizcha eshitiladi | til diktovka ro‘yxatida yo‘q | ruscha gapiring yoki yozing |
| Faqat bitta loyihada noto‘g‘ri til | loyiha fayli ustun turibdi | `.claude` papkasidagi fayllarni tekshiring |

Dastur umuman ochilmasa, [Claude Code ishlamayapti](/blog/claude-code-ishlamayapti/) maqolasiga o‘ting. claude.ai va telefondagi ilova tilini o‘zgartirish alohida: [Claude tilini o‘zgartirish](/blog/claude-tilini-ozgartirish/). Kundalik buyruqlar esa [Claude Code qanday ishlatiladi](/blog/claude-code-qanday-ishlatiladi/) qo‘llanmasida.

## Soxta «rus/o‘zbek versiya»dan ehtiyot bo‘ling

Til uchun alohida yig‘ma, «rusifikator» yoki tayyor akkaunt kerak emas. Faqat rasmiy [code.claude.com](https://code.claude.com/docs/en/setup) yo‘riqnomasi bilan o‘rnating; Telegram’dagi fayllar kalitingizni o‘g‘irlashi mumkin.

## Savol-javob

### Claude Code rus tilida ishlaydimi?

Ha. `language` qiymatini `russian` qiling yoki shunchaki ruscha yozing. Diktovka ro‘yxatida ham rus tili bor.

### Claude Code o‘zbek tilini tushunadimi?

O‘zbekcha yozib sinab ko‘rish mumkin, lekin Anthropic’ning [ko‘p tillilik sahifasidagi](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) o‘lchov jadvalida o‘zbek tili yo‘q. Muhim natijalarni tekshiring.

### Claude Code qaysi tillarni qo‘llab-quvvatlaydi?

Javob tili uchun qat’iy ro‘yxat yo‘q: Claude o‘qiy oladigan istalgan til nomini yozsa bo‘ladi. Diktovkada esa 20 ta til bor.

### Claude Code’da tilni qanday almashtiraman?

`/config language=...` yoki `settings.json`dagi `language` qatori orqali.

## Shu mavzuda yana

- [Claude tilini o‘zgartirish: interfeys, javob va ovoz tili](/blog/claude-tilini-ozgartirish/)
- [Claude Code qanday ishlatiladi: buyruqlar va misol](/blog/claude-code-qanday-ishlatiladi/)
- [Claude Code kirish: akkaunt bilan login qilish tartibi](/blog/claude-code-kirish/)
