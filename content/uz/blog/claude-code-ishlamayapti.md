---
title: Claude Code ishlamayapti: xatolar va yechimlar
description: Claude Code ishlamayapti: status sahifasi, claude doctor, o‘rnatish va kirish xatolari, limit, VS Code muammolari va qo‘llab-quvvatlanadigan mamlakatlar.
date: 2026-12-23
slug: claude-code-ishlamayapti
type: article
tags: Claude Code, xatolar, Anthropic, VS Code, AI vositalar
key: claude-code-ishlamayapti
rubric: biznes
cohort: reach
---

Claude Code ishlamasa, avval [status.claude.com](https://status.claude.com) sahifasida «Claude Code» va «Claude API» holatini ko‘ring, keyin terminalda `claude doctor` buyrug‘ini ishga tushiring. Xizmat joyida bo‘lsa, sabab odatda o‘rnatish (PATH), kirish, limit yoki tarmoqda bo‘ladi. Quyida har biri uchun aniq yechim bor.

Bu mustaqil qo‘llanma, Anthropic’ning rasmiy sahifasi emas. Parol, kirish kodi yoki API kalitni hech kimga yubormang.

## Claude Code ishlamayapti: 5 qadamli tekshiruv

1. [Status sahifasida](https://status.claude.com) bugungi hodisalarni tekshiring.
2. `claude --version` yozing: versiya raqami chiqsa, dastur o‘rnatilgan.
3. `claude doctor` — sessiya boshlamasdan o‘rnatish va sozlamalarni tekshiradi.
4. Dastur ochilsa, ichida `/status` bilan qaysi akkaunt bilan kirganingizni, `/usage` bilan limitni ko‘ring.
5. Xato matnini aynan nusxalab, pastdagi jadvaldan qidiring.

Ochiladigan sessiya ichida `/doctor` ham bor: u sozlama va kengaytmalarni tekshiradi.

## Xato matni bo‘yicha: sabab va yechim

| Xato | Ma’nosi | Nima qilish |
|---|---|---|
| `command not found: claude` / `'claude' is not recognized` | Dastur papkasi PATH’da yo‘q | PATH’ni to‘g‘rilang, yangi terminal oching |
| `syntax error near unexpected token '<'` yoki 403 | O‘rnatish skripti o‘rniga sahifa kelgan | [Rasmiy yechimlar](https://code.claude.com/docs/en/troubleshoot-install) |
| `irm is not recognized` | Buyruq noto‘g‘ri oynada yozilgan | PowerShell va CMD buyruqlarini adashtirmang |
| `Not logged in` | Sessiyadan chiqilgan | `/login` |
| `You've hit your session limit` | Obuna limiti tugadi | Ko‘rsatilgan vaqtgacha kuting |
| `API Error: 529 Overloaded` yoki `500` | Server tomonda yuklama yoki xato | Birozdan keyin qayta urinib ko‘ring |
| `Request rejected (429)` | So‘rovlar ko‘p yoki kalit limiti | Tezlikni kamaytiring, `/status`ni tekshiring |
| `App unavailable in region` | Mamlakat qo‘llab-quvvatlanmaydi | Pastdagi hudud bo‘limini o‘qing |

## O‘rnatish va buyruq topilmasa

macOS va Linux’da dastur odatda `~/.local/bin` papkasiga tushadi. PATH’ga qo‘shish (zsh):

```
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc && source ~/.zshrc
```

Windows’da `%USERPROFILE%\.local\bin` papkasini foydalanuvchi PATH o‘zgaruvchisiga qo‘shing va terminalni qayta oching. Talablar: macOS 13+, Windows 10 1809+ yoki Ubuntu 20.04+, kamida 4 GB operativ xotira ([tizim talablari](https://code.claude.com/docs/en/setup)). O‘rnatishning to‘liq bosqichlari: [Claude Code yuklab olish: Windows, Mac va telefon](/blog/claude-code-yuklab-olish/).

## Kirish ishlamasa

Claude Code uchun Pro, Max, Ultra, Team, Enterprise yoki Console akkaunti kerak: [rasmiy hujjatga ko‘ra](https://code.claude.com/docs/en/setup), bepul claude.ai tarifi unga kirmaydi. Muammo bo‘lsa: `/logout`, dasturni yoping, qayta `claude` ishga tushiring va kirishni boshidan bajaring. «That doesn't look like the full code» chiqsa, brauzerdagi kodni `#` belgisi bilan to‘liq nusxalang. Kompyuter soati noto‘g‘ri bo‘lsa ham token tekshiruvdan o‘tmaydi. Batafsil kirish tartibi: [Claude Code kirish: akkaunt bilan login qilish tartibi](/blog/claude-code-kirish/).

Yana bir tuzoq: terminalda eski `ANTHROPIC_API_KEY` o‘zgaruvchisi qolib ketgan bo‘lsa, obunangiz emas, kalit ishlatilishi mumkin.

## Level Marketing tajribasi: vosita to‘xtasa, ish to‘xtamasin

Agentligimiz Level Marketing Toshkentda 3 yildan beri faoliyat yuritadi, loyihalar soni 200 dan oshgan. CRM tizimimizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan AI yordamchi bor, shu sabab AI vositasiga bog‘liqlik mavzusi bizga amaliy.

Maslahatimiz: mijozga javob, hisobot yoki saytdagi forma bitta AI sessiyasiga bog‘lanib qolmasin. Har bir avtomatlashtirilgan ishning qo‘lda bajariladigan zaxira yo‘lini va mas’ul odamini yozib qo‘ying, kodni esa git’da saqlang: shunda vosita ishlamasa ham o‘zgarishni odam davom ettiradi. Kalit va akkauntlarni ham oldindan tartibga soling: kim kiradi, limit tugasa kim xabar oladi, xodim ketsa kirishni kim yopadi. Shu uch savolga yozma javob bo‘lsa, nosozlik paytida vaqt qidiruvga emas, ishga ketadi. Marketing jarayoningizdagi zaif joyni topish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## VS Code’da Claude Code ishlamayapti

[VS Code bo‘yicha rasmiy yo‘riqnomaga](https://code.claude.com/docs/en/vs-code-troubleshooting) ko‘ra:

- **Belgi ko‘rinmasa:** biror fayl oching, papkaga ishonch (Workspace Trust) berilganini va VS Code 1.94 yoki yangiroq ekanini tekshiring, boshqa AI kengaytmalarni vaqtincha o‘chiring.
- **Panel bo‘sh bo‘lsa:** kengaytmani yangilang va «Developer: Reload Window» buyrug‘ini bajaring.
- **«Not logged in» chiqsa:** ochilgan oynada kiring.
- **Javob bermasa:** terminal versiyasini o‘rnatib, `claude` yozib batafsil xatoni ko‘ring.

VS Code kengaytmasi uchun pullik tarif yoki Console akkaunti kerak. Muammo davom etsa, «Claude Code: Show Logs»dan logni oling va shaxsiy ma’lumotni o‘chirib yuboring.

## Hudud: qayerda ishlaydi

Anthropic’ning [qo‘llab-quvvatlanadigan mamlakatlar ro‘yxatida](https://www.anthropic.com/supported-countries) O‘zbekiston va Qozog‘iston bor, Rossiya va Belarus yo‘q (2026-yil dekabr holatiga). Ro‘yxatda bo‘lmagan hududda xizmat qo‘llab-quvvatlanmaydi; bu yerda VPN yoki chetlab o‘tish usullari tavsiya qilinmaydi — akkaunt xavf ostida qoladi.

## Claude’ning o‘zi ishlamayaptimi?

Agar brauzerdagi claude.ai ham ochilmasa, muammo Claude Code’da emas: [Claude ishlamayapti: sabab, xato matnlari va yechim](/blog/claude-ishlamayapti/) sahifasini ko‘ring.

## Savol-javob

### Claude Code bugun ishlamayaptimi?

[status.claude.com](https://status.claude.com)’da hodisa bor-yo‘qligini ko‘ring. Hodisa yo‘q bo‘lsa, `claude doctor` bilan o‘z kompyuteringizni tekshiring.

### Claude Code Rossiyada nega ishlamaydi?

Rossiya Anthropic’ning qo‘llab-quvvatlanadigan mamlakatlari ro‘yxatida yo‘q. Rasmiy yo‘l bilan u yerda foydalanib bo‘lmaydi.

### Limit tugasa nima bo‘ladi?

Xabarda tiklanish vaqti yoziladi. Sessiya va haftalik limit barcha modellar uchun umumiy; `/usage` bilan holatni ko‘ring. Tariflar: [Claude Code narxi](/blog/claude-code-narxi/).

### 529 xatosi mening limitimga kiradimi?

Yo‘q, rasmiy hujjatga ko‘ra 529 — server yuklamasi, u sizning kvotangizga hisoblanmaydi.

## Xulosa

Status sahifasi → `claude doctor` → `/status` va `/usage` → xato matni bo‘yicha jadval. Muammoni shu tartibda toraytirsangiz, ko‘pincha bir necha daqiqada topasiz. Marketing avtomatlashtirish bo‘yicha savol bo‘lsa, [bepul audit so‘rang](/ariza/).

## Shu mavzuda yana

- [Claude Code kirish: akkaunt bilan login qilish tartibi](/blog/claude-code-kirish/)
- [Claude Code yuklab olish: Windows, Mac va telefon](/blog/claude-code-yuklab-olish/)
- [Claude ishlamayapti: sabab, xato matnlari va yechim](/blog/claude-ishlamayapti/)
