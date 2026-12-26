---
title: Promptga misol va namunalarni to‘g‘ri berish
description: Promptga misol va namunalarni to‘g‘ri berish qoidalari: nechta namuna kerak, qanday belgilash, mijoz javoblari bo‘yicha tayyor shablon va xatolar.
date: 2026-12-27
slug: promptga-misol-va-namunalarni-togri-berish
type: article
tags: sun’iy intellekt, promptlar, namuna, Claude, ChatGPT
key: promptga-misol-va-namunalarni-togri-berish
rubric: biznes
cohort: biz3
---

Promptga misol va namunalarni to‘g‘ri berish — bu modelga xohlagan natijangizni ta’riflash bilan birga ko‘rsatish. Namunalar vazifangizga yaqin, bir-biridan farqli va ko‘rsatmadan aniq ajratilgan bo‘lishi kerak. Claude qo‘llanmasi 3–5 ta yaxshi namunani tavsiya qiladi, bitta namuna esa ko‘pincha nusxa ko‘chirilishiga olib keladi.

## Nima uchun misol kerak

Ohang va formatni so‘z bilan tasvirlash qiyin: «samimiy, lekin rasmiy» degan iborani har kim boshqacha tushunadi. Ikki namuna esa gap uzunligi, murojaat shakli va tuzilmani darhol ko‘rsatadi. Anthropic hujjati namunalarni javob formati, ohangi va tuzilmasini boshqarishning eng ishonchli usullaridan biri deb ataydi ([Claude prompting qo‘llanmasi](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)). Namunasiz va namunali so‘rov farqining atamalari [Zero-shot va few-shot nima: farqi, misol va shablon](/blog/zero-shot-va-few-shot-nima/) maqolasida.

OpenAI tavsiyasi ham bosqichli: avval ko‘rsatmaning o‘zi bilan sinang, natija yetmasa, bir nechta kirish va javob juftligini qo‘shing. Demak, namuna har bir so‘rovga shart emas.

## Yaxshi namuna qanday bo‘ladi

Uchta talab bor: mos, xilma-xil va ajratilgan.

| Talab | Yaxshi | Yomon |
|---|---|---|
| Mos | haqiqiy mijoz savoliga javob | internetdan olingan boshqa sohadagi matn |
| Xilma-xil | narx, muddat va shikoyat haqida uch xil holat | uchta deyarli bir xil savol |
| Ajratilgan | `<namuna>` teglari yoki aniq sarlavha | ko‘rsatma ichiga aralashgan matn |
| To‘g‘ri | faktlari tekshirilgan | eski narx yozilgan |

Model namunadagi tasodifiy belgilarni ham nusxalaydi. Uchala javob «Albatta!» bilan boshlansa, to‘rtinchisi ham shunday boshlanadi. Shuning uchun boshlanish, uzunlik va so‘zlarni ataylab o‘zgartiring.

Ajratishning eng sodda usuli: promptni uch qismga bo‘ling. Avval vazifa va qoidalar, keyin namunalar, oxirida yangi savol. Har bir qism o‘z sarlavhasiga ega bo‘lsin. Shunda narx o‘zgarganda faqat qoidalarni, ohang o‘zgarganda faqat namunalarni almashtirasiz va model namunadagi eski faktni ko‘rsatma deb qabul qilmaydi.

## Level Marketing tajribasi: namunani qayerdan olish

Level Marketing — Toshkentdagi marketing agentligi, jamoada 25 dan ortiq mutaxassis bor va 30 dan ortiq brend bizga ishonadi. Ish jarayonimizda «strategiya — kontent — ishga tushirish — optimallashtirish» bosqichlari ketma-ket keladi: kontent optimallashtirishda nima ishlagani ko‘rinadi.

Namuna tanlashda ham shu mantiqni qo‘llashni maslahat beramiz: did bo‘yicha emas, natija bergan matnni oling. Biz o‘z reklama videolarimizdan taxminan 3 000 tasini transkripsiya qilib, ushlab qolish, ko‘rish davomiyligi va lid narxini solishtirganmiz. Sizda ham reklama kabineti yoki yozishmalar arxivi bo‘lsa, eng arzon ariza bergan e’lonlarni namuna qilib oling. Ta’lim sohasida reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi 1,59 dollar, ko‘chmas mulkda 2,02 dollar, shuning uchun boshqa sohaning «zo‘r» matni sizga mos kelmasligi mumkin. Kreativlaringizni birga ko‘rib chiqish uchun [bepul auditga yoziling](/ariza/).

## Tayyor shablon: mijoz javoblari

Quyidagi shablonni nusxalab, kvadrat qavslarni to‘ldiring. Namunalar shartli.

> Sen [biznes nomi] administratorisan. Mijoz savoliga qisqa javob yoz. Faqat quyidagi faktlardan foydalan: [narx, manzil, ish vaqti].
> Quyidagi namunalar ohang va tuzilmani ko‘rsatadi, matnini so‘zma-so‘z ko‘chirma.
>
> <namuna>
> Savol: Narxi qancha?
> Javob: Xizmat narxi [summa] so‘mdan boshlanadi va [nimaga] bog‘liq. Aniq hisob uchun o‘lcham yoki rasm yuborasizmi?
> </namuna>
>
> <namuna>
> Savol: Bugun kelsam bo‘ladimi?
> Javob: Bugun [soat] gacha ishlaymiz. Qaysi vaqt qulay, yozib qo‘yaman.
> </namuna>
>
> <namuna>
> Savol: Kecha aytgan muddatda bo‘lmadi.
> Javob: Noqulaylik uchun uzr. Buyurtma raqamini yuboring, hozir holatini tekshirib, soat [vaqt] gacha javob beraman.
> </namuna>
>
> Endi shu savolga javob yoz: [yangi savol].

Uch namuna uch holatni yopadi: narx, tashrif va shikoyat. Shikoyat namunasi bo‘lmasa, model norozi mijozga ham quvnoq ohangda javob berishi mumkin.

## Namunalar to‘plamini yig‘ish tartibi

Namunani har safar noldan o‘ylab topmang, ularni kichik to‘plamda saqlang. Bir hafta davomida eng ko‘p takrorlangan mijoz savollarini yozib boring: narx, muddat, manzil, to‘lov usuli, qaytarish. Har bir guruhdan bitta yaxshi javob tanlang va sinchiklab tahrirlang, chunki model aynan shu matnning sifatini takrorlaydi.

Keyin to‘plamni uch ustunli jadvalga soling.

| Holat | Namuna savol | Tekshirilgan javobda bo‘lishi kerak |
|---|---|---|
| Narx | «Qancha turadi?» | diapazon va aniqlovchi savol |
| Muddat | «Qachon tayyor bo‘ladi?» | shart va tasdiqlash vaqti |
| Norozilik | «Kutganimdek emas» | uzr, buyurtma raqami, muddat |
| Mavzudan tashqari | «Ish bormi?» | qisqa javob va kimga yozish |

Promptga to‘plamning hammasini emas, hozirgi vazifaga mos uch-to‘rttasini qo‘ying. Narx yoki shart o‘zgarsa, avval jadvalni, keyin promptni yangilang.

## Ko‘p uchraydigan xatolar

1. Bitta namuna berish — javob uning nusxasiga aylanadi.
2. Yomon namunani «bunday qilma» deb qo‘shish. Model undagi iboralarni eslab qoladi; yaxshisini ko‘rsatgan ma’qul.
3. Haqiqiy mijoz ismi va telefonini namunada qoldirish. Ularni «Mijoz A» bilan almashtiring.
4. Namunada eski aksiya yoki narxni qoldirish.
5. Juda ko‘p namuna. Uzun ro‘yxat ko‘rsatmani ko‘mib yuboradi.

## Natijani qanday tekshirish

Yangi, namunalarda yo‘q savollarni bering: chegirma so‘rash, ruscha yozilgan savol, mavzudan tashqari so‘rov. Javoblarni uchta mezonda tekshiring: fakt to‘g‘rimi, ohang mosmi, namunadan ko‘chirilmaganmi. Xato takrorlansa, unga mos yana bitta namuna qo‘shing. Prompt andozasini hamma xodim ishlatsa, uni bitta hujjatda saqlang va narx o‘zgarganda yangilang. Boshqa usullar: [Prompt turlari: 10 usul, misol va qachon ishlatish](/blog/prompt-turlari/).

## Namuna bilan va namunasiz: farqni qanday ko‘rish

Bitta kichik tajriba o‘tkazing. Bir xil vazifani ikki marta bering: birinchisida faqat ko‘rsatma, ikkinchisida ko‘rsatma va uchta namuna. Beshta yangi savolga javoblarni yonma-yon qo‘ying va uch narsani sanang: nechtasida fakt xato, nechtasida ohang mos emas, nechtasini tahrirsiz yuborish mumkin. Namunali variant ustun chiqmasa, namunalar vazifaga mos emas yoki juda bir xil. Ularni almashtirib, sinovni takrorlang. Shunday qilsangiz, promptni tuyg‘u bilan emas, sanoq bilan yaxshilaysiz va jamoaga qaysi variant ishlatilishini asoslab bera olasiz.

## Savol-javob

### Nechta namuna yetarli?

Anthropic Claude uchun 3–5 ta namunani tavsiya qiladi. Keyin natijani o‘lchab qaror qiling.

### Namunani modelning o‘ziga yozdirsa bo‘ladimi?

Ha, lekin faktlarni o‘zingiz tekshiring va eng yaxshilarini tanlang.

### `<namuna>` teglari shartmi?

Shart emas. Muhimi, namuna ko‘rsatmadan aniq ajralsin; teg yoki «1-namuna» sarlavhasi ham bo‘ladi.

### O‘zbekcha javob uchun inglizcha namuna bersa bo‘ladimi?

Javob tilidagi namuna ohangni yaxshiroq ko‘rsatadi. O‘zbekcha javob kerak bo‘lsa, o‘zbekcha namuna bering.

## Xulosa

Namuna — modelga «mana shunday» deyishning eng qisqa yo‘li. Mos, turli va ajratilgan 3–5 ta namuna bering, keyin yangi savollarda sinang. Javoblar sifatli bo‘lib, ariza hali ham kam bo‘lsa, taklifning o‘zini tekshirish vaqti kelgan: bepul auditda boshlaymiz.

## Shu mavzuda yana

- [ChatGPT dan promptning o‘zini yozdirish](/blog/chatgpt-dan-promptning-ozini-yozdirish/)
- [Yomon prompt nima uchun ishlamaydi: AI shablon javobi](/blog/ai-yordamida-yomon-prompt-nima-uchun-ishlamaydi/)
- [Claude uchun promptlar: rasmiy qo‘llanma va 30 ta prompt](/blog/claude-uchun-promptlar/)
