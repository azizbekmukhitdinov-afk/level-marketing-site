---
title: AI recruiter: what it does, who needs it and the risks
description: What an AI recruiter is: resume screening, chat and voice bots, scheduling. When a company in Uzbekistan needs one, a decision table, a copyable prompt and data rules.
date: 2026-12-11
slug: ai-recruiter
type: article
tags: AI recruiter, resume screening, hiring, HR, artificial intelligence
key: ai-rekruter
rubric: biznes
---

An AI recruiter is software or an assistant that handles the repetitive part of working with candidates: it reads and sorts resumes, asks first questions in chat or by phone, and schedules interviews. It should not hire anyone: the decision and the responsibility stay with the manager. For a small company, a prompt and a table usually do the job better than a finished product.

## Types of AI recruiters: which one does which task

"AI recruiter" usually covers four different things. Keep them apart, because price, risk and benefit differ.

| Type | What it does | Where it helps | What a human checks |
|---|---|---|---|
| Resume screening | Compares resumes with criteria, gives a score | Hundreds of applications | A sample of rejected ones |
| Chat bot (Telegram, website) | Asks 5–7 first questions, writes answers to a table | Mass hiring, identical questions | Accuracy of answers, odd cases |
| Voice bot | Calls the candidate for a short survey | Call centre, couriers, sellers | Listen to recordings, mixed Uzbek and Russian |
| Scheduler | Agrees on a time, sends reminders | Any volume | Time clashes |

Be most careful with the voice bot: mixed Uzbek-Russian speech, dialects and phone noise are not always understood. Test it on real recordings of your own candidates before you pay.

## What an AI recruiter does and what it does not

An AI recruiter takes volume: it reads 200 resumes against the same criteria, asks everyone the same questions and leaves nobody without an answer. Its strengths are consistency and speed.

What it does not do:

- it does not reliably judge motivation or team fit: it sees text and answers, not a person;
- it does not catch lies in a resume, it reads what is written;
- it does not negotiate salary and terms;
- it does not decide whom to hire. That decision and its consequences are yours.

So the working scheme is simple: AI shortens the list, a human chooses from it. "AI will decide everything itself" is a seller's phrase, not a practice. For the wider picture see [AI for hiring](/en/blog/ai-for-hiring/).

## Does a small business need an AI recruiter: decision table

The key question is how many candidates you process per month and how similar the questions to them are.

| Situation | What is enough |
|---|---|
| 1–2 vacancies a month, 10–30 applications | A chat assistant + a Google Sheets table |
| 3–5 vacancies, 30–100 applications | Prompt + table + a question form in Telegram |
| Mass hiring: 10+ openings at once, 150+ applications | Consider a chat bot or a screening product |
| Call centre, couriers, seasonal staff | Chat bot + scheduler, the call stays human |

**Illustrative example (approximate numbers).** A trading company hires 12 sellers and gets 240 applications. Reading resumes by hand takes about 3 minutes each: 240 × 3 = 720 minutes, or 12 hours. With a prompt, the first screening (loading 240 resumes into a table and reviewing the output) takes about 2 hours and leaves 60 candidates. Checking 20 rejected resumes by hand adds 1 hour. Total 3 hours instead of 12: 9 hours saved. More important is that a candidate who gets an answer the same day does not drift to another employer.

No product was needed in this calculation. A product pays off from about 150 applications and repeated vacancies, because setup time is spread across many hires.

## HR automation without a product: prompt and table

To start without buying anything, write the criteria and hand the screening to an assistant. A prompt to copy:

```
You are an HR assistant. Vacancy: [job title]. Mandatory criteria: [3–4, e.g. 1 year of sales experience, Uzbek and Russian, lives in Tashkent]. Nice to have: [2 items].
Read the resume and answer as a table: do NOT give the name (only number [N]), for each mandatory criterion "yes / no / unclear" with a quote from the resume, then a one-line conclusion.
Do not draw conclusions from age, gender, marital status, nationality or photo. Do not guess what the resume does not say: write "unclear".
Resume: [text]
```

Three points. Strip names and contacts from the text (replace with a number). Ask for a quote, so checking is easy. Give an "unclear" option, otherwise the model fills the gap itself. More on wording: [how to write prompts](/en/blog/how-to-write-prompts/); a ready set: [AI prompts for HR](/en/blog/ai-prompts-for-hr/).

## From Level Marketing's experience: volume, speed and checking

Level Marketing is a marketing agency in Tashkent, 3 years old, with 25+ specialists, more than 200 projects and over $700 000 of ad budgets managed. Three facts from our work with ad leads suggest three pieces of advice for hiring.

First, speed. We reply to an ad lead within 30 minutes, because a cold lead is a lost lead. Candidates behave the same way: someone who applied writes to several companies, and the first reply wins. So the most useful part of an AI recruiter is often not screening but "nobody is left without an answer": an automatic receipt and a clear deadline.

Second, control. In our own CRM an AI assistant checks the quality of sales calls and reminds the team about leads with no call. We advise the same logic for a candidate stream: let the bot remind you about candidates gone silent, and keep the decision human.

Third, working with a large body of data. We transcribed about 3 000 of our own ad videos and compared hook rate, hold rate and lead cost. For a large pile of resumes we recommend a similar order: text first, then a metric, then a human conclusion. AI does the first read, you review a sample and check each "no" on the merits at least once.

| Rule | What we do in advertising | Advice for hiring |
|---|---|---|
| Reply time | 30 minutes for a lead | 1 working day for a candidate |
| Reminders | AI assistant in our CRM: leads with no call | Bot: candidates with no reply |
| Quality check | AI assistant in our CRM: sales calls | Manager: a sample of AI rejections |

If you have a big stream of applications that is hard to organise, [leave a request](/en/request/) for a free audit and we will go through the process together.

## Bias, consent and personal data

A resume is personal data. Uzbekistan's law "On personal data" (No. LRU-547 of 2 July 2019) requires consent for processing and sets rules for automated decisions: under Article 24 a person has the right not to be subject to a decision based solely on automated processing when it has legal consequences; the exceptions are written consent, a contract, or the law ([lex.uz](https://lex.uz/docs/4831939)). Practical conclusion: "rejected by AI" must not be the final decision; a human reviews and the candidate knows it.

The EU AI Act (Regulation 2024/1689) lists in Annex III systems that analyse and filter applications and evaluate candidates as high-risk ([Annex III](https://artificialintelligenceact.eu/annex/3/)). Uzbekistan has no separate rule like that, but the international practice shows that caution is the norm here. Check legal requirements with your own lawyer.

For fairness: write criteria in advance; forbid screening by age, gender, marital status and photo; review a sample of rejected candidates by hand. Which plan to use and what never to paste: [AI and data privacy](/en/blog/ai-data-privacy/).

## Candidate experience: keeping the bot from spoiling the talk

Tell the candidate they are talking to a bot. Keep questions to 5–7. Ask in plain sentences instead of "press a number". Let the bot say when the answer will come ("within 2 working days"). And leave a way to reach a person: phone or Telegram. The bot must not ask for the same thing twice or demand a resume that has already arrived.

## 8 questions before buying a product

1. Where is candidate data stored and for how long?
2. Can I test it on Uzbek resumes and voice?
3. Does it show the reason for a rejection?
4. Can I change the criteria myself?
5. Is my data used to train the model?
6. What are the trial and cancellation terms?
7. Does it connect to Telegram and your CRM?
8. Is it confirmed to work in Uzbekistan (payment, language, support)?

If there are no written answers, treat the product as unreliable. We deliberately do not name products here: prices and features change fast, so check them on the vendor's official site.

## Questions and answers

### What is an AI recruiter?

Software or an assistant that screens resumes, asks candidates questions and schedules interviews. It shortens the list but does not make the hiring decision.

### AI for HR staff: where to start?

With one vacancy: criteria in a table, screening by prompt, a sample of rejected ones checked by hand. More tasks in [AI in HR](/en/blog/ai-in-hr/).

### What can a neural network write for a vacancy?

A draft job ad, criteria and interview questions. Enter salary and terms yourself and read the text before publishing.

### Will AI replace HR?

No, it takes part of the tasks: screening and scheduling. The conversation, conflict, agreements on terms and responsibility stay human. Full breakdown: [will AI replace HR](/en/blog/will-ai-replace-hr/).

## Conclusion

For a small business an AI recruiter is not a magic button but a tool that reduces volume. With one or two vacancies a month a prompt and a table are enough; for mass hiring a chat bot and a scheduler help. Either way a person decides, data is protected and no candidate is left without a reply. If you want to bring the same order to leads from ads, use Level Marketing's free audit.

## More on this topic

- [AI for hiring: job ads, screening and the final decision](/en/blog/ai-for-hiring/)
- [AI in HR: 6 tasks beyond hiring and 8 copyable prompts](/en/blog/ai-in-hr/)
- [AI prompts for HR: 22 copyable prompts, from job ad to hard talk](/en/blog/ai-prompts-for-hr/)
