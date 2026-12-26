---
title: Excel dan Telegramga hisobotni avtomatik yuborish: 3 usul
description: Excel dan Telegramga hisobotni avtomatik yuborish: Google Sheets skripti, Python va n8n usullari, tayyor kod, jadval sozlash va xatolardan himoya.
date: 2026-12-27
slug: excel-dan-telegramga-hisobotni-avtomatik-yuborish
type: article
tags: Excel, Telegram, hisobot, avtomatlashtirish
key: excel-dan-telegramga-hisobotni-avtomatik-yuborish
rubric: biznes
cohort: biz3
---

Excel dan Telegramga hisobotni avtomatik yuborishning uch yo‘li bor: faylni Google Sheets’ga o‘tkazib Apps Script bilan jadval bo‘yicha yuborish, kompyuterda Python skriptini vazifa rejalashtiruvchi orqali ishga tushirish yoki n8n kabi platformada oqim yig‘ish. Uchalasida ham Telegram boti va chat ID kerak bo‘ladi.

## Qaysi usul sizga mos

| Usul | Qachon mos | Cheklov |
|---|---|---|
| Google Sheets + Apps Script | jadval bulutda yurishi mumkin | Excel formulalarini tekshirish kerak |
| Python + rejalashtiruvchi | fayl kompyuterda qoladi | kompyuter yoniq turishi shart |
| n8n yoki Make | bir necha manba birlashadi | platforma sozlash va tarif |

Dasturlashni bilmasangiz, birinchi usul eng oson. Fayl ofis kompyuteridan chiqmasligi kerak bo‘lsa, ikkinchisi.

## Bot va chat ID tayyorlash

1. Telegram’da [@BotFather](https://core.telegram.org/bots/features#botfather) orqali bot yarating va tokenni oling.
2. Botni hisobot keladigan guruhga qo‘shing yoki shaxsiy chatda unga yozing.
3. Chat ID ni Bot API’ning `getUpdates` javobidan yoki n8n’dagi Telegram Trigger chiqishidan oling.

Token — parol: uni faylga ochiq yozib, boshqalarga yubormang. [Bot API hujjatiga](https://core.telegram.org/bots/api) ko‘ra bitta matnli xabar 4096 belgigacha, bot yuboradigan fayl esa 50 MB gacha bo‘ladi.

## 1-usul: Google Sheets va Apps Script

Excel faylni Google Drive’ga yuklab, Google Sheets formatida oching. «Hisobot» nomli varaqda A ustunga ko‘rsatkich nomi, B ustunga qiymat yozilsin. So‘ng Extensions → Apps Script ga quyidagini qo‘ying:

```javascript
function hisobotYubor() {
  const p = PropertiesService.getScriptProperties();
  const rows = SpreadsheetApp.getActive()
    .getSheetByName('Hisobot').getDataRange().getDisplayValues();
  const text = 'Kunlik hisobot\n' +
    rows.map(r => r[0] + ': ' + r[1]).join('\n');
  const res = UrlFetchApp.fetch('https://api.telegram.org/bot' +
    p.getProperty('TOKEN') + '/sendMessage', {
    method: 'post',
    payload: { chat_id: p.getProperty('CHAT_ID'), text: text },
    muteHttpExceptions: true
  });
  if (res.getResponseCode() !== 200) {
    throw new Error('Telegram: ' + res.getContentText());
  }
}
```

`TOKEN` va `CHAT_ID` ni Project Settings dagi Script Properties ga kiriting, kodga yozmang. Funksiyani bir marta qo‘lda ishga tushirib ruxsat bering.

Jadvalni sozlash: Triggers → Add Trigger → time-driven. [Google hujjatiga](https://developers.google.com/apps-script/guides/triggers/installable) ko‘ra boshlanish vaqti biroz siljiydi: soat 9 uchun tanlangan trigger 9 va 10 oralig‘ida ishlashi mumkin, lekin har kuni bir xil vaqtni saqlaydi. Apps Script haqida [alohida qo‘llanma](/blog/google-apps-script-nima-va-qanday-ishlatiladi/) bor.

## 2-usul: Python va vazifa rejalashtiruvchi

Kompyuterda Python va `openpyxl`, `requests` kutubxonalari o‘rnatilgan bo‘lsin.

```python
import os, requests, openpyxl

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hisobot.xlsx')
wb = openpyxl.load_workbook(path, data_only=True)
ws = wb['Hisobot']
lines = [f'{a}: {"ma’lumot yo‘q" if b is None else b}'
         for a, b in ws.iter_rows(max_col=2, values_only=True) if a]
try:
    r = requests.post(
        f"https://api.telegram.org/bot{os.environ['TG_TOKEN']}/sendMessage",
        data={'chat_id': os.environ['TG_CHAT'], 'text': '\n'.join(lines)},
        timeout=30)
except requests.RequestException:
    raise SystemExit('Telegram: tarmoq xatosi') from None
if not r.ok:
    raise SystemExit(f'Telegram xatosi: {r.status_code} {r.text}')
```

Skript fayli `report.py` deb saqlanadi va jadval bilan bitta papkada turadi. `data_only=True` formulaning Excel saqlagan natijasini o‘qiydi: fayl Excel’da hisoblanib saqlanmagan bo‘lsa, qiymat bo‘sh chiqishi mumkin. Har kuni soat 9:00 da ishga tushirish uchun Windows’da [schtasks buyrug‘i](https://learn.microsoft.com/en-us/windows/win32/taskschd/schtasks) (yo‘llarni o‘zingiznikiga almashtiring): `schtasks /Create /SC DAILY /ST 09:00 /TN hisobot /TR "C:\Python\python.exe C:\hisobot\report.py"`. macOS va Linux’da `crontab -e` ga `0 9 * * * /usr/bin/python3 /home/user/hisobot/report.py` qatorini qo‘shing. `TG_TOKEN` va `TG_CHAT` ni Windows’da foydalanuvchi muhit o‘zgaruvchilariga, cron’da shu qatordan yuqoriga `TG_TOKEN=...` ko‘rinishida yozing: cron terminaldagi o‘zgaruvchilaringizni ko‘rmaydi. Python yo‘li kutubxonalar o‘rnatilgan nusxaga tegishli bo‘lsin. Kompyuter o‘chiq bo‘lsa, hisobot bormaydi.

Faylning o‘zini yuborish uchun `sendDocument` metodidan foydalaning.

## 3-usul: n8n oqimi

n8n’da jadval bo‘yicha ishga tushuvchi tugun, faylni o‘qish (masalan, OneDrive yoki Google Drive’dan), matn tayyorlash va Telegram tugunini ulang. Bir nechta manba bo‘lsa, qulay. Platforma haqida [n8n nima](/blog/n8n-biznes-uchun/), AI bilan xulosa qo‘shish haqida [AI agent bilan kunlik hisobot](/blog/ai-agent-bilan-har-kunlik-hisobot-yigishni-avtomatlashtirish/) maqolasida.

## Level Marketing tajribasi: hisobot qisqa va amalli bo‘lsin

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 30 dan ortiq brend bizga ishonadi. Mijozlarga oylik hisobotni ofisida shaxsan taqdim etamiz.

Tajribamizdan kelib chiqqan maslahat: kunlik xabarga butun jadvalni tiqmang. 5 ko‘rsatkich va bitta xulosa qatori yetadi, tafsilot faylda qolsin. Reklama hisobotida xarajat, lid soni va lid narxini yonma-yon ko‘rsating. Masalan, kabinetlarimiz bo‘yicha o‘rtacha lid klinikalarda $0,49, ta’limda $1,59, mebel va interyerda $4,39: bir xil raqam bir sohada yaxshi, boshqasida qimmat bo‘lishi mumkin.

Lidga 30 daqiqada javob berish me’yorimiz, shuning uchun «qo‘ng‘iroqsiz lidlar» qatorini ham qo‘shing. Hisobot tizimini reklama bilan bog‘lash uchun [bepul auditga yoziling](/ariza/).

Xabarni kim o‘qib, kim harakat qilishini ham oldindan kelishib oling: aks holda hisobot guruhda shunchaki ko‘rilgan bo‘lib qolaveradi.

## Matnni o‘qishga qulay qilish

Katta raqamlarni ajratib yozing, birlikni ko‘rsating, bo‘sh qatorlarni tashlab yuboring. Birinchi qatorda sana bo‘lsin, rejadan og‘ish bo‘lsa, belgi qo‘ying. Misol (shartli):

> Kunlik hisobot, 27.12
> Lidlar: 18 (reja 25)
> Qo‘ng‘iroqsiz: 4
> Sotuv: 3 ta, 2 400 000 so‘m
> Harakat: qo‘ng‘iroqsiz lidlarga 11:00 gacha chiqish

## Xatolar va himoya

- **401:** token noto‘g‘ri yoki bekor qilingan.
- **400 chat not found:** chat ID xato yoki bot guruhda yo‘q.
- **Bo‘sh qiymat:** formula hisoblanmagan yoki varaq nomi boshqa.
- **Hisobot kelmadi:** trigger o‘chgan yoki kompyuter o‘chiq.

Hisobot kelmasa sezish uchun mas’ulga «bugun xabar bo‘lmasa, ayting» degan vazifa bering. Skriptda xatoni alohida chatga yuborish ham foydali. Mijoz telefoni va ismlarini guruhga yubormang, jamlangan raqam yetadi.

## Jadvalni tayyorlash

Skript chalkashmasligi uchun alohida «Hisobot» varag‘ini yarating va unga faqat yuboriladigan qatorlarni formula bilan yig‘ing. Ma’lumot varaqlaridan to‘g‘ridan-to‘g‘ri o‘qish xavfli: xodim ustun qo‘shsa, hisobot buziladi. Varaq va ustun nomlarini o‘zgartirmaslikni jamoaga aytib qo‘ying.

Yuborishdan oldin o‘zingizga sinov chatida bir hafta yuboring, keyin guruhga o‘tkazing. Shu davrda raqamlarni asl jadval bilan solishtiring.

## Savol-javob

### Excel’ning o‘zida Telegramga yuborish tugmasi bormi?

Bunday tayyor tugmani biz ko‘rsatmaymiz; yuqoridagi uch yo‘ldan biri kerak bo‘ladi.

### Diagrammani yuborsa bo‘ladimi?

Ha, rasm yoki fayl sifatida `sendPhoto` yoki `sendDocument` orqali; rasm tayyorlash uchun qo‘shimcha qadam kerak.

### Bir necha guruhga yuborsa bo‘ladimi?

Ha, chat ID ro‘yxatini aylanib yuboring, lekin kimga nima ko‘rinishini tekshiring.

### Bot pullikmi?

Bot yaratish bepul; platforma yoki server xarajati alohida.

## Xulosa

Kichik jadval uchun Apps Script, lokal fayl uchun Python, ko‘p manba uchun n8n. Avval sinov chatiga yuboring va xato bildirishnomasini sozlang. Qaysi ko‘rsatkichlar kerakligini aniqlashda bepul audit yordam beradi.

## Shu mavzuda yana

- [Google Apps Script nima va qanday ishlatiladi: misollar](/blog/google-apps-script-nima-va-qanday-ishlatiladi/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [Haftalik hisobot namuna: 1 varaqli tayyor shablon](/blog/haftalik-hisobot-namuna/)
