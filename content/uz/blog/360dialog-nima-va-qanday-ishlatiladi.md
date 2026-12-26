---
title: 360dialog nima va qanday ishlatiladi: WhatsApp API
description: 360dialog — WhatsApp Business API’ni ulab beruvchi xizmat. Tariflar, kerakli hujjat va raqam, ulash qadamlari va oylik xarajat hisobi.
date: 2026-12-26
slug: 360dialog-nima-va-qanday-ishlatiladi
type: article
tags: 360dialog, whatsapp api, chatbot, crm, mijozlar bilan aloqa
key: 360dialog-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

360dialog — kompaniya raqamini WhatsApp Business Platform (API)ga ulab beruvchi xizmat. U orqali bir raqamga bir necha operator, CRM va chatbot ulanadi. Xizmat oylik to‘lovli, xabarlar uchun Meta haqi alohida olinadi. Oddiy kichik do‘konga ko‘pincha bepul WhatsApp Business ilovasi yetadi.

## 360dialog nima uchun kerak

360dialog ilova emas, balki «quvur»: mijoz WhatsApp’da yozadi, xabar API orqali sizning CRM yoki botingizga tushadi. Shuning uchun u quyidagi holatlarda kerak bo‘ladi:

- bitta raqamga bir nechta menejer javob berishi kerak;
- suhbatlar CRM’da saqlanishi va kim javob bermayotgani ko‘rinishi kerak;
- buyurtma holati, navbat eslatmasi kabi xabarlar avtomatik ketishi kerak;
- [chatbot](/blog/chatbot-nima/) oddiy savollarga o‘zi javob berishi kerak.

Bitta telefondan o‘zingiz javob bersangiz, API ortiqcha xarajat bo‘ladi. Farqi haqida [WhatsApp Business: O‘zbekistondagi kompaniya uchun qachon kerak](/blog/whatsapp-business/) maqolasida yozilgan.

## 360dialog narxi: tariflar

Rasmiy [narx sahifasiga](https://360dialog.com/pricing) ko‘ra to‘lov har bir raqam uchun olinadi (2026-yil dekabr holatiga):

| Tarif | Oyiga, bir raqam | Nimasi bilan farq qiladi |
|---|---|---|
| Regular | €49 | API, 24/7 yordam (birinchi javob 4 soatgacha), Zapier, Make, n8n |
| Premium | €99 | tezroq yordam (30 daqiqagacha), inbox va boshqa qo‘shimchalar |
| Scale | €500 | katta hajm uchun baholash va ekspert yordami |

Bu summaga Meta’ning WhatsApp xabarlari uchun to‘lovi kirmaydi. U xabar turi va mijozning mamlakatiga qarab o‘zgaradi: joriy stavkani [WhatsApp narx sahifasidan](https://business.whatsapp.com/products/platform-pricing) tekshiring. Regular va Premium’ni 6 yoki 12 oylik to‘lov bilan ham olish mumkin, shartlarini o‘sha sahifadan ko‘ring.

## 360dialog’ni qanday ulash kerak

Ulash «Embedded Signup» oynasi orqali bo‘ladi. [Rasmiy hujjat](https://docs.360dialog.com/docs/hub/embedded-signup) bo‘yicha oldindan tayyorlang:

1. 360dialog akkaunti.
2. Biznes telefon raqami — SMS yoki qo‘ng‘iroq orqali tasdiqlash kodini qabul qila olishi shart.
3. Meta biznes portfeli va unda to‘liq administrator huquqi.
4. Portfeldagi ma’lumotlar: yuridik nom, manzil, telefon va ishlayotgan HTTPS sayt.

Ma’lumot chala bo‘lsa, akkaunt cheklanishi mumkin, shuning uchun sayt va rekvizitlarni oldin tartibga keltiring. Raqam WhatsApp Business ilovasida ishlatilayotgan bo‘lsa, «coexistence» rejimi ilova va API’ni birga qoldirishi mumkin; shartlarini hujjatdan tekshiring. Sinab ko‘rish uchun [hujjatlarda](https://docs.360dialog.com/docs) bepul sandbox ham bor. O‘zbekistondan ro‘yxatdan o‘tish va to‘lovni rasmiy sahifada ulashdan oldin aniqlang.

## Level Marketing tajribasi: xabar emas, javob tezligi sotadi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi, 30 dan ortiq brend bizga ishonadi. API’ni ulash o‘z-o‘zidan sotuvni oshirmaydi: u faqat murojaatlarni bir joyga yig‘adi. Bizning standartimiz — lidga 30 daqiqa ichida javob berish. O‘z CRM’imizda AI yordamchi savdo qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlarni jamoaga eslatadi.

Mebel sohasida reklama kabinetlarimiz bo‘yicha DM’ga yozgan bitta mijoz taxminan 1,2 dollar turadi. Har bir javobsiz suhbat shu pulning yo‘qolgani. Shuning uchun maslahatimiz: xizmatni tanlashdan oldin kim, qaysi soatda va qancha vaqt ichida javob berishini yozib qo‘ying, keyin texnikani ulang. Reklama va murojaatlar yo‘lini birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Oylik xarajat: shartli misol

Toshkentdagi o‘quv markazi Regular tarifini oldi deylik. Meta to‘lovi 40 € bo‘ldi deb faraz qilamiz (shartli son):

| Modda | Oyiga |
|---|---|
| 360dialog Regular | €49 |
| Meta xabar to‘lovlari (shartli) | €40 |
| CRM yoki inbox xizmati | tanlangan dasturga qarab |
| Jami (CRM’siz) | €89 |

So‘mga o‘tkazishda [Markaziy bank kursini](https://cbu.uz) oling. Taqqoslang: shu pulga qancha yo‘qolgan arizani qaytarishingiz kerakligini hisoblang.

## Ulashdan keyin yuboriladigan shablonlar: nusxa oling

Suhbatni biznes birinchi bo‘lib boshlasa, Meta tasdiqlagan shablon kerak. Quyidagi uch matnni o‘zingizga moslab, tasdiqlashga yuboring:

| Holat | Shablon matni |
|---|---|
| Ariza qabul qilindi | «Assalomu alaykum, {ism}! Arizangizni oldik. Menejerimiz {vaqt} gacha yozadi.» |
| Yozilish eslatmasi | «{ism}, ertaga soat {vaqt} da sizni kutamiz. Manzil: {manzil}. Kela olmasangiz, shu yerga yozing.» |
| Buyurtma tayyor | «{ism}, {raqam}-buyurtmangiz tayyor. Olib ketish vaqti: {vaqt}.» |

Shablonda ortiqcha va’da, bosim va katta harflar bilan yozilgan chaqiriq bo‘lmasin. Mijoz «to‘xtating» desa, ro‘yxatdan chiqaring: shikoyatlar ko‘paysa, raqam sifati pasayadi va yuborish imkoniyati cheklanadi.

## Ulashda ko‘p uchraydigan xatolar

- shaxsiy raqamni ulash va xodim ketganda nazoratni yo‘qotish;
- Meta portfelini pudratchi nomiga ochish: egasi siz bo‘lishingiz kerak;
- javob tartibini belgilamay, faqat bot o‘rnatish;
- botda «odam bilan gaplashish» yo‘lini qoldirmaslik;
- oylik xarajatda faqat obunani hisoblab, xabar to‘lovini unutish.

Birinchi haftada oddiy jurnal yuriting: nechta murojaat keldi, nechtasiga o‘z vaqtida javob berildi, nechtasi sotuvga aylandi. Shu uch raqam xizmat o‘zini oqlayotganini ko‘rsatadi.

## Muqobillar

- **WhatsApp Business ilovasi** — bepul, bir-ikki odam uchun.
- **Boshqa API provayderlari yoki Meta’ning Cloud API’si** — dasturchi bo‘lsa, to‘g‘ridan-to‘g‘ri ulash mumkin.
- **Telegram bot** — mijozlaringiz asosan Telegram’da bo‘lsa, avval shuni qiling.

Bir nechta kanaldan kelgan mijozni bitta joyda yuritish haqida [Omnikanal marketing nima: barcha kanallarda yagona tajriba](/blog/omnikanal-marketing/) maqolasini o‘qing.

## Kimga kerak emas

Kuniga bir necha xabar keladigan usta yoki kichik do‘konga API shart emas: WhatsApp Business ilovasidagi tezkor javoblar, katalog va yorliqlar yetadi. Mijozlaringiz asosan Instagram yoki Telegram’da yozsa ham shoshilmang. Avval bir haftalik murojaatlarni kanal bo‘yicha sanang va eng ko‘p ariza keladigan joyni tartibga keltiring. WhatsApp ulushi sezilarli bo‘lsa va bir operator ulgurmay qolsa, API’ga o‘tish o‘zini oqlaydi.

## Savol-javob

### 360dialog bepulmi?
Yo‘q, tariflar oyiga €49 dan boshlanadi va Meta’ning xabar to‘lovi alohida. Sandbox’da sinab ko‘rish bepul.

### Oddiy raqamimni ulasam, ilova o‘chib ketadimi?
Coexistence rejimida ilova bilan API birga ishlashi mumkin. Barcha raqamlar ham mos kelavermaydi, shuning uchun hujjatdagi shartlarni o‘qing va suhbatlar nusxasini saqlang.

### Ommaviy reklama yuborsa bo‘ladimi?
Faqat rozilik bergan odamlarga va Meta tasdiqlagan shablonlar orqali. Tasdiqlanmagan biznes uchun 24 soatda boshlaydigan suhbatlar soni cheklangan.

## Xulosa

360dialog WhatsApp’ni jamoa va CRM bilan ishlatmoqchi bo‘lgan biznesga mos. Avval murojaatlar soni va javob berish tartibini hisoblang, keyin tarifni tanlang. Reklama qayerda arizani yo‘qotayotganini bilmasangiz, bepul auditdan boshlang.

## Shu mavzuda yana

- [WhatsApp Business: O‘zbekistondagi kompaniya uchun qachon kerak](/blog/whatsapp-business/)
- [Chatbot nima: turlari, misol va biznesga foydasi](/blog/chatbot-nima/)
- [Omnikanal marketing nima: barcha kanallarda yagona tajriba](/blog/omnikanal-marketing/)
