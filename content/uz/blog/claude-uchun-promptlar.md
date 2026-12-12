---
title: Claude uchun promptlar: rasmiy qo‘llanma va 30 ta prompt
description: Claude uchun promptlar: Anthropic rasmiy qo‘llanmasi tavsiyalari (aniqlik, namuna, XML teglar, rol), uzun hujjat, jadval, xat va Claude Code uchun 30 ta tayyor prompt.
date: 2026-12-13
slug: claude-uchun-promptlar
type: article
tags: claude promptlar, claude prompt, xml teglar, claude code, prompt namunalari
key: claude-uchun-promptlar
rubric: biznes
---

Claude uchun prompt — bu Anthropic modeliga beriladigan topshiriq matni. Anthropic’ning rasmiy qo‘llanmasi to‘rt narsani ta’kidlaydi: aniq va to‘g‘ri ko‘rsatma, kontekst, 3–5 ta namuna va XML teglar bilan tuzilma. Quyida shu tavsiyalar, ularga asoslangan 30 ta nusxa ko‘chiriladigan prompt va Claude Code, Projects hamda Artifacts bilan ishlash qoidalari bor.

## Claude prompting guide: Anthropic nimani tavsiya qiladi

Anthropic hujjatlaridagi «Prompting best practices» sahifasi joriy Claude modellari uchun asosiy manba hisoblanadi ([Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), 2026-yil dekabr holatiga). Umumiy tamoyillar bo‘limidan asosiylari:

| Texnika | Rasmiy tavsiya | Amaliy ko‘rinish |
|---|---|---|
| Aniq va to‘g‘ri bo‘lish | Claude’ni kontekstni bilmaydigan yangi xodim deb tasavvur qiling; format va cheklovni yozing | «5 ta band, har biri 15 so‘zgacha» |
| Kontekst berish | Nega kerakligini tushuntirsangiz, Claude umumlashtira oladi | «Matn ovozli o‘qiladi, shuning uchun ko‘p nuqta qo‘ymang» |
| Namunalar | 3–5 ta namuna; mos, xilma-xil va `<example>` tegida | 3 ta yaxshi javob namunasi |
| XML teglar | Ko‘rsatma, kontekst, namuna va kirishni alohida teglarga o‘rang | `<instructions>`, `<context>`, `<input>` |
| Rol | Tizim ko‘rsatmasida bir jumla ham farq qiladi | «Sen B2B sotuv tahlilchisisan» |
| Uzun hujjat | Hujjatni promptning tepasiga, savolni oxiriga qo‘ying | `<documents>` ichida, so‘rov pastda |

Qo‘llanmada «tekshiruv testi» ham bor: promptni kontekstni bilmaydigan hamkasbingizga ko‘rsating; u adashsa, Claude ham adashadi. Uzun ma’lumotlarda so‘rovni oxiriga qo‘yish murakkab, ko‘p hujjatli kirishlarda javob sifatini oshirishi mumkinligi (sinovlarda 30 % gacha) rasmiy sahifada yozilgan.

Umumiy formula ChatGPT va Claude uchun o‘xshash: [Prompt yozish qoidalari: rol, kontekst, vazifa va format](/blog/prompt-yozish-qoidalari/). ChatGPT bilan taqqoslash uchun: [ChatGPT uchun promptlar: formula va 40 ta tayyor prompt](/blog/chatgpt-uchun-promptlar/).

## Claude uchun prompt shabloni (XML bilan)

Quyidagi shablon rasmiy tavsiyalarni birlashtiradi. Qavs ichidagilarni almashtiring:

```
<role>Sen [rol, masalan: B2B sotuv tahlilchisi]san.</role>
<context>[Vaziyat: kim, qayerda, nima uchun. Natija kim o‘qiydi.]</context>
<documents>
  <document index="1"><source>[nomi]</source><document_content>[matn]</document_content></document>
</documents>
<instructions>
1. [1-qadam]
2. [2-qadam]
Agar ma’lumot yetmasa, taxmin qilma, nimani so‘rashingni yoz.
</instructions>
<format>[Jadval / 5 band / 150 so‘z]</format>
<example>[Yaxshi javob namunasi]</example>
```

Qoida: uzun hujjatni tepaga, topshiriqni pastga qo‘ying.

## Claude prompt generator va prompt kutubxonasi

Boshlang‘ich prompt yo‘q bo‘lsa, Anthropic rasmiy hujjatida «prompt generator» sifatida Claude Cookbook’dagi metaprompt retsepti notebook’ini ko‘rsatadi ([Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)). Oddiy ishlar uchun esa Claude’ning o‘zidan promptni yozishni so‘rash yetadi:

```
Men [vazifa] qilmoqchiman. Natijani [kim] o‘qiydi. Shu vazifa uchun XML teglardan foydalanib prompt yoz.
Avval menga yetishmayotgan 5 ta savolni ber.
```

Prompt kutubxonasi haqida: Anthropic’ning eski kutubxona sahifasi manzili hozir «Prompting best practices» sahifasiga yo‘naltiradi, shuning uchun alohida kutubxona mavjudligiga tayanmang va joriy holatni docs.claude.com saytida tekshiring.

## Claude uchun 30 ta tayyor prompt

Mijoz va xodimlarning shaxsiy ma’lumotini kiritmang: [AI va maxfiy ma’lumotlar](/blog/ai-va-maxfiy-malumotlar/). Claude O‘zbekistonda va o‘zbek tilida qanday ishlashini hamda mintaqa mavjudligini Anthropic’ning rasmiy yordam sahifalaridan tekshiring; o‘zbekcha natijani doim o‘qib chiqing.

### Uzun hujjatlar bilan (1–6)

1. `<document>[shartnoma matni]</document> Shu shartnomadagi to‘lov muddatlari, jarimalar va bir tomonlama bekor qilish bandlarini jadvalga yig‘: band raqami, nima deyilgan, xavf. Yuristga savollar ro‘yxatini oxirida ber.`
2. `<document>[hisobot]</document> 10 jumlada qisqacha mazmun yoz, keyin 5 ta asosiy raqam va 3 ta xavf. Hujjatda yo‘q narsani yozma.`
3. `Quyidagi 3 hujjatni solishtir: <documents>[..]</documents> Farqlar jadvali: mavzu, hujjat 1, hujjat 2, hujjat 3. Qarama-qarshilik bo‘lsa, alohida belgila.`
4. `<document>[chat yozishmasi]</document> Mijozning haqiqiy talablari, e’tirozlari va va’dalarimizni ro‘yxat qil. Sana bilan.`
5. `<document>[qo‘ng‘iroq transkripti]</document> Sotuvchi nimani to‘g‘ri qildi, nimani o‘tkazib yubordi? 3 ta kuchli va 3 ta zaif joy, iqtibos bilan.`
6. `Hujjatdan faqat [kerakli ma’lumot, masalan: narxlar va muddatlar]ni chiqar. Topilmasa «yo‘q» deb yoz. Iqtibos keltir.`

### Jadval va hisobot (7–12)

7. `Quyidagi xom ma’lumotni jadvalga aylantir: ustunlar [..]. Takrorlanuvchilarni birlashtir, bo‘sh joylarni «–» bilan to‘ldir.`
8. `Oylik hisobot: <data>[raqamlar]</data> Tuzilma: 1) natija, 2) o‘tgan oy bilan farq, 3) sabablar (taxmin deb belgilab), 4) keyingi oy rejasi. 250 so‘zgacha.`
9. `Reklama hisoboti jadvalini tahlil qil: eng yaxshi va eng yomon 3 kampaniya, har biri uchun qaysi raqam asos bo‘lgani. Taxminni «taxmin» deb yoz.`
10. `Menga haftalik KPI jadvali tuz: [lavozim]. Ustunlar: ko‘rsatkich, maqsad, haqiqiy, farq, izoh.`
11. `Quyidagi ma’lumotdan direktor uchun 1 sahifali xulosa yoz. Birinchi qatorda qaror, keyin sabab, keyin xavf.`
12. `Raqamlarni qayta hisobla va xatolarni top: <data>[..]</data> Har hisobni qadam-baqadam ko‘rsat.`

### Matn va xatlar (13–18)

13. `Mijozga rasmiy lekin iliq xat yoz: vaziyat <context>[..]</context>. Mening pozitsiyam: [..]. 120 so‘zgacha, oxirida bitta aniq keyingi qadam.`
14. `Quyidagi matnni soddalashtir: <input>[..]</input> Tilni 8-sinf o‘quvchisi tushunadigan darajaga tushir, ma’noni saqla.`
15. `Sharhga javob yoz: <review>[..]</review> Ohang hurmatli. Kechirim so‘rash faqat xato bo‘lsa. 50 so‘z.`
16. `Instagram post: faktlar <facts>[..]</facts> Faqat shu faktlardan foydalan. 100 so‘z, bitta savol bilan tugat.`
17. `Quyidagi matn ohangini [ishonchli, iliq]ga o‘zgartir, mazmunni o‘zgartirma: <input>[..]</input> Nima o‘zgarganini 3 bandda yoz.`
18. `Tijorat taklifi: mijoz [..], muammo [..], yechim [..], narx [..]. Tuzilma: muammo, yechim, narx, keyingi qadam. 1 sahifa.`

### Tahlil va qarorlar (19–24)

19. `[A] va [B] variantlarini solishtir. Mezonlar: narx, vaqt, xavf. Jadval va tavsiya; taxminlarni alohida yoz.`
20. `Quyidagi g‘oyaga qarshi eng kuchli 5 ta e’tiroz keltir: [g‘oya]. Har biriga qanday javob berish mumkinligini yoz.`
21. `<reviews>[10 ta sharh]</reviews> Mavzularga ajrat, har mavzuda nechta sharh va bittadan iqtibos. Keyin 3 ta tavsiya.`
22. `Qaror oldidan «pre-mortem» qil: loyiha 3 oydan keyin muvaffaqiyatsiz bo‘ldi deb tasavvur qil. 7 ta ehtimoliy sabab va oldini olish chorasi.`
23. `Biznes g‘oyam: [..]. Tekshirilishi kerak bo‘lgan 8 ta faraz va har birini arzon tekshirish usuli. Natija jadvalda.`
24. `Quyidagi javobingizni qayta o‘qing va qaysi joylarda faktni tasdiqlay olmasligingizni belgilang.`

### Marketing va reklama (25–27)

25. `<product>[..]</product><audience>[..]</audience> 10 ta Instagram reklama sarlavhasi: 8 so‘zgacha, vadasiz. Har biri uchun qaysi qo‘rquv yoki istakka tayanganini bir so‘z bilan yoz.`
26. `Reels ssenariysi: mavzu [..], 30 soniya. Jadval: vaqt, nutq, ekrandagi tasvir. Nutq og‘zaki tilda, kitobiy emas. Murojaat: lid shakli.`
27. `Raqobatchining ochiq saytidagi matnni men beraman: <input>[..]</input> Ularning va’dalari va bizning ajralib turish joyimiz bo‘yicha 5 ta xulosa. Matnni nusxalama.`

### Claude Code uchun (28–30)

28. `Bu papkadagi [fayl] nima qilishini oddiy tilda tushuntir. Hech narsani o‘zgartirma.`
29. `Google Sheets uchun skript yoz: [vazifa]. Avval reja ber, men tasdiqlagach yoz. Parol va kalitlarni kodga yozma.`
30. `Yozgan kodingni sinab ko‘r va nima ishlamayotganini ro‘yxat qil. Testni o‘tkazish uchun qiymatlarni qattiq kodlama.`

Claude Code haqida batafsil: [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/). Kod va maxfiy kalitlar: parol, token va mijoz bazasini promptga qo‘ymang.

## Level Marketing tajribasi: prompt — bu brif

Biz Toshkentdagi marketing agentligimiz, 3 yildan beri ishlaymiz. Jamoamizda 25 dan ortiq mutaxassis (targetolog, SMM, video, analitik) bor, 50 dan ortiq loyiha va 30 dan ortiq brend. Ishimiz 6 qadamdan iborat: brif va A nuqtasi, strategiya (reja va fakt), kontent, ishga tushirish, optimallashtirish, hisobot va B nuqtasi. Bu tartib promptga ham o‘tadi: prompt — bu brif. Brifda A nuqtasi (vaziyat va hujjat), maqsad (B nuqtasi) va o‘lchov bo‘lmasa, na odam, na model aniq ish qila olmaydi.

Uzun hujjatlar bilan ishlaydigan B2B va ishlab chiqarish bizning portfelimizda 10 dan ortiq loyiha. Reklama kabinetlarimiz bo‘yicha lid narxi o‘rtacha ≈ 1,89 dollar (Toshkentda ≈ 2,18, viloyatlarda ≈ 1,33). B2B uchun ko‘pincha forma emas, qo‘ng‘iroq tugmasi yaxshiroq ishlaydi. Bu reklama raqamlari, sotuv emas.

| B2B ko‘rsatkichi | Qiymat (bizning kabinetlar) |
|---|---|
| O‘rtacha lid narxi | ≈ $1,89 |
| Toshkent | ≈ $2,18 |
| Viloyatlar | ≈ $1,33 |

Xodimlar soni va jarayon bu yerda muhim: oylik hisobotni mijozning ofisida shaxsan taqdim etamiz, mutaxassislarimizning bonusi mijoz shartnomani uzaytirishiga bog‘liq. Shuning uchun hisobot promptlari (7–12) bizga ham, sizga ham bir xil talab qo‘yadi: har bir xulosa raqamga tayansin va taxmin «taxmin» deb belgilansin. Mijoz hisobotda chiroyli gapni emas, o‘zgargan raqamni ko‘radi.

Sizga undan kelib chiqadigan qoida: 1–6-promptlarda (shartnoma, hisobot, yozishma) Claude’ga qaror qildirmang, tahlil qildiring, qarorni o‘zingiz va yurist qabul qilsin. Reklama va sotuv jarayoningizni birga ko‘rib chiqishni xohlasangiz, [bepul audit uchun ariza qoldiring](/ariza/).

## Claude Projects va Artifacts: promptlarni saqlash

Projects — har biri o‘z suhbat tarixi va bilim bazasiga ega ish maydonlari. Anthropic yordam sahifasiga ko‘ra ular bepul foydalanuvchilarda ham bor (bepul tarifda 5 tagacha), loyiha bo‘yicha alohida ko‘rsatma (custom instructions) o‘rnatish mumkin; RAG bilan kengaytirilgan bilim bazasi pullik tariflarda ([What are Projects](https://support.claude.com/en/articles/9517075-what-are-projects), 2026-yil dekabr holatiga; joriy shartlarni o‘sha sahifadan tekshiring). Qanday ishlatilishi: [Claude Artifacts nima: Projects bilan kalkulyator va yordamchi](/blog/claude-artifacts-va-projects/).

Loyiha ko‘rsatmasiga yozing: kim siz (soha, shahar), qaysi tilda va qaysi yozuvda javob berish, format, «ma’lumot yetmasa so‘ra», «raqamni manba bilan yoz». Keyin har promptda bu qismlarni takrorlamaysiz. Umumiy boshlang‘ich qo‘llanma: [Claude’dan foydalanish: biznes uchun amaliy qo‘llanma](/blog/claude-dan-foydalanish/).

## Claude prompt yozishdagi 6 ta xato

- **Hujjat oxirida, savol boshida.** Uzun hujjatni tepaga, savolni pastga qo‘ying.
- **Teglarsiz aralash.** Ko‘rsatma, ma’lumot va namuna bir matnda aralashsa, model adashadi.
- **Bitta namuna.** Rasmiy tavsiya 3–5 xilma-xil namuna; bittasi nusxalanib qoladi.
- **Sababni yozmaslik.** «Buni qilma» o‘rniga nega kerak emasligini yozing.
- **Natijani tekshirmaslik.** Iqtibos va raqamni manbadan solishtiring: [AI gallyutsinatsiyalari: nega AI fakt to‘qiydi va tekshiruv](/blog/ai-gallyutsinatsiyalari/).
- **Maxfiy ma’lumot.** Shartnoma va mijoz bazasini kiritishdan oldin tarif shartlarini o‘qing.

## Savol-javob

### Claude uchun eng yaxshi prompt qanday yoziladi?

Aniq ko‘rsatma, kontekst, 3–5 namuna va XML teglar bilan; uzun hujjat tepada, savol pastda. Bu Anthropic rasmiy qo‘llanmasining asosiy tavsiyalari.

### Claude Code uchun promptlar boshqachami?

Tamoyil bir xil, lekin ish kod bilan bog‘liq: avval reja so‘rang, kichik qadamlarda bajartiring, parol va kalitlarni kodga yozdirmang va natijani sinab ko‘ring.

### Claude’da prompt kutubxonasi bormi?

Anthropic’ning eski kutubxona manzili hozir best practices sahifasiga yo‘naltiradi. Joriy holatni rasmiy hujjatlarda tekshiring.

### Claude’da o‘zbek tilida prompt yozsa bo‘ladimi?

Ha, ammo natijada qo‘shimcha va apostrof xatolari bo‘lishi mumkin; tayyor matnni o‘zbek tilini biladigan odam o‘qib chiqsin.

## Xulosa

Claude’da sifat prompt qoidasiga bog‘liq: tuzilma (teglar), namunalar va aniq format. 30 ta promptdan o‘zingizga kerak 3–4 tasini tanlab, Project ko‘rsatmasiga joylang. Reklama yoki sotuv jarayoningizni tahlil qilishda yordam kerak bo‘lsa, [bepul auditga yoziling](/ariza/).

## Shu mavzuda yana

- [Claude’dan foydalanish: biznes uchun amaliy qo‘llanma](/blog/claude-dan-foydalanish/)
- [Claude Artifacts nima: Projects bilan kalkulyator va yordamchi](/blog/claude-artifacts-va-projects/)
- [Claude Code nima: dasturchisiz tadbirkor nima qura oladi](/blog/claude-code-biznes-uchun/)
