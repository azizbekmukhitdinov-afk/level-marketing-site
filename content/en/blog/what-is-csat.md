---
title: What is CSAT: formula, when to ask and acting on low scores
description: CSAT, the customer satisfaction score: formula, which touchpoint to ask after, a 1–5 scale or emoji, how many answers you need, how it differs from NPS, and low scores.
date: 2026-12-01
slug: what-is-csat
type: article
tags: CSAT, customer satisfaction, surveys, service quality, NPS
key: csat-nima
rubric: biznes
---

You don't have to guess whether customers are happy with your service; you can measure it. The simplest way is **CSAT** (Customer Satisfaction Score): one question asked right after a specific experience. It is simpler than NPS and gives results faster, but used badly it shows a pretty number and hides the problems. Let's cover the formula, when to ask, the scale, how many answers you need and what to do with low scores.

## The CSAT question and formula

The classic question is tied to one specific event:

> "How satisfied were you with today's visit? 1 = not satisfied at all, 5 = very satisfied"

A second, optional question: "What should we improve?" The number tells you there is a problem; the comment tells you where.

**CSAT = (number of 4 and 5 ratings ÷ total number of answers) × 100%**

So CSAT is not an average rating but the share of satisfied customers. The difference matters: the average can be 4.2 while a few very unhappy customers are hidden inside it.

## A worked example

Illustrative example: a delivery service received 180 answers through a Telegram bot after orders in one month.

| Rating | Answers |
|---|---|
| 5 | 92 |
| 4 | 54 |
| 3 | 18 |
| 2 | 9 |
| 1 | 7 |
| Total | 180 |

CSAT = (92 + 54) ÷ 180 × 100% = **81%**. The average rating is 4.19, which looks "good". But the most important number is a different one: 16 customers gave a 1 or a 2. That means 16 concrete tasks this month: call each of them and find the cause. More on that below.

## When to ask: after which touchpoint

CSAT measures a single experience, so the question has to arrive soon after it. A week later the customer has forgotten the details and the rating turns into a general mood. A [customer journey map](/en/blog/customer-journey-map/) helps you choose which touchpoints to measure.

| Touchpoint | When to send | What it measures |
|---|---|---|
| Advice by phone or chat | Right after the conversation closes | The operator's work |
| Visit to a clinic or salon | 1–3 hours later | Reception, waiting, the stylist or doctor |
| Delivery | Within 1–2 hours of handover | Timing, courier, packaging |
| Installation or repair | The day the work ends or the next day | The technician's work and tidiness |
| Complaint resolved | 1–3 days after the solution | Quality of [complaint handling](/en/blog/handling-customer-complaints/) |

Two rules: don't survey the same customer too often (for example, no more than once a month), and ask in the same channel where the interaction happened. If you send it through a bot, follow the [Telegram broadcast rules](/en/blog/telegram-bot-broadcast-rules/).

## A 1–5 scale, emoji or something else

| Format | Pros | Cons | When it fits |
|---|---|---|---|
| Numbers 1–5 | Standard, easy to compare | Some people read 1 as "best" | Most situations |
| 5 emoji | Fast, no language barrier, more answers | Less precise, read differently by different people | On-site tablet, chat |
| 3 emoji or 👍/👎 | Fastest | Hides nuance | Very short interactions |
| 1–10 scale | Detailed | Gets confused with NPS | Usually unnecessary |

Whichever format you choose, don't change it: a new scale makes past months impossible to compare. If you work in two languages (Uzbek and Russian), state clearly in both versions that 5 is the best rating.

## How many answers you need

With few answers, the percentage jumps around. For a rough estimate, use the statistical margin of error (95% confidence, CSAT around 80%):

| Number of answers | Margin of error |
|---|---|
| 30 | ±14 points |
| 50 | ±11 points |
| 100 | ±8 points |
| 200 | ±6 points |
| 400 | ±4 points |

The practical takeaway: to compare branches or employees, collect at least 100 answers for each. Illustrative example: branch A has a CSAT of 85% from 120 answers, branch B has 70% from 30 answers. The gap looks big, but branch B's margin of error is about ±16 points, so its true value could be anywhere from 54% to 86%. Collect another month of answers before drawing conclusions.

To get more answers: one question, answerable with one tap, sent the same day. Don't promise a gift for answering; it inflates the ratings.

## CSAT vs NPS: what's the difference

| | CSAT | NPS |
|---|---|---|
| What it measures | Satisfaction with a specific experience | Willingness to recommend the brand |
| Question | "How satisfied were you?" | "How likely are you to recommend us?" |
| Scale | 1–5 | 0–10 |
| Formula | Share of 4–5 ratings | % promoters − % detractors |
| When | After each important touchpoint | Once a quarter or every six months |
| Useful for | Managing processes and staff | Overall loyalty and referrals |

NPS was introduced by Fred Reichheld in a 2003 [Harvard Business Review article](https://hbr.org/2003/12/the-one-number-you-need-to-grow); see [what is NPS](/en/blog/what-is-nps/) for details. The two don't replace each other: CSAT answers "what broke today", NPS answers "how does the customer feel about us overall". A third metric, CES (Customer Effort Score), measures how easy it was to buy or get help.

## Turning low scores into tasks

If CSAT stays just a number, it is useless. Every low score should automatically create a task in the CRM.

| Rating | What happens | Who | Deadline |
|---|---|---|---|
| 1–2 | Call, find the cause, use [service recovery](/en/blog/service-recovery-compensation/) if needed | Manager | Within 24 hours |
| 3 | Read the comment, send a short message if needed | Assigned employee | Within 3 days |
| 4–5 | Thank them; invite those who gave 5 to leave a review | Automatic | Immediately |

Every week, count the categories in the comments on low scores: waiting, attitude, quality, price. The most frequent category becomes one process task for the following week. That is how CSAT becomes a management tool rather than a pretty report. If there are many comments, use the grouping methods from the article on [collecting customer feedback](/en/blog/collecting-customer-feedback/).

## Rolling out CSAT: five steps

- **1. Pick two or three touchpoints.** Don't measure everything at once. Start with the stages that generate the most complaints or the most money.
- **2. Set up the channel.** A Telegram bot, an SMS link or Google Forms. Write the question, the scale and the "thank you" message in advance.
- **3. Connect a CRM trigger.** When a deal moves to "delivered" or "service completed", the question goes out automatically, and a 1–2 rating creates a task for a manager.
- **4. Weekly review.** 15 minutes: new low scores, their status and the most frequent cause.
- **5. Monthly report.** CSAT, number of answers, share of 1–2 ratings and share of cases resolved. Four numbers are enough.

Illustrative example: a store with 20 orders a day and a 30% response rate gets about 180 answers a month. That is enough for an overall CSAT, but comparing each courier separately will need two or three months of data.

## Common mistakes

- **Only asking happy customers.** If staff choose who gets the question, CSAT comes out at 98% and means nothing. The question must go to every customer automatically.
- **Tying staff bonuses to CSAT alone.** Staff start asking customers to "please give us a 5". Use CSAT together with other metrics.
- **Looking at the average.** The example above shows it: an average of 4.19 still hides 16 unhappy customers.
- **Scores with no response.** A customer gave a 1 and nobody called; next time they won't answer at all.

## Questions and answers

### What is a good CSAT?

There is no universal benchmark: it depends on the industry, the wording and the channel. Compare your number with previous months and watch the trend. If the share of 1–2 ratings is growing, investigate, even if the overall percentage looks fine.

### Should the question be the same in Russian and Uzbek?

Yes, the meaning and scale must match. Send it in the language the customer used with you, and calculate the results together.

### Can you ask for CSAT by phone?

You can, but if the employee who served the customer asks, the ratings come out higher. It is better if a different employee or an automatic message asks.

### How many questions can you ask?

One main question and one optional comment. Every extra question lowers the response count. Run a longer survey separately once or twice a year.

## Conclusion

CSAT is one question, a simple formula and a clear rule: a low score becomes a task. Measured at the right touchpoint, with enough answers and without staff influence, it shows service problems within a week. If you'd like to check whether customers from your ads are being lost at the service stage, book a free audit with Level Marketing.

## More on this topic

- [What is NPS: how to calculate and improve customer loyalty](/en/blog/what-is-nps/)
- [How to collect customer feedback and what to do with it](/en/blog/collecting-customer-feedback/)
- [Customer service standards: 10 rules and how to enforce them](/en/blog/customer-service-standards/)
