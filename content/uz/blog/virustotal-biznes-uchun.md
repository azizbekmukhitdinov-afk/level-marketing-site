---
title: VirusTotal nima: fayl va havolani tekshirish, maxfiylik qoidasi
description: VirusTotal nima, shubhali havola va hisob-faktura faylini qadam-baqadam tekshirish, natijani o‘qish jadvali, APK va API haqida va nega shartnoma yuklab bo‘lmaydi.
date: 2026-12-13
slug: virustotal-biznes-uchun
type: article
tags: VirusTotal, antivirus, fishing, kiberxavfsizlik, biznes
key: virustotal-biznes-uchun
rubric: biznes
---

VirusTotal — bu bepul onlayn xizmat: u fayl, havola, domen yoki IP-manzilni bir vaqtning o‘zida 70 dan ortiq antivirus skaneri va xavfli sayt ro‘yxatlari orqali tekshiradi (rasmiy hujjatlarda shunday yozilgan). Xizmat Google’ga qarashli. Asosiy ogohlik: yuklangan fayl boshqa foydalanuvchilar va premium mijozlar uchun ochiq bo‘lishi mumkin, shuning uchun shartnoma, mijozlar bazasi va pasportni yuklamang.

## VirusTotal qanday ishlaydi va kim tekshiradi

VirusTotal o‘zi hukm chiqarmaydi. U mustaqil kompaniyalarning antivirus mexanizmlarini bitta sahifaga yig‘adi va har birining javobini ko‘rsatadi. Rasmiy «How it works» sahifasida shu aytilgan: xizmat 70 dan ortiq antivirus skaneri va URL/domen blok-ro‘yxatlari bilan ishlaydi, o‘zi esa bu mexanizmlarni targ‘ib qilmaydi, faqat ma’lumotni yig‘adi.

Tekshirishning uch usuli bor:

- **Fayl yuklash.** Brauzerda faylni tanlaysiz, xizmat uni skanerlaydi.
- **Havola (URL) yoki domen kiritish.** Fayl yuklanmaydi, faqat manzil tekshiriladi.
- **Qidiruv (hash bo‘yicha).** Faylning «barmoq izi» (hash) ma’lum bo‘lsa, faylning o‘zini yuklamasdan uni qidirib, mavjud hisobotni ko‘rasiz. Bu eng xavfsiz yo‘l.

Qo‘shimcha ravishda brauzer kengaytmalari, kompyuter uchun yuklagichlar va API bor. «VirusTotal yuklab olish» deb qidirganlar uchun: xizmatni o‘rnatish shart emas, u veb-sahifa sifatida ishlaydi. Telefon ilovalari esa VirusTotal tomonidan emas, jamoa dasturchilari tomonidan yaratilgan va rasmiy hujjatda «bular uchun javobgar emasmiz» deb ko‘rsatilgan.

## VirusTotal maxfiyligi: nimani yuklab bo‘lmaydi

Bu maqolaning eng muhim qismi. Rasmiy hujjatga ko‘ra, VirusTotal’ga yuborilgan fayl yoki havolaning asosiy natijalari yuboruvchi bilan birga tekshiruvchi hamkorlarga ham ko‘rinadi, hisobotlar ommaviy VirusTotal jamoasi bilan bo‘lishiladi, fayl yoki sahifa mazmuni esa premium mijozlarga ham berilishi mumkin ([How it works](https://docs.virustotal.com/docs/how-it-works)).

Amalda bu shuni anglatadi: yuklangan fayl «sizniki» bo‘lib qolmaydi. Quyidagi jadval qaror qabul qilishga yordam beradi.

| Fayl yoki ma’lumot | VirusTotal’ga yuklash mumkinmi |
|---|---|
| Internetdan yuklangan o‘rnatuvchi (.exe, .apk) | Ha, odatda muammo yo‘q |
| Notanish yuboruvchidan kelgan ilova, ZIP, PDF | Ha, agar ichida sizning ma’lumotingiz bo‘lmasa |
| Shartnoma, hisob-faktura, narxlar jadvali | Yo‘q |
| Mijozlar bazasi, Excel-hisobot | Yo‘q |
| Pasport, ID-karta, ERI kaliti | Yo‘q, hech qachon |
| Parollar, kalitlar, bank ma’lumotlari | Yo‘q |

Xavfsiz yo‘l: avval faylning hash’ini qidiring. Windows’da PowerShell’da `Get-FileHash fayl.pdf` buyrug‘i SHA-256 hash beradi. Uni VirusTotal qidiruviga qo‘ying: agar fayl allaqachon boshqa kishi tomonidan yuklangan bo‘lsa, hisobot darhol chiqadi va siz hech narsa yuklamaysiz. Hisobot bo‘lmasa, faqat o‘zingizga tegishli bo‘lmagan, begona fayllarni yuklang.

Agar maxfiy faylni bexosdan yuklab yuborgan bo‘lsangiz, rasmiy hujjat maxsus aloqa formasi orqali VirusTotal’ga yozishni tavsiya qiladi ([hujjat](https://docs.virustotal.com/docs/accidental-upload)). Natija kafolatlanmagan, shuning uchun boshidanoq yuklamang. Shuningdek, xizmatning alohida Private Scanning rejimi bor: u fayllarni tashqi tomonlarga bermaydi, lekin antivirus hukmlarini ham bermaydi ([Private Scanning](https://docs.virustotal.com/docs/private-scanning)). Shartlar va narx o‘zgarishi mumkin, joriy ma’lumotni rasmiy hujjatdan tekshiring.

## Shubhali havolani tekshirish: Telegram’dan kelgan xabar

«VirusTotal url» eng ko‘p qidiriladigan holat. Telegram yoki Instagram’da «to‘lov qiling», «hujjatni ko‘ring» degan havola kelsa, quyidagicha ishlang:

1. Havolani **bosmang**. Uni sichqoncha bilan bosib turib «havola manzilini nusxalash» ni tanlang (telefonda — uzoq bosish).
2. VirusTotal’ni oching, «URL» yorlig‘iga o‘ting va manzilni qo‘ying.
3. Hisobotni kuting. Natijada nechta mexanizm «xavfli» yoki «fishing» degani ko‘rinadi.
4. Domenni ham ko‘ring: sahifaning «Details» bo‘limida domen qachon ro‘yxatdan o‘tgani yozilgan bo‘lishi mumkin. Bir necha kun oldin ochilgan «bank» yoki «yetkazib berish» sayti shubhali.
5. Havola qisqartirilgan bo‘lsa (bit.ly kabi), avval to‘liq manzilni oching va shu manzilni tekshiring.
6. Natija «toza» bo‘lsa ham, parol, karta raqami yoki kod so‘ralsa, sahifaga kirmang.

Oxirgi qoida muhim: yangi yaratilgan fishing sahifasini hali hech bir mexanizm bilmasligi mumkin, shuning uchun «0 ta aniqlash» xavfsizlikni kafolatlamaydi.

## «Yetkazib beruvchi hisob-fakturasi» ilovasini tekshirish

Buxgalterga «hisob-faktura», «solishtirma dalolatnoma» yoki «shartnoma» nomli ZIP, PDF, Excel yoki .exe fayl kelganda:

1. Kengaytmaga qarang. Hisob-faktura .exe, .scr, .js yoki ikkita kengaytma (`faktura.pdf.exe`) bilan kelmasligi kerak. Windows’da kengaytmalarni ko‘rsatishni yoqing.
2. Faylni ochmasdan, hash’ini oling va VirusTotal’da qidiring.
3. Hisobot topilmasa va fayl faqat sizning hujjatingiz bo‘lmasa (masalan, kimdir yuborgan noma’lum o‘rnatuvchi), faylni yuklang. Agar ichida siz kutgan haqiqiy hisob-faktura bo‘lishi mumkin bo‘lsa, yuklamang: avval yuboruvchiga boshqa kanalda (telefon) qo‘ng‘iroq qiling.
4. Parolli arxiv kelsa va parol xabarning o‘zida yozilgan bo‘lsa, ehtiyot bo‘ling: antivirusdan o‘tmaslik uchun ko‘pincha shunday qilinadi. Arxivlar haqida [WinRAR nima: parolli arxiv, 7-Zip va xavfsiz yuklab olish](/blog/winrar-biznes-uchun/) maqolasida yozilgan.
5. Hisob-fakturani ochishdan oldin to‘lov rekvizitlari o‘zgargan bo‘lsa, telefon orqali tasdiqlatib oling. Bu fayl emas, odam orqali qilingan firibgarlik, VirusTotal uni ko‘rmaydi.

## VirusTotal natijasini qanday o‘qish kerak

Hisobotning yuqorisida «nechta mexanizmdan nechtasi aniqladi» ko‘rsatiladi, masalan 3/70. Faqat raqamga qarash xato: mexanizm nomi va aniqlash turi ham muhim.

| Natija (shartli) | Odatiy ma’no | Nima qilish |
|---|---|---|
| 0/70 | Hozircha hech kim aniqlamagan | Yangi zararli fayl bo‘lishi mumkin; manba shubhali bo‘lsa ishlatmang |
| 1–2/70, noma’lum nomlar | Ko‘pincha yolg‘on ishga tushish (false positive) | Fayl manbasini tekshiring, hisobotni keyinroq qayta tekshiring |
| 3–10/70, «Trojan», «Stealer» | Jiddiy shubha | Ochmang, o‘chiring |
| 15 va undan ko‘p | Ehtimol zararli | Ochmang; kompyuter ochilgan bo‘lsa, qadamlarga o‘ting |

Shartli misol: yetkazib beruvchi yuborgan o‘rnatuvchida 2/70 aniqlash bor, mexanizmlar «Generic» yoki «Heur» deb yozgan. Bu odatda «evristik» ogohlantirish: dastur shubhali xatti-harakatga o‘xshaydi, lekin aniq zararli deb isbotlanmagan. Qaror: o‘rnatmang, avval yetkazib beruvchiga qo‘ng‘iroq qiling va rasmiy saytdan yuklang.

Agar sizning o‘z faylingiz yolg‘on aniqlansa, rasmiy hujjat quyidagicha yo‘l ko‘rsatadi: «Reanalyse» tugmasini bosing, so‘ng aniqlagan antivirus kompaniyasiga to‘g‘ridan-to‘g‘ri murojaat qiling, chunki VirusTotal uchinchi tomon aniqlashlarini o‘zgartira olmaydi ([false positive](https://docs.virustotal.com/docs/false-positive)).

## VirusTotal APK va API: biznes uchun cheklovlar

**VirusTotal APK.** Rasmiy hujjatga ko‘ra, xizmat ikkilik kontentning har qanday turini, jumladan Android APK fayllarini skanerlaydi ([hujjat](https://docs.virustotal.com/docs/file-types)). Yetkazib beruvchi «ilovamizni telefoningizga o‘rnating» deb .apk yuborsa, uni avval tekshiring. Lekin Google Play’dan tashqari o‘rnatish o‘zi xavfli, shuning uchun «toza» natija ham kafolat emas.

**VirusTotal API.** Ro‘yxatdan o‘tgan har kim API kalit olishi mumkin. Lekin ommaviy API cheklangan: odatiy holda daqiqada 4 ta so‘rov, va rasmiy shartlarga ko‘ra uni tijoriy mahsulot yoki xizmatda ishlatish mumkin emas hamda antivirus o‘rnini bosuvchi sifatida ham qo‘llab bo‘lmaydi ([API overview](https://docs.virustotal.com/docs/api-overview)). Agar sizning dasturingiz yoki xizmatingiz fayllarni avtomatik tekshirishi kerak bo‘lsa, pullik tarif va shartlarni VirusTotal bilan aniqlang.

**Sun’iy intellekt.** Xizmatning rasmiy hujjatlarida AI bo‘limi (VirusTotal AI) bor: u fayl, URL, domen va IP bo‘yicha ma’lumotni AI-mijozlarga beradi. Xizmatning o‘zida tasdiqlangan boshqa AI imkoniyatlari haqida bu yerda yozilmaydi. Amaliy usul: hisobot matnini (faqat havola va aniqlash nomlari, ichki ma’lumotsiz) ChatGPT, Claude yoki Gemini’ga qo‘yib, xodimga sodda tilda tushuntirishni so‘rash mumkin. Mijoz va shartnoma ma’lumotini AI’ga ham yubormang.

## Level Marketing tajribasi: reklama kabinetlari xavfsizligi tekshiruvdan boshlanadi

Level Marketing — Toshkentdagi marketing agentligi, bozorda 3 yildan beri ishlaymiz, jamoamizda 25 dan ortiq mutaxassis bor. Meta reklama kabinetlarida 600 000 dollardan ortiq reklama byudjetini boshqarganmiz, shuning uchun bir narsani aniq bilamiz: reklama hisobiga kirish — bu pul bilan bog‘liq kalit.

Shundan amaliy qoidalar:

- **Reklama va Business Manager’ga kirish uchun alohida kompyuter yoki brauzer profili ajrating.** Notanish fayllarni va havolalarni shu kompyuterda ochmang.
- **Mijozlardan kelgan «brif», «logotip», «kreativ» arxivlarini avval hash bo‘yicha qidiring.** Agar hisobot bo‘lmasa va fayl sizning ma’lumotlaringizni o‘z ichiga olmasa, tekshiruvdan o‘tkazing.
- **Lidlarga 30 daqiqa ichida javob berish** bizning qoidamiz. Zararlangan kompyuter CRM yoki Telegram’ni to‘xtatib qo‘ysa, shu muddat buziladi, shuning uchun zaxira kompyuter va kirish usulini oldindan belgilang.
- **Oylik hisobotni mijoz ofisida shaxsan taqdim etamiz.** Bunday uchrashuv uchun olib kelinadigan fayllarni ham yo‘lda tekshirilgan USB emas, o‘z bulutingizdan oching.

| Reklama xavfsizligi qatlami | Kimga tegishli |
|---|---|
| Fayl va havola tekshiruvi (VirusTotal) | Har bir xodim |
| Antivirus va yangilanishlar | Ofis va IT |
| Ikki bosqichli kirish, kirish huquqlari | Reklama kabineti egasi |
| Parolli arxiv va zaxira | Buxgalter, menejer |

Hisob xavfsizligi bo‘yicha batafsil reja: [Biznes akkaunt xavfsizligi: Instagram va Telegram himoyasi](/blog/biznes-akkaunt-xavfsizligi/). Ofis va reklama xavfsizligini birga ko‘rib chiqish uchun [bepul audit uchun ariza qoldiring](/ariza/).

## Fishingdan himoya: xodimlar uchun 6 qoida

1. **Bosishdan oldin to‘xtang.** «Shoshilinch», «blok qilinadi», «oxirgi imkoniyat» degan xabar — signal.
2. **Domenni o‘qing.** `kapitalbank.uz` va `kapital-bank.top` bir narsa emas. Bank va davlat xizmatlariga faqat o‘zingiz saqlagan manzildan kiring.
3. **Havola va faylni VirusTotal’da tekshiring**, lekin shaxsiy ma’lumotli faylni yuklamang.
4. **Kod, parol va karta raqamini hech kimga bermang,** hatto «bank xodimi» yoki «direktor» yozsa ham. Direktor so‘rasa, telefon qiling.
5. **Kengaytmalarni ko‘rsating.** `.exe`, `.scr`, `.js`, `.apk` fayllarni «hujjat» deb ochmang.
6. **Gumon bo‘lsa, kompyuterni tarmoqdan uzing** va mas’ul shaxsga xabar bering; parollarni boshqa qurilmadan o‘zgartiring.

Parollarni tartibga solish uchun [Bitwarden nima: jamoa uchun parol menejeri, narx va qoidalar](/blog/bitwarden-biznes-uchun/) yoki [KeePass nima: bepul parol menejeri, KeePassXC va jamoa ishi](/blog/keepass-biznes-uchun/) maqolalarini ko‘ring.

## VirusTotal antivirusning o‘rnini bosmaydi

Cheklovlar:

- U **bir martalik tekshiruv**, fonda doimiy himoya emas.
- Yangi, hali ma’lum bo‘lmagan zararli fayl «0 ta aniqlash» bilan o‘tishi mumkin.
- U **odamni aldashni** ko‘rmaydi: zararsiz PDF ichidagi «yangi rekvizitlar» ham firibgarlik.
- Havola tekshiruvi va xuddi shu kompaniyaning o‘rnatilgan antivirusi har doim bir xil natija bermaydi: rasmiy yordam bo‘limida bu alohida savol sifatida ko‘rib chiqilgan.

Shuning uchun kompyuterlarda doimiy antivirus bo‘lishi kerak. Mahsulotlarni neytral mezonlar bo‘yicha solishtirish: [Kaspersky nima: kichik ofis uchun himoya, bepul vositalar va reja](/blog/kaspersky-biznes-uchun/), [ESET NOD32 nima: ofis uchun mahsulotlar, kalit va baza xavfi](/blog/eset-nod32-biznes-uchun/), [Dr.Web nima: CureIt, biznes mahsulotlari va zararlangan PC](/blog/dr-web-biznes-uchun/).

## Savol-javob

### VirusTotal ishonchlimi?

Xizmat o‘zi hukm chiqarmaydi, u ko‘plab antivirus kompaniyalari natijasini yig‘adi. Ishonchli yordamchi, lekin yakuniy qaror emas: «toza» natija xavfsizlik kafolati emas, «1–2 aniqlash» esa ko‘pincha yolg‘on signal.

### VirusTotal’ga yuborilgan faylni boshqalar ko‘ra oladimi?

Rasmiy hujjatga ko‘ra, ha: hisobotlar ommaviy jamoa bilan bo‘lishiladi, fayl mazmuni esa premium mijozlarga berilishi mumkin. Shuning uchun shartnoma va shaxsiy hujjatlarni yuklamang.

### VirusTotal bepulmi, kompaniya uchun ishlatsa bo‘ladimi?

Veb-sahifa orqali tekshirish oddiy foydalanuvchi uchun bepul. Rasmiy hujjatda xizmat tijoriy bo‘lmagan foydalanish uchun bepul ekani aytilgan, shuning uchun avtomatlashtirish va API haqida joriy shartlarni o‘qing va kerak bo‘lsa, VirusTotal’dan so‘rang.

### Natijada 1–2 ta aniqlash bor, o‘rnatsam bo‘ladimi?

Faylning manbasiga qarang. Agar dastur rasmiy saytdan bo‘lsa va aniqlashlar «Generic» tipida bo‘lsa, ehtimol yolg‘on signal. Notanish manba bo‘lsa, o‘rnatmang.

## Xulosa

VirusTotal — bu «ikkinchi fikr» xizmati: havola va noma’lum faylni tekshirish uchun tez va bepul, lekin maxfiy fayllar uchun mos emas va antivirusning o‘rnini bosmaydi. Qoidani yozib qo‘ying: avval hash, so‘ng yuklash, maxfiy hujjat esa hech qachon. Ofisingizning reklama va hisob xavfsizligini baholashni xohlasangiz, Level Marketing’ning bepul auditiga murojaat qiling.

## Shu mavzuda yana

- [Kaspersky nima: kichik ofis uchun himoya, bepul vositalar va reja](/blog/kaspersky-biznes-uchun/)
- [ESET NOD32 nima: ofis uchun mahsulotlar, kalit va baza xavfi](/blog/eset-nod32-biznes-uchun/)
- [Dr.Web nima: CureIt, biznes mahsulotlari va zararlangan PC](/blog/dr-web-biznes-uchun/)
