---
title: Google Sheets ga ChatGPT ni ulash yo‘llari: 3 usul
description: Google Sheets ga ChatGPT ni ulash yo‘llari: rasmiy qo‘shimcha, faylni chatga yuklash va API bilan Apps Script. O‘rnatish qadamlari, xarajat va xavfsizlik.
date: 2026-12-27
slug: google-sheets-ga-chatgpt-ni-ulash-yollari
type: article
tags: ChatGPT, Google Sheets, Apps Script, avtomatlashtirish
key: google-sheets-ga-chatgpt-ni-ulash-yollari
rubric: biznes
cohort: biz3
---

Google Sheets ga ChatGPT ni ulashning uch yo‘li bor: OpenAI ning rasmiy “ChatGPT” qo‘shimchasini o‘rnatish, jadvalni fayl sifatida chatga yuklash yoki Apps Script orqali OpenAI API ga so‘rov yuborish. Ko‘pchilikka birinchi usul yetadi; API faqat takrorlanadigan avtomatik ishlar uchun kerak.

## Qaysi usulni tanlash kerak

Tanlov ish qanchalik tez-tez takrorlanishiga bog‘liq.

| Usul | Qachon mos | Alohida to‘lov | Kod |
|---|---|---|---|
| Rasmiy qo‘shimcha | Jadval ichida savol berish, formula, tozalash | ChatGPT tarifi limiti | Yo‘q |
| Faylni yuklash | Bir martalik tahlil | ChatGPT tarifi limiti | Yo‘q |
| API + Apps Script | Yuzlab qatorni bir xil qoida bilan qayta ishlash | API alohida hisoblanadi | Ha |

## Rasmiy qo‘shimchani o‘rnatish

Qo‘shimcha Google Workspace Marketplace da [OpenAI nomidan joylangan](https://workspace.google.com/marketplace/app/chatgpt/870214997678) va [yordam sahifasiga](https://help.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets) ko‘ra Free, Go, Plus, Pro hamda biznes tariflarida ishlaydi (2026-yil dekabr holatiga). Bepul va Go tariflarida foydalanish cheklangan.

1. Marketplace dan ChatGPT ni o‘rnating va ruxsatlarni o‘qib chiqing.
2. Google Sheets ni oching.
3. Kengaytmalar menyusidan ChatGPT ni oching.
4. O‘z OpenAI hisobingiz bilan kiring va o‘ng paneldan so‘rov yozing.

Marketplace da bir xil nomli boshqa qo‘shimchalar ko‘p. Ishlab chiquvchi OpenAI ekanini tekshiring. Muhim farq: jadvaldagi suhbatlar ChatGPT tarixiga qo‘shilmaydi va ChatGPT xotirasidan foydalanmaydi. Korporativ hisobda qo‘shimchani administrator yoqishi kerak bo‘lishi mumkin.

## Panelda nima so‘rash mumkin

So‘rovda varaq nomi, ustun va natija qayerga yozilishini ayting.

- `"Lidlar" varag‘ida C ustunidagi telefonlarni bitta formatga keltiruvchi formulani D ustuniga yoz.`
- `"Sotuv" varag‘i bo‘yicha oy va filial kesimida yangi varaqda jamlanma tuz. Asl ma’lumotga tegma.`
- `F2 katakdagi formulani oddiy tilda tushuntir va xato chiqishi mumkin bo‘lgan holatlarni ayt.`
- `B ustunidagi izohlarni “narx”, “yetkazib berish”, “sifat”, “boshqa” toifalariga ajrat.`

O‘zgartirishdan oldin jadval nusxasini yarating. Formulalarni AI bilan yozish usullari [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/) maqolasida kengroq.

## Level Marketing tajribasi: lid jadvalidan nimani kutish kerak

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 30 dan ortiq brend ishonchi. Lid jadvali bizga yaqin mavzu, chunki lidga 30 daqiqa ichida javob berish — biz amal qiladigan qoida. Jadvaldagi AI izohlarni saralab berishi mumkin, lekin mijozga qo‘ng‘iroq qilmaydi.

Shu sababli maslahatimiz: avval jadvalda “tushgan vaqt”, “birinchi aloqa vaqti”, “mas’ul” va “holat” ustunlarini oching. Keyin AI dan 30 daqiqadan kechikkan qatorlarni ajratadigan formula so‘rang. O‘zimizning CRM da sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni eslatadigan AI yordamchi bor — ya’ni nazoratni odam xotirasiga qoldirmaslik kerak. Reklamadan kelayotgan arizalar qayerda yo‘qolayotganini ko‘rish uchun [bepul auditga yoziling](/ariza/). Jadvalga yangi ustun qo‘shishdan oldin uni kim to‘ldirishini ham belgilang, aks holda eng aqlli formula ham bo‘sh kataklarni hisoblaydi.

## API va Apps Script orqali ulash

Bu usulda jadval o‘zi OpenAI ga so‘rov yuboradi. API to‘lovi ChatGPT obunasidan [alohida hisoblanadi](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform): Plus sotib olish API ni bepul qilmaydi. O‘zbekistondan to‘lov va xizmat mavjudligini rasmiy sahifadan tekshiring.

Jadvalda Kengaytmalar → Apps Script ni oching va quyidagi funksiyani qo‘ying. Kalitni kodga yozmang: loyiha sozlamalaridagi Script Properties ga `OPENAI_KEY` nomi bilan saqlang, `MODEL` ga esa rasmiy hujjatdagi amaldagi model nomini yozing.

```
function askAI(prompt) {
  const p = PropertiesService.getScriptProperties();
  const res = UrlFetchApp.fetch('https://api.openai.com/v1/responses', {
    method: 'post',
    contentType: 'application/json',
    headers: {Authorization: 'Bearer ' + p.getProperty('OPENAI_KEY')},
    payload: JSON.stringify({model: p.getProperty('MODEL'), input: prompt})
  });
  const data = JSON.parse(res.getContentText());
  return data.output.flatMap(o => o.content || []).map(c => c.text || '').join('');
}
```

Katakda `=askAI("Izohni toifala: " & A2)` deb chaqiriladi. Diqqat: jadval funksiyasi [30 soniyagacha](https://developers.google.com/apps-script/guides/services/quotas) ishlaydi, va har bir qayta hisoblash yangi pullik so‘rov bo‘lishi mumkin. Tayyor natijani “faqat qiymat” qilib joylang. Yuzlab qator uchun funksiya o‘rniga menyudan ishga tushadigan skript yozing.

## Xarajat va xavfsizlikni nazorat qilish

- API hisobida xarajat chegarasini qo‘ying va avval 10 qatorda sinang.
- Kalit yozilgan jadvalni begonalarga tahrir huquqi bilan bermang: skriptni ko‘rgan odam uni ishlatishi mumkin.
- Telefon, pasport va karta ma’lumotlarini so‘rovga qo‘shmang.
- Javoblarni tasodifiy tanlab qo‘lda tekshiring.

Maxfiylik qoidalari: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## Ulashda uchraydigan odatiy muammolar

Muammolarning aksariyati ruxsat, hisob yoki jadval tuzilishi bilan bog‘liq. Quyidagi jadval tezda sababni topishga yordam beradi.

| Belgi | Ehtimoliy sabab | Nima qilish kerak |
|---|---|---|
| Menyuda ChatGPT ko‘rinmaydi | Qo‘shimcha o‘rnatilmagan yoki boshqa Google hisobi ochiq | Hisobni tekshirib, sahifani yangilang |
| Kirish rad etiladi | Administrator ruxsat bermagan | Ish joyi administratoriga murojaat qiling |
| API so‘rovi 401 xatosi beradi | Kalit noto‘g‘ri yoki saqlanmagan | Script Properties dagi nom va qiymatni tekshiring |
| So‘rov 429 xatosi beradi | Limit yoki balans tugagan | API hisobidagi limit va to‘lovni ko‘ring |
| Natija noto‘g‘ri ustunga yozildi | So‘rovda manzil aytilmagan | Varaq va katak manzilini aniq yozing |

Google brauzerda bir nechta hisob ochiq bo‘lsa, qo‘shimchalar chalkashishi mumkin. Bunday holatda faqat kerakli hisob qolgan alohida brauzer profilida sinab ko‘ring.

## Savol-javob

### ChatGPT ni Google Sheets da bepul ishlatsa bo‘ladimi?

Rasmiy qo‘shimcha bepul tarifda ham ishlaydi, lekin foydalanish limiti bor. API usuli esa alohida pullik.

### Uchinchi tomon qo‘shimchalari xavflimi?

Har biri o‘z ruxsatlari va narxiga ega. O‘rnatishdan oldin ishlab chiquvchi, ma’lumot qayerga yuborilishi va maxfiylik siyosatini o‘qing.

### Qo‘shimcha jadvaldagi ma’lumotni ko‘radimi?

Ha, ishlashi uchun tegishli mazmun OpenAI va Google ga yuborilishi mumkin. Maxfiy jadvalda ishlatishdan oldin ruxsat oling.

### Kod bilmasam, API usulini qilsam bo‘ladimi?

Kichik funksiyani tushuntirib berishni ChatGPT dan so‘rash mumkin, ammo kalit va xarajatni nazorat qiladigan mas’ul odam bo‘lsin.

## Xulosa

Avval rasmiy qo‘shimchani nusxa jadvalda sinab ko‘ring. Bir xil ish har kuni yuzlab qatorda takrorlansa, API usulini o‘ylang va xarajatni oldindan cheklang. Skriptlar qanday ishlashini bilish uchun [Google Apps Script](/blog/google-apps-script-nima-va-qanday-ishlatiladi/) maqolasini o‘qing.

## Shu mavzuda yana

- [Google Apps Script nima va qanday ishlatiladi: misollar](/blog/google-apps-script-nima-va-qanday-ishlatiladi/)
- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
