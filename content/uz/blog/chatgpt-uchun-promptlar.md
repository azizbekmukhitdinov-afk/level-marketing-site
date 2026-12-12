---
title: ChatGPT uchun promptlar: formula va 40 ta tayyor prompt
description: ChatGPT uchun promptlar: 6 qismli formula, sotuv, reklama, kontent, tahlil, HR, o‘qish, rasm va kundalik ishlar uchun 40 ta nusxa ko‘chiriladigan prompt.
date: 2026-12-13
slug: chatgpt-uchun-promptlar
type: article
tags: chatgpt promptlar, prompt namunalari, prompt formulasi, ai biznes, custom instructions
key: chatgpt-uchun-promptlar
rubric: biznes
---

ChatGPT uchun prompt — bu modelga topshiriq beradigan matn. Yaxshi prompt oltita qismdan iborat: rol, kontekst, vazifa, format, cheklov va namuna. Shu oltitasini to‘ldirsangiz, javob umumiy gapdan aniq ishga aylanadi. Quyida formula, 8 guruhda 40 ta nusxa ko‘chirib ishlatiladigan prompt va ularni o‘z biznesingizga moslash qoidasi bor.

## ChatGPT prompt formulasi: 6 qism

OpenAI’ning o‘z yordam sahifasida uch qoida ta’kidlanadi: aniq va tushunarli yozish, javobni qadam-baqadam yaxshilash (iterativ) va kerakli ohangni nomlash ([ChatGPT uchun prompt yozish bo‘yicha tavsiyalar](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)). Dasturchilar uchun qo‘llanmada bunga namunalar (kirish-chiqish juftliklari) va modelda yo‘q kontekstni berish qo‘shiladi ([OpenAI prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)). Biz buni oltita qismga bo‘lamiz.

| Qism | Savol | Misol |
|---|---|---|
| Rol | Kim sifatida javob bersin? | «Sen savdo bo‘limi rahbarisan» |
| Kontekst | Vaziyat va auditoriya qanday? | «Toshkentda bolalar kiyimi do‘koni, mijoz — onalar» |
| Vazifa | Aniq nima qilinsin? | «3 ta sarlavha yoz» |
| Format | Natija qanday ko‘rinsin? | «Jadval: variant, sabab» |
| Cheklov | Nima mumkin emas? | «80 so‘zdan oshmasin, vada berma» |
| Namuna | Yaxshi javob qanday? | «Masalan: …» |

Qoida: ketma-ketlik muhim emas, lekin kontekst va format yo‘q bo‘lsa, model taxmin qiladi. Prompt yozishning umumiy qoidalari: [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/).

## ChatGPT prompt generator: promptni ChatGPT’ning o‘ziga yozdiring

Prompt generator — bu alohida dastur emas, oddiy usul: ChatGPT’dan so‘ralgan vazifa uchun prompt yozishni so‘rang. Shablon:

```
Men [vazifa] qilmoqchiman. Auditoriya: [kim]. Natija: [format].
Menga shu vazifa uchun to‘liq prompt yoz: rol, kontekst, vazifa, format, cheklov bo‘lsin.
Avval menga prompt uchun yetishmayotgan 5 ta savol ber.
```

Savollarga javob bergach, chiqqan promptni yangi suhbatda sinab ko‘ring. Bu yo‘l oddiy «reklama yoz» so‘rovidan aniqroq natija beradi.

## ChatGPT uchun tayyor promptlar: 8 guruhda 40 ta

Qavs ichidagi joylarni o‘zingizning ma’lumotingiz bilan almashtiring. Mijozlarning shaxsiy ma’lumotlarini (telefon, shartnoma raqami) qo‘ymang; qanday ma’lumotni kiritmaslik haqida: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

### Sotuv uchun promptlar (1–5)

1. `Sen sotuv rahbarisan. Mijoz «[e’tiroz, masalan: qimmat]» dedi. Mahsulot: [nima]. 3 ta javob yoz: tushunish bilan, savol bilan, taqqoslash bilan. Har biri 2 jumla.`
2. `[Soha] egasiga Telegram’da birinchi xabar yoz. Maqsad: suhbat boshlash, sotmaslik. 40 so‘zgacha, salomlashish va bitta savol bilan.`
3. `Quyidagi ma’lumotdan 1 sahifali tijorat taklifi tuz: mahsulot [..], narx [..], muddat [..]. Tuzilma: muammo, yechim, narx, keyingi qadam.`
4. `Telefon qo‘ng‘irog‘i skripti yoz: [mahsulot], mijoz lid qoldirgan. 5 qadam: salom, ehtiyoj, taklif, e’tiroz, kelishuv. Har qadamda 1–2 jumla.`
5. `Mijoz 3 kundir javob bermayapti. 3 ta qisqa eslatma xabari yoz, har biri boshqa sababli: yangi ma’lumot, savol, vaqt cheklovi. Bosim qilma.`

Ko‘proq: [Sotuv uchun promptlar: 25 ta tayyor prompt va tekshiruv](/blog/sotuv-uchun-promptlar/).

### Reklama uchun promptlar (6–10)

6. `[Mahsulot] uchun Instagram reklamasiga 10 ta sarlavha yoz. Auditoriya: [kim]. Har biri 8 so‘zgacha, bittasida raqam bo‘lsin, vada va «kafolat» so‘zlarisiz.`
7. `Meta reklama matni, 3 variant: muammo bilan, natija bilan, savol bilan. Mahsulot [..], taklif [..], tugma: lid shakli. Har biri 40 so‘zgacha.`
8. `Quyidagi reklama matnini qisqartir: [matn]. Ma’nosini va taklifni saqla, 50 % qisqa bo‘lsin. Ikki variant ber.`
9. `Reels’ning birinchi 3 soniyasi uchun 8 ta ochilish jumlasi yoz. Mavzu: [..]. Jumla nutqda aytiladigan, kitobiy bo‘lmasin.`
10. `Reklama testi rejasi: bitta o‘zgaruvchini sinash uchun 4 ta variant (sarlavha, rasm, taklif, tugma). Jadval: nima o‘zgaradi, nimani o‘lchaymiz, qachon to‘xtatamiz.`

### Kontent uchun promptlar (11–15)

11. `[Soha] uchun 30 kunlik kontent-reja tuz. Jadval: sana, format (post, Reels, Stories), mavzu, maqsad. 40 % foydali, 30 % ishonch, 30 % taklif.`
12. `Quyidagi faktlardan Instagram post yoz: [faktlar]. 120 so‘z, oddiy til, oxirida bitta savol. Fakt qo‘shma.`
13. `Karusel uchun 8 slayd matni: 1-slayd sarlavha, 2–7 qadamlar, 8-slayd taklif. Mavzu: [..]. Har slaydda 20 so‘zgacha.`
14. `Mijozlar tez-tez so‘raydigan 10 ta savolni yoz va har biriga qisqa javob ber. Soha: [..]. Narx va muddat o‘rniga [..] qoldir.`
15. `Mijoz sharhiga javob yoz. Sharh: «[matn]». Ohang: samimiy, hurmat bilan. Salbiy bo‘lsa, kechirim so‘rab, yechim taklif qil. 50 so‘zgacha.`

### Tahlil uchun promptlar (16–20)

16. `Quyida reklama hisoboti (jadval). Eng yomon 3 kampaniyani top va sababini taxmin qil. Har taxmin uchun qaysi raqam bilan tekshirishni yoz. Jadval: [..]`
17. `Men bergan 5 ta sharhni mavzularga ajrat: narx, sifat, xizmat, yetkazish. Har mavzuda nechta sharh borligini va bittadan iqtibosni ko‘rsat.`
18. `Google Sheets uchun formula yoz: [tavsif, masalan: A ustunidagi sana bo‘yicha oylik jami]. Formula, qanday ishlashi va bitta sinov misoli bo‘lsin.`
19. `Ikki variant orasida tanlov qilishim kerak: [A] va [B]. Mezonlar: narx, vaqt, xavf. Jadval va tavsiya ber, taxminlaringni alohida yoz.`
20. `Bu raqamlarni 5 jumlada tushuntir: [raqamlar]. Oddiy tilda, direktor uchun. Nima yaxshilandi, nima yomonlashdi, nima qilish kerak.`

Raqamlarni har doim o‘zingiz qayta tekshiring: [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/).

### HR uchun promptlar (21–25)

21. `[Lavozim] uchun vakansiya e’loni yoz. Ma’lumot: maosh [..], jadval [..], joy [..], talablar [..]. Tuzilma: nima qilasiz, nima beramiz, kimni qidiramiz. Kamsituvchi so‘zlarsiz.`
22. `[Lavozim] uchun suhbat savollari: 8 ta, har biriga «yaxshi javob belgisi» va «xavfli belgi». Nomzodning shaxsiy hayotiga oid savol bo‘lmasin.`
23. `Yangi xodim uchun 30 kunlik moslashuv rejasi: 1-hafta, 2-hafta, 3–4-hafta. Lavozim: [..]. Har haftada 3 ta vazifa va tekshiruv mezoni.`
24. `Nomzodga hurmatli rad javobi yoz. Sabab: [..]. 60 so‘zgacha, kelajakda bog‘lanish imkoniyatini qoldir.`
25. `Lavozim yo‘riqnomasi qoralamasi: [lavozim]. Bo‘limlar: maqsad, vazifalar, natija ko‘rsatkichlari, bo‘ysunish. Yuridik tekshiruv uchun qoralama ekanini yoz.`

Ko‘proq: [HR uchun promptlar: 22 ta tayyor prompt va tekshiruv](/blog/hr-uchun-promptlar/).

### O‘qish uchun promptlar (26–30)

26. `[Mavzu]ni 12 yoshli bolaga tushuntirgandek tushuntir. Keyin 3 ta tekshiruv savoli ber.`
27. `[Ko‘nikma] uchun 7 kunlik reja: kuniga 30 daqiqa. Har kunga bitta vazifa va o‘z-o‘zini tekshirish savoli.`
28. `Shu matn bo‘yicha 10 ta test savoli tuz, 4 variantli. Javob kalitini va har javob uchun bir jumla izoh yoz. Matn: [..]`
29. `Mening yozgan matnimdagi xatolarni top. Faqat xatolar ro‘yxatini ber: joy, nima xato, qanday to‘g‘rilash. Matnni o‘zgartirma.`
30. `Men [mavzu]ni o‘z so‘zlarim bilan tushuntiraman. Xatolarimni toping va tushunmagan joylarimni so‘rang: [mening tushuntirishim].`

### Rasm va foto uchun promptlar (31–35)

31. `Mahsulot fotosining fonini [oq stol, yumshoq yorug‘lik] qilib o‘zgartir. Mahsulotning shakli, rangi va yozuvini o‘zgartirma.`
32. `Banner uchun fon rasmi: [rang, kayfiyat], o‘rtada matn uchun bo‘sh joy, hech qanday yozuvsiz. Format: 16:9.`
33. `Restoran menyusi uchun [taom nomi] fotosi: yuqoridan ko‘rinish, tabiiy yorug‘lik, oddiy likopcha. Mavjud bo‘lmagan masalliq qo‘shma.`
34. `Post uchun illyustratsiya: [mavzu], tekis (flat) uslub, brend ranglari [#..], yozuvsiz, kvadrat.`
35. `Yuklangan fotodagi odamning yuzi va kiyimini o‘zgartirmasdan, orqa fonni [joy]ga almashtir.`

Rasm formulasi va yana ko‘p shablonlar: [Rasm uchun promptlar: ChatGPT va Gemini uchun 25 ta shablon](/blog/rasm-uchun-promptlar/). Boshqa odamning yuzi bilan ishlashda ruxsat va qonun qoidalarini unutmang.

### Kundalik ishlar uchun promptlar (36–40)

36. `Uchrashuvga tayyorgarlik: ishtirokchi [kim], maqsad [..]. 5 ta savol, 3 ta xavf va 1 ta kutilgan e’tiroz yoz.`
37. `Quyidagi xatga javob yoz: [xat]. Ohang: rasmiy lekin iliq. Mening fikrim: [..]. 100 so‘zgacha.`
38. `Mana mening haftalik vazifalarim: [ro‘yxat]. Muhimlik va shoshilinchlik bo‘yicha tartibla, har kunga 3 tadan vazifa qo‘y.`
39. `Oila uchun 5 kunlik tushlik menyusi: byudjet [so‘m], 4 kishi, mahalliy mahsulotlar. Xaridlar ro‘yxatini ham yoz.`
40. `Hamkorimga qiyin xabar yozishim kerak: [vaziyat]. 3 ta variant ber: to‘g‘ridan-to‘g‘ri, yumshoq, kompromissli.`

## Level Marketing tajribasi: promptni raqam bilan sinash

Biz Toshkentdagi marketing agentligimiz: 3 yildan beri bozordamiz, 30 dan ortiq brend va 50 dan ortiq loyiha bilan ishlaganmiz, Meta reklama kabinetlarida 600 000 dollardan ortiq byudjetni boshqarganmiz. Prompt mavzusiga tegishli ikki aniq fakt bor.

Birinchisi: o‘z reklama videolarimizning taxminan 3 000 tasini matnga aylantirib, hook rate, hold rate va lid narxini solishtirganmiz. Hook va video uzunligi bo‘yicha qoidalarimiz shu tahlildan chiqqan. Sizga undan kelib chiqadigan qoida: matnning «chiroyli» ko‘rinishi o‘lchov emas, o‘lchov raqam. Shu sabab 6–10-promptlar bergan variantlarni «chiroyli» deb emas, test bilan tanlang: bir xil auditoriya, bir xil byudjet, o‘zgaruvchi bittagina.

Ikkinchisi: bizning CRM’imizdagi AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlar haqida eslatadi. Undan chiqadigan qoida: 1–5 guruhdagi promptlarga haqiqiy e’tirozlaringizni (o‘z qo‘ng‘iroqlaringizdan) bering, internetdagi umumiy ro‘yxatni emas.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi sohaga qarab farq qiladi:

| Soha | O‘rtacha lid narxi |
|---|---|
| Ta’lim | ≈ $1,59 |
| Klinika va tibbiyot | ≈ $0,49 |
| Mebel va interyer | ≈ $4,39 |

Bu reklama raqamlari, sotuv emas. Xulosa: ChatGPT matn yozadi, lekin matn yaxshimi, bozor aytadi. Reklamangizni bepul auditdan o‘tkazish uchun [ariza qoldiring](/ariza/).

## Custom instructions va Projects: promptni har safar yozmaslik

Custom instructions — ChatGPT’ning har javobida hisobga oladigan doimiy ko‘rsatmalaringiz (rol, ohang, til, format). Veb-versiyada: Settings, Personalization, Custom instructions. Bepul va Go tariflarida 1 500 belgigacha, Plus, Pro, Business, Enterprise va Education tariflarida 5 000 belgigacha saqlanadi (OpenAI [yordam sahifasi](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions), 2026-yil dekabr holatiga). Joriy chegarani o‘sha sahifadan tekshiring.

Namuna ko‘rsatma:

```
Men Toshkentda [soha] bilan shug‘ullanaman. Lotin yozuvidagi oddiy o‘zbek tilida yoz.
Qisqa javob ber. Raqam yoki fakt bo‘lsa, manbasini yoz yoki «tasdiqlanmagan» deb belgila.
```

Bitta mavzu bo‘yicha ko‘p fayl va doimiy qoida kerak bo‘lsa, Projects qulay: [ChatGPT Projects va GPT’lar: jamoa uchun yordamchi qurish](/blog/chatgpt-loyihalar-va-gpts/). ChatGPT’dan foydalanishni boshlayotganlar uchun: [ChatGPT’dan foydalanish: tadbirkor uchun boshlang‘ich qo‘llanma](/blog/chatgpt-dan-foydalanish/). ChatGPT sizning mintaqangizda va tilingizda ishlashini rasmiy sahifadan tekshiring; o‘zbekcha matnda qo‘shimchalar va apostroflarni doim o‘qib chiqing.

## Prompt yozishdagi 7 ta tipik xato

- **Juda umumiy vazifa.** «Reklama yoz» o‘rniga mahsulot, auditoriya, taklif va uzunlikni yozing.
- **Kontekstsiz raqam.** Model sizning narxingiz va muddatingizni bilmaydi; bermasangiz, to‘qiydi.
- **Bir vaqtda 5 ta vazifa.** Bitta suhbatda bitta vazifa; murakkabini bo‘laklarga bo‘ling.
- **Format yo‘q.** Jadval, ro‘yxat yoki so‘z soni so‘ralmasa, javob cho‘ziladi.
- **Birinchi javobga ishonish.** Ikkinchi aylanada «qisqaroq», «ohangni yumshat» deb yaxshilang.
- **Shaxsiy ma’lumot kiritish.** Telefon, parol, shartnoma tafsilotlarini yozmang.
- **Faktni tekshirmaslik.** Qonun, narx, statistika bo‘yicha javobni rasmiy manbadan tasdiqlang.

Pul topish yoki «kafolatli daromad» haqidagi promptlar foydasiz; ularga tayyor ro‘yxat bermaymiz.

## Savol-javob

### ChatGPT uchun eng yaxshi prompt qanday bo‘ladi?

Rol, kontekst, vazifa, format, cheklov va namunani o‘z ichiga olgan, bitta aniq natijani so‘raydigan prompt. Yuqoridagi 6 qismli formula shuni beradi.

### ChatGPT’da foto uchun prompt qanday yoziladi?

Nimani tasvirlash, qanday yorug‘lik va fon, qaysi format va nimaga tegmaslik kerakligini yozing. Tayyor shablonlar 31–35-bandlarda va alohida maqolada.

### Promptlarni o‘zbek tilida yozsa bo‘ladimi?

Ha, lekin o‘zbekcha natijani o‘qib chiqish kerak: qo‘shimcha va apostrof xatolari uchraydi. Murakkab vazifada ruscha yoki inglizcha so‘rab, natijani o‘zbekchaga tarjima qildirish ham mumkin.

### Prompt generator bormi?

Alohida dastur shart emas: ChatGPT’ning o‘zidan prompt yozishni so‘rang va avval u sizga aniqlashtiruvchi savollar bersin.

## Xulosa

Yaxshi prompt — formula, konkret ma’lumot va tekshiruv. 40 ta promptdan 3–4 tasini tanlab, o‘z raqamlaringiz bilan sinang, ishlaganini Custom instructions yoki Projects’ga saqlang. Reklama matnlarini sinashda yordam kerak bo‘lsa, Level Marketing’ning bepul auditiga [murojaat qiling](/ariza/).

## Shu mavzuda yana

- [Biznes uchun promptlar: 25 ta tayyor prompt va moslash qoidasi](/blog/biznes-uchun-promptlar/)
- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
- [ChatGPT Projects va GPT’lar: jamoa uchun yordamchi qurish](/blog/chatgpt-loyihalar-va-gpts/)
