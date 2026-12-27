---
title: Telegram kanalni boshqa odamga o‘tkazib berish tartibi
description: Telegram kanal egaligini boshqa odamga o‘tkazish: talablar, 2 bosqichli tasdiqlash muddatlari, qadamlar, tekshiruv ro‘yxati va sotuv hamda pudratchi holatlari.
date: 2026-12-27
slug: telegram-kanalni-boshqa-odamga-otkazib-berish-tartibi
type: article
tags: telegram, kanal, egalik, smm
key: telegram-kanalni-boshqa-odamga-otkazib-berish-tartibi
rubric: smm
cohort: biz3
---

Telegram kanalni boshqa odamga o‘tkazish uchun u kanalda administrator bo‘lishi, sizda esa ikki bosqichli tasdiqlash (parol) kamida 7 kundan beri yoqilgan va qurilmaga kirganingizga 24 soatdan oshgan bo‘lishi kerak. Keyin administratorlar bo‘limida uni tanlab, egalikni topshirish tugmasini bosib, parolni kiritasiz.

## Nima o‘tadi, nima o‘zgaradi

Egalik — kanal ustidan to‘liq huquq: administrator tayinlash, sozlamalarni o‘zgartirish va kanalni o‘chirish. Telegram’ning [2026-yildagi e’lonida](https://telegram.org/blog/crafting-android-design-and-more) kanal va guruh egalari istalgan payt, chiqib ketmasdan, egalikni boshqa a’zoga topshirishi mumkinligi aytilgan. Ilovadagi ogohlantirishga ko‘ra, o‘tkazgandan keyin siz yaratuvchi hisoblanmaysiz va yangi egasi sizning huquqlaringizni olib qo‘yishi yoki hatto sizni bloklashi mumkin ([matn](https://translations.telegram.org/screenshots/6899/phrase/Channel.OwnershipTransfer.DescriptionInfo)). Demak, bu qaytmaydigan qadam deb hisoblang.

## Talablar

Telegram interfeysidagi [shartlar matni](https://translations.telegram.org/en/macos/bots_and_payments/Bot.TransferOwner.Error.Text) ikkita asosiy shartni ko‘rsatadi:

- ikki bosqichli tasdiqlash akkauntingizda 7 kundan ko‘proq oldin yoqilgan;
- ushbu qurilmaga 24 soatdan ko‘proq oldin kirgansiz.

Bundan tashqari, parol so‘raladi ([Telegram dasturchi hujjati](https://core.telegram.org/tdlib/docs/classtd_1_1td__api_1_1transfer_chat_ownership.html)), egalikni bot yoki o‘chirilgan akkauntga berib bo‘lmaydi. Shuning uchun o‘tkazishni rejalashtirsangiz, parolni bir haftadan oldin yoqing.

## Qadamlar

1. «Sozlamalar → Maxfiylik va xavfsizlik» bo‘limida ikki bosqichli tasdiqlashni yoqing va pochtani tiklash uchun bog‘lang.
2. Yangi egani kanalga obunachi qilib, keyin administrator qilib tayinlang.
3. Kanal ma’lumotlarini oching, tahrirlash oynasidan «Administratorlar» ro‘yxatiga kiring.
4. O‘sha administratorni tanlang va egalikni topshirish (Transfer ownership) bandini bosing.
5. Parolni kiriting va tasdiqlang.
6. Yangi egasi kanalda o‘zining huquqlarini tekshirsin.

Menyu nomlari ilova va til bo‘yicha farq qilishi mumkin. Band ko‘rinmasa, administratorga barcha huquqlar berilganini va yuqoridagi shartlarni tekshiring.

## Nima uchun tugma ishlamaydi

| Xabar yoki holat | Sabab | Yechim |
|---|---|---|
| «7 kun» haqida xabar | Parol yaqinda yoqilgan | Kutib turing |
| «24 soat» haqida xabar | Qurilmaga yangi kirgansiz | Boshqa, eski seansdan urining |
| Band yo‘q | Nomzod administrator emas | Avval tayinlang |
| Parol esdan chiqqan | Ikki bosqichli tasdiqlash | Tiklash pochtasidan foydalaning |
| Qabul qiluvchi bot | Botga berib bo‘lmaydi | Haqiqiy foydalanuvchi tanlang |

Parolni o‘zgartirsangiz, ayrim cheklovlar qayta kuchga kirishi mumkin, shuning uchun o‘tkazish arafasida parolni almashtirmang.

## O‘tkazishdan oldin tekshiruv ro‘yxati

- kanal nomi, username va havolalar yozib olingan;
- administratorlar ro‘yxati ko‘rib chiqilgan, keraksizlari olingan;
- kanal bilan bog‘langan botlar va muhokama guruhi aniqlangan — guruh egaligi alohida topshiriladi;
- reklama shartnomalari, to‘lov va obuna sozlamalari kelishilgan;
- tomonlar kelishuvi yozma: nima topshiriladi, qachon, qanday summa;
- yangi egasining username’i va akkaunti shaxsan tekshirilgan.

Botlar egaligi [BotFather orqali](/blog/telegram-bot-yaratish/) alohida boshqariladi — kanal bilan birga o‘tmaydi.

## Level Marketing tajribasi: aktivlar egasi aniq bo‘lsin

Avval tanishtirib o‘tsak. Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz; 25 dan ortiq mutaxassisimiz bor va 30 dan ortiq brend bizga ishongan. Jarayonimiz brief va strategiyadan hisobotgacha bo‘lgan bosqichlardan iborat.

Maslahatimiz: brend kanali boshidanoq biznes egasining akkauntida yaratilsin, SMM mutaxassisi yoki pudratchi esa faqat administrator bo‘lsin. Kanal allaqachon xodim nomida bo‘lsa, ishdan bo‘shash suhbatini kutmang: ikki bosqichli tasdiqlashni hoziroq yoqing, bir haftadan keyin egalikni topshiring. Kim egasi, kim administrator va parol qayerda saqlanishi haqida yozma ro‘yxat tuzing. Kanaldan keladigan savollarga javob beradigan odam o‘zgarmasin: biz arizaga 30 daqiqada javob berish tarafdorimiz.

Har chorakda ushbu ro‘yxatni ochib, ismlar va huquqlar hali ham to‘g‘riligini tekshiring.

Bu ro‘yxat rahbarda ham tursin.

Kanalingiz tartibini birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

## Kanal sotilayotgan yoki sotib olinayotgan bo‘lsa

Egalikni pul bilan almashtirish xavfli: obunachilar haqiqiyligi, avvalgi buzilishlar va qaytarish mumkin emasligi muammo. Sotib olishdan oldin [tayyor kanal xavflari](/blog/telegram-kanal-sotib-olish-xavfi/) maqolasini o‘qing. Kelishuv yozma bo‘lsin; qonunchilik va soliq masalasida huquqshunos bilan maslahatlashing. Bu maqola yuridik maslahat emas.

## Akkaunt o‘chsa yoki yo‘qolsa

Telegram [FAQ](https://telegram.org/faq)ida akkaunt o‘chirilsa, siz yaratgan guruh va kanallar egasiz qolishi, administratorlar esa o‘z huquqlarini saqlashi yozilgan. Bu holatda hech kim yangi ega tayinlay olmasligi mumkin, shuning uchun akkauntni o‘chirishdan oldin egalikni topshiring. Akkauntni himoyalash haqida [akkauntni o‘chirish](/blog/telegram-akkauntni-ochirish/) va [admin huquqlari](/blog/telegram-admin-huquqlari/) maqolalari yordam beradi.

## Uchta amaliy holat

| Holat | Nima qilish | E’tibor |
|---|---|---|
| Xodim ketyapti, kanal uning nomida | Parolni hoziroq yoqtirib, bir haftadan keyin topshirtiring | Ketish sanasidan oldin ulguring |
| Pudratchi kanalni yaratgan | Shartnomada egalik bandini tekshiring va topshirish sanasini yozing | Oxirgi to‘lov bilan bog‘lash mumkin |
| Biznes sherikka o‘tyapti | Ikkalangiz birga bitta seansda bajaring | Username va havolalarni yozib oling |

Shartli misol: o‘quv markazi kanali sobiq menejerning akkauntida edi. Rahbar menejerdan parolni yoqishni so‘radi, sakkiz kundan keyin egalik markaz telefoniga o‘tdi, menejer esa xayrlashguncha administrator bo‘lib qoldi. Obunachilar hech narsani sezmadi, chunki havola va postlar o‘zgarmadi.

## Topshirgandan keyingi tekshiruv

Yangi egasi shu ishlarni bajarsin: administratorlar ro‘yxatini ochib keraksizlarni olish, o‘zining ikki bosqichli tasdiqlash va tiklash pochtasini yoqish, muhokama guruhi egaligini alohida hal qilish, rejalashtirilgan postlarni ko‘rib chiqish, reklama va bot integratsiyalaridagi mas’ul odamni yangilash. Eski egada qolgan bot tokenlari yoki tashqi xizmatlarga ulanishlar bo‘lsa, ularni ham almashtiring.

Oxirida kanalga qisqa xabar yozish shart emas, lekin mijozlar bog‘lanadigan aloqa o‘zgargan bo‘lsa, yangi manzilni yozib, qadab qo‘ying.

## Savol-javob

### Egalikni qaytarib olsa bo‘ladimi?

Faqat yangi egasi o‘zi qayta topshirsa. O‘zingiz bir tomonlama qaytarolmaysiz.

### Obunachilar va postlar saqlanadimi?

Ega o‘zgarishi kanalni ko‘chirmaydi: postlar, obunachilar va havola o‘sha kanalda qoladi.

### Egalikni topshirgandan keyin administrator bo‘lib qola olamanmi?

Yangi egasi sizni administrator qoldirsa, ha. Uning ixtiyori.

### Kanal va guruh bir vaqtda o‘tadimi?

Yo‘q, muhokama guruhi alohida chat, uning egaligini ham alohida topshiring.

## Xulosa

Parolni oldindan yoqing, yangi egani administrator qiling, shartlarni yozma kelishing va faqat ishonchli odamga topshiring: bu qaytarib bo‘lmaydigan qadam. Kanal va sotuv jarayonini baholash uchun [bepul audit so‘rang](/ariza/).

## Shu mavzuda yana

- [Telegram admin huquqlari: kimga qaysi huquqni berish kerak](/blog/telegram-admin-huquqlari/)
- [Tayyor Telegram kanal sotib olish: xavflar va tekshiruv tartibi](/blog/telegram-kanal-sotib-olish-xavfi/)
- [Telegram kanal ochish: qadamlar, shablonlar va 10 post](/blog/telegram-kanal-ochish/)
