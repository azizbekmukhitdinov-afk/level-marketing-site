---
title: Meta prompting nima: AI o‘ziga prompt yozganda
description: Meta prompting nima: modeldan prompt yozdirish yoki yaxshilash usuli, tayyor meta-prompt shabloni, misol, sinov tartibi va ehtiyot choralari.
date: 2026-12-27
slug: meta-prompting-nima
type: article
tags: meta prompting, prompt, sun’iy intellekt, prompt-injiniring
key: meta-prompting-nima
rubric: biznes
cohort: biz3
---

Meta prompting — bu sun’iy intellektdan javobni emas, avval shu javob uchun yaxshi prompt (ko‘rsatma) yozib yoki yaxshilab berishni so‘rash usuli. Siz vazifa, auditoriya va natija mezonini aytasiz, model esa to‘liq ko‘rsatma tuzadi; uni o‘qib, sinab, keyin ish shabloniga aylantirasiz.

## Meta prompting qanday ishlaydi

Ish ikki qatlamda boradi: birinchi so‘rovda model prompt yozadi, ikkinchisida o‘sha prompt bajariladi. [OpenAI qo‘llanmasi](https://developers.openai.com/api/docs/guides/prompt-generation) meta-promptni vazifa tavsifi asosida yaxshi prompt yaratadigan yoki mavjudini yaxshilaydigan ko‘rsatma deb tushuntiradi.

Ilmiy adabiyotda atama torroq ma’noda ham ishlatiladi: [Suzgun va hammuallifining maqolasida](https://arxiv.org/abs/2401.12954) bitta model «dirijyor» bo‘lib, vazifani bo‘laklarga ajratadi va har bo‘lakni alohida «ekspert» ko‘rsatma bilan bajartiradi. Kundalik ishda ko‘pchilik birinchi, oddiy ma’noni nazarda tutadi.

## Oddiy prompt va meta prompt farqi

Oddiy promptda siz natijani so‘raysiz, meta promptda esa natijaga olib boradigan ko‘rsatmani.

| Mezon | Oddiy prompt | Meta prompt |
|---|---|---|
| So‘raladigan narsa | tayyor matn | ko‘rsatma (shablon) |
| Qayta ishlatish | ko‘pincha bir marta | ko‘p marta |
| Kimga foydali | tez savol | takrorlanadigan ish |
| Vaqt | kamroq | boshida ko‘proq |

Oddiy promptning tuzilishi haqida: [prompt nima](/blog/prompt-nima/).

## Meta-prompt namunasi

Quyidagi shablonni ko‘chiring va kvadrat qavslarni to‘ldiring.

> Sen prompt yozuvchi mutaxassissan. Vazifam: [nima qilinishi kerak]. Natijani o‘qiydigan odam: [kim]. Yaxshi natija mezonlari: [3 ta mezon]. Cheklovlar: [til, uzunlik, nima yozilmasin]. Avval menga yetishmayotgan ma’lumot bo‘yicha ko‘pi bilan 5 ta savol ber. Javobimdan keyin tayyor promptni yoz: rol, kontekst, vazifa, qadamlar, format va bitta misol bilan.

Muhim qism — «avval savol ber» degan jumla. Usiz model yetishmayotgan joyni o‘zi to‘ldirib yuborishi mumkin, masalan narx yoki muddat to‘qiydi.

## Level Marketing tajribasi: mezonsiz prompt yaxshilanmaydi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 25 dan ortiq mutaxassisimiz bor. Biz taxminan 3 000 ta o‘z reklama videomizni transkripsiya qilib, birinchi soniyalarda ushlab qolish, oxirigacha ko‘rish va lid narxini solishtirganmiz. Shu ishdan hook va video uzunligi bo‘yicha qoidalarimiz kelib chiqqan.

Undan amaliy xulosa: meta-promptga «yaxshi yoz» emas, o‘lchanadigan mezon bering. Masalan, «birinchi jumla 12 so‘zdan oshmasin, unda mijoz muammosi bo‘lsin, chegirma va natija va’dasi qo‘shilmasin». Model yozgan promptni ham ikki-uch variantda sinang va qaysi biri ariza olib kelishini reklamada tekshiring. Matnlaringiz va reklama jarayoningizni ko‘rib chiqishni istasangiz, [bepul auditga ariza qoldiring](/ariza/).

Yana bir odat: ishlagan promptni bitta umumiy faylda versiya va sana bilan saqlang. Kim o‘zgartirgani va nima uchun o‘zgartirgani yozilsa, natija yomonlashganda oldingi variantga qaytish oson bo‘ladi. Model yangilangach, o‘sha faylni ochib, sinov savollarini qayta yuriting.

Prompt natijasi jamoada kim tomonidan tekshirilishini ham oldindan belgilang.

## Qadam-baqadam misol

Shartli misol: Yunusoboddagi mebel do‘koni mijoz savollariga javob shabloni tayyorlamoqchi.

1. Meta-promptga vazifa yoziladi: «Instagram’dagi narx savoliga javob».
2. Model so‘raydi: narx oralig‘i qanday, yetkazib berish bormi, qaysi tilda?
3. Do‘kon egasi haqiqiy ma’lumotni beradi.
4. Model prompt yozadi: rol — menejer, javob 4 jumlagacha, oxirida o‘lchamni so‘rash, yo‘q ma’lumot bo‘lsa «aniqlab beraman» deyish.
5. 10 ta eski savolda sinaladi, xatolar modelga qaytariladi: «shu 3 javob nega yomon, promptni tuzat».

| Sinov bosqichi | 10 savoldan to‘g‘ri javob |
|---|---|
| Birinchi prompt | 6 |
| Xatolar qaytarilgach | 8 |
| Misol qo‘shilgach | 9 |

Sonlar shartli, lekin tartib foydali: har o‘zgarishdan keyin o‘sha savollarda qayta tekshiring.

## Qachon ishlatish kerak va qachon yo‘q

Meta prompting takrorlanadigan va sifati o‘lchanadigan ishda o‘zini oqlaydi: mijozga javob, mahsulot tavsifi, hisobot xulosasi. Bir martalik oddiy savolga kerak emas. Doimiy qoidalarni esa [tizimli prompt](/blog/tizimli-prompt-nima/) ichida saqlang.

Ehtiyot choralari: model o‘ylab topgan misollarni haqiqiy deb qoldirmang; uzun va takrorli ko‘rsatmani qisqartiring; mijoz ismi va raqamini sinov matniga qo‘ymang; model almashsa, promptni qayta tekshiring.

## Mavjud promptni yaxshilash uchun so‘rov

Ko‘pincha noldan yozish emas, ishlayotgan ko‘rsatmani tuzatish kerak bo‘ladi. Buning uchun modelga eski promptni, natijani va shikoyatni birga bering. Faqat «yaxshiroq qil» desangiz, u matnni uzaytirib yuborishi mumkin.

> Quyida hozirgi promptim va u bergan 3 ta javob. Muammo: [masalan, javoblar juda uzun va narxni to‘qiydi]. Avval muammo sababini 3 jumlada tushuntir. Keyin promptga eng kam o‘zgartirish kirit, o‘zgargan qatorlarni alohida ko‘rsat va uzunlikni oshirma.

«Eng kam o‘zgartirish» talabi muhim: shunda qaysi tahrir natijani o‘zgartirganini bilasiz. Bir vaqtda o‘nta narsa o‘zgarsa, sabab yo‘qoladi.

## Meta-promptni baholash mezonlari

Model yozgan ko‘rsatmani ishlatishdan oldin quyidagi savollar bilan tekshiring.

| Tekshiruv | Yaxshi belgisi | Yomon belgisi |
|---|---|---|
| Vazifa | bitta aniq ish | bir nechta aralash maqsad |
| Kontekst | haqiqiy ma’lumot | model to‘qigan faktlar |
| Format | uzunlik va tuzilma yozilgan | «chiroyli yoz» |
| Cheklov | nima qilinmasligi aytilgan | cheklov yo‘q |
| Noma’lum holat | «bilmasam so‘rayman» qoidasi | taxmin qilishga ruxsat |

Beshtadan ikkitasi yomon tomonda bo‘lsa, promptni jamoaga tarqatmang. Qisqa va aniq ko‘rsatma odatda uzun, lekin takrorli matndan yaxshiroq ishlaydi.

## Jamoada qanday joriy qilinadi

Bitta vazifadan boshlang va bir haftaga bitta mas’ul tayinlang. U promptni yozdiradi, sinaydi va xodimlarga faqat tekshirilgan variantni beradi. Hammaga o‘zicha prompt yozdirish natijani har xil qilib yuboradi.

## Savol-javob

### Meta prompting va prompt-injiniring bir xilmi?

Yo‘q. [Prompt-injiniring](/blog/prompt-injiniring-nima/) — ko‘rsatma yozish ko‘nikmasi, meta prompting — uning usullaridan biri.

### Dasturlash bilish kerakmi?

Yo‘q, oddiy chat oynasida ishlaydi. API orqali avtomatlashtirish uchun dasturchi kerak bo‘ladi.

### O‘zbekcha prompt yozdirsa bo‘ladimi?

Ha, lekin natijani o‘zbek tilida so‘zlashuvchi tekshirsin va kerak bo‘lsa ruscha yoki inglizcha variant bilan solishtirsin.

### Model yozgan prompt doim yaxshiroqmi?

Yo‘q. U uzunroq bo‘lishi mumkin, sifatni faqat sinov ko‘rsatadi.

## Xulosa

Meta prompting — AI’ni prompt muallifi sifatida ishlatish. Vazifa va mezonni aniq ayting, savol berdiring, 10 ta real misolda sinang va ishlagan variantni jamoa faylida sana bilan saqlang. Shunda keyingi safar noldan boshlamaysiz.

## Shu mavzuda yana

- [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/)
- [Prompt-injiniring nima: usullar, misol va ko‘nikma](/blog/prompt-injiniring-nima/)
- [Tizimli prompt nima: namuna va yozish tartibi](/blog/tizimli-prompt-nima/)
