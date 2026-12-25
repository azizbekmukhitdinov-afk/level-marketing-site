---
title: Ochiq kodli AI model nima: open-weight farqi va tanlash
description: Ochiq kodli AI model nima: open-weight va open source farqi, litsenziyalar, misollar, kompyuterda ishlatish talablari va biznes uchun tanlash jadvali.
date: 2026-12-25
slug: ochiq-kodli-ai-model-nima
type: article
tags: ochiq model, open-weight, AI, biznes
key: ochiq-kodli-ai-model-nima
rubric: biznes
cohort: biz
---

Ochiq kodli AI model — bu o‘rgatilgan parametrlari (vaznlari) yuklab olinishi va o‘z serveringiz yoki kompyuteringizda ishga tushirilishi mumkin bo‘lgan model. Aniqrog‘i, ko‘pchiligi «open-weight» deb ataladi: vaznlar ochiq, lekin o‘rgatish ma’lumotlari va kodi to‘liq ochiq bo‘lmasligi mumkin. Foydalanish shartlari litsenziyaga bog‘liq.

## Open-weight va open source farqi

Ikkalasi ham «ochiq» deyiladi, ammo kafolat har xil. Open Source Initiative ta’rifiga ko‘ra ([OSI](https://opensource.org/ai/open-source-ai-definition)), ochiq AI tizimidan istalgan maqsadda foydalanish, o‘rganish, o‘zgartirish va ulashish mumkin bo‘lishi hamda buning uchun parametrlar, kod va o‘rgatish ma’lumotlari haqida yetarli axborot berilishi kerak.

| Jihat | Open-weight | Open source (OSI ta’rifi) | Yopiq model |
|---|---|---|---|
| Vaznlarni yuklab olish | ha | ha | yo‘q |
| O‘rgatish kodi | ko‘pincha to‘liq emas | ha | yo‘q |
| Ma’lumot haqida tafsilot | cheklangan bo‘lishi mumkin | talab qilinadi | yo‘q |
| O‘z serverida ishlatish | mumkin | mumkin | yo‘q, faqat xizmat orqali |
| Shartlar | litsenziyaga qarab | erkin foydalanish | provayder qoidalari |

## Misollar va litsenziyalar

2026-yil dekabr holatiga mashhur oilalar orasida: OpenAI’ning [gpt-oss](https://huggingface.co/openai/gpt-oss-20b) modellari (Apache 2.0), Qwen’ning ayrim modellari, masalan [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) (Apache 2.0), [DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) (MIT) va Meta’ning Llama modellari o‘z litsenziyasi bilan ([Llama 4 litsenziyasi](https://www.llama.com/llama4/license/) juda yirik kompaniyalarga qo‘shimcha shart qo‘yadi). Har bir model uchun aniq versiya sahifasidagi litsenziyani o‘qing: bir oiladagi modellarda shartlar farq qilishi mumkin.

## Nima uchun biznesga kerak bo‘ladi

Foydasi uch holatda seziladi: ma’lumot tashqariga chiqmasligi shart bo‘lsa, internet uzilishlarida ham ishlash kerak bo‘lsa yoki bir xil so‘rov juda ko‘p bo‘lib, xizmat narxi qimmatlashsa. Kamchiligi ham bor: uskunani o‘zingiz saqlaysiz, yangilanish va xavfsizlik sizning zimmangizda, o‘zbek tilida sifat modelga qarab farq qiladi va uni sinab ko‘rish kerak. Batafsil hisob [lokal AI modellar](/blog/lokal-ai-modellar/) maqolasida.

## Kompyuterda ishlatish uchun nima kerak

Talab model hajmiga bog‘liq. Kichik modellar oddiy kompyuterda ishlashi mumkin, kattaroqlari videokarta xotirasini talab qiladi. Masalan, gpt-oss-20b kvantlangan holda 16 GB xotirada ishlashga mo‘ljallangani model sahifasida yozilgan, 120b varianti esa 80 GB’li GPU’ga mo‘ljallangan. Uskunani tanlashda [AI uchun GPU](/blog/gpu-videokarta-ai-uchun-nima/) maqolasi yordam beradi.

Sodda boshlanish: Ollama yoki shunga o‘xshash dastur orqali kichik modelni yuklab, o‘z savollaringizni bering. Modelni biznesga ulash uchun API kerak bo‘ladi: [API nima](/blog/api-nima/).

## Level Marketing tajribasi: avval vazifa, keyin model

Biz Level Marketing agentligimizda o‘z CRM tizimimizdagi AI yordamchi orqali sotuv qo‘ng‘iroqlari sifatini tekshiramiz va qo‘ng‘iroq qilinmagan lidlarni eslatib turamiz. 25 dan ortiq mutaxassisli jamoa uchun bunday vositada muhimi modelning mashhurligi emas, natijani tekshirish imkoni va xodim uni ishlatishi.

Maslahatimiz: model tanlashdan oldin 20 ta haqiqiy misol yig‘ing — o‘zbek va rus tilidagi mijoz savollari, narx so‘rovlari, shikoyatlar. Har nomzod modelni shu to‘plamda sinab, to‘g‘ri javob ulushini yozing. Ochiq model sifat bo‘yicha yetmasa, xizmat orqali ishlaydigan model arzonroq tushishi mumkin, chunki uskuna va sozlash ham xarajat. Jarayoningizni [bepul auditda](/ariza/) ko‘rib chiqamiz.

Tekshiruvni xodimlarning o‘zi o‘tkazsa yaxshi: ular javobdagi nozik xatoni tez sezadi va vositaga ishonch ham shunda paydo bo‘ladi. Natijani sana va model versiyasi bilan birga saqlang.

## Model tanlash jadvali

| Holat | Tavsiya |
|---|---|
| Sinab ko‘rmoqchisiz | tayyor chat xizmati |
| Ma’lumot sir, so‘rov oz | kichik ochiq model o‘z kompyuterda |
| So‘rov ko‘p, IT xodim bor | ochiq model serverda, narxni hisoblang |
| IT xodim yo‘q | xizmat (API) orqali ishlash |
| Qonun talabi qat’iy | yurist va xavfsizlik mutaxassisi bilan |

Shaxsga doir ma’lumot bilan ishlansa, modelning ochiqligi o‘z-o‘zidan qonunga muvofiqlikni bermaydi: [mijozlar bazasi qoidalari](/blog/mijozlar-bazasi-shaxsiy-malumotlar/)ni ham ko‘ring.

## So‘mda xarajatni qanday hisoblash (shartli misol)

Ochiq model «bepul» ko‘rinsa ham, oylik xarajatni hisoblang. Raqamlar shartli, o‘z narxlaringizni qo‘ying:

| Band | Oylik, so‘m |
|---|---|
| Server ijarasi yoki uskuna amortizatsiyasi | 2 500 000 |
| Elektr va internet | 300 000 |
| Mutaxassis vaqti (yangilash, kuzatuv) | 3 000 000 |
| Jami | 5 800 000 |

Agar xizmat orqali xuddi shu so‘rovlar oyiga 1 200 000 so‘mga tushsa, o‘z serveringiz moliyaviy jihatdan o‘zini oqlamaydi — faqat maxfiylik yoki uzluksizlik talabi bo‘lsa mantiqli. So‘rovlar soni keskin oshsa, hisobni qayta qiling. Narxlarni rasmiy tariflardan olib, so‘mga joriy kursda o‘giring.

## Ishga tushirishdan oldingi xavfsizlik ro‘yxati

1. Faylni rasmiy sahifa yoki ishonchli reyestrdan yuklang.
2. Server internetga ochiq qolmasin, kirish parol va tarmoq cheklovi bilan.
3. Qaysi ma’lumot modelga kiritilishi mumkinligini yozing.
4. Javobni mijozga yuborishdan oldin kim tekshirishini belgilang.
5. Modelning versiyasini va litsenziyasini hujjatga yozib qo‘ying.

## Yangilanish va versiyalar

Ochiq model o‘zi yangilanmaydi: yangi versiya chiqsa, siz sinab, almashtirasiz. Almashtirishdan oldin o‘sha 20 ta misolni qayta o‘tkazing va eski natija bilan solishtiring. Yangi model umumiy testda yaxshiroq bo‘lib, sizning o‘zbekcha savollaringizda yomonroq javob berishi mumkin. Ishlaydigan versiyani saqlab qo‘ying, qaytish imkoni bo‘lsin. Litsenziya ham yangi versiyada o‘zgarishi mumkin, shuning uchun har safar qayta o‘qing.

## Savol-javob

### Ochiq model bepulmi?

Yuklab olish ko‘pincha bepul, ammo uskuna, elektr va mutaxassis vaqti pul turadi.

### Ochiq modelni tijoratda ishlatsa bo‘ladimi?

Litsenziyaga bog‘liq. Apache 2.0 va MIT keng ruxsat beradi, boshqa litsenziyalarda shartlarni o‘qish shart.

### Modelni o‘z ma’lumotimizda o‘rgatsa bo‘ladimi?

Ha, vaznlar ochiq bo‘lgani uchun moslash (fine-tuning) mumkin. Ko‘p holda esa hujjatlardan javob topish usuli osonroq boshlanish bo‘ladi.

### Ochiq model xavfsizmi?

O‘z serveringizda ma’lumot tashqariga chiqmaydi, lekin serverni himoyalash va yuklab olingan fayl manbasini tekshirish sizning vazifangiz.

## Xulosa

Ochiq model — nazorat va moslashuvchanlik, ammo ko‘proq mas’uliyat. Litsenziya, sifat va umumiy xarajatni tekshiring. Qayerdan boshlashni [bepul auditda](/ariza/) aniqlaymiz.

## Shu mavzuda yana

- [Lokal AI modellar: biznesga qachon kerak va qancha turadi](/blog/lokal-ai-modellar/)
- [AI API biznes uchun: tokenlar, integratsiya va xarajat nazorati](/blog/ai-api-biznes-uchun/)
- [AI xarajatlari: kichik biznesga sun’iy intellekt qanchaga tushadi](/blog/ai-xarajatlari/)
