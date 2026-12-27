---
title: Claude ni Google Drive va Gmail ga ulash: qadamlar
description: Claude ni Google Drive va Gmail ga ulash: qayerdan yoqiladi, nimalarni o‘qiy oladi va o‘zgartira oladi, xavfsizlik sozlamalari va tayyor promptlar.
date: 2026-12-27
slug: claude-ni-google-drive-va-gmail-ga-ulash
type: article
tags: Claude, Google Drive, Gmail, AI ulanishlar
key: claude-ni-google-drive-va-gmail-ga-ulash
rubric: biznes
cohort: biz3
---

Claude ni Google Drive va Gmail ga ulash uchun Claude’dagi konnektorlar (Connectors) bo‘limida Google akkauntingizni tanlab, ruxsat berasiz. Shundan keyin Claude xatlarni qidiradi, javob qoralamasini tayyorlaydi, Drive’dagi hujjatlarni topadi va o‘qiydi. [Rasmiy yordam sahifasiga](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) ko‘ra, 2026-yil dekabr holatiga bu konnektorlar Claude va Claude Desktop’ning barcha foydalanuvchilariga ochiq.

## Ulash qadamlari

Ulash bir necha daqiqalik ish va alohida dastur talab qilmaydi.

1. [claude.ai](https://claude.ai/) yoki Claude Desktop’ni oching.
2. Chat oynasidagi «+» tugmasini bosing va Connectors bandini tanlang.
3. Gmail yoki Google Drive konnektorini yoqing.
4. Google kirish oynasida kerakli akkauntni tanlang va ruxsatlarni o‘qib chiqing.
5. Sinov so‘rovi bering: «O‘tgan haftada yetkazib beruvchidan kelgan xatlarni top».

Jamoa (Team) va Enterprise tariflarida yangi tashkilotlarda konnektorlar ko‘pincha yoqilgan bo‘ladi. Yoqilmagan bo‘lsa, avval tashkilot egasi (Owner) ularni sozlamalarda yoqadi. Kompaniyangiz Google Workspace ishlatsa va ulanish bloklansa, Workspace administratori admin.google.com’da Claude ilovasini ishonchli deb belgilashi kerak bo‘lishi mumkin.

## Claude nima qila oladi va nimani qila olmaydi

Claude faqat ulagan akkauntingiz ko‘ra oladigan ma’lumotga kiradi, begona fayllarga ruxsat qo‘shilmaydi.

| Vazifa | Gmail | Google Drive |
|---|---|---|
| Qidirish va o‘qish | Xatlar, biriktirmalar (taxminan 12 MB gacha) | Docs, Sheets, Slides, PDF, rasm va Office fayllari |
| Yaratish | Qoralama, javob, yo‘naltirish | Papka, fayl yuklash |
| O‘zgartirish | Yorliq va zanjirlarni tartiblash | Ulashish, ko‘chirish, o‘chirish — faqat Claude o‘zi yaratgan fayllarda |
| Jo‘natish | Standart holatda sizdan tasdiq so‘raydi | — |

Drive’dan faylni o‘qiganda Claude faqat matnni oladi: hujjat ichidagi rasmlar qayta ishlanmaydi. Google Docs, Sheets va Slides’ni chat yonidagi panelda jonli tahrirlash uchun alohida Docs, Sheets va Slides konnektorlari bor.

## Tayyor promptlar

Aniq davr, mavzu va natija shakli aytilgan so‘rov yaxshiroq ishlaydi.

1. «Oxirgi 7 kunda javob berilmagan mijoz xatlarini topib, jadval qil: kimdan, mavzu, nima so‘rayapti.»
2. «Shu xat zanjiriga muloyim javob qoralamasi yoz. Narx va muddatni o‘zingdan qo‘shma.»
3. «Drive’dan dekabr hisobotini top va asosiy xulosalarni 5 bandda ayt, qaysi fayldan olganingni ko‘rsat.»
4. «Shartnoma shablonidagi bo‘sh joylar ro‘yxatini chiqar.»

Natijani manba bo‘yicha tekshiring: Claude javobida qaysi xat yoki hujjatdan olganini ko‘rsatadi, havolani ochib, raqam va sanalarni solishtiring.

## Bir ish kunlik misol (shartli)

Kichik ulgurji savdo kompaniyasini tasavvur qiling: buyurtmalar Gmail’ga, narxnoma va shartnomalar Drive’ga tushadi. Ertalab menejer «kechadan beri javob berilmagan buyurtma xatlarini top» deb so‘raydi. Claude ro‘yxat beradi, menejer uchta xatni ochib tekshiradi. Keyin «narxnomadan shu mahsulot narxini top va javob qoralamasi yoz» deydi. Qoralamadagi narxni menejer fayl bilan solishtiradi va o‘zi jo‘natadi.

Bu yerda Claude qidirish va yozishni tezlashtiradi, qaror va mas’uliyat odamda qoladi. Sinov uchun bir hafta shu bitta zanjirni ishlating, so‘ng nechta xat o‘z vaqtida javob olganini sanang.

## Level Marketing tajribasi: hujjat ulashdan oldin tartib

Level Marketing — Toshkentdagi marketing agentligi: jamoada 25 dan ortiq mutaxassis bor, 30 dan ortiq brend bizga ishonadi. O‘z CRM tizimimizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadigan AI yordamchi bor. Shu yo‘nalishdan kelib chiqib maslahatimiz: AI’ga butun pochtani «tartibga sol» deb berishdan oldin bitta tor vazifani tanlang, masalan javobsiz qolgan arizalarni topish.

Mijozga tez javob berish biz uchun ham muhim: arizaga 30 daqiqa ichida javob berishni maqsad qilganmiz. AI qoralama tayyorlashda yordam beradi, lekin jo‘natishdan oldin odam o‘qisin. Pochta va Drive’da mijoz telefonlari bo‘lsa, kimning akkaunti ulanayotganini va kim ruxsat berganini yozib qo‘ying.

Reklama arizalari yo‘qolib qolayotgan bo‘lsa, [bepul auditga yoziling](/ariza/).

## Xavfsizlik va maxfiylik

Konnektor ulashdan oldin ma’lumot qayoqqa borishini bilib oling.

- Claude Gmail yoki Drive’dan olgan ma’lumot Anthropic serverlarida o‘sha chat bilan birga saqlanadi; chatni o‘chirsangiz, u ham o‘chadi.
- Anthropic konnektor ma’lumotida model o‘rgatmasligini yozgan. Lekin shaxsiy tariflarda chatlaringizdan o‘qitishga ruxsat bergan bo‘lsangiz, xatdan nusxalab qo‘ygan matningiz va Claude javoblaridagi ma’lumot ishlatilishi mumkin.
- Standart holatda jo‘natish kabi amallar tasdiq so‘raydi. Auto rejimida so‘ramasdan bajarilishi mumkin, shuning uchun muhim pochtada qo‘lda tasdiqlash rejimini qoldiring.
- Begona xat ichida AI uchun yashirin ko‘rsatma bo‘lishi mumkin. Claude kutilmagan amal taklif qilsa, rad eting.

Ulanishni uzish uchun Claude’dagi konnektor sahifasida Disconnect tugmasini bosing yoki Google akkauntingizning ulanishlar bo‘limidan Claude’ni olib tashlang.

## Claude javob topa olmasa nima qilish kerak

Ko‘pincha sabab so‘rovning umumiyligi yoki fayl tuzilishida bo‘ladi. So‘rovga jo‘natuvchi, sana oralig‘i va kalit so‘zni qo‘shing. Juda katta pochtada bir nechta so‘rov ketishi va sekinlashishi mumkin, ayrim murakkab Gmail filtrlari ishlamasligi mumkin. «Drive bilan qayta ulaning» kabi xato chiqsa, konnektorni uzib, qaytadan ulang. Skan qilingan yoki rasm shaklidagi hujjatdan matn olinmasligi mumkin, bunday faylni matnli nusxaga aylantiring.

## Jamoada ulashdan oldin kelishib oling

Konnektorni har bir xodim o‘z akkaunti bilan ulaydi. Shuning uchun bitta sahifalik qoida yozing:

1. Qaysi akkaunt ulanadi — faqat ish pochtasi.
2. Qaysi papkalarda shaxsiy ma’lumot bor va ularni kim ko‘ra oladi.
3. Claude tayyorlagan xatni kim o‘qib jo‘natadi.
4. Xodim ishdan ketganda ulanishni kim uzadi.

Drive’da ortiqcha ulashilgan fayllar bo‘lsa, AI ularni ham topadi: ulashdan oldin ruxsatlarni tozalang.

## Savol-javob

### Bepul tarifda ulasa bo‘ladimi?

Ha, rasmiy sahifaga ko‘ra Gmail, Calendar va Drive konnektorlari barcha foydalanuvchilarga ochiq. Xabar limitlari tarifga qarab farq qiladi.

### Claude mening nomimdan xat jo‘natadimi?

Jo‘nata oladi, lekin Auto rejimidan tashqarida standart holatda har safar tasdiq so‘raydi.

### Nega Claude Drive’dagi faylimni o‘chira olmadi?

U faqat o‘zi yaratgan fayllarni ulashadi, ko‘chiradi va o‘chiradi. Boshqa fayllarni Drive’ning o‘zida o‘zgartiring.

### Bir nechta Google akkaunt ulash mumkinmi?

Claude faqat ulangan akkaunt ma’lumotini ko‘radi. Ish uchun qaysi akkaunt kerakligini ulash paytida tanlang.

## Xulosa

Ulash oson, asosiysi — tartib: ish akkaunti, tor vazifa, qo‘lda tasdiqlash va manbani tekshirish. Arizalar pochta va jadvallarda sochilib ketgan bo‘lsa, avval jarayonni tartibga soling, yordam kerak bo‘lsa [bepul auditdan boshlang](/ariza/). Tariflar haqida: [Claude narxi](/blog/claude-narxi/).

## Shu mavzuda yana

- [Claude’dan foydalanish: biznes uchun amaliy qo‘llanma](/blog/claude-dan-foydalanish/)
- [Google Drive nima: biznes uchun papka shabloni va ruxsatlar](/blog/google-drive-biznes-uchun/)
- [Gmail nima: o‘z domeni pochtasi, 5 kishilik jamoa sozlamasi](/blog/gmail-biznes-uchun/)
