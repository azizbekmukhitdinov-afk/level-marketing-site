---
title: Codex ishlamayapti: sababini topish va tuzatish
description: Codex ishlamayapti? Holat sahifasi, limit, kirish, eski versiya, Windows sandbox va VS Code kengaytmasi bo‘yicha rasmiy yechimlar hamda sabab jadvali.
date: 2026-12-23
slug: codex-ishlamayapti
type: article
tags: codex ishlamayapti, Codex, ChatGPT, OpenAI, xatolar
key: codex-ishlamayapti
rubric: biznes
cohort: reach
---

Codex ishlamayapti deganda avval [status.openai.com](https://status.openai.com/) sahifasini oching: u yerda Codex ilovasi, veb, CLI va VS Code kengaytmasi alohida ko‘rsatiladi. Nosozlik bo‘lmasa, **Settings** > **Usage**’da limitni, keyin akkauntga kirish va versiyani tekshiring. Ko‘pchilik holat shu to‘rt sababdan bittasiga to‘g‘ri keladi.

Bu mustaqil qo‘llanma, OpenAI sahifasi emas. Login, parol yoki kodingizni hech kimga yubormang.

## 5 daqiqalik tekshiruv

1. [status.openai.com](https://status.openai.com/)’da Codex qatorlarini ko‘ring. «Operational» bo‘lsa, muammo ehtimol sizda.
2. Ilovada **Settings** > **Usage**: qoldiq va tiklanish vaqtini yozib oling.
3. Akkaunt to‘g‘riligini tekshiring. Terminalda `codex login status` qaysi usul faolligini ko‘rsatadi.
4. Ilova yoki CLI’ni yangilang.
5. Yangi chat oching va kichik, aniq topshiriq bering. Bir chatda ish to‘planib qolgan bo‘lishi mumkin.

«Downdetector» kabi saytlar faqat foydalanuvchilar shikoyatini ko‘rsatadi. Rasmiy holat OpenAI sahifasida.

## Limit tugagan bo‘lsa

[OpenAI yordam sahifasiga](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) ko‘ra, 2026-yil dekabr holatiga Plus, Pro va Business tariflarida ChatGPT va Codex bitta umumiy ulushdan foydalanadi. Plus va Business Standard’da 5 soatlik hamda haftalik limit bor, Pro’da haftalik. 5 soatlik tiklanish haftalik limitni to‘ldirmaydi.

Shuning uchun «ertalab hali ishlatmadim» degani limit borligini bildirmaydi: kecha rasm, ovoz yoki og‘ir rejim ulushni sarflagan bo‘lishi mumkin. Yechim: tiklanishni kuting, tarifni ko‘taring yoki mavjud bo‘lsa kredit oling. Tariflar taqqoslashi: [ChatGPT narxi](/blog/chatgpt-tariflari-narxi/).

## Kirish xatosi

- Ilovadan chiqib, qayta kiring. CLI’da: `codex logout`, keyin `codex login`.
- Brauzer ochilmaydigan serverda `codex login --device-auth` ishlatiladi; avval xavfsizlik sozlamalarida yoqilgan bo‘lishi kerak ([Authentication](https://learn.chatgpt.com/docs/auth)).
- `~/.codex/auth.json` faylini hech kimga yubormang: unda kirish tokenlari bor.

Telefon tasdig‘i va boshqa kirish muammolari alohida: [Codex kirish](/blog/codex-kirish/).

## VS Code’da Codex ko‘rinmayapti

1. Kengaytma nashriyotchisi OpenAI ekanini tekshiring ([rasmiy sahifa](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt)).
2. Belgi yo‘q bo‘lsa, Command Palette’ni ochib **Codex: Open Codex Sidebar** buyrug‘ini ishga tushiring ([IDE hujjati](https://learn.chatgpt.com/docs/codex/ide)).
3. Kengaytma va VS Code’ni yangilang, oynani qayta yuklang va qayta kiring.
4. Kengaytmada limit noto‘g‘ri ko‘rinsa, **Usage** sahifasini yoki CLI’dagi `/status` ni solishtiring.

CLI’da ishlayotgan funksiya ilovada bo‘lmasligi ham mumkin: rasmiy [muammolar sahifasiga](https://learn.chatgpt.com/docs/reference/troubleshooting) ko‘ra, ular turli versiyalarni o‘z ichiga oladi. CLI versiyasi `codex --version` bilan ko‘riladi.

## Windows sandbox va Computer Use

**Windows’da sandbox o‘rnatilmasa** yoki `1385` xatosi chiqsa, [Windows sandbox hujjatidagi](https://learn.chatgpt.com/docs/windows/windows-sandbox) tegishli bandni o‘qing. Bu odatda tizim huquqlari bilan bog‘liq; ish kompyuterida administrator yordami kerak.

**Computer Use ishlamasa:** bu imkoniyat faqat qo‘llanadigan hududlarda, macOS va Windows ilovasida bor. **Settings** > **Computer use**’ni yoqing, xabar maydonida fikrlash darajasi **Instant**’dan yuqori bo‘lsin. Mac’da **Screen Recording** va **Accessibility** ruxsatlari kerak, Windows’da boshqariladigan oyna ko‘rinib tursin ([hujjat](https://learn.chatgpt.com/docs/computer-use)).

## Yangilash buyruqlari (CLI)

Qaysi usulda o‘rnatgan bo‘lsangiz, o‘sha usulda yangilang ([CLI hujjati](https://learn.chatgpt.com/docs/codex/cli)):

| O‘rnatish usuli | Yangilash |
|---|---|
| npm | `npm install -g @openai/codex` |
| Homebrew (Mac) | `brew upgrade --cask codex` |
| Rasmiy skript (Mac, Linux) | o‘rnatish skriptini qayta ishga tushiring |
| Windows PowerShell skripti | o‘sha PowerShell buyrug‘ini qayta bajaring |

Yangilagach terminalni yopib oching va `codex --version` bilan raqam o‘zgarganini tekshiring. Ikki xil usulda o‘rnatilgan nusxa bo‘lsa, terminal eskisini chaqirishi mumkin.

## Telefondan ulanmasa

Telefondagi Codex kompyuterdagi ishni boshqarsa, kompyuter yoniq, internetda va bir xil ChatGPT akkauntida bo‘lishi kerak. Ilovada **Settings** > **Connections** bo‘limini tekshiring. Vazifa bulutga o‘tib ketgan bo‘lsa, kompyuterdagi fayllarni ko‘rmaydi: [OpenAI sahifasi](https://learn.chatgpt.com/docs/reference/troubleshooting) kompyuter oflayn paytida boshlangan vazifa shunday ishlashi mumkinligini yozadi.

## Level Marketing tajribasi: AI to‘xtasa, ish to‘xtamasin

Level Marketing — Toshkentdagi marketing agentligi, 25 dan ortiq mutaxassis ishlaydi. Reels’ni 48 soat ichida tayyorlash va arizaga 30 daqiqada javob berish kabi muddatlar bizda bor, shuning uchun bitta vositaga bog‘lanib qolish xavfli.

Maslahatimiz: AI bilan qilinadigan har bir muhim ishning zaxira yo‘lini yozib qo‘ying. Kod yoki skriptni faqat chatda saqlamang, faylga va Git’ga yozing. Mijozga va’da qilingan muddat AI limitiga bog‘liq bo‘lmasin. Yana bir odat: xato chiqqanda matnni to‘liq nusxalab, vaqti va qilingan ishni bitta jamoa daftariga yozing. Keyingi safar sababni noldan qidirmaysiz.

Reklama arizalari oqimida kechikish bo‘layotgan bo‘lsa, [bepul auditga ariza qoldiring](/ariza/).

## Sabab va yechim jadvali

| Belgisi | Ehtimoliy sabab | Nima qilish |
|---|---|---|
| Hamma joyda javob yo‘q | OpenAI tomonidagi nosozlik | holat sahifasini kuzating, keyinroq qayta urining |
| «Usage limit» xabari | 5 soatlik yoki haftalik ulush tugagan | **Usage**’da vaqtni ko‘ring |
| Kirishdan keyin yana login | eskirgan sessiya | logout, keyin login |
| «Not available in your country» | hudud ro‘yxatda yo‘q | [rasmiy ro‘yxat](https://help.openai.com/en/articles/7947663-chatgpt-supported-countries)ni ko‘ring |
| Vazifa to‘xtab qoldi | tasdiqlash kutilmoqda | ruxsat oynasini tekshiring |
| `codex` topilmadi | PATH yoki o‘rnatish | terminalni qayta oching, [qayta o‘rnating](/blog/codex-yuklab-olish/) |
| Ish kompyuterida ulanmaydi | tarmoq yoki siyosat cheklovi | administratorga xato matnini yuboring |

## Hudud masalasi

OpenAI ro‘yxatida O‘zbekiston bor. Rossiya ro‘yxatda yo‘q va OpenAI ro‘yxatdan tashqari hududlardan foydalanish akkauntni bloklashga olib kelishi mumkinligini ogohlantiradi. Cheklovni aylanib o‘tishni maslahat bermaymiz.

## Hali ham ishlamasa

Xabarlar maydoniga `/` yozib fikr-mulohaza yuboring yoki [GitHub’dagi Codex muammolari](https://github.com/openai/codex/issues)dan shunga o‘xshashini qidiring. Jurnal (log) fayllarini yuborishdan oldin ichida maxfiy ma’lumot yo‘qligini tekshiring. Akkaunt yoki to‘lov masalasi bo‘lsa, rasmiy yordam: help.openai.com.

## Savol-javob

### Codex bugun nega ishlamayapti?

Avval status.openai.com’ni ko‘ring. U yerda hammasi yaxshi bo‘lsa, limit, kirish yoki versiyani tekshiring.

### ChatGPT ishlayapti, Codex esa yo‘q. Nega?

Codex va ChatGPT holat sahifasida alohida qatorlar. Oddiy chat limitdan tashqarida ham ishlashi mumkin, Codex esa ulushdan sarflaydi. Umumiy chat muammosi uchun: [ChatGPT ishlamayapti](/blog/chatgpt-ishlamayapti/).

### Codex VS Code’da ochilmayapti, nima qilay?

Kengaytmani yangilang, **Codex: Open Codex Sidebar** buyrug‘ini ishga tushiring va akkauntga qayta kiring.

## Shu mavzuda yana

- [Codex kirish: ChatGPT akkaunti bilan qanday kiriladi](/blog/codex-kirish/)
- [Codex yuklab olish: kompyuter va telefonga rasmiy havolalar](/blog/codex-yuklab-olish/)
- [OpenAI Codex nima: tadbirkor uchun tarif, limit va xavflar](/blog/openai-codex-biznes-uchun/)
