---
title: ChatGPT ga Excel fayl yuklab tahlil qildirish: yo‘riqnoma
description: ChatGPT ga Excel faylni qanday yuklash, jadvalni tayyorlash, tahlil so‘rovlari va natijani tekshirish: limitlar, promptlar va so‘mdagi shartli misol.
date: 2026-12-27
slug: chatgpt-ga-excel-fayl-yuklab-tahlil-qildirish
type: article
tags: ChatGPT, Excel, ma’lumotlar tahlili, sun’iy intellekt
key: chatgpt-ga-excel-fayl-yuklab-tahlil-qildirish
rubric: biznes
cohort: biz3
---

ChatGPT ga Excel fayl yuklab tahlil qildirish uchun chat maydonidagi fayl biriktirish tugmasini bosib XLSX yoki CSV faylni tanlang, so‘ng nimani bilmoqchi ekaningizni aniq yozing. Birinchi qatorda tushunarli ustun nomlari bo‘lsin, shaxsiy ma’lumotlarni olib tashlang va chiqqan raqamlarni Excelda qayta tekshiring.

## Qanday fayllar va qancha hajm qabul qilinadi

ChatGPT jadvallarning XLSX, XLS, CSV, TSV va ODS formatlarini o‘qiydi. [OpenAI yordam sahifasiga](https://help.openai.com/en/articles/8555545-file-uploads-faq) ko‘ra (2026-yil dekabr holatiga), jadval fayli taxminan 50 MB gacha bo‘lishi mumkin, aniq chegara qatorlar og‘irligiga bog‘liq. Bepul tarifda kuniga 3 ta fayl yuklash mumkin. Pullik tariflarda imkoniyat kattaroq, lekin ular o‘zgarib turadi, shuning uchun sotib olishdan oldin rasmiy sahifani oching.

## Yuklashdan oldin jadvalni qanday tayyorlash kerak

Jadval qancha sodda bo‘lsa, javob shuncha aniq chiqadi. [OpenAI ma’lumot tahlili qo‘llanmasi](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt) birinchi qatorda tavsifli ustun nomlarini va har bir yozuvni bitta qatorda saqlashni tavsiya qiladi.

- Birlashtirilgan kataklarni ajrating, bo‘sh qator va oraliq “Jami” qatorlarini olib tashlang.
- Bitta varaqda bitta jadval qoldiring.
- Sana bir xil formatda, summa esa matnsiz, faqat son bo‘lsin.
- Ustun nomiga birlikni yozing: “Summa, so‘m”, “Soni, dona”.
- Mijoz ismi va telefonini o‘chiring yoki kod bilan almashtiring.

## Tahlil so‘rovlari: 5 ta tayyor prompt

Umumiy “tahlil qil” so‘zi o‘rniga savol, ustun va natija shaklini ayting.

1. `Faylda qaysi varaq va ustunlar borligini sanab chiq. Bo‘sh, takroriy va g‘alati qiymatlarni ko‘rsat. Hali hech narsani o‘zgartirma.`
2. `"Oy" va "Kategoriya" bo‘yicha sotuv summasini jadvalda ber. Jami qatorni ham qo‘sh va qaysi qatorlar hisobga olinmaganini yoz.`
3. `Tushum bo‘yicha eng yaxshi 10 ta tovarni va ularning umumiy tushumdagi ulushini hisobla.`
4. `O‘tgan oyga nisbatan pasaygan kategoriyalarni top. Har biri uchun sabab emas, faqat ma’lumotda ko‘rinadigan farqni ayt.`
5. `Ushbu hisobni Excelda o‘zim takrorlashim uchun formulalarni katak manzillari bilan yoz.`

Umumiy so‘rov tuzish qoidalari [ChatGPT uchun promptlar](/blog/chatgpt-uchun-promptlar/) maqolasida berilgan.

## Misol: do‘kon sotuvi (shartli misol)

Quyidagi raqamlar o‘ylab topilgan va faqat tartibni ko‘rsatadi.

| Kategoriya | Sentabr, so‘m | Oktabr, so‘m | O‘zgarish |
|---|---|---|---|
| Choynak va idishlar | 24 000 000 | 27 600 000 | +15 % |
| Tekstil | 18 000 000 | 15 300 000 | −15 % |
| Maishiy texnika | 40 000 000 | 42 000 000 | +5 % |
| Jami | 82 000 000 | 84 900 000 | +3,5 % |

Bunday jadvalni olgach, ChatGPT dan “Tekstil pasayishi soni kamayganidanmi yoki o‘rtacha narxdanmi?” deb so‘rang. Javob faqat faylda miqdor ustuni bo‘lsa ma’noga ega. Grafik kerak bo‘lsa, [AI bilan jadvaldan diagramma yasash](/blog/ai-bilan-jadvaldan-diagramma-yasash/) yo‘lidan foydalaning.

## Level Marketing tajribasi: raqam manbadan boshlanadi

Level Marketing — Toshkentdagi 3 yillik marketing agentligi: 25 dan ortiq mutaxassis, 200 dan ortiq loyiha, Meta kabinetlarida 700 000 dollardan ortiq boshqarilgan reklama byudjeti. Reklama raqamlarida o‘rtacha ko‘rsatkich nimalar qo‘shilganiga bog‘liq. Masalan, reklama kabinetlarimiz bo‘yicha ta’lim yo‘nalishida bitta lid o‘rtacha 1,59 dollar, mebel va interyerda 4,39 dollar. Bu ikki sohani bitta jadvalda qo‘shib o‘rtacha chiqarsangiz, hech kimga yaramaydigan son hosil bo‘ladi.

Shuning uchun maslahatimiz: ChatGPT ga faylni berishdan oldin “qaysi qatorlarni birga qo‘shish mumkin” degan savolga o‘zingiz javob bering. Kanal, shahar, filial va oyni alohida ustunlarda saqlang, keyin so‘rovda shu ustunlar bo‘yicha guruhlashni talab qiling. Reklama xarajati va lidlar jadvalini to‘g‘ri tuzishda yordam kerak bo‘lsa, [bepul auditga ariza qoldiring](/ariza/).

## Natijani qanday tekshirish kerak

ChatGPT ba’zi hisoblar uchun Python kodi yozib ishga tushiradi, lekin ustunni noto‘g‘ri tushunishi yoki qatorlarni tashlab ketishi mumkin. Quyidagi uch tekshiruv ko‘pchilik xatoni ushlaydi.

| Tekshiruv | Qanday qilinadi |
|---|---|
| Jami summa | Excelda `=SUM()` bilan solishtiring |
| Qatorlar soni | Hisobga olingan qatorlarni so‘rang va fayl bilan solishtiring |
| Bitta misol | Bitta kategoriyani filtr orqali qo‘lda hisoblang |

Kod va taxminlarni ko‘rsatishni so‘rash ham foydali: noto‘g‘ri filtr darhol ko‘rinadi.

## Qaysi ma’lumotni yuklamaslik kerak

Pasport, karta raqami, parol, sog‘liq ma’lumoti va mijozlarning telefon bazasini yuklamang. Kompaniya fayllari uchun rahbariyat ruxsatini oling. Shaxsiy tariflarda suhbatlar model sifatini yaxshilashda ishlatilishi mumkin, buni sozlamalardan o‘chirsa bo‘ladi. Batafsil: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/).

## O‘zbekistondagi fayllarda uchraydigan muammolar

Mahalliy hisob jadvallarida eng ko‘p chalkashlik son va til formatidan chiqadi. Yuklashdan oldin quyidagilarni tekshiring.

- Summa “1 250 000 so‘m” ko‘rinishida matn bo‘lib yozilgan bo‘lsa, so‘m so‘zini ustun nomiga ko‘chiring va katakda faqat son qoldiring.
- Dollar va so‘mdagi summalar bitta ustunda turmasin. Valyuta va kurs uchun alohida ustun oching, kurs sanasini ham yozing.
- Tovar nomi bir necha xil yozilgan bo‘lsa (“Choynak”, “choynak 1L”, ruscha “chaynik”), yagona nomlar ro‘yxatini tuzing.
- Kirill va lotin yozuvi aralash bo‘lsa, ChatGPT ga bu ikki yozuv bir xil tovar ekanini ayting va birlashtirish jadvalini avval ko‘rsatishini so‘rang.

Nomlarni birlashtirishda modelning taklifini ko‘r-ko‘rona qabul qilmang: o‘xshash nomli ikki xil tovar bitta bo‘lib qolishi mumkin. Avval “eski nom — yangi nom” ro‘yxatini ko‘rib chiqing, keyin tasdiqlang. Tozalash usullari [AI bilan ma’lumotlar jadvalini tozalash](/blog/ai-bilan-malumotlar-jadvalini-tozalash/) maqolasida batafsil.

## Natijani hisobot qilib rasmiylashtirish

Xulosani uch qismda so‘rang: nima o‘zgardi, so‘m va foizda qancha, sababini bilish uchun yana qanday ma’lumot kerak. Bunday shakl taxminni fakt qilib ko‘rsatishga yo‘l qo‘ymaydi. Rahbarga faqat tekshirilgan sonlarni yuboring va davr, fayl manbasi hamda yuklab olingan sanani yozib qo‘ying. Hisob har oy takrorlansa, promptni alohida hujjatda saqlang va ustun nomlarini o‘zgartirmang: shunda oylarni bir-biri bilan solishtirish mumkin bo‘ladi.

## Savol-javob

### ChatGPT bepul tarifda Excel faylni tahlil qiladimi?

Ha, lekin kuniga yuklanadigan fayllar soni cheklangan va ma’lumot tahlilining o‘z limiti bor. Limit tugasa, keyinroq urinib ko‘ring.

### ChatGPT faylimning o‘zini o‘zgartiradimi?

Kompyuteringizdagi asl fayl o‘zgarmaydi. Natijani alohida fayl sifatida yuklab olishni so‘rashingiz mumkin.

### Skanerlangan jadval yuklasa bo‘ladimi?

Aniq raqam muhim bo‘lsa, rasm o‘rniga jadval faylini yuklang: skandan o‘qishda xato ehtimoli katta.

### Javob chala chiqsa nima qilaman?

Faylni oy yoki filial bo‘yicha kichik qismlarga bo‘ling va har birini alohida so‘rang.

## Xulosa

Toza ustunlar, aniq savol va qo‘lda tekshiruv — ChatGPT bilan jadval tahlilining uch sharti. Kichik fayldan boshlang, birinchi natijani Excel bilan solishtiring va shundan keyingina muntazam hisobotga qo‘llang. Formulalarni o‘zingiz yozmoqchi bo‘lsangiz, [Excel qanday ishlatiladi](/blog/excel-qanday-ishlatiladi/) maqolasi yordam beradi.

## Shu mavzuda yana

- [AI bilan Excel va Google Sheets: formula, tozalash, pivot](/blog/ai-bilan-excel-jadvallar/)
- [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/)
- [AI bilan jadvaldan diagramma yasash: 5 qadam](/blog/ai-bilan-jadvaldan-diagramma-yasash/)
