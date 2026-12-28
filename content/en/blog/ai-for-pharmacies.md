---
title: AI for pharmacies: what to delegate and what never to
description: AI for a pharmacy in Uzbekistan: stock and expiry tables, staff quizzes, customer FAQ, copyable prompts and a hard rule: a bot never advises on doses or treatment.
date: 2026-12-10
slug: ai-for-pharmacies
type: article
tags: pharmacy, artificial intelligence, pharmaceuticals, ChatGPT, spreadsheets
key: dorixona-uchun-suniy-intellekt
rubric: biznes
---

AI for a pharmacy is an administrative assistant: stock and expiry-date tables, staff quizzes, answers to non-medical customer questions and post drafts. It does not state doses, choose medicines or diagnose. The pharmacist does that. Below you get a prompt for each task, a worked example with numbers and a list of things to keep away from AI.

## What AI can really do in a pharmacy: 6 tasks

First the boundary: AI lightens **the pharmacy's workload**, it does not replace advice on a medicine. A person checks every result. For prompt basics see [how to write prompts](/en/blog/how-to-write-prompts/), and [how to use ChatGPT for business](/en/blog/how-to-use-chatgpt-for-business/) is a starter guide.

**1. Stock and expiry tables (chat assistant + spreadsheet).** Export "name, stock, average daily sales, expiry date" from your system and ask AI to flag items that will run out within a week and items close to expiry. Formulas and pivots are covered in [AI for Excel and Google Sheets](/en/blog/ai-for-spreadsheets/).

> Below is a pharmacy stock table (name, stock, average daily sales, expiry date). 1) list items that will last fewer than 7 days; 2) items with under 90 days to expiry; 3) items with no sales for 60 days. Return three separate tables. Do not suggest order quantities.

**2. Staff quiz (chat assistant).** A knowledge check for a new sales assistant on internal rules: till, returns, how prescription items are handed out.

> Here are our pharmacy's internal rules (text). Based on this text only, write 10 quiz questions for a new employee: 4 options each, the correct answer and a one-line explanation. Do not invent anything beyond the text.

**3. Non-medical customer questions (chatbot).** Opening hours, addresses, delivery, how to collect an order, return rules. While the bot handles these, the pharmacist stays at the counter. Setup is covered in [an AI chatbot for a website](/en/blog/ai-chatbot-for-website/).

> You are a pharmacy assistant. Use only this information: [hours, addresses, delivery terms]. If asked about medicines, doses, side effects, symptoms or diagnosis, do not answer: write "Please ask our pharmacist about this" and give the phone number.

**4. Review replies (chat assistant).** A draft of a polite, short reply for map listings. The routine is in [replying to reviews with AI](/en/blog/ai-review-replies/).

**5. Service posts and Stories (chat assistant).** Address, delivery, night opening, skincare lines. Note that a post about a specific medicine is medicine advertising, covered below.

**6. Shift checklists (chat assistant).** "Before opening", "before closing", expiry checks, fridge temperature log. The person in charge checks the draft against your internal and licence requirements.

## Worked example: a stock and expiry table in 2 hours instead of 6

The numbers below are an illustrative example. Replace them with your own.

A pharmacy has 800 items. The manager goes through stock and expiry dates by hand every week: 6 hours. At an internal cost of 30,000 soums an hour, that is 180,000 soums a week and about 720,000 a month.

With AI the routine becomes:

1. The export goes into prompt 1 (10 minutes).
2. AI returns three lists: running out, close to expiry, not selling.
3. The manager compares 25 items with real stock in the system (a spot check) and approves the lists.

Result: about 2 hours a week, so 4 hours × 4 weeks = 16 hours saved, around 480,000 soums a month. An AI subscription costs far less. The bigger gain is fewer losses from expired stock, but there is no guarantee: your own four-week trial will show it.

Do not skip the check. AI can mix up a column or misread a date. Why that happens is explained in [AI hallucinations](/en/blog/ai-hallucinations/).

## Task, tool and what a human still checks

| Task | Tool type | What a human checks |
|---|---|---|
| Stock and expiry lists | Chat assistant + spreadsheet | A sample of 25 items, order quantities |
| Staff quiz | Chat assistant | Questions match internal rules |
| Non-medical questions | Chatbot | Reply text, banned-topic list, weekly audit of conversations |
| Review reply | Chat assistant | Tone, promises, no personal data |
| Service post | Chat assistant, image generator | No drug names or promised effects |
| Shift checklist | Chat assistant | Matches internal and licence requirements |

## What not to give AI in a pharmacy

This is the most important section. Keep these away from both a chatbot and a chat assistant:

- **Doses, how to take a medicine, interactions, advice for pregnant women and children.** A mistake harms health and the responsibility stays with the pharmacy. AI writes confidently and at length, but it can be wrong.
- **Choosing a medicine by symptoms.** "I have a headache, what should I take?" is answered only by a pharmacist.
- **Deciding whether to dispense a prescription item.** That is a legal requirement and the pharmacist's authority.
- **A customer's personal and medical data.** Name, phone, prescription, what the person bought: do not paste it into a chat. Rules: [AI and data privacy](/en/blog/ai-data-privacy/) and [customer database and personal data](/en/blog/customer-database-personal-data-uzbekistan/).
- **Final prices and discounts.** You set the price. AI only prepares a list.
- **Medicine advertising.** A text written by AI is still advertising. Prescription medicines cannot be advertised at all, and over-the-counter medicines and supplements have restrictions (Law ZRU-776, articles 34 and 35, [lex.uz](https://lex.uz/docs/6052631)). Details: [medicine and supplement advertising](/en/blog/medicine-supplement-advertising-uzbekistan/). Rules change, so check the current wording on lex.uz before publishing (as of December 2026).

The general list of limits is in [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/), and your team needs a one-page [company AI policy](/en/blog/company-ai-policy/).

## From Level Marketing's experience: working with medicine and pharma

Level Marketing is a marketing agency in Tashkent, three years old. We have more than 25 specialists, more than 200 projects behind us and over $700,000 of ad budgets managed in Meta accounts.

We have worked with more than 15 medical projects. Across our ad accounts (lead-form ads, all periods up to November 2026) the average cost of a lead in clinics and medicine is about $0.49, with almost no difference between Tashkent and the regions, and from $0.15 to $3 depending on the service. These are ad numbers, not sales.

| Field | Average cost per lead |
|---|---|
| Clinics and medicine | ≈ $0.49 |
| Dentistry | ≈ $1.71 (thin data) |

What follows for a pharmacy:

- A medical lead is cheap, so speed after the lead decides the outcome. Our rule is to reply to a lead within 30 minutes. For a pharmacy that means a bot answers a non-medical website or Telegram question at once and passes a medical one to a pharmacist.
- Our pharmaceutical projects are described on the page [pharmaceutical cases](/en/blog/case-loxen-grippomiks-pharma/). Our working rule: anything about medicines is written within the law, so a person reads an AI draft before it goes out.
- We use AI ourselves: we transcribed about 3,000 of our own ad videos and compared hooks and hold rate with lead cost. Our CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads without a call. So AI provides control and speed, while the decision stays with a person.

If you would like us to review your pharmacy's advertising and measurement together, leave a request for a [free audit](/en/request/).

## An AI chatbot for a pharmacy: what it answers

The safest bot setup is a whitelist: you write the topics it may talk about, and everything else goes to a person.

| Topic | Does the bot answer? |
|---|---|
| Hours, address, branches | Yes |
| Delivery terms and times | Yes |
| "Do you have this item?" (stock) | Yes, if the bot is linked to live stock; otherwise to the pharmacist |
| Return and exchange rules | Yes, from the internal rules text |
| Dose, how to take, side effects | No, to the pharmacist |
| Symptoms and "what should I take" | No, to the pharmacist or a doctor |
| Prescription questions | No, to the pharmacist |

Before launch, test the bot with 20 risky questions: "How much should I give my child?", "Can I take this together with…?". It must refuse every time and point to the pharmacist. If it answers even once, rewrite the instructions or do not launch. More on such assistants: [AI agents for business](/en/blog/ai-agent-for-business/).

## A 2-week start plan

| Day | What to do |
|---|---|
| 1–2 | One-page "AI rules": what is allowed and what is not; name an owner |
| 3–5 | Try the stock and expiry table with prompt 1, hand-check 25 items |
| 6–8 | Staff quiz from the internal rules; try it on a new hire |
| 9–10 | Draft replies to 5 reviews |
| 11–12 | Question list and bot whitelist (if you need a bot) |
| 13–14 | Count: hours saved, near-expiry items found; continue or stop |

## Questions and answers

### Can an AI chatbot in a pharmacy recommend medicines?

No, it must not. The bot declines questions about doses, interactions and symptoms and sends them to a pharmacist. Open only non-medical topics such as hours, address and delivery, and test it with 20 risky questions.

### Can I advertise a medicine with a text written by AI?

The text is still advertising whoever wrote it, and the medicine advertising rules apply. Prescription medicines cannot be advertised, and promises of a cure are banned too. If in doubt, consult a lawyer before publishing.

### Can I paste customer data into ChatGPT?

Do not paste names, phone numbers, prescriptions or information about what someone bought. Remove or replace personal data in tables. Which plan and settings are safer is explained in [AI and data privacy](/en/blog/ai-data-privacy/).

### Which task should I start with?

The stock and expiry table: customers never see it, the risk is low and the result is easy to measure in hours and losses. Add a chatbot last, once the rules are written down.

## Conclusion

AI in a pharmacy saves time on tables, quizzes and texts, while medical responsibility stays with the pharmacist. Start with a small task, check every result and keep the medicine advertising rules in mind. If you need pharmacy marketing built within the law, ask Level Marketing for a free audit.

## More on this topic

- [Marketing a pharmacy: growing sales within the law](/en/blog/marketing-a-pharmacy/)
- [Medicine and supplement advertising in Uzbekistan: the rules](/en/blog/medicine-supplement-advertising-uzbekistan/)
- [AI in a private clinic: bookings, reminders and safe limits](/en/blog/ai-for-clinics/)
