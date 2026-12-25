---
title: Fikrlash zanjiri nima: chain of thought va misollar
description: Fikrlash zanjiri (chain of thought) nima, AI nega masalani bosqichma-bosqich yechganda aniqroq javob beradi, tayyor prompt va so‘mdagi hisob misoli.
date: 2026-12-25
slug: fikrlash-zanjiri-nima
type: article
tags: fikrlash zanjiri, chain of thought, prompt, AI
key: fikrlash-zanjiri-nima
rubric: biznes
cohort: biz
---

Fikrlash zanjiri (chain of thought) — bu AI modelning yakuniy javobdan oldin masalani ketma-ket bosqichlarga bo‘lib yechishi. Siz buni promptda «bosqichma-bosqich yech» deb so‘rashingiz yoki misol ko‘rsatishingiz mumkin. Hisob-kitob, mantiq va bir necha shartli qarorlarda bu usul xatoni kamaytirishga yordam beradi.

## Fikrlash zanjiri qanday ishlaydi

Model javobni so‘zma-so‘z yaratadi. Oraliq qadamlar yozilganda keyingi so‘zlar shu qadamlarga tayanadi. [2022-yilgi tadqiqot](https://arxiv.org/abs/2201.11903) bosqichli misollar katta modellarning arifmetik va mantiqiy masalalarda natijasini yaxshilaganini ko‘rsatgan. Hozirgi ayrim modellar ichki fikrlashni o‘zi bajaradi: [OpenAI qo‘llanmasida](https://platform.openai.com/docs/guides/reasoning) bunday modellar alohida tur sifatida tavsiflangan (2026-yil dekabr holatiga).

## Fikrlash zanjiri misoli: reklama byudjeti

Quyida shartli misol. Vazifa: oyiga 40 ta yangi o‘quvchi kerak, sinov darsiga kelganlarning 25 foizi o‘qishga yoziladi, ariza berganlarning 50 foizi sinovga keladi, bir ariza 20 000 so‘m.

| Bosqich | Hisob | Natija |
|---|---|---|
| 1. Sinov darsidagilar | 40 ÷ 0,25 | 160 kishi |
| 2. Arizalar | 160 ÷ 0,5 | 320 ariza |
| 3. Reklama byudjeti | 320 × 20 000 | 6 400 000 so‘m |

Javobni birdaniga so‘rasangiz, model bir bosqichni tushirib qoldirishi mumkin. Jadval esa har bir raqamni tekshirishga imkon beradi.

## Tayyor prompt namunasi

Nusxalab, o‘z raqamlaringizni qo‘ying:

«Men o‘quv markazi egasiman. Oylik maqsad: [N] o‘quvchi. Sinovdan o‘qishga o‘tish: [a]%. Arizadan sinovga o‘tish: [b]%. Ariza narxi: [c] so‘m. Byudjetni bosqichma-bosqich hisobla, har bosqichda formulani yoz. Oxirida qaysi taxminlar xavfli ekanini ayt.»

Oxirgi gap muhim: model taxminlarini ko‘rsatadi va siz ularni haqiqiy ma’lumot bilan almashtirasiz.

## Level Marketing tajribasi: bosqichlarga bo‘lib hisoblash

Biz Toshkentdagi marketing agentligimiz, Meta reklama kabinetlarida 600 000 dollardan ortiq reklama byudjetini boshqarganmiz. Byudjetni «taxminan» emas, zanjir bo‘yicha hisoblashni maslahat beramiz: lid narxi, keyin sinovga kelish, keyin sotuv. Har halqada o‘z raqami bo‘ladi.

Masalan, kabinetlarimizda ta’lim yo‘nalishida lid narxi o‘rtacha 1,59 dollar, Toshkentda 1,27, viloyatlarda 2,13 dollar; bepul sinov darsi lidni bir necha barobar arzonlashtiradi. Bu raqamlar reklama ko‘rsatkichi, sotuv emas — shuning uchun sinovdan sotuvga o‘tishni o‘zingiz o‘lchang. Hisobni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

Yana bir amaliy maslahat: hisobdagi har bir foizni oy oxirida haqiqiy natija bilan solishtiring. Shunda keyingi oy byudjeti taxminga emas, o‘z ma’lumotingizga tayanadi.

## Qachon foydali va qachon keraksiz

Ko‘p qadamli vazifada foydali, oddiy savolda ortiqcha.

| Vazifa | Zanjir kerakmi |
|---|---|
| Byudjet va foyda hisobi | Ha |
| Shartnomadagi shartlarni solishtirish | Ha |
| «Salom» deb javob berish | Yo‘q |
| Qisqa sarlavha yozish | Odatda yo‘q |

Eslab qoling: bosqichlar chiroyli ko‘rinsa ham, natija noto‘g‘ri bo‘lishi mumkin. Arifmetikani kalkulyator yoki jadvalda qayta tekshiring. Promptlarni tuzish bo‘yicha [biznes uchun promptlar](/blog/biznes-uchun-promptlar/) maqolasi yordam beradi.

## Fikrlash zanjirini so‘rash usullari

Uch xil yo‘l bor, har birining o‘z o‘rni mavjud.

| Usul | Qanday yoziladi | Qachon |
|---|---|---|
| Oddiy so‘rov | «Bosqichma-bosqich yech» | Tez tekshirish |
| Tayyor qadamlar | «Avval A, keyin B hisobla» | Tartib muhim |
| Namuna bilan | Bitta yechilgan misol | Bir xil hisob takrorlanadi |

Uchinchi usul [zero-shot va few-shot](/blog/zero-shot-va-few-shot-nima/) farqiga asoslanadi: namuna modelga format beradi.

## Natijani tekshirish

Model yozgan qadamlar ishonchli ko‘rinadi, shuning uchun aynan shu yerda ehtiyot bo‘ling.

1. Kirish raqamlarini o‘zingiz yozgan bilan solishtiring.
2. Har bosqich birligini tekshiring: kishi, foiz, so‘m.
3. Bitta bosqichni kalkulyatorda qayta hisoblang.
4. Taxminlardan birini o‘zgartirib, natija mantiqan o‘zgarishini ko‘ring.

Masalan, yuqoridagi misolda sinovga kelish 50 emas, 40 foiz bo‘lsa, arizalar 400 taga, byudjet 8 000 000 so‘mga ko‘tariladi. Bunday tekshiruv bitta raqam qanchalik muhim ekanini ko‘rsatadi.

## Biznesda yana qayerda qo‘llanadi

Reklama byudjetidan tashqari quyidagi ishlarda ham foyda beradi: aksiya foydasini hisoblash (chegirma, xarajat, qo‘shimcha sotuv), xodim ish grafigini tuzish, yetkazib berish narxini shartlar bo‘yicha aniqlash, ikki taklifni solishtirish. Har birida modeldan avval shartlarni ro‘yxat qilib olishini so‘rang, keyin hisoblashni buyuring. Ro‘yxatda noto‘g‘ri shart bo‘lsa, uni darhol ko‘rasiz va xato javobga aylanmasdan tuzatasiz.

## Jamoada qanday qo‘llash

Hisob promptini umumiy hujjatga qo‘ying va kim qaysi raqamni kiritishi kerakligini belgilang: reklama ko‘rsatkichlarini marketolog, sotuvga o‘tishni sotuv bo‘limi. Shunda model taxmin qiladigan joylar kamayadi va natija haqida bahs raqamlar ustida boradi.

## Eslatma

Zanjirni so‘raganda javob uzayadi, pullik API’da esa bu tokenlar sarfini ham oshiradi. Shuning uchun oddiy savollar uchun uni yoqib qo‘ymang, faqat hisob va qaror talab qiladigan vazifalarda ishlating. Avval bitta haqiqiy vazifada sinab, farq borligiga ishonch hosil qiling.

## Savol-javob

### Fikrlash zanjiri har modelda ishlaydimi?

Ko‘p modellarda foydali, lekin fikrlovchi modellarda qo‘shimcha «bosqichma-bosqich» so‘rovi har doim ham shart emas.

### Zanjirni ko‘rish model haqiqatan shunday o‘ylaganini bildiradimi?

Kafolat yo‘q. Ko‘rsatilgan izoh ichki jarayonni to‘liq aks ettirmasligi mumkin, shuning uchun natijani tekshiring.

### Few-shot bilan birga ishlatsa bo‘ladimi?

Ha. Bitta yechilgan misol bering va model xuddi shu tartibni takrorlasin.

### Javob juda uzun chiqsa nima qilish kerak?

Modeldan qadamlarni jadvalda va qisqa yozishni so‘rang, yoki faqat formula va natijani ko‘rsatishni ayting. Muhim hisobda esa qisqartirmang: xato aynan oraliq qatorda yashirinadi va uni ko‘rib turish tekshirishni osonlashtiradi.

## Xulosa

Fikrlash zanjiri murakkab savolni kichik qadamlarga ajratadi va xatoni topishni osonlashtiradi. Eng ko‘p takrorlanadigan hisobingiz uchun yuqoridagi promptni saqlab qo‘ying.

## Shu mavzuda yana

- [Biznes uchun promptlar: 25 ta tayyor prompt va moslash qoidasi](/blog/biznes-uchun-promptlar/)
- [ChatGPT uchun promptlar: formula va 40 ta tayyor prompt](/blog/chatgpt-uchun-promptlar/)
- [Claude uchun promptlar: rasmiy qo‘llanma va 30 ta prompt](/blog/claude-uchun-promptlar/)
