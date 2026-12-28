---
title: Make AI agents nima: kredit narxi va lid yo‘naltirish
description: Make AI agents nima, 2026-yil dekabr narxlari, kredit hisobi, agent qanday asbob ishlatadi, lid yo‘naltirish namunasi va n8n bilan taqqoslash.
date: 2026-12-10
slug: make-ai-agents-biznes-uchun
type: article
tags: make, ai agents, avtomatlashtirish, lid, n8n
key: make-ai-agents-biznes-uchun
rubric: biznes
---

Make AI agents — bu Make (avvalgi Integromat) avtomatlashtirish platformasidagi AI agentlar: ular stsenariy ichida ko‘rsatma va asboblar bilan vazifa oladi va keyingi qadamni o‘zi tanlaydi. Eng foydali joyi — lidni mazmuniga qarab turli yo‘nalishga yuborish. Narxlar 2026-yil dekabr holatiga keltirilgan.

## Make AI agents nima

Make’da avtomatlashtirish “stsenariy” deb ataladi: modullar zanjiri, masalan “yangi lid → jadvalga yozish → xabar”. Oddiy stsenariyda yo‘l qat’iy. AI agent esa zanjirning ichiga qo‘yiladi: unga vazifa tavsifi (instruksiya), bilim fayllari va asboblar beriladi, agent esa vaziyatga qarab asbobni tanlaydi.

Rasmiy yordam sahifalarida (help.make.com) agent asboblari sifatida modullar, boshqa stsenariylar va MCP asboblari sanalgan. Agent sozlamalari: instruksiya, bilim (knowledge) va asboblar.

Muhim aniqlik: qidiruvda ikkita versiya uchraydi. Eski “Make AI Agents” sahifalarida mahsulot funksiyasi va narxi beta davrida o‘zgarishi mumkinligi yozilgan; yangi hujjatlar esa “Make AI Agent (New)” ilovasi uchun. Narx sahifasida AI agentlar “Beta” belgisi bilan va barcha tariflarda, jumladan bepulida, ko‘rsatilgan. Shu sababli funksiyalar o‘zgaradi: ishga tushirishdan oldin hujjatni qayta o‘qing.

Tasdiqlanmagan narsa: Make’ning O‘zbekistondan ishlashi, to‘lov usullari va agentning o‘zbek tilidagi sifati. Rasmiy sahifalarda bu haqda yozuv topmadik; bepul tarifda sinab ko‘ring.

## Make AI agents narxi: kredit va tariflar (2026-yil dekabr)

Narxlar make.com/en/pricing sahifasidan olingan; ular o‘zgaradi.

| Tarif | Narx | Kredit narxi | Asosiy farq |
|---|---|---|---|
| Free | $0 / oy | — | 1 000 kredit/oy, 2 faol stsenariy, minimal interval 15 daqiqa |
| Core | $9 / oy | 1 000 kredit uchun $0,90 | cheksiz faol stsenariy, 1 daqiqalik jadval |
| Pro | $16 / oy | 1 000 kredit uchun $1,60 | ustuvor ijro, maxsus o‘zgaruvchilar, log bo‘yicha qidiruv |
| Teams | $29 / oy | 1 000 kredit uchun $2,90 | jamoalar va rollar |
| Enterprise | kelishuv bo‘yicha | kelishuv bo‘yicha | savdo bo‘limi bilan |

Core, Pro va Teams’da yillik to‘lovga 15 % tejash belgisi bor.

**Kredit qanday sarflanadi.** Stsenariydagi har bir modul amali bitta kredit: masalan Google Sheets’ga qator qo‘shish. Router va xato ishlovchi (error handler) kredit olmaydi. Kreditlar muddat oxirida kuyadi; qo‘shimcha kreditlar oylik tarifda sotib olingandan bir oy keyin yo‘qoladi. Kredit tugasa, stsenariylar to‘xtaydi: tarifni oshirish, 1 000 yoki 10 000 lik paket olish yoki 10 000 kreditni avtomatik sotib olishni yoqish mumkin (Core, Pro, Teams).

**Agent qancha turadi.** Yordam sahifasiga ko‘ra, Make’ning AI-provayderi bilan agent ishga tushishi har amal uchun bitta kredit va qo‘shimcha AI-tokenlar uchun to‘lov demakdir. O‘zingizning provayderingiz (OpenAI yoki Anthropic Claude) ulansa, agent chaqirig‘i uchun amal boshiga bitta kredit olinadi, ya’ni tokenlar uchun provayderingizga alohida to‘laysiz. O‘z provayderingizni ulash pullik tariflarda mavjud. Bilim fayllari yuklanganda bir marta hisoblanadi. Aniq raqamlar jadvalini help.make.com sahifasidan ko‘ring: u o‘zgarib turadi.

## Make AI agents bepulmi

Qisman. Free tarifda 1 000 kredit va 2 ta faol stsenariy bor, ya’ni agentni sinash va kichik oqimni yurgizish mumkin. Lekin minimal interval 15 daqiqa: lid kelganda stsenariy darhol emas, 15 daqiqagacha kechikib ishga tushadi. Lidga tez javob kerak bo‘lsa, bu muhim: pullik tariflarda interval 1 daqiqagacha qisqaradi.

## Make AI agents tutorial: lidni yo‘naltirish namunasi

Vazifa: Meta lead-formadan kelgan lidni agent mazmuniga qarab uch yo‘nalishdan biriga yuborsin: issiq (darhol menejerga Telegram), iliq (jadvalga va ertaga qo‘ng‘iroq), sovuq (eslatma ro‘yxatiga). Quyidagi tuzilma shartli.

| Qadam | Modul | Kredit (shartli) |
|---|---|---|
| 1 | yangi lid (trigger) | 1 |
| 2 | AI agent: lidni baholash | 1 + token (Make’ning provayderida) |
| 3 | router: issiq / iliq / sovuq | 0 |
| 4 | Google Sheets’ga yozish yoki Telegram xabari | 1 |
| 5 | CRM’ga yozuv | 1 |

Agent instruksiyasi namunasi:

> Sen sotuv menejerining yordamchisisan. Lid ma’lumotini o‘qi va faqat bitta so‘z qaytar: HOT, WARM yoki COLD. HOT: 7 kun ichida sotib olishni aytgan va byudjetni ko‘rsatgan. COLD: faqat narx so‘ragan yoki bo‘sh javob bergan. Shubhada WARM tanla. Hech qachon mijozga yozma.

Hisob (shartli misol): har lid taxminan 4 kredit (trigger, agent, amal, CRM; router bepul). Oyiga 300 lid × 4 = 1 200 kredit. Bu Free’ning 1 000 limitidan oshadi, shuning uchun Core ($9/oy) kerak bo‘ladi. Make’ning provayderida token to‘lovi qo‘shiladi, shuning uchun 10 lid ustida sinab, real sarfni kabinetdan o‘qing.

Qoida: agentga hukm emas, tasnif toping. “Mijozga javob yoz” agentda xavfli; “HOT/WARM/COLD” esa xatosini odam tez ko‘radi. Lid sifati haqida: [lid nima](/blog/lid-nima/).

## Make AI agents vs n8n

Ikkalasi ham vizual stsenariy quradi, lekin hisob va joylashuvi boshqa. Make’da hisob kredit orqali, bulutda yuritiladi. n8n bilan batafsil tanishuv: [n8n nima: biznes uchun avtomatlashtirish, narx va lid → CRM](/blog/n8n-biznes-uchun/).

Make’da hisob birligi — kredit (modul amali), agent esa beta ilovada va bulutda ishlaydi. n8n’ning narx va joylashuv shartlarini maqolamizdan o‘qing: biz u yerda tasdiqlangan ma’lumotni keltirganmiz.

Tanlash qoidasi: zanjir sodda va tezda ishga tushsin desangiz, Make; ikkinchi yondashuvni solishtirmoqchi bo‘lsangiz, [n8n](/blog/n8n-biznes-uchun/) maqolasini o‘qing. Zapier bilan narx farqi: [Zapier AI](/blog/zapier-ai-biznes-uchun/).

## Level Marketing tajribasi: lid yo‘naltirish va uning narxi

Level Marketing — Toshkentdagi agentlik, 3 yildan beri ishlaymiz: 25 dan ortiq mutaxassis, 30 dan ortiq brend, 200 dan ortiq loyiha. Lid yo‘naltirishni biz reklama raqamlari tomondan ko‘ramiz: yo‘naltirish qancha ahamiyatli, lid qanchaga tushishiga bog‘liq.

Reklama kabinetlarimiz bo‘yicha o‘rtacha lid narxi (Meta lead-forma, 2026-yil noyabrgacha):

| Soha | O‘rtacha lid narxi |
|---|---|
| Ko‘chmas mulk va qurilish | $2,02 |
| Mebel va interer | $4,39 |
| Ta’lim | $1,59 |

Bu reklama raqamlari, sotuv emas. Ko‘chmas mulkda butun mamlakat bo‘yicha lid $1,29, regionlarda $2,75; mebelda DM’ga yozilgan murojaat taxminan $1,2 turadi. Shundan chiqadigan qoida: qimmat lid niyat belgisiga ko‘ra ajratilishi kerak, aks holda menejer vaqtini sovuq lidga sarflaydi. Agent bunda yordam beradi, lekin birinchi navbatda siz qaysi savol lidni “issiq” qilishini formaga qo‘shishingiz kerak.

Ikkinchi qoidamiz: avtomatik yo‘naltirishdan keyin ham javob 30 daqiqa ichida bo‘lsin. Bizning CRM’imizdagi AI yordamchi qo‘ng‘iroq sifatini tekshiradi va qo‘ng‘iroqsiz qolgan lidlar haqida eslatadi; ya’ni agent “kimga” degan savolga javob beradi, “qachon” esa jamoa intizomida qoladi. Ko‘chmas mulk uchun [Global Avenue keysi: 6 oyda 100 ta kvartira sotuvi](/blog/keys-global-avenue/) sahifasiga qarang. Lid oqimingizni birga ko‘rib chiqish uchun [bepul audit](/ariza/) so‘rang.

## Birinchi haftada nimani tekshirish kerak

Agentni ishga tushirgach, kamida beshta narsani kuzating: kredit sarfi kuniga qancha; agent HOT deb belgilagan lidlarning nechtasi haqiqatan issiq chiqdi; stsenariy xato bilan to‘xtagan kunlar bormi; lid kelgandan menejer xabar olguncha qancha vaqt o‘tdi; jadvaldagi qatorlar soni reklama kabinetidagi lidlar soniga tengmi. Farq bo‘lsa, avval formadagi maydon nomlarini tekshiring: ular o‘zgarsa, agent bo‘sh ma’lumot oladi.

## Cheklovlar va maxfiylik

- **Maxfiy ma’lumot.** Agent lid ma’lumotini AI-provayderga yuboradi. Make’ning provayderidan foydalansangiz, matn Make orqali o‘tadi; o‘z kalitingizni ulasangiz, provayder shartlariga ham rioya qiling. Nimani yubormaslik: [AI va maxfiy ma’lumotlar: nimani kiritmaslik va qaysi tarif](/blog/ai-va-maxfiy-malumotlar/).
- **Beta.** Agent funksiyalari va narxi o‘zgarishi mumkin.
- **Xarajat nazorati.** Router bepul, lekin har modul kredit oladi: uzun zanjir tez sarflaydi. Birinchi hafta kreditni har kuni tekshiring.
- **Xatolar.** Agent noto‘g‘ri tasniflashi mumkin; 20 ta real lidni qo‘lda tekshirib chiqing.

## Make AI agents kimga kerak

Kerak: lid yoki so‘rovni mazmuniga qarab turli yo‘nalishga yuboradigan, oddiy “agar-unda” qoidalari yetmay qolgan kichik jamoalar. Kerak emas: qoidalar aniq bo‘lsa. Unda agentsiz oddiy router arzonroq va barqarorroq. Agentlar haqida kengroq: [AI-agent nima va biznesda qanday ishlaydi](/blog/ai-agent-nima/).

## Savol-javob

### Make AI agents bepulmi?

Narx sahifasiga ko‘ra AI agentlar barcha tariflarda, jumladan Free’da (1 000 kredit, 2 faol stsenariy) mavjud, “Beta” belgisi bilan. Ayrim funksiyalar Make’ning AI-provayderida ko‘proq kredit sarflashi mumkin.

### Make AI agents documentation qayerda?

help.make.com saytida “AI agents” bo‘limi bor: agentlar kirishi, asboblar, sozlamalar va kredit sarfi alohida maqolalarda.

### Make AI agents n8n’dan nimasi bilan farq qiladi?

Make — kredit hisobli bulut xizmati, agent Beta’da. n8n haqidagi maqolamizda ikkinchi yondashuv tushuntirilgan.

### Make O‘zbekistonda ishlaydimi?

Rasmiy ma’lumot topilmadi. Ro‘yxatdan o‘tish va to‘lovni oldindan tekshiring.

## Xulosa

Make AI agents lidni mazmuniga qarab yo‘naltirishni osonlashtiradi, ammo kredit sarfi va beta holatini hisobga oling. Avval 10–20 lid bilan sinab, keyin kengaytiring. Lid jarayoningizni tekshirtirmoqchi bo‘lsangiz, Level Marketing’ning bepul auditidan foydalaning.

## Shu mavzuda yana

- [Zapier AI nima: agentlar, narx va lid → jadval → xabar zanjiri](/blog/zapier-ai-biznes-uchun/)
- [AI agent yaratish: biznes uchun kodsiz birinchi agent](/blog/ai-agent-yaratish/)
- [Marketing avtomatlashtirish: nimani robotga berish kerak](/blog/marketing-avtomatlashtirish/)
