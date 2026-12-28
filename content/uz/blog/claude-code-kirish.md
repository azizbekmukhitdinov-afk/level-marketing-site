---
title: Claude Code kirish: akkaunt bilan login qilish tartibi
description: Claude Code kirish uchun terminalda claude buyrug‘ini yozing va brauzerda claude.ai akkauntini tasdiqlang. Qaysi tarif kerak, qadamlar, xatolar va xavfsizlik.
date: 2026-12-23
slug: claude-code-kirish
type: article
tags: Claude Code, kirish, login, claude.ai, terminal
key: claude-code-kirish
rubric: biznes
cohort: reach
---

Claude Code kirish uchun o‘rnatilgan dasturda `claude` buyrug‘ini ishga tushiring: brauzer ochiladi va [claude.ai](https://claude.ai/) akkauntingiz bilan tasdiqlaysiz. Pro, Max, Ultra, Team yoki Enterprise tarifi, Claude Console hisobi yoki bulut provayder kerak; bepul tarif Claude Code’ni o‘z ichiga olmaydi.

Bu mustaqil qo‘llanma, Anthropic’ning rasmiy sahifasi emas. Login, parol, kod yoki to‘lov ma’lumotini so‘ramaymiz. Dastur hali o‘rnatilmagan bo‘lsa, avval [Claude Code yuklab olish](/blog/claude-code-yuklab-olish/) maqolasiga o‘ting.

## Kompyuterda terminal orqali kirish

1. Terminal yoki PowerShell’ni oching va loyiha papkasiga o‘ting.
2. `claude` deb yozib, Enter bosing. Birinchi ishga tushirishda kirish oynasi brauzerda ochiladi.
3. Brauzer o‘zi ochilmasa, klaviaturada `c` tugmasini bosing: kirish havolasi nusxalanadi, uni brauzerga qo‘ying.
4. Akkauntingiz bilan tasdiqlang. Brauzer qaytish o‘rniga kod ko‘rsatsa, kodni to‘liq nusxalab, terminaldagi «Paste code here if prompted» qatoriga qo‘ying.
5. «Login successful» chiqqach, Enter bosing.
6. `/status` yozib, qaysi akkaunt va qaysi usul faol ekanini tekshiring.

Akkauntni almashtirish: `/logout`, keyin `claude` yoki `/login`.

## Telefon, brauzer va ilovalardan kirish

Telefonda terminal o‘rnatish shart emas:

1. Brauzerda [claude.ai/code](https://claude.ai/code) ni oching.
2. Claude akkauntingiz bilan kiring.
3. Vazifa beriladigan repozitoriyni ulang va ruxsatlarni diqqat bilan o‘qing.

Kompyuterda terminalsiz variant ham bor: Claude desktop ilovasi. VS Code va JetBrains kengaytmalarida ham o‘sha akkaunt bilan kiriladi. Ekrandagi tugma nomlari versiyaga qarab farq qilishi mumkin.

## Qaysi akkaunt bilan kirasiz

| Akkaunt turi | Kimga mos | To‘lov |
|---|---|---|
| Pro, Max, Ultra | yakka foydalanuvchi | obuna, limit chat bilan umumiy |
| Team, Enterprise | jamoa | o‘rin bo‘yicha, admin boshqaradi |
| Claude Console | API orqali ishlaydiganlar | sarflangan token uchun |
| Amazon Bedrock, Google Cloud, Microsoft Foundry | infratuzilmasi bulutda bo‘lgan kompaniya | bulut hisobiga |

2026-yil dekabr holatiga Pro oyiga 20 dollar (yillik to‘lovda oyiga 17 dollarga teng), Max 100 dollardan boshlanadi, soliq alohida ([rasmiy tariflar](https://claude.com/pricing)).

## Kirmayotgan bo‘lsa: sabab va yechim

| Muammo | Sabab | Nima qilish |
|---|---|---|
| «Not logged in · Please run /login» | saqlangan kirish yo‘q | `/login` yozing |
| «Login expired» | kirish muddati tugagan yoki bekor qilingan | qayta `/login`; kompyuter soatini tekshiring |
| «OAuth error: Invalid code» | kod to‘liq nusxalanmagan yoki eskirgan | Enter bosib qaytadan boshlang, kodni to‘liq qo‘ying |
| «API Error: 403 Request not allowed» | obuna faol emas, rol yo‘q yoki proksi | claude.ai/settings’da obunani, ish joyida proksini tekshiring |
| «Credit balance is too low» | obuna o‘rniga API kaliti ishlayapti | `ANTHROPIC_API_KEY` o‘zgaruvchisini olib tashlang, `/status` ni ko‘ring |
| «…disabled Claude subscription access…» | tashkilot admini obuna orqali kirishni yopgan | admindan ruxsat yoki Console kalitini so‘rang |

Eng ko‘p chalg‘itadigan holat: kompyuterda eski `ANTHROPIC_API_KEY` qolgan bo‘lsa, Claude Code obuna o‘rniga shu kalitdan foydalanadi va API narxida pul yechiladi ([rasmiy tushuntirish](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan)).

## Server, WSL yoki SSH orqali kirish

Masofadagi kompyuterda brauzer ochilmasligi yoki `localhost` manzilida xato chiqishi mumkin. Bunday holda terminal ko‘rsatgan kirish havolasini `c` bilan nusxalang, o‘z kompyuteringizdagi brauzerda oching va chiqqan kodni terminalga qaytaring. `claude auth login` buyrug‘i ham shu yo‘l bilan ishlaydi.

## Ikki akkaunt: ish va shaxsiy

Ikkalasida bir vaqtda kirib turish uchun har biriga alohida sozlama papkasi beriladi: `CLAUDE_CONFIG_DIR` o‘zgaruvchisi shu papkani ko‘rsatadi. Har papkaning o‘z sessiya tarixi va kirishi bo‘ladi, mijoz loyihasi shaxsiy obunaga aralashib ketmaydi ([rasmiy autentifikatsiya hujjati](https://code.claude.com/docs/en/authentication)).

## Level Marketing tajribasi: kalit va akkaunt kimda turadi

Level Marketing — Toshkentdagi marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha. O‘z CRM’imizda qo‘ng‘iroq sifatini tekshiradigan AI yordamchi bor, shuning uchun AI vositasini ish jarayoniga qo‘shishda birinchi savol bizga tanish: ma’lumotga kim kiradi va kirishni kim yopadi.

Tadbirkorga maslahat: Claude Code’ni dasturchining shaxsiy akkauntiga bog‘lamang. Kompaniya pochtasida hisob oching, API kalitini fayl yoki guruh chatiga yozmang, xodim ketgan kuni kirishini yoping. Agentga mijozlar bazasining nusxasida sinov o‘tkazdiring, asl bazada emas. Avval bitta kichik vazifada natijani odam tekshirsin, keyin ruxsat doirasini kengaytiring. Jarayonlaringizni birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Hudud: O‘zbekistondan kirish

O‘zbekiston Anthropic’ning [qo‘llab-quvvatlanadigan hududlar ro‘yxatida](https://www.anthropic.com/supported-countries) bor. Rossiya va Belarus ro‘yxatda yo‘q. O‘rnatishda «App unavailable in region» chiqsa, xizmat o‘sha joyda taqdim etilmaydi; cheklovni aylanib o‘tishni tavsiya qilmaymiz. Ro‘yxatdan hali o‘tmagan bo‘lsangiz: [Claude ro‘yxatdan o‘tish](/blog/claude-royxatdan-otish/).

## Soxta o‘rnatuvchi va sayt

- O‘rnatish buyrug‘ini faqat code.claude.com hujjatidan oling: terminalga begona joydan ko‘chirilgan buyruq kompyuteringizga to‘liq kirish berishi mumkin.
- Kirish sahifasi manzili claude.ai, claude.com yoki platform.claude.com ekanini tekshiring.
- «Arzon Claude Code akkaunti», «tayyor API kaliti» sotuvchilaridan hech narsa olmang.

## Kirgandan keyin birinchi 3 ish

1. `/status` bilan akkauntni tekshiring.
2. Sinov papkasida kichik vazifa bering, haqiqiy loyihada emas.
3. Har bir ruxsat so‘rovini o‘qib tasdiqlang. Imkoniyatlar haqida: [Claude Code nima](/blog/claude-code-biznes-uchun/).

## Savol-javob

### Claude Code Pro obunasiga kiradimi?

Ha. Pro, Max va Ultra obunasida chat va Claude Code bitta limitni bo‘lishadi.

### Claude Code’ga bepul akkaunt bilan kirsa bo‘ladimi?

Yo‘q. claude.ai’ning bepul tarifi Claude Code’ni bermaydi.

### Claude Code uchun alohida ro‘yxatdan o‘tish kerakmi?

Yo‘q, mavjud Claude akkauntingiz ishlaydi; API yo‘lini tanlasangiz, Console hisobi kerak bo‘ladi.

### Rossiyadan Claude Code’ga ro‘yxatdan o‘tsa bo‘ladimi?

Rossiya qo‘llab-quvvatlanadigan hududlar ro‘yxatida yo‘q.

## Shu mavzuda yana

- [Claude Code yuklab olish: Windows, Mac va telefon](/blog/claude-code-yuklab-olish/)
- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
- [Claude kirish: claude.ai ga Google, Apple yoki email orqali](/blog/claude-kirish/)
