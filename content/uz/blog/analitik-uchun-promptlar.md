---
title: Analitik uchun promptlar: 20 ta shablon va raqamni tekshirish
description: Analitik uchun promptlar: ma’lumot tozalash, gipoteza, SQL va formula, grafik tanlash, insight va hisobot xulosasi. 20 ta shablon va AI raqamini tekshirish usuli.
date: 2026-12-11
slug: analitik-uchun-promptlar
type: article
tags: analitik uchun promptlar, biznes analitik, marketing analitigi, SQL prompt, ChatGPT tahlil
key: analitik-uchun-promptlar
rubric: biznes
---

Analitik uchun promptlar — bu biznes yoki marketing analitigi chat-yordamchiga topshiradigan vazifalar uchun tayyor ko‘rsatmalar: ma’lumotni tozalash rejasi, gipotezalar ro‘yxati, SQL va formula qoralamasi, grafik tanlash, insight yozish. Quyida 20 ta shablon bor. Muhim qoida: AI qoralama va g‘oya beradi, raqamni esa jadval yoki so‘rov hisoblaydi va siz tekshirasiz.

## Analitik uchun prompt qanday tuziladi

Analitik promptida oddiy matn promptidan ko‘ra ko‘proq aniqlik kerak, chunki xato raqamga o‘tib ketadi. Umumiy asos [prompt yozish qoidalari](/blog/prompt-yozish-qoidalari/) maqolasida; analitik uchun to‘rtta qo‘shimcha talab bor.

1. **Ustunlarni tasvirlang, ma’lumotni emas.** «date (sana), channel (kanal), spend (so‘m), leads (soni)» deb yozing va 3–5 uydirma namuna qator qo‘shing.
2. **Biznes savolini ayting.** «Qaysi kanal arzon lid beradi?» degan savol «jadvalni tahlil qil»dan yaxshi.
3. **Formatni belgilang.** «Formulani Google Sheets sintaksisida yoz», «SQL PostgreSQL uchun».
4. **Taxminni so‘rang.** «Qaysi taxminlarga tayanding?» degan qator nimani tekshirishni ko‘rsatadi.

Mijoz ismi, telefon, to‘lov va ish haqi ma’lumotlarini kiritmang: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/). Vazifalar xaritasi uchun [ma’lumotlar tahlili uchun sun’iy intellekt](/blog/analitik-uchun-suniy-intellekt/) maqolasiga qarang.

## Ma’lumotni tozalash va tayyorlash promptlari

- **1. Tozalash rejasi.** «Quyidagi ustunlar bor: [ro‘yxat]. Namuna qatorlar: [3–5 uydirma qator]. Tahlildan oldin tekshirish kerak muammolarni (bo‘sh qiymat, takror, format, g‘alati sonlar) ustuvorlik bo‘yicha ro‘yxat qil va har biri uchun topish usulini ayt». *Tekshiruv:* ro‘yxatni haqiqiy faylda sinab ko‘ring.
- **2. Nomlarni birlashtirish.** «Kanal ustunida ‘instagram’, ‘Instagram ads’, ‘ig’ kabi variantlar bor. Ularni yagona nomga keltiradigan qoida jadvalini tuz». *Tekshiruv:* qoida jadvalini nusxada ishlating va yig‘indi o‘zgarmaganini tekshiring.
- **3. Sana va valyuta.** «Sana ustunida ‘12.03.2026’, ‘2026-03-12’ va matn ko‘rinishlari aralash. Bir formatga keltiradigan formula ber (Google Sheets)». *Tekshiruv:* oy va kun o‘rni almashmaganini 5 qatorda ko‘ring.
- **4. Anomaliya qoidalari.** «Reklama xarajatlari jadvalida shubhali qatorlarni topish uchun 6 qoida yoz (nol xarajat, ortiqcha lid, manfiy son)». *Tekshiruv:* topilgan qatorlarni qo‘lda ko‘rib, qaysi biri haqiqiy xato ekanini hal qiling.

## Gipoteza va savol promptlari

- **5. Gipotezalar ro‘yxati.** «Metrika: [nom] [foiz] ga tushdi. Mumkin sabablar bo‘yicha 10 ta gipoteza yoz; har biriga ‘qaysi ma’lumot tasdiqlaydi/inkor qiladi’ni yoz». *Tekshiruv:* eng arzon tekshiriladigan 3 tasini tanlang. Zanjir uchun: [uchdan-uchgacha analitika](/blog/uchdan-uchgacha-analitika/).
- **6. Segment savollari.** «Lidlar [soha]ga tegishli. Konversiyani ajratish uchun 8 ta kesim taklif qil (kanal, hudud, qurilma, vaqt…) va har biri uchun mijoz ma’lumotisiz qanday hisoblashni yoz». *Tekshiruv:* kesimlarda kamida 30 ta kuzatuv bo‘lishini tekshiring.
- **7. A/B test dizayni.** «Test: [o‘zgarish]. Asosiy metrika: [metrika]. Namuna hajmi, davomiyligi va to‘xtatish qoidasini hisoblash uchun nimani bilishim kerakligini ayt». *Tekshiruv:* hisobni mutaxassis yoki kalkulyator bilan qayta ko‘ring. Amaliy: [reklama kreativlari uchun A/B test](/blog/kreativlar-ab-test/).

## SQL va formula promptlari

- **8. SQL qoralama.** «Jadval leads(id, created_at, channel, status) va spend(date, channel, amount). PostgreSQL’da kanal bo‘yicha oylik lid soni va lid narxini chiqaradigan so‘rov yoz; har qatorga izoh qo‘y». *Tekshiruv:* kichik namunada so‘rovni ishga tushirib, qo‘lda hisob bilan solishtiring; JOIN lidlarni ko‘paytirib yubormaganini tekshiring.
- **9. SQL tushuntirish.** «Quyidagi so‘rovni qator-qator tushuntir va xavfli joylarini (JOIN, filtr, NULL) ayt: [so‘rov]». *Tekshiruv:* tushuntirishni natijaga solishtiring.
- **10. Formula.** «A — sana, B — kanal, C — xarajat, D — lid. Har kanal uchun oylik lid narxini beradigan formula yoz (Google Sheets, SUMIFS). Nolga bo‘lishni oldini ol». *Tekshiruv:* 3 qatorni qo‘lda hisoblang. Ko‘proq: [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/).
- **11. Xato topish.** «Bu formula #REF! beradi: [formula]. Sabablar va tuzatilgan variant». *Tekshiruv:* tuzatilganini nusxada sinang.

## Grafik va dashboard promptlari

- **12. Grafik tanlash.** «Ma’lumot: [tavsif]. Savol: [savol]. Qaysi grafik turi mos (chiziq, ustun, jadval) va nima uchun? Qaysi turdan qochish kerak?» *Tekshiruv:* o‘qiydigan odamga 5 soniyada tushunarlimi, shuni ko‘ring.
- **13. Dashboard tuzilmasi.** «Egasi uchun bir sahifalik panel: asosiy 6 ko‘rsatkich, har biri uchun formula va signal chegarasi. Soha: [soha]». *Tekshiruv:* chegaralarni o‘z tarixingiz bilan o‘rnating. Namuna: [marketing dashboard](/blog/marketing-dashboard/) va [Looker Studio hisobot](/blog/looker-studio-hisobot/).
- **14. Sarlavha va izoh.** «Grafik: [nima ko‘rsatadi]. Sarlavhani xulosa ko‘rinishida (‘…ga ko‘ra…’), 12 so‘zgacha yoz va 2 jumlalik izoh qo‘sh». *Tekshiruv:* sarlavhadagi raqam grafik bilan mos.

## Insight va hisobot promptlari

- **15. Insight formulasi.** «Quyidagi natijalar bo‘yicha 3 ta insight yoz: kuzatuv → sabab taxmini → qaror → qaysi sonni kuzatamiz. Natijalar: [jadval]». *Tekshiruv:* sabab ‘taxmin’ deb belgilanganini ko‘ring.
- **16. Haftalik xulosa.** «Quyidagi sonlar bo‘yicha egasi uchun 6 jumlalik xulosa: nima o‘zgardi, nima uchun bo‘lishi mumkin, nima qilamiz. Faqat berilgan sonlarni ishlat: [jadval]». *Tekshiruv:* har sonni jadval bilan solishtiring. Shablon: [hisobot uchun sun’iy intellekt](/blog/hisobot-uchun-suniy-intellekt/).
- **17. Reklama hisoboti.** «Kampaniyalar: [nom, xarajat, lid, sotuv]. Anomaliyalarni va ular uchun 3 ta tekshiruv qadamini ayt». *Tekshiruv:* qadamlarni kabinetda bajaring. Batafsil: [AI bilan reklama hisoboti tahlili](/blog/ai-bilan-reklama-hisoboti-tahlili/).

## Tekshiruv va nazorat promptlari

- **18. Teskari tekshiruv.** «Yuqoridagi tahlilning 5 ta zaif joyini ayt: namuna kichikligi, mavsum, bog‘lanish va sabab farqi, ma’lumot sifati». *Tekshiruv:* zaif joylarni hisobotga ‘cheklov’ sifatida yozing.
- **19. Hisobni qayta qilish.** «Quyidagi sonlar bilan lid narxini qadamma-qadam hisobla va har qadamni yoz: [sonlar]». *Tekshiruv:* hisob-kitobni kalkulyatorda takrorlang.
- **20. Savollar ro‘yxati menejerga.** «Bu hisobotni ko‘rgach, egasi bera oladigan 7 ta qiyin savol va tayyor javob uchun qaysi sonlar kerak». *Tekshiruv:* javoblarni sonlar bilan to‘ldiring.

## AI hisoblagan raqamni qanday tekshirish kerak

Til modeli uzun ustunlarda yig‘ishda, o‘rtachani hisoblashda va ishorada xato qilishi mumkin. Shuning uchun ish tartibi quyidagicha:

| Qadam | Nima qilasiz |
|---|---|
| 1 | Raqamni modeldan emas, formula yoki SQL’dan oling |
| 2 | Jami yig‘indini asl jadval bilan solishtiring |
| 3 | 3–5 qatorni qo‘lda hisoblang |
| 4 | O‘rtachani qiymatlar o‘rtachasi emas, vaznli hisobda tekshiring |
| 5 | Natija kutilgan oraliqdan chiqsa, ma’lumotni qayta ko‘ring |
| 6 | Hisobotda manba va taxminlarni yozing |

Gallyutsinatsiya haqida alohida: [AI gallyutsinatsiyalari](/blog/ai-gallyutsinatsiyalari/).

## Namuna: ‘o‘rtachaning o‘rtachasi’ xatosi

Shartli misol. Ikkita kampaniya: A — xarajat 6 000 000 so‘m, 150 lid; B — xarajat 4 000 000 so‘m, 80 lid. Lid narxi: A = 6 000 000 / 150 = 40 000 so‘m; B = 4 000 000 / 80 = 50 000 so‘m.

Model ‘o‘rtacha lid narxi’ deb (40 000 + 50 000) / 2 = 45 000 so‘m deyishi mumkin. To‘g‘risi: umumiy xarajat / umumiy lid = 10 000 000 / 230 ≈ 43 478 so‘m. Farq 1 522 so‘m, ya’ni taxminan 3,5 %. Kichik ko‘rinadi, lekin qaror lid narxi chegarasiga yaqin bo‘lsa, shunday farq kampaniyani to‘xtatish yoki davom ettirish haqidagi qarorni o‘zgartirishi mumkin. Shuning uchun 19-prompt kabi so‘rovda ‘umumiy xarajatni umumiy lidga bo‘l’ deb yozish kerak.

## Level Marketing tajribasi: raqamga ishonishdan oldin tekshirish

Level Marketing — Toshkentdagi marketing agentligi, 3 yildan beri ishlaydi: 200 dan ortiq loyiha, 25 dan ortiq mutaxassis (ular orasida analitiklar ham bor), Meta reklama kabinetlarida 700 000 dollardan ortiq byudjet. Mijozga hisobotni har oy ofisida shaxsan taqdim etamiz, shuning uchun raqam bizda ‘taxminan’ bo‘lib qolmaydi.

Taxminan 3 000 reklama videomizni matnga o‘tkazib, hook rate, hold rate va lid narxini solishtirganmiz. Bu ishda AI matnni tartibga soldi, lekin qaysi ko‘rsatkich qarorga ta’sir qilishini jadval va odam hal qildi. Analitik uchun xulosa shu: model ishni tezlashtiradi, tekshiruv zanjirini olib tashlamaydi.

Raqamni ‘aqlga sig‘adimi’ deb tekshirishga yordam beradigan oraliqlar bor. Reklama kabinetlarimizdagi lid shaklli reklamalar bo‘yicha o‘rtacha lid narxi (barcha davrlar, 2026-yil noyabrgacha):

| Soha | O‘rtacha lid narxi |
|---|---|
| Elektronika va asbob do‘konlari | $0,39 |
| Klinika va tibbiyot | $0,49 |
| Ta’lim | $1,59 |
| B2B va ishlab chiqarish | $1,89 |
| Ko‘chmas mulk va qurilish | $2,02 |

Bular reklama raqamlari, sotuv emas. Qoida oddiy: AI sohangizda $0,05 yoki $30 chiqarsa, formulani va ma’lumot ustunlarini qayta ko‘ring. Shuningdek o‘z CRM’imizda AI yordamchi sotuv qo‘ng‘iroqlari sifatini tekshiradi va qo‘ng‘iroq qilinmagan lidlarni eslatadi: bu ham tahlil emas, signal.

Hisobotingizdagi raqamlarni birga tekshirmoqchi bo‘lsangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Savol-javob

### Biznes analitik uchun qaysi promptlar eng foydali?

Eng ko‘p vaqt tejaydigani: SQL va formula qoralamasi (8–11), gipotezalar ro‘yxati (5) va haftalik xulosa (16). Eng kam xavflisi: tushuntirish va g‘oya berish; eng xavflisi: AI’ning o‘zi raqam hisoblashi.

### Tizimli analitik uchun promptlar farq qiladimi?

Ha, sezilarli. Tizimli analitik talablar, hujjat va integratsiya bilan ishlaydi, shuning uchun uning promptlari ko‘proq ‘talabni aniq savollarga aylantir’, ‘ziddiyatlarni top’, ‘qabul mezonlarini yoz’ ko‘rinishida bo‘ladi. Ushbu maqoladagi 18-sonli teskari tekshiruv shu ishga ham mos.

### AI’ga haqiqiy mijoz jadvalini yuklash mumkinmi?

Shaxsiy ma’lumotlarsiz (ism, telefon, hisob raqami) va kompaniya siyosati ruxsat bergan tarifda. Xavfsizroq yo‘l: ustunlarni tavsiflab, formula yoki so‘rovni modeldan olib, uni o‘zingiz ishga tushirish. Qoidalar: [kompaniyada AI siyosati](/blog/kompaniya-ai-siyosati/).

### SQL bilmaydigan marketolog AI bilan so‘rov yoza oladimi?

Oddiy so‘rovlarni ha, lekin natijani kichik namunada qo‘lda tekshirish sharti bilan. Ayniqsa JOIN lidlarni ikki baravar sanab yuborishi mumkin.

## Xulosa

Analitik uchun prompt — raqam chiqaradigan mashina emas, savol va qoralama yordamchisi. Bugun bitta ishni sinab ko‘ring: o‘z hisobotingizdagi 8-sonli SQL yoki 10-sonli formula promptini, natijani esa qo‘lda hisoblab tasdiqlang. Hisobotni agentlik ko‘zi bilan ham ko‘rishni istasangiz, Level Marketing bepul audit taklif qiladi.

## Shu mavzuda yana

- [Ma’lumotlar tahlili uchun sun’iy intellekt: jadval va tekshiruv](/blog/analitik-uchun-suniy-intellekt/)
- [Hisobot uchun sun’iy intellekt: haftalik hisobot shabloni](/blog/hisobot-uchun-suniy-intellekt/)
- [Biznes uchun promptlar: 25 ta tayyor prompt va moslash qoidasi](/blog/biznes-uchun-promptlar/)
