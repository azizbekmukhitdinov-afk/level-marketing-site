---
title: Supabase nima: narxi, xavfsizligi va Lovable bilan aloqasi
description: Supabase nima, nega Lovable ilovangiz uni so‘raydi, 2026-yil dekabr narxlari (Free va Pro), RLS xatosi, kalitlar va 12 oylik xarajat hisobi.
date: 2026-12-12
slug: supabase-biznes-uchun
type: article
tags: supabase, ma’lumotlar bazasi, lovable, xavfsizlik, ilova yaratish
key: supabase-biznes-uchun
rubric: biznes
---

Supabase — bu ochiq kodli backend xizmati: unda ilovangizning ma’lumotlar bazasi (Postgres), foydalanuvchilar kirishi (auth), fayllar ombori va serverdagi kichik funksiyalar turadi. Ilova ekrani Lovable yoki Bolt’da chiziladi, mijozlar ro‘yxati, buyurtmalar va fayllar esa Supabase’da saqlanadi. Biznes egasi uchun asosiy savol: bu ma’lumotlar kimniki va qanchalik himoyalangan.

## Supabase nima va nega Lovable undan foydalanadi

Ilova ikki qismdan iborat: ko‘rinadigan qism (tugmalar, formalar) va ko‘rinmaydigan qism (ma’lumot saqlash, parol tekshirish, fayl yuklash). AI quruvchilar — [Lovable](/blog/lovable-ai-biznes-uchun/) yoki [Bolt.new](/blog/bolt-new-biznes-uchun/) — ko‘rinadigan qismni tez yasaydi. Ma’lumotni saqlash uchun esa tayyor backend kerak, shu sababli ular Supabase’ni ulashni so‘raydi.

Soddalashtirib aytganda: Lovable — mebel quruvchi usta, Supabase — ombor va qulf. Ustani almashtirish mumkin, ombordagi narsalar esa qoladi.

Narxlar va limitlarni rasmiy sahifadan oldik (2026-yil dekabr holatiga): [supabase.com/pricing](https://supabase.com/pricing). Qoidalar o‘zgarishi mumkin, to‘lashdan oldin sahifani qayta o‘qing.

## Supabase narxi (2026-yil dekabr holatiga)

| Reja | Narx | Nimalar kiradi |
|---|---|---|
| Free | $0 | 500 MB baza, 50 000 faol foydalanuvchi/oy, 1 GB fayl, 5 GB trafik, 2 ta faol loyiha |
| Pro | $25/oydan | 8 GB disk, 100 000 faol foydalanuvchi/oy, 100 GB fayl, 250 GB trafik, birinchi loyiha kiritilgan |

Qo‘shimcha to‘lovlar Pro’da: disk $0,125/GB, har bir qo‘shimcha faol foydalanuvchi $0,00325, qo‘shimcha fayl $0,0213/GB, ortiqcha trafik $0,09/GB, qo‘shimcha loyiha $10/oydan.

Eng muhim cheklov — **Free’da loyiha 1 hafta faoliyatsizlikdan keyin to‘xtatiladi (paused)**. Mijozlar kirib turadigan ish ilovasi uchun bu yaramaydi: haftada bir marta ochiladigan ichki jadval ham “uxlab” qolishi mumkin. Pullik rejalarda faoliyatsizlik uchun to‘xtatilmaydi.

Supabase’dan O‘zbekistonda foydalanish va to‘lov usuli rasmiy sahifada yozilmagan. Free reja bilan sinab ko‘ring, to‘lovni esa o‘zingizning kartangizda oldindan tekshiring.

## Supabase’da nima saqlanadi va ma’lumot kimniki

Supabase’da 4 narsa bor:

- **Baza (Database)** — jadvallar: mijozlar, buyurtmalar, bronlar, lidlar.
- **Kirish (Auth)** — foydalanuvchilar, email va parollar, kirish tokenlari.
- **Fayl ombori (Storage)** — rasmlar, hujjatlar, yuklangan fayllar.
- **Edge Functions** — serverdagi kichik kod: to‘lov yoki xabar yuborish.

Ma’lumot kimniki? Odatda loyiha sizning Supabase hisobingizda yaratilishi kerak. Agar Lovable siz uchun “o‘zi ulab bergan” bo‘lsa, loyiha qaysi hisobga tegishli ekanini Supabase panelida tekshiring. Maqsad: loyiha egasi — sizning email’ingiz, dasturchi esa taklif qilingan a’zo. Aks holda dasturchi ketsa, baza uning hisobida qoladi.

## Supabase bilan 3 ta biznes vazifa

### 1. Mijoz kabineti

Mijoz telefon yoki email bilan kiradi va faqat o‘z buyurtmalarini ko‘radi. Auth kirishni, baza buyurtmalarni beradi. “Faqat o‘zinikini ko‘rish” qoidasi RLS siyosatlari bilan yoziladi (pastda).

### 2. Bron ilovasi bazasi

Salon, klinika yoki o‘quv markazi uchun bron jadvali: xizmat, usta, sana, mijoz. Misol so‘rov Lovable’ga:

```
Bron jadvali yarat: service, master, start_time, client_name, phone, status.
Bir vaqtga bitta ustaga ikki bron bo‘lmasin.
Mijoz faqat o‘z bronini ko‘rsin, admin hammasini ko‘rsin (RLS yoq).
```

### 3. Landing uchun lid ombori

Sayt formasi lidni Supabase jadvaliga yozadi, menejer panelda ko‘radi. Lidlar [lid](/blog/lid-nima/) deb ataladi va ularni yo‘qotish — reklama puli yo‘qolishi. Shu sababli har yangi yozuvga Telegram yoki email xabari ham qo‘ying.

## 2 ta eng tez-tez uchraydigan xavfsizlik xatosi

### RLS o‘chiq jadval

Row Level Security (RLS) — qatorlarga kirishni jadval darajasida cheklaydigan qoida. Rasmiy hujjat bo‘yicha, ochiq sxemadagi RLS’siz jadvalni ruxsati (grant) bor har qanday rol o‘qiy va yozishi mumkin. Mavjud loyihalarda `anon` roli ham yangi `public` jadvallarga barcha huquqlarga ega bo‘lishi mumkin. Natijada tashqi odam butun mijozlar jadvalini o‘qishi mumkin. Hujjatlar: [RLS bo‘yicha qo‘llanma](https://supabase.com/docs/guides/database/postgres/row-level-security).

Qoida: har bir jadvalda RLS yoqilgan bo‘lsin, siyosat (policy) esa “faqat o‘zinikini” deb yozilsin. Yoqilgan, ammo siyosatsiz jadvalga ochiq kalit bilan hech narsa o‘qilmaydi: bu xavfsiz, lekin ilova ham ishlamaydi.

### Maxfiy kalit kodda

Supabase’da ochiq (publishable) kalit brauzerda bo‘lishi mumkin, maxfiy (secret, `service_role`) kalit esa RLS’ni chetlab o‘tadi va faqat serverda turishi shart. Agar AI quruvchi maxfiy kalitni sayt kodiga qo‘ygan bo‘lsa, har kim bazangizga to‘liq kira oladi.

### Tekshiruv ro‘yxati

| Savol | To‘g‘ri javob |
|---|---|
| Barcha jadvallarda RLS yoqilganmi? | Ha |
| Maxfiy kalit brauzer kodida bormi? | Yo‘q |
| Loyiha egasi kimning email’i? | Sizniki |
| Zaxira nusxa bormi? | Ha, tekshirilgan |
| Test va ishchi loyiha ajratilganmi? | Ha |

## 12 oylik xarajat hisobi (shartli misol)

Shartli misol: kichik bron ilovasi, ikkita loyiha (test va ishchi), kurs shartli 12 500 so‘m = $1.

| Qism | Hisob | Natija |
|---|---|---|
| Pro, birinchi loyiha | $25 × 12 | $300 |
| Ikkinchi (test) loyiha | $10 × 12 | $120 |
| Jami Supabase | | $420 ≈ 5 250 000 so‘m |

Yana domen, Lovable yoki Bolt obunasi va dasturchi vaqti qo‘shiladi. Agar test loyiha kerak bo‘lmasa, yiliga $300 ≈ 3 750 000 so‘m. Ilova faqat ichki sinov uchun bo‘lsa, Free yetadi, lekin 1 haftalik to‘xtash qoidasini hisobga oling.

## Level Marketing tajribasi: lid yo‘qolsa, reklama puli yo‘qoladi

Egalar ko‘pincha “ilova tayyor” deb o‘ylaydi, lekin ma’lumot bazasi sozlanmagan bo‘ladi. Bizning ishimiz boshqa joydan: reklamadan lid olib kelish. Biz Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz, 50 dan ortiq loyihamiz va 600 000 dollardan ortiq reklama byudjeti bor.

Supabase kabi baza sizning landingingizda aynan lid ombori bo‘lib xizmat qiladi, shuning uchun reklama raqamlarini bilish kerak. Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (lid-forma reklamasi): B2B va ishlab chiqarishda $1,89, ko‘chmas mulk va qurilishda $2,02, ta’limda $1,59. Bu reklama raqamlari, sotuv emas. Shartli hisob: bazaga yozilmay yo‘qolgan 50 ta lid $1,89 narxda taxminan $95 reklama puli degani.

Bundan 3 ta amaliy qoida:

- Lid tushganda darhol xabar keladigan qiling. Bizda lidga 30 daqiqa ichida javob berish qoidasi bor, chunki sovigan lid tez yo‘qoladi. Baza esa xabarsiz “jim” ombor bo‘lib qolmasligi kerak.
- Lid jadvalida manba (qaysi reklama) ustuni bo‘lsin, aks holda reklamani baholab bo‘lmaydi.
- Mijoz ma’lumotlari bo‘lgan jadvalni birinchi kundan RLS bilan yoping, reklamaga pul sarflashdan oldin.

O‘z CRM tizimimizda AI yordamchi qo‘ng‘iroq qilinmagan lidlar haqida eslatib turadi. Siz ham jadvalda “aloqa bo‘ldimi” ustunini saqlang.

Lid oqimingiz va sayt ilovangiz birga ishlayaptimi? [Bepul audit uchun ariza qoldiring](/ariza/).

## Supabase AI va MCP: nimaga ehtiyot bo‘lish kerak

Supabase MCP — AI vositalarni (masalan, Cursor yoki Claude) Supabase loyihangizga ulaydigan server. Rasmiy hujjat xavfsizlik xavfini ogohlantiradi: ishchi loyihada o‘qish rejimini (read-only) yoqing, loyihaga bog‘lang, so‘rovlarni qo‘lda tasdiqlang va promptdagi yashirin buyruqlardan (prompt injection) ehtiyot bo‘ling. MCP’ni mijozlarga bermang, u sizning dasturchi huquqlaringiz bilan ishlaydi. Manba: [Supabase MCP](https://supabase.com/docs/guides/getting-started/mcp).

Dasturlash tomonini [Cursor AI](/blog/cursor-ai-biznes-uchun/) yoki [Base44](/blog/base44-biznes-uchun/) kabi vositalar bilan ham olib borish mumkin: ulardagi baza va xavfsizlik savollari shunga o‘xshash.

## Supabase sizga kerakmi: qaror qoidasi

Hamma ilova ham baza talab qilmaydi. Quyidagi jadval bilan tez qaror qiling.

| Vaziyat | Qaror |
|---|---|
| Faqat vizitka sayt, forma yo‘q | Supabase kerak emas |
| Forma lidni emailga yuboradi, ro‘yxat kerak emas | Oddiy forma xizmati yetadi |
| Mijoz kirib o‘z buyurtmasini ko‘radi | Supabase mos |
| Bron, to‘lov holati, fayl yuklash | Supabase mos, Pro rejasini rejalashtiring |
| Bir necha ming mijozning shaxsiy ma’lumoti | Supabase + RLS, dasturchi tekshiruvi shart |

Uchta savol bering dasturchiga yoki AI quruvchiga: ma’lumotlar qayerda turadi, loyiha egasi kim, zaxira nusxa qanday olinadi. Agar javob aniq bo‘lmasa, ilovani ommaga ochmang.

Yana bir eslatma: ishchi loyiha va test loyihani aralashtirmang. AI quruvchi test paytida jadvallarni o‘zgartirishi mumkin, ishchi bazadagi mijoz ma’lumoti esa tajriba uchun emas.

## Savol-javob

### Supabase dashboard va login qayerda?

Boshqaruv paneli Supabase’ning o‘z saytida, hisobingiz orqali ochiladi. Kirish uchun email yoki rasmiy sahifada ko‘rsatilgan usullardan foydalaning. Havolani faqat supabase.com saytidan oling.

### Supabase bepulmi?

Free reja bor: 500 MB baza va 2 ta faol loyiha. Ammo bir hafta faoliyatsiz qolgan bepul loyiha to‘xtatiladi. Mijozlar ishlatadigan ilova uchun Pro ($25/oydan) kerak.

### Supabase Storage nima?

Bu fayllar ombori: rasmlar va hujjatlar. Free’da 1 GB, Pro’da 100 GB kiritilgan. Fayllarga kirish ham RLS siyosatlari bilan cheklanadi.

### Supabase CLI nima?

Bu dasturchi uchun buyruq qatori vositasi: loyihani kompyuterda ishga tushirish va o‘zgarishlarni boshqarish uchun. Biznes egasi uchun majburiy emas.

## Xulosa: kimga kerak

Supabase mijoz kabineti, bron yoki lid ombori kabi “ma’lumotli” ilovalar uchun mos. Ishlaydigan loyiha uchun Pro’ni rejalashtiring, loyiha egasi o‘zingiz bo‘lsin va RLS’ni boshidan yoqing. Reklama orqali kelgan lidlaringiz yo‘qolmayotganini tekshirmoqchi bo‘lsangiz, [ariza qoldiring](/ariza/).

## Shu mavzuda yana

- [Lovable AI nima: biznes uchun sayt va ilova, narxi](/blog/lovable-ai-biznes-uchun/)
- [Bolt.new nima: brauzerda AI bilan ilova yasash, tokenlar](/blog/bolt-new-biznes-uchun/)
- [Base44 nima: kodsiz ilova yaratish, narxi va cheklovlari](/blog/base44-biznes-uchun/)
