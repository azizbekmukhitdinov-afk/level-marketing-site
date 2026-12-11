---
title: O‘qish uchun promptlar: 22 ta tayyor prompt va 30 kunlik reja
description: O‘qish uchun promptlar: tushuntirish, Feynman tekshiruvi, savol-javob, kartochkalar, kasb ko‘nikmalari, dasturlash va xodimlarni o‘qitish uchun 22 ta prompt.
date: 2026-12-11
slug: oqish-uchun-promptlar
type: article
tags: o‘qish uchun promptlar, o‘rganish, ChatGPT, kartochkalar, xodimlarni o‘qitish
key: oqish-uchun-promptlar
rubric: biznes
---

O‘qish uchun promptlar — bu ChatGPT, Gemini yoki Claude’ni repetitor sifatida ishlatish uchun tayyor ko‘rsatmalar: tushuntirish, o‘zingizni savol bilan tekshirish, kartochka va reja tuzish. Eng muhim qoida: AI sizning o‘rningizga o‘qimaydi, u tushunishni tezlashtiradi. Quyida 22 ta prompt, ularning tekshiruvi va 30 kunlik reja bor.

## AI bilan o‘qishning asosiy qoidasi

AI bilan o‘rganishda ikki xil yo‘l bor. Birinchisi: «menga yoz» — javob tayyor, lekin miyada hech narsa qolmaydi. Ikkinchisi: «menga tushuntir va meni tekshir» — javobni siz berasiz, AI esa xatoni ko‘rsatadi. Faqat ikkinchisi o‘rgatadi.

Ikkinchi qoida: AI ishonchli ohangda xato ham aytadi. Bu hodisa [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) maqolasida batafsil yozilgan. Shuning uchun raqam, sana, qonun va manbani darslik yoki rasmiy sahifadan tekshiring. Talabalar uchun alohida eslatma: universitetlar matn originalligini va AI yozgan matnni tekshiradi, to‘qilgan manba esa eng ko‘p uchraydigan tuzoq. Talabalar uchun to‘liq yo‘riqnoma — [Talaba uchun neyroset](/blog/talaba-uchun-neyroset/).

Prompt tuzish qoidalari — [Prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/) maqolasida. O‘qish uchun ularni qisqa qilib aytsak: o‘z darajangizni yozing, mavzuni yozing, javob formatini yozing.

## Qaysi vazifada nima ishlaydi

| Vazifa | Vosita turi | Odam nimani tekshiradi |
|---|---|---|
| Tushuntirish | Chat yordamchi | Fakt va sanani darslikdan |
| O‘zini tekshirish (test) | Chat yordamchi | Javob kalitini manbadan |
| Kartochkalar | Chat + kartochka dasturi | Har bir kartochkaning to‘g‘riligi |
| Ovozli mashq | Ovozli rejim / transkripsiya | Talaffuz va mazmun |
| Reja tuzish | Chat yordamchi | Reja vaqtingizga mosligi |
| Manba qidirish | Qidiruvli AI | Manbani o‘zingiz ochib o‘qing |

## Tushunish uchun promptlar (1–5)

**1-prompt. 12 yoshli bolaga tushuntirish.**

> [Mavzu] ni 12 yoshli bolaga tushuntirgandek tushuntir. Hayotdan 2 ta misol ber. Keyin menga shu mavzu bo‘yicha 3 ta savol ber.

Tekshiruv: tushuntirishni darslikdagi ta’rif bilan solishtiring; soddalashtirish xato bo‘lib qolgan joylarni qidiring.

**2-prompt. Daraja tanlab tushuntirish.**

> Men [mavzu] bo‘yicha [yangi boshlovchi / o‘rta] darajadaman. Avval menga 3 ta savol ber, qanchalik bilishimni aniqlash uchun. Keyin tushuntirishni mening darajamga moslab ber.

Tekshiruv: javoblaringiz asosida AI darajani to‘g‘ri baholadimi, o‘zingiz hukm qiling.

**3-prompt. Feynman tekshiruvi.**

> Men [mavzu] ni o‘z so‘zlarim bilan tushuntiraman: [matn]. Xatolarimni, tushirib qoldirgan joylarimni va noaniq jumlalarimni ko‘rsat. Hammasini qayta yozma, faqat nima noto‘g‘ri ekanini ayt.

Tekshiruv: AI ko‘rsatgan «xato»ni manbadan tasdiqlang: ba’zan to‘g‘ri gapni ham xato deydi.

**4-prompt. O‘xshatma.**

> [Murakkab tushuncha] ni [mening kasbim] sohasidan o‘xshatma bilan tushuntir. O‘xshatma qayerda to‘g‘ri kelmasligini ham ayt.

Tekshiruv: o‘xshatma faqat tushunishga yordam beradi, aniq ta’rifni manbadan oling.

**5-prompt. Mavzu xaritasi.**

> [Mavzu] bo‘yicha asosiy tushunchalarni 7–10 ta ro‘yxat qil, ular o‘rtasidagi bog‘lanishni bir qatorda yoz. Qaysi tushunchani birinchi o‘rganish kerak?

Tekshiruv: ro‘yxatni o‘quv dasturi yoki kitob mundarijasi bilan solishtiring.

## Esda saqlash uchun promptlar (6–9)

**6-prompt. Meni so‘rab chiq.**

> [Matn yoki mavzu] bo‘yicha menga bittadan 10 ta savol ber. Har javobimdan keyin to‘g‘ri/noto‘g‘ri deb ayt va qisqa izoh yoz. Xato qilgan joylarimni oxirida qaytar.

Tekshiruv: noaniq javoblarni matn bilan solishtiring; AI kalitni noto‘g‘ri berishi mumkin.

**7-prompt. Kartochkalar.**

> Quyidagi matndan 15 ta kartochka tuz: chap tomonda savol, o‘ng tomonda qisqa javob. Faqat matnda bor ma’lumotdan foydalan. Jadval ko‘rinishida ber: savol | javob. Matn: [matn]

Tekshiruv: har bir kartochkani matn bilan solishtiring; «faqat matndan» sharti fakt to‘qishni kamaytiradi.

**8-prompt. Takrorlash jadvali.**

> Men [mavzu] ni [sana] gacha o‘rganishim kerak. Takrorlash jadvalini tuz: 1, 3, 7, 14, 30-kunlarda nimani takrorlayman? Kuniga [30] daqiqa vaqtim bor.

Tekshiruv: bu intervallar oraliqli takrorlash g‘oyasi; o‘zingizga moslab o‘zgartirsangiz bo‘ladi.

**9-prompt. Eslab qolish uchun hiyla.**

> Mana ro‘yxat: [ro‘yxat]. Uni eslab qolish uchun 2 ta usul taklif qil: qisqartma va hikoya. Keyin o‘zim yozgan variantimni tekshir.

Tekshiruv: tartib va tushirilgan bandlarni qo‘lda tekshiring.

## Reja va resurs promptlari (10–12)

**10-prompt. 30 kunlik o‘quv rejasi.**

> Men [ko‘nikma] ni o‘rganmoqchiman. Hozirgi darajam: [daraja]. Kuniga [45] daqiqa vaqtim bor. Maqsadim: [natija, sana]. 30 kunlik reja tuz: har hafta uchun maqsad, kunlik topshiriq va hafta oxirida mini-test.

Tekshiruv: reja real vaqtingizga mosmi; birinchi 3 kun sinov, keyin to‘g‘rilang.

**11-prompt. Manba tanlash mezonlari.**

> [Mavzu] bo‘yicha ishonchli manbani qanday tanlash kerak? 6 ta mezon ber. Men topgan manbani shu mezonlar bo‘yicha baholab ber: [havola yoki matn].

Tekshiruv: manbani o‘zingiz ochib, muallif va sanani ko‘ring.

**12-prompt. Nimani o‘tkazib yuborish mumkin.**

> [Maqsad] uchun [mavzu] ning qaysi qismlari muhim, qaysilari hozircha shart emas? 80/20 prinsipida ayt va sababini yoz.

Tekshiruv: imtihon yoki kasb talablarini rasmiy dasturdan oling.

## Kasb ko‘nikmalari uchun promptlar (13–16)

**13-prompt. Target reklamani o‘rganish.**

> Men boshlovchi targetologman. Menga Meta reklamasi bo‘yicha 5 ta amaliy vazifa ber: har birida shartli byudjet va natija. Javobimni tekshir va xatolarimni ayt.

Tekshiruv: platforma interfeysi tez o‘zgaradi; yordam markazi sahifasini o‘zingiz oching.

**14-prompt. Sotuv suhbati mashqi.**

> Sen [soha] da shubhali mijozsan. Men sotuvchiman. Suhbatni rol o‘yini sifatida olib bor, har 5 ta javobimdan keyin menga bahola ber va yaxshilash uchun bitta maslahat ayt.

Tekshiruv: haqiqiy mijoz bilan farq katta; haqiqiy qo‘ng‘iroq yozuvlaridan ham o‘rganing: [Sotuv menejerlarini o‘qitish](/blog/sotuv-menejerlarini-oqitish/).

**15-prompt. Excel o‘rganish.**

> Men Excel’da [vazifa] ni qilishni o‘rganmoqchiman. Avval formulani tushuntir, so‘ng 3 ta mashq ber, oxirgisi qiyinroq bo‘lsin. Javobimni tekshir.

Tekshiruv: formulani jadvalda sinab ko‘ring; batafsil — [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/).

**16-prompt. Keys tahlili.**

> Mana kichik keys: [matn]. Menga 5 ta savol ber: muammo nima, qaror qanday bo‘lardi, xavf nima. Javoblarimdan keyin o‘z fikringni ayt.

Tekshiruv: AI fikri yagona to‘g‘ri javob emas, boshqa variantlarni ham o‘ylang.

## Dasturlash va ingliz tili promptlari (17–21)

**17-prompt. Kodni tushuntirish.**

> Mana kod: [kod]. Qator-baqator nima qilishini tushuntir, men boshlovchiman. Keyin shu kodga o‘xshash 1 ta mashq ber.

Tekshiruv: kodni o‘zingiz ishga tushirib ko‘ring; tushuntirish to‘g‘ri bo‘lsa-da, kod ishlamasligi mumkin.

**18-prompt. Xatoni o‘zim topay.**

> Mening kodimda xato bor: [kod, xato matni]. Javobni darrov berma. Avval 3 ta yo‘naltiruvchi savol ber, men o‘zim topay.

Tekshiruv: ishlaydigan kodni o‘zingiz yozganingizni tekshiring.

**19-prompt. Mini loyiha.**

> Men [til] ni o‘rganmoqchiman. Bir haftada tugatsa bo‘ladigan 3 ta mini loyiha taklif qil, har biri uchun bosqichlar va nimani o‘rganishimni yoz.

Tekshiruv: loyihaning realligi va vaqti.

**20-prompt. Ingliz tili: suhbat.**

> Sen ingliz tili o‘qituvchisisan. Men [daraja] darajadaman. [Mavzu] bo‘yicha suhbat qur. Har xatomni xabar oxirida tuzat va nima uchun xato ekanini 1 gapda yoz.

Tekshiruv: murakkab grammatikani darslikdan tasdiqlang.

**21-prompt. Ingliz tili: so‘zlar.**

> Mening kasbim [soha]. Ish uchun eng foydali 20 ta ingliz so‘zini yoz: so‘z, tarjima, 1 ta misol gap. Keyin menga shu so‘zlar bilan test ber.

Tekshiruv: tarjimani lug‘atdan tekshiring. Kengroq reja — [Ingliz tili uchun promptlar](/blog/ingliz-tili-uchun-promptlar/) maqolasida; dasturchi uchun yo‘nalish — [Dasturchi uchun sun’iy intellekt](/blog/dasturchi-uchun-suniy-intellekt/).

## Xodimlarni o‘qitish uchun prompt (22)

**22-prompt. Qoida bo‘yicha test.**

> Mana kompaniyamizning [qoida/skript] matni: [matn]. Yangi xodim uchun 10 ta savolli test tuz: 7 ta variantli, 3 ta vaziyat. Javob kalitini alohida yoz va har savol qaysi bandga tegishli ekanini ko‘rsat.

Tekshiruv: kalitni rahbar o‘zi o‘qib chiqsin; kompaniya sirlarini va shaxsiy ma’lumotlarni kiritmang: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

Xodimlar uchun to‘liq reja — [Jamoani AI’ga o‘rgatish](/blog/jamoani-ai-ga-orgatish/).

## Level Marketing tajribasi: o‘qitish va ta’lim biznesi

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaymiz. Ta’lim bizning eng katta yo‘nalishlarimizdan biri: portfeldamiz 25 dan ortiq maktab, o‘quv markazi, kurs va trener loyihasi bor. Meta reklama kabinetlarimiz bo‘yicha o‘rtacha, lid-forma reklamasidan bir ariza taxminan $1,59 turadi (taxminan $146 000 sarf va 92 000 ariza asosida; bular reklama raqamlari, sotuv emas).

| Hudud | Ta’lim: o‘rtacha lid narxi (reklama kabinetlarimiz bo‘yicha) |
|---|---|
| Toshkent | $1,27 |
| Viloyatlar | $2,13 |
| Barcha ta’lim | $1,59 |

Bu raqamlardan amaliy xulosa: til maktablarida arizaning narxi odatda $2–4 atrofida, bepul birinchi qadam (sinov dars, master-klass) esa arizani bir necha baravar arzonlashtiradi. Demak, o‘quv markazi egasi uchun «o‘qitish» faqat o‘quvchilar bilan emas, o‘z jamoasi bilan ham boshlanadi: menejer sinov darsga taklif qila olmasa, arzon ariza ham yo‘qoladi. Bitta ko‘nikmadan, ya’ni sinov darsga taklif qilishdan boshlashni va uni haqiqiy suhbatlar yozuvida mashq qilishni maslahat beramiz.

Jamoani o‘qitish uchun foydali ikkita faktimiz bor. O‘z CRM tizimimizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi; shuningdek, biz o‘z reklama videolarimizdan taxminan 3 000 tasini matnga aylantirib, hook, ushlab turish va lid narxini solishtirganmiz. Hamma xodim bir xil tushuncha asosida ishlashi uchun 6-promptga o‘xshash savollar bilan ichki test o‘tkazish mumkin. Onlayn ta’lim bo‘yicha ochiq keysimiz — [Onlayn kurslar keysi: Telegram'da noldan 35 000 va 25 000 obunachi](/blog/keys-onlayn-kurs-telegram-auditoriya/). Arizalarni qanday jalb qilish: [O‘quv markazi uchun marketing](/blog/oquv-markazi-marketing/).

O‘quv markazingiz reklamasi va jamoani tayyorlashni birga ko‘rib chiqmoqchi bo‘lsangiz, [bepul auditga ariza qoldiring](/ariza/).

## Misol: 30 daqiqalik kunlik reja (shartli misol)

Tasavvur qiling, sotuv menejeri Excel’ni noldan o‘rganmoqchi: kuniga 30 daqiqa, 4 hafta. Shartli reja:

| Hafta | Maqsad | Prompt | Kuniga |
|---|---|---|---|
| 1 | Jadval, yig‘indi, filtr | 2, 15 | 10 daq tushuntirish + 20 daq mashq |
| 2 | VLOOKUP/XLOOKUP | 15, 17-ga o‘xshash | 10 + 20 |
| 3 | Pivot jadval | 15, 6 | 10 + 20 |
| 4 | Haqiqiy hisobot | 16, 3 | 30 daq hisobot ustida |

Bu — oyiga 15 soat. Agar siz kuniga 5 ta kartochkani (7-prompt) 1, 3, 7, 14, 30-kunlarda takrorlasangiz, 30 kunda taxminan 150 ta yangi kartochka paydo bo‘ladi. Lekin ularni takrorlash vaqti ham kuniga yig‘iladi. Shuning uchun kuniga 5 ta kartochka, uchun amaliy chegara — 20 daqiqadan oshmaydigan takrorlash. Bu ham shartli: o‘z tezligingizga qarab sozlang.

Xodimlar bilan hisob: yangi menejerga skriptni og‘zaki tushuntirish 2 soat bo‘lsa, 22-prompt bilan test tayyorlash 10 daqiqa oladi, tekshiruv yana 20 daqiqa. Tejalgan vaqt — taxminan 1,5 soat har bir yangi xodimga (shartli).

## AI’ga nima topshirilmaydi

- **Imtihon va topshiriqni sizning o‘rningizga yozish.** O‘qishning mohiyati tushunishda. Referat yoki mustaqil ishni AI bilan halol tayyorlash tartibi — [Talaba uchun neyroset](/blog/talaba-uchun-neyroset/).
- **Tibbiy, huquqiy va moliyaviy xulosa.** Bu mavzularda faqat umumiy tushuncha oling, qarorni mutaxassis qabul qiladi: [AI’ga nima topshirilmaydi](/blog/ai-ga-topshirmaslik-kerak/).
- **Manba to‘qish.** Havola yoki kitob nomi so‘ralganda AI mavjud bo‘lmagan manbani keltirishi mumkin. Har bir havolani o‘zingiz oching.
- **Maxfiy ma’lumot.** O‘quvchilar, xodimlar va mijozlar haqidagi shaxsiy ma’lumotlarni kiritmang.

## 30 kunlik boshlash rejasi

1. **1–3-kun.** Bitta mavzu tanlang; 1, 2, 5-promptlarni sinang.
2. **4–7-kun.** 3-prompt bilan o‘z so‘zlaringiz bilan tushuntirib, xatolarni toping.
3. **2-hafta.** 6 va 7-promptlar: har kuni 5 ta kartochka.
4. **3-hafta.** 8-prompt bilan takrorlash jadvalini yoqing; 10-prompt bilan rejani yangilang.
5. **4-hafta.** Haqiqiy kichik topshiriq (hisobot, kod, taqdimot) qiling, 16 yoki 22-prompt bilan tekshiring.

## Savol-javob

### AI bilan o‘qish halolmi?

Ha, agar AI tushuntirsa, tekshirsa va savol bersa, javobni esa siz o‘zingiz yozsangiz. Tayyor matnni topshirish halol emas va universitet tekshiruvidan o‘tmasligi mumkin.

### O‘rganish uchun eng yaxshi prompt qaysi?

3-prompt (Feynman tekshiruvi): o‘z so‘zlaringiz bilan tushuntirasiz, AI esa bo‘shliqlarni topadi. Bu tayyor javobdan ko‘ra kuchliroq.

### AI bilan kartochkalarni qanday tayyorlash kerak?

7-prompt: faqat o‘z matningizdan, savol | javob jadvalida. Har bir kartochkani matn bilan solishtiring, keyin 8-prompt bo‘yicha takrorlang.

### Xodimlarni o‘qitishda AI nima beradi?

Test, vaziyatli mashqlar va rol o‘yinlari tayyorlashni tezlashtiradi. Mazmunni, ya’ni qoida va skriptni esa kompaniya rahbari belgilaydi.

## Xulosa

O‘qish promptlari sizni o‘rganishga majbur qiladi: tushuntir, tekshir, takrorla. Tayyor javob oling emas, o‘z javobingizni yaxshilang. Jamoangiz va o‘quv markazingiz uchun marketingni tartibga solish kerak bo‘lsa, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Jamoani AI’ga o‘rgatish: kichik biznes uchun 30 kunlik reja](/blog/jamoani-ai-ga-orgatish/)
- [Ingliz tili uchun promptlar: 22 ta tayyor prompt va reja](/blog/ingliz-tili-uchun-promptlar/)
- [Talaba uchun neyroset: halol o‘qish, promptlar, portfolio](/blog/talaba-uchun-neyroset/)
