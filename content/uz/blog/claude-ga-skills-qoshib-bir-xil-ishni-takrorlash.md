---
title: Claude ga Skills qo‘shib bir xil ishni takrorlash: qanday
description: Claude ga Skills qo‘shib bir xil ishni takrorlash: skill nima, SKILL.md namunasi, yuklash va sinash qadamlari, tariflar va xavfsizlik qoidalari.
date: 2026-12-27
slug: claude-ga-skills-qoshib-bir-xil-ishni-takrorlash
type: article
tags: Claude, Skills, avtomatlashtirish, AI
key: claude-ga-skills-qoshib-bir-xil-ishni-takrorlash
rubric: biznes
cohort: biz3
---

Claude ga Skills qo‘shib bir xil ishni takrorlash — ko‘rsatma, namuna va kerak bo‘lsa fayllarni bitta papkaga yig‘ib, Claude mos vazifada uni o‘zi yuklaydigan qilish. Skill papkasining asosiy fayli SKILL.md: unda nom, tavsif va qoidalar yoziladi.

## Skill nima va promptdan farqi

[Claude yordam markaziga ko‘ra](https://support.claude.com/en/articles/12512180-use-skills-in-claude) skill — Claude mos vazifada ishga tushiradigan ko‘rsatmalar to‘plami. Oddiy promptni har safar qayta yozasiz, skill esa saqlanadi va tavsifga qarab o‘zi tanlanadi. Funksiya Free, Pro, Max, Ultra, Team va Enterprise rejalarida mavjud, lekin kod bajarish (code execution and file creation) yoqilgan bo‘lishi kerak (2026-yil dekabr holatiga).

| Belgi | Prompt | Skill |
|---|---|---|
| Qayerda turadi | suhbatda | hisobda saqlanadi |
| Qachon ishlaydi | siz yozganda | tavsif mos kelganda |
| Fayllar | qo‘lda yuklanadi | papkaga kiradi |
| Jamoaga ulashish | matn yuborish | Team va Enterprise da ulashish |

## SKILL.md namunasi

[Skill yaratish qo‘llanmasi](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) ikkita majburiy maydonni ko‘rsatadi: name (64 belgigacha) va description (1024 belgigacha). Quyidagini moslang:

```
---
name: haftalik-hisobot
description: Haftalik marketing hisobotini shablon bo‘yicha tayyorlaydi. Foydalanuvchi hisobot yoki haftalik natija so‘raganda ishlating.
---

# Haftalik hisobot
1. Jadvaldagi sarf, lid va lid narxini hisobla.
2. O‘tgan hafta bilan solishtir.
3. Uchta xulosa va ikkita keyingi qadam yoz.
Raqam yetishmasa, o‘ylab topma, so‘ra.
```

Tavsifda qachon ishlatilishini aniq yozing: model shunga qarab qaror qiladi.

## Yuklash va sinash

1. Sozlamalar → Capabilities da fayl yaratish va kod bajarishni yoqing (yorliq nomi versiyaga qarab o‘zgarishi mumkin).
2. Papka nomi skill nomiga mos bo‘lsin, papkani ZIP qiling: ildizda papkaning o‘zi turadi.
3. Yordam sahifasiga ko‘ra yuklash yon paneldagi Plugins bo‘limi orqali: Add → Upload plugin. Menyu yangilanishi mumkin.
4. Uni yoqing va bir nechta so‘rov bilan sinang.

Tez yo‘l: Claude dan skill yaratishda yordam so‘rash va natijani tahrirlash. Ko‘p uchraydigan yuklash xatolari: ZIP katta, papka nomi mos emas, SKILL.md yo‘q.

## Qaysi ishlar mos keladi

| Ish | Mos | Izoh |
|---|---|---|
| Haftalik hisobot | ha | shakl doimiy |
| Brend ohangida post qoralamasi | ha | namunalar qo‘shiladi |
| Tijorat taklifi shabloni | ha | narx odam tasdiqlaydi |
| Bir martalik tadqiqot | yo‘q | prompt yetadi |
| Yuridik xulosa | yo‘q | mutaxassis kerak |

Prompt yozish asoslari uchun [Prompt nima: tuzilishi, namunalar va tez-tez xatolar](/blog/prompt-nima/), doimiy ko‘rsatma uchun [Tizimli prompt nima: namuna va yozish tartibi](/blog/tizimli-prompt-nima/) ni o‘qing. Google yordamchisidagi o‘xshash imkoniyat [Gemini Gems nima: Skills’ga o‘tish va 3 ta tayyor ko‘rsatma](/blog/gemini-gems-biznes-uchun/) da.

## Level Marketing tajribasi: takrorlanadigan ish jarayoni

Level Marketing — Toshkentdagi 3 yillik agentlik; ishimiz olti bosqichda ketadi: brif, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Takrorlanadigan bosqich — skill uchun yaxshi nomzod: kirish ma’lumoti, chiqish shakli va tekshirish mezoni oldindan ma’lum. Biroq skill yozishdan oldin jarayonni odam bilan bir necha marta bajarib ko‘ring, aks holda noto‘g‘ri tartibni avtomatlashtirasiz. Mijoz hisoboti bo‘yicha qoidamiz — reja va fakt bir joyda turishi; skill ham ikkalasini talab qilsin. Marketing jarayonlaringizni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Masalan, kontent bosqichida skill post qoralamasini tayyorlashi mumkin, lekin yakuniy matnni brendni biladigan odam tasdiqlaydi. Natijaga qarab ko‘rsatmani oyda bir marta yangilang: qaysi qoralamalar deyarli o‘zgarishsiz chiqdi va qaysilari qayta yozildi, shuni belgilab boring.

Kim tasdiqlashini ko‘rsatmaning o‘ziga yozib qo‘ying, shunda qoralama nazoratsiz chiqib ketmaydi.

## Xavfsizlik

Yordam sahifasi faqat ishonchli manbalardan skill o‘rnatishni tavsiya qiladi: uchinchi tomon paketlari, prompt injection va ma’lumot chiqib ketishi xavfi bor. Begona skillni yoqishdan oldin barcha fayllarini o‘qing. SKILL.md ichiga parol, API kalit yoki mijoz ma’lumoti yozmang.

## Sifatni saqlash

Skill natijasini uchta real misolda tekshiring: oddiy, chalkash va ma’lumot yetishmaydigan holat. Xato chiqsa, ko‘rsatmaga qoida qo‘shing va versiya sanasini yozing. Ortiqcha uzun fayl modelni chalg‘itadi: uzun ma’lumotni alohida faylga chiqaring. Jarayon o‘zgarsa, skillni ham yangilang.

## Misol: tijorat taklifi uchun skill

Shartli vaziyat: kichik qurilish materiallari firmasi har kuni o‘xshash takliflar yozadi. Skill papkasida uch fayl bo‘ladi: SKILL.md, narxlar jadvali namunasi va taklif shabloni. Ko‘rsatma quyidagicha bo‘lishi mumkin:

1. Mijozdan tovar, miqdor, manzil va muddatni so‘ra.
2. Narxni faqat jadvaldan ol; yo‘q bo‘lsa, “menejer aniqlaydi” deb yoz.
3. Yetkazib berishni alohida qatorda ko‘rsat.
4. Taklifning amal qilish sanasini yoz.
5. Oxirida yetishmayotgan ma’lumotlarni ro‘yxatla.

Sinov uchta so‘rovdan iborat: to‘liq ma’lumotli, miqdor aytilmagan va jadvalda yo‘q tovar. Uchinchisida model narx o‘ylab topsa, qoidani kuchaytiring va qayta sinang.

## Jarayonni tanlash mezoni

Skill yozishga arziydigan ish uch belgiga ega: tez-tez takrorlanadi, natija shakli bir xil va xatoni tekshirish oson. Oyiga bir marta bo‘ladigan ish uchun yaxshi saqlangan prompt yetadi. Yozishdan oldin vaqtni hisoblang: shartli ravishda har taklif 20 daqiqa, oyiga 40 ta bo‘lsa 800 daqiqa; skill bilan 8 daqiqaga tushsa, tejam 480 daqiqa. Buni bir oy o‘lchab tasdiqlang, va’da sifatida qabul qilmang.

Skill matnini kompaniyada bir kishi yuritsin va o‘zgarishlarni yozib borsin, aks holda har xodimda o‘z versiyasi paydo bo‘ladi.

## Skill va boshqa vositalarni chalkashtirmang

Skill bilim va tartibni beradi, lekin o‘zi tashqi tizimga ulanmaydi: CRM yoki jadvaldan ma’lumot olish uchun alohida ulanish kerak bo‘ladi. Shuningdek u loyiha sozlamasidagi doimiy ko‘rsatma o‘rnini ham bosmaydi: har suhbatda amal qiladigan qoida ko‘rsatmada, muayyan ish uchun tartib skillda tursin. Bir nechta skill bir-biriga zid qoida bermasligini tekshiring, aks holda natija kutilmagan bo‘ladi. Har bir skillni kim va qachon yangilaganini yozib boring.

Ikki haftadan keyin natijani o‘lchang: skill bilan va usiz vazifaga qancha vaqt ketdi, tayyor matnda nechta tuzatish kerak bo‘ldi va qaysi xato takrorlandi. Tuzatish kamaymagan bo‘lsa, odatda tavsif noaniq yoki yaxshi natija namunasi yo‘q. Bitta muvaffaqiyatli va bitta muvaffaqiyatsiz misol qo‘shing va farqini tushuntiring.

## Savol-javob

### Skill bepul rejada ishlaydimi?
Ha, yordam sahifasida Free ham ko‘rsatilgan, lekin kod bajarish yoqilgan bo‘lishi kerak.

### Jamoa bilan ulashsa bo‘ladimi?
Ulashish Team va Enterprise rejalarida bor; guruhlarga ulashish Enterprise ga tegishli.

### Claude skillni ishlatmasa?
Tavsifni aniqlashtiring va foydalanuvchi aytadigan so‘zlarni unga qo‘shing.

## Xulosa

Bitta takrorlanadigan ishdan boshlang, qisqa SKILL.md yozing, uch misolda sinang va faqat ishonchli skilldan foydalaning.

## Shu mavzuda yana

- [Prompt nima: tuzilishi, namunalar va tez-tez xatolar](/blog/prompt-nima/)
- [Tizimli prompt nima: namuna va yozish tartibi](/blog/tizimli-prompt-nima/)
- [Gemini Gems nima: Skills’ga o‘tish va 3 ta tayyor ko‘rsatma](/blog/gemini-gems-biznes-uchun/)
