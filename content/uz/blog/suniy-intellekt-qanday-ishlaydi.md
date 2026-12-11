---
title: Sun’iy intellekt qanday ishlaydi: oddiy tilda, jadval va 7 qoida
description: Sun’iy intellekt qanday ishlaydi: o‘qitish, token, keyingi so‘zni taxmin qilish, kontekst oynasi, gallyutsinatsiya. Ko‘rinadigan holat, ichki jarayon va amaliy qoida jadvali.
date: 2026-12-12
slug: suniy-intellekt-qanday-ishlaydi
type: article
tags: sun’iy intellekt, neyroset, til modeli, token, prompt
key: suniy-intellekt-qanday-ishlaydi
rubric: biznes
---

Sun’iy intellekt (chat-assistent kabi til modeli) qoidalar bo‘yicha emas, ko‘p matnlardan o‘rganilgan qonuniyatlar bo‘yicha ishlaydi: u so‘rovingizni bo‘laklarga (tokenlarga) ajratadi va ehtimoli eng yuqori keyingi bo‘lakni ketma-ket tanlab, javob quradi. U haqiqatni «bilmaydi», shuning uchun ishonarli, lekin noto‘g‘ri javob berishi mumkin.

## Sun’iy intellekt qanday ishlaydi: to‘rt qadamda

Matn va rasm modellarining ishlashi bir-biridan farq qiladi, lekin tadbirkor uchun umumiy sxema bir xil.

1. **O‘qitish.** Model ulkan hajmdagi matn, rasm yoki kod namunalarini «ko‘rib», ular orasidagi bog‘liqliklarni topadi. Bu bir marta, juda katta quvvat bilan bajariladi va tugagach, model «muzlatiladi».
2. **So‘rov (prompt).** Siz savol yozasiz. Model uni **tokenlarga** — so‘z yoki so‘z bo‘laklariga — ajratadi.
3. **Keyingi bo‘lakni taxmin qilish.** Model har qadamda «bu matndan keyin nima kelishi ehtimoli yuqori?» deb hisoblaydi, bitta bo‘lak tanlaydi, uni matnga qo‘shadi va yana takrorlaydi.
4. **Javob.** Bo‘laklar ketma-ketligi siz o‘qiydigan matnga aylanadi.

Zamonaviy til modellarining asosi 2017-yilda e’lon qilingan Transformer arxitekturasi: u matndagi bo‘laklarning bir-biriga qanchalik bog‘liqligini hisobga oladi ([original maqola, arXiv](https://arxiv.org/abs/1706.03762)). Tarixiy kontekst — [sun’iy intellekt tarixi](/blog/suniy-intellekt-tarixi/) maqolasida.

## Neyroset qanday ishlaydi: so‘zlarning oddiy tavsifi

Neyroset (neyron tarmoq) — ko‘p qatlamli hisob-kitob tizimi. Ichida millionlab (hozirgi modellarda milliardlab) sonli «og‘irliklar» bor. O‘qitish davomida ular shunday sozlanadiki, model namunalardagi qonuniyatni takrorlay olsin.

Uch tushunchani bilish yetarli:

- **Token** — matnning bo‘lagi. O‘zbek so‘zlari qo‘shimchalar tufayli ko‘pincha bir necha tokenga bo‘linadi, shuning uchun bir xil mazmun turli tilda turli token sonini oladi. Tarifda yoki API narxida token hisobi bo‘lsa, buni hisobga oling ([AI xarajatlari](/blog/ai-xarajatlari/)).
- **Kontekst oynasi** — model bir vaqtda «ko‘ra oladigan» matn hajmi: sizning savolingiz, oldingi xabarlar va yuklagan hujjatingiz. Oynadan chiqib ketgan narsa javobga ta’sir qilmaydi. Hajm vositaga qarab farq qiladi, shuning uchun uni rasmiy sahifadan tekshiring.
- **Temperatura** — javobning «tasodifiyligi» sozlamasi. Past qiymatda javob barqaror va bashorat qilinadigan, yuqorida xilma-xil. Ko‘p chat-ilovalarda bu sozlama ko‘rinmaydi; API orqali ishlaganda o‘zgartiriladi.

Rasm modellari boshqacha ishlaydi: ular shovqindan boshlab, matn tavsifiga mos tasvirni bosqichma-bosqich «tozalab» chiqaradi. Shuning uchun rasmdagi yozuv va aniq shakllar ko‘pincha xato bo‘ladi; bu haqda [neyroset bilan rasm](/blog/neyroset-bilan-rasm/) maqolasida yozilgan.

## Sun’iy intellekt nega fakt to‘qiydi va nega sizning kompaniyangizni bilmaydi

Model **ehtimolga** tayanadi, haqiqatga emas. Agar o‘qitish ma’lumotida biror narsa kam bo‘lsa (masalan, sizning kompaniyangiz, narxingiz yoki mahalliy qonun), u eng ishonarli ko‘rinadigan bo‘lakni tanlaydi. Bu — gallyutsinatsiya: [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/) maqolasida sabablari va tekshiruv usuli yozilgan.

Ikkinchi sabab: model o‘qitish tugagan sanadan keyin yuz bergan voqealarni bilmaydi, agar vosita qidiruvga ulanmagan bo‘lsa. Uchinchi: sizning ichki hujjatlaringiz o‘qitishda bo‘lmagan, ularni siz so‘rovga qo‘shishingiz kerak.

## «Ko‘rinadigan holat → ichki jarayon → qoida» jadvali

| Siz nimani ko‘rasiz | Ichkarida nima bo‘ladi | Amaliy qoida |
|---|---|---|
| Javob juda ishonchli, lekin xato | Model ehtimolli bo‘lakni tanlaydi, fakt tekshirmaydi | Raqam, sana, narxni manbadan solishtiring |
| Uzun suhbatda boshidagi shartni «unutdi» | Kontekst oynasi to‘ldi, eski qism chiqib ketdi | Muhim shartni qayta yozing yoki yangi suhbat boshlang |
| Bir savolga har safar boshqacha javob | Tanlashda tasodifiylik (temperatura) | Aniq format va misol bering |
| Kompaniyangiz haqida noto‘g‘ri gapirdi | Bu ma’lumot o‘qitishda yo‘q edi | Haqiqiy matnni so‘rovga qo‘shing |
| O‘zbekchada g‘alati iboralar | O‘zbekcha namunalar kam bo‘lishi mumkin | Natijani o‘zbek tilini biladigan odam o‘qisin |
| Uzoq hujjatda o‘rtadagi qismni o‘tkazib yubordi | Uzun matnda e’tibor notekis taqsimlanadi | Hujjatni bo‘laklab bering, aniq savol qo‘ying |
| Prompt biroz o‘zgarsa natija o‘zgardi | Model so‘rovdagi har so‘zga sezgir | Ishlagan promptni saqlang va qayta ishlating |

Prompt yozish tafsilotlari uchun — [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/).

## Amaliy misol: narx ro‘yxatisiz va ro‘yxat bilan

**Shartli misol (illustrativ).** Mebel do‘konida mijozlarga javob qoralamasi uchun chat-assistentdan foydalanishmoqchi. Katalogda 40 ta mahsulot.

- **1-urinish:** «Divan narxi qancha va qanday chegirma bor?» — model do‘koningizni bilmaydi, shuning uchun «umumiy» narx va chegirmani o‘ylab topadi.
- **2-urinish:** so‘rovga 40 qatorli narx ro‘yxatini va chegirma qoidasini qo‘shasiz va «faqat shu ro‘yxatdan javob ber, ro‘yxatda yo‘q bo‘lsa, ‘menejerga uzataman’ deb yoz» deysiz.

Ikkinchi holatda javob ro‘yxatga tayanadi, lekin baribir 10 ta tasodifiy javobni qo‘lda tekshirish kerak: agar 10 tadan bittasida xato topilsa, assistentga mijoz bilan to‘g‘ridan-to‘g‘ri yozishga ruxsat bermang. Bu hisob siz uchun «ishonch» o‘lchovi bo‘ladi.

## Oddiy analogiya: telefon klaviaturasi va tajribali xodim

Telefon klaviaturasi keyingi so‘zni taklif qilganini bilasiz. Til modeli ham shunga o‘xshash, faqat u milliardlab namunadan o‘rgangan va butun bir matn bo‘yicha o‘ylaydi. Shuning uchun u qisqa xat, tavsif yoki jadval tuzishda juda foydali.

Boshqa analogiya: model «hamma kitobni o‘qigan, lekin sizning kompaniyangizga hali kelmagan xodim». U umumiy bilimga ega, lekin sizning mahsulotlaringiz, narxlaringiz va mijozlaringizni bilmaydi. Yangi xodimga qanday topshiriq berasiz? Vazifani, kontekstni, namunani va natija formatini aytasiz, so‘ng ishini tekshirasiz. AI bilan ham xuddi shunday ishlash kerak.

Shu ikki analogiya bir narsani tushuntiradi: nega bir xil vosita bir kishida zo‘r, boshqasida o‘rtacha ishlaydi. Farq vositada emas, so‘rovdagi kontekst va tekshiruv odatida.

## Level Marketing tajribasi: AI sizning ma’lumotingiz bilan ishlaydi

Biz Toshkentdagi marketing agentligimiz: 25 dan ortiq mutaxassis (target, SMM, video, analitika), 30 dan ortiq brend ishonadi, Meta reklama kabinetlarida 600 000 dollardan ortiq byudjet boshqarilgan. Modelning ishlash tamoyilidan kelib chiqadigan eng amaliy xulosa: sifat sizning ma’lumotingizga bog‘liq, vosita nomiga emas.

Buni ikki faktda ko‘ramiz. Birinchisi: o‘zimizning taxminan 3 000 ta reklama videomizni matnga aylantirdik va hook, ushlab turish ko‘rsatkichi hamda lid narxini solishtirdik. Video uzunligi va hook qoidalarimiz umumiy maslahatdan emas, shu o‘z ma’lumotimizdan chiqqan. Qoida: model sizning materialingizni tahlil qilsa, foyda beradi; «umuman» so‘ralsa, o‘rtacha javob qaytaradi.

Ikkinchisi: CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi. Bu yerda ham AI sizning real qo‘ng‘iroqlaringiz va lidlaringiz bilan ishlaydi, lekin yakuniy qarorni odam qabul qiladi. Qoida: AI’ga ichki ma’lumotni bering, natijani esa odam tasdiqlasin.

Raqamli taqqoslash uchun: reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma, 2026-yil noyabrigacha) klinikalarda $0,49, ta’limda $1,59, mebel va interyerda $4,39. Bu reklama raqamlari, sotuv emas. Ular AI’ga qanday ma’lumot kiritishingizni belgilaydi: bir xil prompt har bir sohada boshqacha natija beradi, chunki mijozning qarori boshqacha.

Biznesingizda AI qayerda ma’lumot bilan ishlashi mumkinligini bepul auditda ko‘rib chiqamiz: [audit uchun ariza](/ariza/).

## Tadbirkor uchun 7 qoida

1. **Faktni o‘zingiz tekshiring.** Narx, sana, qonun va raqamni model emas, manba tasdiqlaydi.
2. **Kontekstni o‘zingiz bering.** Kompaniya, mahsulot va shartlarni so‘rovga yozing.
3. **Rol, vazifa va formatni ayting.** Aniq so‘rov — barqaror javob.
4. **Uzun suhbatni bo‘laklang.** Muhim shartni vaqti-vaqti bilan takrorlang.
5. **«Bilmayman» deyishga ruxsat bering.** «Ma’lumot yo‘q bo‘lsa, taxmin qilma» deb yozing.
6. **Maxfiy ma’lumotni kiritmang.** Mijoz telefoni, shartnoma va narx hisobi — himoyalangan tarifsiz yo‘q ([AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/)).
7. **Ishlagan promptni saqlang.** Shablon jamoaga ham tegadi va natijani barqaror qiladi.

Modellarning turlari — [sun’iy intellekt turlari](/blog/suniy-intellekt-turlari/) maqolasida.

## Savol-javob

### Sun’iy intellekt o‘zi o‘ylaydimi?

U odamga o‘xshab tushunmaydi: matnda ehtimoli yuqori davomni hisoblaydi. Natija ko‘pincha aqlli ko‘rinadi, lekin bu fikrlash emas, naqsh topish.

### Neyroset internetdan javob qidiradimi?

Yo‘q, agar qidiruv funksiyasi alohida yoqilmagan bo‘lsa. Oddiy rejimda u o‘qitishda olgan bilimiga tayanadi, shuning uchun yangi voqealarni bilmasligi mumkin.

### Nega bir savolga har xil javob beradi?

Javob bo‘laklarni tanlashda tasodifiylik bor. Aniq format, misol va cheklov bersangiz, javob barqarorroq bo‘ladi.

### AI mening ma’lumotlarimdan o‘rganadimi?

Bu vosita va tarifga bog‘liq. Maxfiy ma’lumotni kiritishdan oldin rasmiy sahifada ma’lumotdan foydalanish shartlarini o‘qing.

## Xulosa

Sun’iy intellekt qanday ishlashini bilish ishni soddalashtiradi: model ehtimol bo‘yicha javob quradi, sizning kompaniyangizni bilmaydi va xato qilishi mumkin. Unga kontekst bering, natijani tekshiring va maxfiy ma’lumotni saqlang. Level Marketing’ning bepul auditida sizning marketing ma’lumotlaringiz AI bilan qayerda foyda berishini birga aniqlaymiz.

## Shu mavzuda yana

- [Sun’iy intellekt nima: tadbirkor uchun oddiy tilda](/blog/suniy-intellekt-nima/)
- [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/)
- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
