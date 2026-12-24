---
title: After Effects qanday ishlatiladi: birinchi animatsiya
description: After Effects qanday ishlatiladi: interfeys, 9:16 narx kartochkasi animatsiyasi (vaqt jadvali bilan), Roto Brush, kamera, Twixtor, eksport va so‘mda hisob.
date: 2026-12-24
updated: 2026-12-25
slug: after-effects-qanday-ishlatiladi
type: article
tags: After Effects, motion dizayn, animatsiya, video montaj, Reels
key: after-effects-qanday-ishlatiladi
rubric: biznes
cohort: quality
---

After Effects — Adobe’ning animatsiya va vizual effektlar dasturi. Ish tartibi oddiy: kompozitsiya yaratasiz, rasm, matn yoki videoni qatlam qilib qo‘yasiz, vaqt chizig‘ida kalit kadrlar (keyframe) bilan harakat berasiz va natijani MP4 qilib chiqarasiz. Quyida 6 soniyalik narx kartochkasi misolida shu yo‘lni bosib o‘tamiz.

Dasturni hali o‘rnatmagan bo‘lsangiz, avval [After Effects yuklab olish](/blog/after-effects-yuklab-olish/) maqolasiga qarang: u yerda rasmiy sinov versiyasi va kompyuter talablari bor. Telefon uchun After Effects yo‘q.

## After Effects interfeysi: besh panel

Interfeys inglizcha, rus tili ham bor, o‘zbekchasi yo‘q. Menyu nomlarini inglizcha yozamiz, chunki darsliklar va qidiruv natijalari asosan shu tilda. Versiyaga qarab panellar joyi boshqacha bo‘lishi mumkin.

| Panel | Nima uchun | Birinchi ish |
|---|---|---|
| Project | yuklangan fayllar ro‘yxati | logotip va foto shu yerga import qilinadi |
| Composition | natija ko‘rinadigan oyna | obyektni sichqoncha bilan surish |
| Timeline | qatlamlar va vaqt | kalit kadr qo‘yish |
| Tools | matn, shakl, cho‘tka, kamera asboblari | matn yozish |
| Effects & Presets | tayyor effektlar qidiruvi | nomini yozib, qatlam ustiga tortish |

Panel yo‘qolib qolsa, **Window** menyusidan qayta yoqing yoki standart ish maydonini tiklang.

Muhim tushuncha: After Effects faylni loyiha ichiga ko‘chirmaydi, faqat unga havola saqlaydi. Foto yoki videoni boshqa papkaga surib qo‘ysangiz, dastur uni topa olmaydi. Shuning uchun ishni boshlashdan oldin bitta papka oching: `loyiha/`, ichida `foto/`, `logo/`, `tayyor/`.

## After Effects’da birinchi animatsiya: narx kartochkasi

Vazifa: do‘kon uchun 9:16 formatdagi 6 soniyalik rolik. Ekranda logotip, mahsulot surati, narx va chaqiriq chiqadi. Narx shartli misol: 199 000 so‘m.

1. **File → New → New Project**, keyin darhol loyihani papkaga saqlang.
2. **File → Import → File** orqali logotip (PNG, shaffof fonli) va mahsulot fotosini yuklang.
3. **Composition → New Composition**: Width 1080, Height 1920, Frame Rate 30, Duration 0:00:06:00.
4. Fotoni Project panelidan Timeline’ga torting. Kattaligini **S** (Scale) bilan moslang.
5. Tools panelidan matn asbobini (**Ctrl+T**, Mac’da Cmd+T) tanlab, narxni yozing. Har bir matn alohida qatlam bo‘ladi.
6. Qatlamni tanlang, **P** tugmasini bosing: Position ochiladi. Vaqt ko‘rsatkichini boshlanish nuqtasiga qo‘ying va soat belgisini (stopwatch) bosing.
7. Vaqt ko‘rsatkichini oldinga suring va obyektni yangi joyga olib boring: ikkinchi kalit kadr o‘zi paydo bo‘ladi.
8. Ikkala kalit kadrni belgilab, o‘ng tugma → **Keyframe Assistant → Easy Ease**. Harakat silliq boshlanib, silliq to‘xtaydi.
9. **Space** bilan ko‘rib chiqing.

Kompozitsiya, import va kalit kadr mantig‘i Adobe’ning [kompozitsiya asoslari](https://helpx.adobe.com/after-effects/using/composition-basics.html) va [kalit kadr animatsiyasi](https://helpx.adobe.com/my_en/after-effects/how-to/keyframe-animation.html) sahifalarida tushuntirilgan.

## Vaqt jadvali: to‘ldirilgan namuna

Dasturni ochishdan oldin shu jadvalni to‘ldiring. Keyin ish faqat jadvalni ko‘chirishga aylanadi.

| Vaqt | Qatlam | Xususiyat | Qiymat |
|---|---|---|---|
| 0,0–0,3 s | fon | Opacity | 0 → 100% |
| 0,3–1,0 s | logotip | Scale + Easy Ease | 80 → 100% |
| 1,0–2,0 s | mahsulot | Position | pastdan markazga |
| 2,0–2,6 s | «199 000 so‘m» | Scale | 0 → 110 → 100% |
| 2,6–4,5 s | hammasi | to‘xtab turadi | narx o‘qiladi |
| 4,5–6,0 s | «Buyurtma berish» | Opacity | 0 → 100% |

Narx ekranda kamida 2 soniya qimirlamay tursin: harakatlanayotgan raqamni odam o‘qiy olmaydi. Matnni ekranning eng yuqorisi va pastiga qo‘ymang, u yerni ijtimoiy tarmoq tugmalari yopadi.

### Nusxa oling: animatsiya brifi

```
Format: 1080×1920, 6 soniya, 30 kadr/s
Kadr 1 (0–1 s): logotip
Kadr 2 (1–2 s): mahsulot surati
Kadr 3 (2–4,5 s): narx: ______ so‘m, muddat: ______
Kadr 4 (4,5–6 s): chaqiriq: ______
Ranglar: ______  Shrift: ______  Musiqa huquqi: ______
```

## Kerakli tugmalar

| Vazifa | Windows | macOS |
|---|---|---|
| Position / Scale | P / S | P / S |
| Rotation / Opacity | R / T | R / T |
| Kalit kadrli xususiyatlarni ko‘rsatish | U | U |
| Easy Ease | F9 | F9 |
| Ko‘rib chiqish | Space | Space |
| Qatlamni nusxalash | Ctrl+D | Cmd+D |
| Kompozitsiya sozlamasi | Ctrl+K | Cmd+K |
| Render navbatiga qo‘shish | Ctrl+M | Control+Cmd+M |

To‘liq ro‘yxat Adobe’ning [klaviatura tugmalari sahifasida](https://helpx.adobe.com/after-effects/desktop/get-started/keyboard-shortcuts/keyboard-shortcuts-reference.html).

## Roto Brush, cho‘tka, kamera va Twixtor

### Roto Brush: odamni fondan ajratish

Qatlamni ikki marta bosib Layer panelida oching. Obyekt to‘liq ko‘rinadigan kadrni tanlang va Roto Brush bilan uning **o‘rtasidan** yashil chiziq torting, chetini chizmang. Ortiqcha joyni Alt (Mac’da Option) bosib chizing. Space bilan keyingi kadrlarga tarqating, xato chiqqan birinchi kadrda tuzating, so‘ng **Freeze** bosing. Batafsil: [Roto Brush qo‘llanmasi](https://helpx.adobe.com/after-effects/desktop/roto-brush-and-refine-matte/roto-brush/roto-brush-refine-matte.html).

### Cho‘tka (Brush)

Cho‘tka ham Layer panelida ishlaydi: qatlamni oching, **Ctrl+B** (Cmd+B) bilan asbobni tanlang, o‘lcham va rangni Paint va Brushes panellaridan belgilang. Chizgan chiziqni keyin animatsiya qilsa bo‘ladi. Clone Stamp va Eraser ham shu guruhda.

### Kamera

**Layer → New → Camera** bilan kamera qo‘shing. Two-Node kamera bitta nuqtaga qarab turadi, obyekt atrofida aylanishga qulay; One-Node qo‘ldagi kameraga o‘xshaydi. Muhimi: kamera faqat **3D** belgisi yoqilgan qatlamlarga ta’sir qiladi. **C** tugmasi kamera asboblarini almashtiradi. Manba: [kameralar va chiroqlar](https://helpx.adobe.com/after-effects/using/cameras-lights-points-interest.html).

### Twixtor va sekin harakat

Twixtor After Effects ichida kelmaydi: bu [RE:Vision Effects kompaniyasining pullik plagini](https://revisionfx.com/products/twixtor/after-effects/). Sinov nusxasi natijaga suv belgisi qo‘yadi. O‘rnatilgach, uni Effects & Presets’dan qidirib videoga torting, manba videoning kadr chastotasini kiriting va tezlikni kamaytiring.

Plaginsiz yo‘l: **Layer → Time → Enable Time Remapping** bilan tezlikni kalit kadrlar orqali o‘zgartiring, qatlamda kadr aralashtirishni (Frame Blending) yoqing. Eng yaxshi natija 60 kadr/s va undan yuqori suratga olingan videoda chiqadi.

## Level Marketing tajribasi: animatsiya qaysi joyda pul tejaydi

Level Marketing — Toshkentdagi 3 yoshli marketing agentligi, jamoada 25 dan ortiq mutaxassis, Meta kabinetlarida $600 000 dan ortiq reklama byudjeti boshqarilgan. Reklama videolari bo‘yicha asosiy manbamiz — o‘zimizniki: taxminan 3 000 ta reklama rolikini matnga aylantirib, hook rate, ushlab turish darajasi va lid narxini solishtirganmiz. Hook va video uzunligi bo‘yicha qoidalarimiz shundan chiqqan.

Amaliy xulosa After Effects o‘rganayotgan tadbirkor uchun shunday: chiroyli o‘tish emas, raqam hal qiladi. Bitta animatsiyani baholashda quyidagilarni yozib boring:

- birinchi soniyalarda nechta odam to‘xtab qoldi (hook rate);
- videoni yarmigacha nechtasi ko‘rdi (hold rate);
- bitta ariza qanchaga tushdi.

Bizda Reels 48 soatda tayyorlanadi. Buning sababi oddiy: bitta mukammal rolikdan ko‘ra ikki xil boshlanishli ikki rolik ko‘proq narsa o‘rgatadi. Shuning uchun After Effects’da ham avval shablon yig‘ing, keyin faqat boshlanish va narxni almashtiring. Har bir variantni alohida kompozitsiya qiling (**Ctrl+D**) va fayl nomiga variant raqamini yozing.

Jarayonimiz ham shu tartibni talab qiladi: brif, strategiya, kontent, ishga tushirish, optimallashtirish va hisobot. Animatsiya uchinchi qadamda yig‘iladi, ammo uni yaxshi yoki yomon deb faqat oxirgi ikki qadamdagi raqam aytadi. Shu sababli har bir shablonning birinchi kunida hisobotga qaysi ko‘rsatkich kirishini yozib qo‘ying.

Yana bir qoida: animatsiya zaif taklifni qutqarmaydi. Narx, muddat yoki keyingi qadam tushunarsiz bo‘lsa, harakat qo‘shish bilan ariza ko‘paymaydi. Reklama va videolaringizni birga ko‘rib chiqish uchun [bepul auditga ariza qoldiring](/ariza/).

## Eksport: MP4 qilib chiqarish

1. Kompozitsiyani tanlang va **File → Export → Add to Render Queue** (Ctrl+M).
2. Output Module’da format sifatida **H.264** ni tanlang. Adobe’da 5, 15 va 40 Mbps tayyor sozlamalari bor; ijtimoiy tarmoq uchun 15 Mbps yetadi.
3. Fayl joyini belgilang va **Render** bosing.

Manba: [Render Queue’dan H.264](https://helpx.adobe.com/after-effects/desktop/render-and-export/export-h-264-from-the-after-effects/exporting-h264-from-the-after-effects-render-queue.html). Boshqa variant — **Composition → Add to Adobe Media Encoder Queue**: render fonda ketadi, siz ishni davom ettirasiz. Eski versiyalarda H.264 faqat Media Encoder orqali chiqishi mumkin.

## After Effects kerakmi: qaror jadvali

| Vazifa | Yetarli vosita |
|---|---|
| Videoni kesish, subtitr, musiqa | [CapCut](/blog/capcut-qanday-ishlatiladi/) |
| Uzun video va intervyu montaji | [Premiere Pro](/blog/premiere-pro-biznes-uchun/) |
| Telefonda oddiy harakat | [Alight Motion](/blog/alight-motion-biznes-uchun/) |
| Logotip va narx animatsiyasi shabloni | After Effects |
| Odamni fondan ajratish, murakkab effekt | After Effects |

## O‘zingiz qilasizmi yoki buyurtma: hisob

Shartli misol, bozor narxi emas. Oyiga 8 ta narx kartochkasi kerak, buyurtmada bittasi 150 000 so‘m: jami 1 200 000 so‘m.

O‘zingiz qilsangiz: After Effects yillik tarifi, oyma-oy to‘lovda — $10,29, QQS bilan (Adobe narxni O‘zbekistondan shunday ko‘rsatadi, 2026-yil dekabr), 25.12.2026 [Markaziy bank kursida](https://cbu.uz/uz/arkhiv-kursov-valyut/) taxminan 124 600 so‘m. Tayyor shablonda har biriga 1,5 soat, soatingizni 50 000 so‘m desak, 8 × 75 000 = 600 000 so‘m. Jami taxminan 725 000 so‘m.

Lekin o‘rganishga shartli 30 soat ketadi: 1 500 000 so‘m. Oylik tejash taxminan 475 000 so‘m, ya’ni o‘rganish xarajati 3–4 oyda qoplanadi. Oyiga 3–4 ta rolik kerak bo‘lsa, u 8–15 oyda qoplanadi va buyurtma berish foydaliroq. Narxni to‘lov oynasida tekshiring.

## Boshlovchilarning odatiy xatolari

| Xato | Natija | Tuzatish |
|---|---|---|
| Kompozitsiya o‘lchami videoga mos emas | qora chetlar | 1080×1920 ni boshida tanlang |
| Fayllarni ko‘chirib yuborish | «missing footage» | bitta papka, keyin **Replace Footage** |
| Hamma narsa bir vaqtda harakatlanadi | ko‘z chalg‘iydi | bir lahzada bitta asosiy harakat |
| Easy Ease yo‘q | harakat «robot» kabi | F9 |
| Effekt ko‘p, kompyuter qotadi | ko‘rish sekin | ko‘rish sifatini Half yoki Quarter qiling |

Subtitr qo‘shsangiz, o‘qilish qoidalari [video subtitrlari](/blog/videoga-subtitr-qoidalari/) maqolasida, matn tuzilishi esa [Reels ssenariy shabloni](/blog/reels-ssenariy-shablon/)da.

## Birinchi haftalik mashq rejasi

Sinov muddati 7 kun, shuning uchun har kunga bitta natija belgilang (kuniga taxminan bir soat):

1. Interfeys va import, bo‘sh kompozitsiya.
2. Position, Scale, Opacity va Easy Ease.
3. Matn animatsiyasi va narx kartochkasi.
4. Logotip animatsiyasi.
5. Roto Brush bilan bitta qisqa kadr.
6. H.264 eksport va telefonda ko‘rib tekshirish.
7. Shablonni boshqa mahsulot uchun qayta yig‘ish.

Oxirgi kun eng muhimi: shablonni 15 daqiqada moslay olsangiz, obuna o‘zini oqlashi mumkin.

## Savol-javob

### After Effects’ni bepul ishlatsa bo‘ladimi?

Faqat Adobe’ning 7 kunlik sinovida. Sinovni boshlashdan oldin fayllar va vaqt jadvalini tayyorlab qo‘ying.

### Telefonda After Effects’ni qanday ishlataman?

Telefon versiyasi yo‘q. Telefonda oddiy animatsiya uchun boshqa ilovalar kerak.

### Qancha vaqtda o‘rganiladi?

Shu maqoladagi kartochkani bir kechada yig‘sa bo‘ladi. Mustaqil ishlash uchun bir necha hafta muntazam mashq kerak; bu shaxsiy sur’atga bog‘liq.

### Ruscha interfeys bormi?

Ha, rus tili bor. O‘zbek tili yo‘q.

## Xulosa

Birinchi kuni faqat beshta narsani o‘rganing: kompozitsiya, qatlam, kalit kadr, Easy Ease va H.264 eksport. Qolgani vazifa paydo bo‘lganda keladi. Video reklamangiz ariza olib kelmayotgan bo‘lsa, Level Marketing’ning [bepul auditiga yoziling](/ariza/).

## Shu mavzuda yana

- [After Effects yuklab olish: rasmiy sinov versiyasi va talablar](/blog/after-effects-yuklab-olish/)
- [After Effects nima: narxi, Premiere farqi va animatsiya brifi](/blog/after-effects-biznes-uchun/)
- [Video montaj uchun dasturlar: telefon va kompyuter uchun 2026](/blog/video-montaj-dasturlari/)
