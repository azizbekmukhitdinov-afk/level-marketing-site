---
title: Customer survey questions: a 7–10 question template
description: How to design a customer survey: a 7–10 question template, leading and double-barrelled questions to avoid, Telegram bot or Google Forms delivery, response rates and analysis.
date: 2026-12-01
slug: customer-survey-questions
type: article
tags: customer survey, customer feedback, Google Forms, Telegram bot, market research
key: mijoz-sorovnomasi-savollari
rubric: biznes
---

A survey is the cheapest way to find out what your customers think. But a badly designed survey gives you noise, not data: questions hint at the answer, people quit halfway through, and you end up with a false "everything is fine". Below: a ready 7–10 question template, question types to avoid, delivery channels and how to read the results.

## Goal first, questions second

A survey should serve one decision. "Learn about our customers" is not a goal. Examples of real goals:

- which district to choose for a new branch;
- why customers do not come back a second time;
- how much people would pay for a new service;
- where customers first heard about us.

Before each question, ask yourself: "If I knew the answer, what would I change?" If the answer is "nothing", drop the question. Every extra question lowers the response rate.

If the goal is to understand why customers choose your product, run 5–7 interviews before the survey: the [Jobs to be Done approach](/en/blog/jobs-to-be-done/) shows which questions to ask. Answer options that come up in interviews then become closed questions in the survey.

## A 7–10 question template

This template is designed for service businesses (clinic, salon, training centre, shop). Trim it to fit your goal.

| # | Question | Type | Why |
|---|---|---|---|
| 1 | How long have you been our customer? | Options | Separate new and regular customers |
| 2 | Where did you first hear about us? | Options + "other" | Evaluate channels |
| 3 | What was the main reason you chose us? | Options, single choice | Core value |
| 4 | How satisfied are you with your last visit or purchase? | 1–5 scale | Overall satisfaction |
| 5 | What did you like most? | Free text | Keep the strengths |
| 6 | What was inconvenient or difficult? | Free text | Fix list |
| 7 | How likely are you to recommend us to a friend? | 0–10 | NPS |
| 8 | Which service or product are you missing? | Free text | New offers |
| 9 | How do you prefer to stay in touch with us? | Options | Channel choice |
| 10 | May we contact you about your answers? | Yes/no + number | Follow-up on low scores |

Note the order: easy questions first, free text in the middle, personal details at the end. More on the NPS question in row 7: [what NPS is and how to calculate it](/en/blog/what-is-nps/).

## Questions to avoid

| Mistake | Bad example | Better version |
|---|---|---|
| Leading | "Did you enjoy our high-quality service?" | "Rate the service quality from 1 to 5" |
| Double-barrelled | "Are you happy with the price and quality?" | Two separate questions |
| Vague word | "Do you visit often?" | "How many times have you visited in the last 3 months?" |
| Predicting the future | "Would you buy the new service?" | "How much did you last pay for a similar service?" |
| Forced free text | A comment required on every question | Free text in 2–3 places, optional |
| Overlapping options | "1–3 months", "3–6 months" | "Under 3 months", "3–6 months", "Over 6 months" |
| No "other" | Only 4 options | Add "Other (please specify)" |

The most dangerous are questions about the future. People happily say "yes, I'd buy it" because it commits them to nothing. Questions about past behaviour are far more reliable.

## Where to send it: Telegram bot or Google Forms

| Channel | Pro | Con | Best for |
|---|---|---|---|
| Telegram bot | Customers are already on Telegram; one-tap answers | Needs setup; long text is awkward to type | 1–3 questions after a service |
| Google Forms | Free, fast, answers land in a spreadsheet | Requires clicking a link | 7–10 questions, periodic survey |
| Telegram channel poll | Fast, many people see it | Anonymous, one question only | Content and simple choices |
| Phone | Highest response rate, deep answers | Expensive, staff time | Small base, B2B |

The Telegram Bot API has a [sendPoll method](https://core.telegram.org/bots/api#sendpoll), so a bot can post a poll with buttons straight into the chat. We covered building a bot from scratch in [how to create a Telegram bot](/en/blog/create-a-telegram-bot/), and polls inside a channel in [Telegram channel polls](/en/blog/telegram-channel-polls/).

A practical combination: after the service, the bot asks one question (say, a 1–5 rating), then offers a Google Forms link "if you have two more minutes".

Important: phone numbers and names are personal data. Get the customer's consent to be contacted and check how you store your base; the main requirements are in our article on [customer databases and personal data](/en/blog/customer-database-personal-data-uzbekistan/).

## The short version: 3 questions after a service

The full survey is for twice a year. For daily feedback, three questions sent by the bot 1–3 hours after a visit are enough:

1. "Rate today's visit from 1 to 5" with buttons.
2. If the score is 1–3: "What went wrong?" as short text. If 4–5: "What did you like most?"
3. "May a manager contact you?" yes/no.

The branching in question 2 matters: there is no need to ask a happy customer about problems, or an unhappy one about what they liked. Answers scoring 1–3 go straight to the administrator as a CRM task with one rule: call back the same day. That way the short survey works not only as a measurement but as an early warning system.

## How to raise the response rate

- **Timing.** Send within 24 hours of the service. After a week, the response rate drops sharply.
- **Length.** Say upfront: "3 minutes, 8 questions". And keep to it.
- **An easy first question.** Start with something answered in one tap.
- **Personal tone.** Not "Dear customer" but the person's name, and who is writing.
- **One reminder.** A single reminder after 2–3 days is enough. More is nagging.
- **Show results.** A message like "after the last survey we extended Saturday hours" raises responses next time.
- **Careful with rewards.** A small bonus increases responses, but a big prize attracts people who fill it in "for the gift" and lowers answer quality.

## Illustrative example: how many answers you need

Illustrative example. A training centre has 2,000 active customers. The survey goes out via a Telegram bot with a 15% response rate: 300 answers.

You can estimate the margin of error roughly: at 95% confidence and a share near 50%, the error ≈ 1.96 × √(0.25 / 300) ≈ 5.7 points. So a result like "58% of customers named price as the main reason" really sits somewhere around 52–64%.

| Number of answers | Approximate error (±, points) |
|---|---|
| 100 | 9.8 |
| 200 | 6.9 |
| 300 | 5.7 |
| 400 | 4.9 |
| 1,000 | 3.1 |

A practical rule: to compare groups (for example, new vs regular customers), you need at least 100 answers in each group. Otherwise a 5–8 point difference may just be chance.

One more point: respondents are not a random slice of your base. Very happy and very unhappy customers answer more often. So never present one survey as "what all our customers think".

## How to read the results

1. **Clean.** Remove straight-line answers ("5" for everything), forms completed in 20 seconds and test entries.
2. **Numeric questions.** Calculate shares for each question and split them by new and regular customers (that is what question 1 is for).
3. **Free text.** Give each answer 1–2 tags: price, waiting, staff, location, quality. Then count the tags. If there is a lot of text, AI helps: the method from [analysing customer reviews with AI](/en/blog/ai-review-analysis/) works for survey answers too.
4. **Cross-tabs.** Which tags do low-scoring customers mention most? The main finding is usually here.
5. **Decision.** Two or three concrete changes, each with an owner and a deadline. Call unhappy customers who said "yes" to question 10 within a week.

## Questions and answers

### How many questions should a survey have?

For a post-service survey, 1–3 questions. For a periodic in-depth survey, 7–10 questions taking 3–5 minutes. Beyond 15 questions, many people quit halfway.

### Is an anonymous survey better?

Anonymity gives more honest answers, but you lose the chance to follow up with an unhappy customer. The fix: keep the survey anonymous and add an optional "may we contact you?" question at the end.

### How often should we run surveys?

Short post-service surveys run continuously. An in-depth survey once or twice a year. Do not send one customer more than one survey a month.

### What if we get very few answers?

First check the length and the timing. With a small base (under 200 customers), 15–20 phone conversations will tell you more than a form.

## Conclusion

A good survey serves one decision, asks no more than 10 questions, avoids leading and double-barrelled wording and reaches customers in a channel they already use. Clean the results, tag them, read them in cross-tabs and turn them into two or three concrete changes. If you want to connect customer opinions to your ads and content, book Level Marketing's free audit.

## More on this topic

- [Customer Effort Score (CES): measure and cut customer effort](/en/blog/customer-effort-score/)
- [How to collect customer feedback and what to do with it](/en/blog/collecting-customer-feedback/)
- [Analysing customer reviews with AI: 5 insights from 100 reviews](/en/blog/ai-review-analysis/)
