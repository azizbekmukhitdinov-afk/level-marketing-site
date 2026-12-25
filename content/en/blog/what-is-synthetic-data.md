---
title: What is synthetic data? Types, uses and risks
description: Synthetic data is created by software or AI instead of being recorded from real people. Types, a sample test table, uses, risks and quality checks.
date: 2026-12-25
slug: what-is-synthetic-data
type: article
tags: synthetic data, AI training, privacy, artificial intelligence
key: sintetik-malumotlar-nima
rubric: biznes
cohort: biz
---

Synthetic data is information that was not recorded from real people or events but produced by a program, a rule or artificial intelligence. It resembles the real thing and may match its format, columns and distribution. It is used to test software, train models, coach staff and protect personal information.

## Types of synthetic data

| Type | Example | Purpose |
|---|---|---|
| Rule-based | invented phone-shaped numbers | testing forms and software |
| Statistical | orders with a similar distribution | checking a report template |
| AI-written text | variants of customer questions | testing a chatbot |
| Artificial images | a product in different light | training a vision model |
| Simulation | traffic on a virtual street | testing dangerous cases |

## Synthetic, anonymised and real data

Real data comes from a customer. Anonymised data has identifying details removed or altered. Synthetic data is created anew.

| Aspect | Real | Anonymised | Synthetic |
|---|---|---|---|
| Source | customer | customer without identifiers | program or model |
| Risk of identifying someone | high | may remain | low but not zero |
| Accuracy | high | medium to high | depends on model |

The word “synthetic” is not a safety guarantee. A model may memorise real records and produce near copies.

## How it is created

1. Set the goal: test, training or demo.
2. Describe the columns and rules.
3. Choose a method: a script, spreadsheet formulas or AI.
4. Check for duplicates, nonsense values and likeness to real people.
5. Label the file as synthetic.

## Sample: five test leads for a CRM (illustrative)

| Name | Phone | Source | Status | Amount, so‘m |
|---|---|---|---|---|
| Test-Ali | +998 00 000 00 01 | Instagram | new | 0 |
| Test-Gul | +998 00 000 00 02 | Telegram | called | 0 |
| Test-Bek | +998 00 000 00 03 | website | paid | 1,500,000 |
| Test-Nil | +998 00 000 00 04 | referral | declined | 0 |
| Test-Sam | +998 00 000 00 05 | Instagram | waiting | 0 |

The numbers are deliberately of a kind that does not exist. Never add a real number, or a message might reach that person. Include odd cases: an empty name, a very long note, a duplicate phone.

## From Level Marketing's experience: tests must not touch customers

We are a three-year-old Tashkent marketing agency with more than 25 specialists, and the AI assistant in our CRM checks sales call quality and reminds us about leads without a call. When setting up such a system the main question is who suffers if it goes wrong: a real lead. So we advise testing new automation, such as a message rule, on invented records first.

The rule that no lead stays uncalled is also easy to test this way: create a “came in yesterday, no call” case by hand and confirm the reminder fires. We can review your process in a [free audit](/en/request/).

One more practical tip: put one record for each stage in the test list, new lead, called, meeting set, paid and declined, so you can check reports and reminders in one sitting.

## Where it helps and where it falls short

| Task | Is synthetic data enough |
|---|---|
| Testing forms and integrations | yes |
| Practice conversation for staff | yes |
| Bot replies to odd questions | partly |
| Forecasting prices or demand | no, real data needed |
| Conclusions about customer behaviour | no |

An AI-written “customer opinion” is not market research: the model repeats familiar patterns and misses what is specific to your buyers.

## Risks

- Likeness to real records.
- Loss of rare cases.
- Amplified errors when a model learns from its own output.
- Mixing test and real records.
- Invented figures slipping into a report.

Mark every test record “TEST”, then delete it or keep it in a separate database.

## Personal data law

In Uzbekistan personal data is governed by the law [On personal data](https://lex.uz/docs/4396428) (ZRU-547 of 2 July 2019, Russian text on lex.uz). Even if you make a synthetic copy of a real customer base, processing the source data stays within that law. Check current requirements as of December 2026 on lex.uz and with a lawyer. Our article on [customer databases and personal data](/en/blog/customer-database-personal-data-uzbekistan/) also helps.

## A ready prompt

“Write 20 questions a furniture shop might receive: 5 in Uzbek, 5 in Russian, 5 mixed, 5 with typos. Use no real names or phone numbers.” Read the output, remove repeats and fix what does not sound like your customers.

## Quality check

Ask three things before using a set. Do records follow real formats for numbers, dates and sums? Are rare and faulty cases there, not only perfect ones? Does any row match a real customer? Compare proportions: if most of your enquiries come from Instagram, a test set of website leads only shows nothing. Note who made the set and when.

AI basics: [What is artificial intelligence? A plain guide for business](/en/blog/what-is-artificial-intelligence/). Writing a prompt that gets the result you need: [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/).

## Questions and answers

### Is synthetic data free?

Spreadsheet formulas can produce it. Large volumes and specialist tools may cost money.

### Can I present it as real?

No. Showing invented reviews, customer counts or results is deception.

### Does a small business need it?

Yes, if you are testing a CRM, bot or website form.

### How many records should I create?

As many as the task needs: 20 to 50 may be enough for a form if they cover different cases.

## Conclusion

Synthetic data is a safe practice ground, not a replacement for reality. Label it, separate it and confirm findings on real data. A [free audit](/en/request/) can help with your processes.

## More on this topic

- [Customer database and personal data in Uzbekistan: a guide](/en/blog/customer-database-personal-data-uzbekistan/)
- [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/)
- [AI chatbot for a website: when it pays off and how to set it up](/en/blog/ai-chatbot-for-website/)
