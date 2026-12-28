---
title: CRM dagi mijozlarni AI yordamida segmentlash: 5 qadam
description: CRM dagi mijozlarni AI yordamida segmentlash tartibi: ma’lumotni tayyorlash, shaxsiy ma’lumotni yashirish, tayyor promptlar va natijani tekshirish.
date: 2026-12-27
slug: crm-dagi-mijozlarni-ai-yordamida-segmentlash
type: article
tags: CRM, sun’iy intellekt, segmentatsiya, mijozlar bazasi
key: crm-dagi-mijozlarni-ai-yordamida-segmentlash
rubric: sotuv
cohort: biz3
---

CRM dagi mijozlarni AI yordamida segmentlash — bazadan ism va telefonlarsiz jadval chiqarib, sun’iy intellektga xarid sanasi, soni, summasi va qiziqishi bo‘yicha guruh qoidalarini tuzdirish, so‘ng o‘sha qoidani formulada butun bazaga qo‘llash. AI qoida va izoh beradi, hisob esa jadvalda qoladi.

## Segmentlashdan oldin qanday ma’lumot kerak

AI uchun har mijoz bitta qatorda turgan toza jadval kerak. Bir odam ikki raqam bilan ikki marta yozilgan bo‘lsa, segment ham noto‘g‘ri chiqadi. Avval dublikatlarni birlashtiring, sana va summa formatini bir xil qiling.

| Ustun | Namuna qiymat | Nima uchun kerak |
|---|---|---|
| mijoz_id | M-0042 | natijani CRM ga qaytarish |
| oxirgi_xarid | 2026-10-14 | qancha vaqtdan beri jim |
| xaridlar_soni | 3 | takroriy yoki yangi |
| jami_summa | 2 400 000 | qiymati |
| qiziqish | bolalar kursi | taklif mazmuni |
| manba | Instagram | qaysi kanaldan kelgan |
| rad_sababi | qimmat | qaytarish yondashuvi |

Ism, telefon, manzil va pasport ma’lumotlarini umuman yuklamang. O‘zbekistonda shaxsga doir ma’lumotlar [alohida qonun](https://lex.uz/uz/docs/-4396419) bilan himoyalanadi va tashqi xizmatga uzatishning o‘z shartlari bor; batafsil: [mijozlar bazasi va shaxsiy ma’lumotlar](/blog/mijozlar-bazasi-shaxsiy-malumotlar/). Izoh maydonlarida ham ism yoki raqam qolib ketmaganini tekshiring.

## AI yordamida segmentlash qadamlari

Ish besh qadamdan iborat va birinchi marta bir ish kuniga sig‘adi.

1. CRM dan oxirgi 12–18 oylik mijozlarni jadvalga eksport qiling.
2. Shaxsiy ustunlarni o‘chiring, faqat ichki ID qoldiring.
3. AI ga 100–200 qatorlik namuna va maqsadni bering: kimga, qanday taklif yuborasiz.
4. Taklif qilingan qoidalarni o‘zingiz o‘qing va soddalashtiring.
5. Qoidani formula qilib butun bazaga qo‘llang va segment nomini CRM ga qaytaring.

Butun bazani chatga tashlash shart emas. Namuna qoidani topish uchun yetarli, minglab qatorni esa jadval aniqroq sanaydi. Formulalarda yordam kerak bo‘lsa, [AI bilan Excel va Google Sheets](/blog/ai-bilan-excel-jadvallar/) qo‘llanmasi qo‘l keladi.

## Tayyor promptlar

Quyidagi promptlarni nusxalab, qavs ichini o‘z biznesingizga moslang.

**1-prompt, qoida tuzish:** «Sen CRM tahlilchisisan. Biznes: [nima sotamiz]. Jadvalda mijoz_id, oxirgi_xarid, xaridlar_soni, jami_summa, qiziqish bor. 4–6 ta segment taklif qil. Har biriga aniq son chegarali qoida, nom va bitta taklif yoz. Bitta mijoz ikki segmentga tushmasin».

**2-prompt, rad sabablari:** «Mana rad_sababi ustunidagi izohlar. Ularni ko‘pi bilan 5 sababga guruhla. Har guruhga 3 ta asl misol keltir. Tushunarsiz izohlarni “aniqlanmagan” de, taxmin qilma».

**3-prompt, formula:** «Quyidagi segment qoidalarini Google Sheets uchun bitta IFS formulasiga aylantir. B ustuni sana, C soni, D summa. Sana bo‘sh bo‘lsa “tekshirish” chiqsin».

**4-prompt, xabar:** «[Segment nomi] uchun 300 belgigacha Telegram xabari yoz. Chegirma va va’da o‘ylab topma, faqat men bergan taklifni ishlat: [taklif]».

## Kirish va natija misoli

Quyida shartli misol: o‘quv markazi 1 200 ta mijoz ID sini segmentlaydi.

| Segment | Qoida | Soni | Harakat |
|---|---|---|---|
| Faol | 90 kun ichida to‘lagan | 260 | keyingi bosqich kursi |
| Takroriy, jimib qolgan | 2+ xarid, 90–270 kun | 140 | shaxsiy qo‘ng‘iroq |
| Bir martalik | 1 xarid, 90–270 kun | 480 | sinov darsiga taklif |
| Qimmat dedi | sotib olmagan, sabab narx | 190 | bo‘lib to‘lash varianti |
| Aloqasiz | 270+ kun | 130 | bitta xabar, keyin arxiv |

Ballar bilan baholashni afzal ko‘rsangiz, [RFM tahlil](/blog/rfm-tahlil/) tayyor usul. AI ni esa matnli ustunlarni (izoh, rad sababi, qiziqish) guruhlashda ishlating: formula buni qila olmaydi.

## Har segmentga qanday taklif mos keladi

Taklif segmentning muammosiga javob berishi kerak, hammaga bir xil chegirma yuborish esa segmentlashni bekorga chiqaradi. Jim qolgan mijozga «nima o‘zgardi» degan yangilik, rad etganga e’tiroziga javob, faol mijozga keyingi qadam kerak.

- **Faol:** davom mahsuloti yoki do‘stini olib kelish taklifi.
- **Jimib qolgan:** avval savol («davom ettirishga nima xalaqit berdi?»), keyin taklif.
- **Bir martalik:** birinchi xaridni eslatib, unga mos ikkinchi qadam.
- **Narx sabab rad etgan:** to‘lovni bo‘lish yoki kichikroq paket, agar ular haqiqatan bor bo‘lsa.

Xabar yuborishga rozilik bermagan yoki «yozmang» degan mijozlarni har qanday segmentdan chiqarib tashlang va buni alohida ustunda belgilang.

## Level Marketing tajribasi: segment reklamadan boshlanadi

Level Marketing — Toshkentdagi marketing agentligi: 3 yildan beri ishlaymiz, 200 dan ortiq loyiha qilganmiz va Meta reklama kabinetlarida $700 000 dan ortiq byudjetni boshqarganmiz.

CRM dagi segment sifati lid qayerdan va qanday kelganiga bog‘liq. Reklama kabinetlarimiz bo‘yicha o‘rtacha ta’limda lid $1,59 turadi, Toshkentda $1,27, viloyatlarda $2,13. Shuning uchun maslahat: CRM ga «shahar» va «e’lon nomi» ustunlarini darhol qo‘shing, aks holda AI ikki xil auditoriyani bitta guruhga aralashtiradi.

O‘z CRM imizda sotuv qo‘ng‘iroqlari sifatini tekshiradigan va qo‘ng‘iroqsiz qolgan lidlarni eslatadigan AI yordamchi bor. Undan kelib chiqadigan oddiy qoida: segment tuzishdan oldin har bir lidda kamida oxirgi aloqa sanasi va natijasi yozilgan bo‘lsin.

Reklama va baza birga qanday ishlayotganini ko‘rmoqchi bo‘lsangiz, [bepul auditga yoziling](/ariza/).

## Natijani qanday tekshirish

AI bergan qoidani ishga tushirishdan oldin qo‘lda sinang. Har segmentdan 10 ta mijozni oching va sotuvchidan «bu odam haqiqatan shu guruhdami» deb so‘rang.

- Segmentlar yig‘indisi bazadagi jami songa tengmi?
- Bitta ID ikki joyda chiqmaganmi?
- Juda kichik segment (bazaning 2–3 foizi) alohida xabarga arziydimi?
- AI mavjud bo‘lmagan ustun yoki sababni o‘ylab topmaganmi?

Qoidani har oy qayta ishga tushiring, chunki mijoz segmentdan segmentga o‘tadi. Har xabar uchun javob va xaridni belgilang: segment foydasi aynan shu farqda ko‘rinadi.

## Segmentlashda ko‘p uchraydigan xatolar

Eng ko‘p xato — AI dan maqsadsiz «mijozlarni guruhlarga bo‘l» deb so‘rash: chiroyli nomlar chiqadi, lekin ular bilan qiladigan ish yo‘q. Ikkinchisi — chakana va ulgurji kabi turli yo‘nalishlarni bitta jadvalda aralashtirish. Uchinchisi — modelning mijoz daromadi yoki xarakteri haqidagi taxminini fakt deb qabul qilish. Faqat ustunlaringizda bor va sotuvchi tekshira oladigan belgilarni qoldiring.

## Savol-javob

### Butun CRM bazasini ChatGPT ga yuklasa bo‘ladimi?

Shaxsiy ma’lumot bilan yuklamang. Ism va telefonsiz namuna yetarli, hisobni esa jadvalda qiling.

### Nechta segment kerak?

Kichik bazada 4–6 ta. Har segmentga alohida taklif va mas’ul tayinlay olmasangiz, segment ortiqcha.

### CRM bo‘lmasa, Excel bilan bo‘ladimi?

Ha. Bitta qator — bitta mijoz tamoyiliga rioya qilsangiz, Google Sheets yetarli; maydonlar ro‘yxati [mijozlar bazasini segmentlash](/blog/mijozlar-bazasini-segmentlash/) maqolasida.

## Xulosa

AI segmentlashni tezlashtiradi, lekin toza baza, aniq maqsad va qo‘lda tekshiruvni almashtirmaydi. Birinchi safar eng katta «jim» guruhni toping va unga bitta aniq taklif yuboring. Lid oqimingizda muammo bo‘lsa, bepul auditdan boshlash mumkin.

## Shu mavzuda yana

- [Mijozlar bazasini segmentlash: CRM maydonlari va 6 segment](/blog/mijozlar-bazasini-segmentlash/)
- [RFM tahlil: Google Sheets’da mijozlarni 1–5 ball bilan baholash](/blog/rfm-tahlil/)
- [Mijozlar bazasi va shaxsga doir ma’lumotlar: tadbirkor uchun](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)
