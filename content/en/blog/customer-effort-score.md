---
title: Customer Effort Score (CES): measure and cut customer effort
description: Customer Effort Score: question wording, the 1–7 scale, when to ask, typical high-effort points (transfers, repeating details, callbacks) and how to fix them.
date: 2026-12-01
slug: customer-effort-score
type: article
tags: CES, customer experience, service quality, service metrics
key: ces-mijoz-harakati
rubric: biznes
---

Customers rarely leave because of "bad service". More often they leave because "it was too hard": they called three times, explained the problem from scratch each time and never knew who would call them back. **CES** (Customer Effort Score) measures exactly that: how much effort a person spent to buy, book or return something. Below: how to ask the question, how to calculate the result and how to fix the heaviest points.

## Where CES comes from and why it matters

The idea became widely known in 2010 through [an article by Dixon, Freeman and Toman in Harvard Business Review](https://hbr.org/2010/07/stop-trying-to-delight-your-customers). The core argument: removing obstacles from the customer's path does more for loyalty than trying to "delight" them beyond expectations.

The logic is simple. Customers expect good service and barely notice it. Difficulties, though, they remember and tell others about. So CES answers not "what did you like?" but "what got in your way?".

CES does not replace other metrics; it complements them:

| Metric | What it measures | When to ask | What the answer helps with |
|---|---|---|---|
| NPS | Willingness to recommend | Periodically, overall attitude | Overall brand loyalty |
| CSAT | Satisfaction with one interaction | After a service | Quality of a staff member or service |
| CES | How easy a task was | After a specific task | Finding obstacles in the process |

More on NPS: [what NPS is and how to calculate it](/en/blog/what-is-nps/).

## How to word the question

The most common modern form is a statement with an agreement scale:

> "[Company] made it easy for me to handle my issue." 1 = strongly disagree, 7 = strongly agree.

A second, optional question: "What was difficult?" as free text. These answers become your list of fixes.

Wording rules:

- **Name the specific task.** "Was it easy to book your appointment?" beats "Is it easy to work with us?".
- **One question, one thing.** "Was booking and paying easy?" has no clear answer: which part was hard?
- **Keep the scale.** If you chose 1–7, stick with it so months stay comparable.
- **Language.** Uzbek and Russian versions must mean the same thing, or the two groups cannot be compared.

## Two ways to calculate

**Method 1: average score.** Sum of all answers / number of answers. For example, 4.8.

**Method 2: share of "easy" answers.** Number of 5, 6 or 7 answers / all answers × 100%. This figure is easier to explain to a manager: "booking is easy for 72% of customers".

Method 2 is better because an average hides polarisation: if half the customers give 7 and half give 2, the average is 4.5, though in reality there are two very different experiences. Track the share of 1–3 answers separately as well: that is your "hard experience" group.

## When and where to ask

Ask for CES right after a specific task ends, not a week later. Good moments:

- after **booking** online or by phone;
- after an **order is delivered**;
- after a **return or exchange** is completed;
- after a support **ticket is closed**;
- after the first **payment** or contract signing.

Channel: a Telegram bot, an SMS link (with consent) or a short message at the end of a chat. We covered choosing the channel in [how to collect customer feedback](/en/blog/collecting-customer-feedback/). Calculate CES separately for each task: do not mix "booking CES" with "returns CES".

## 8 typical high-effort points

Read the free-text answers and the same reasons almost always come up:

| # | Effort point | What the customer says | Fix |
|---|---|---|---|
| 1 | Transfer to another person | "They transferred me three times" | The first person owns the issue to the end, or connects and passes on the context |
| 2 | Repeating information | "I explained it from scratch every time" | Contact history in the CRM, opened before the conversation |
| 3 | Promised callback | "They said they'd call back. They didn't" | An exact time and a CRM task |
| 4 | Channel switching | "I wrote on Instagram, they told me to call" | Answer in the channel the customer used |
| 5 | After hours | "Nobody answered in the evening" | Auto-reply: when we will answer, plus a link |
| 6 | Long forms | "I filled in 10 fields" | Only the fields you really need |
| 7 | Unclear price or terms | "The price at the till was different" | Price and terms in writing, upfront |
| 8 | Paperwork for returns | "They asked for a receipt, passport, application" | A minimal document list, announced in advance |

The first three do the most damage: transfers, repeating details and missed callbacks. They usually appear not inside a system but in the gaps between people. To get conversations from Telegram and other channels into your CRM, you need [Telegram CRM integration](/en/blog/telegram-crm-integration/).

## Illustrative example: a repair centre

Illustrative example. An appliance repair centre asked for CES after each completed repair for one month and collected 160 answers.

| Metric | Value |
|---|---|
| Average score (1–7) | 4.3 |
| "Easy" share (5–7) | 54% |
| "Hard" share (1–3) | 29% |
| Transferred to another person at least once | 70 people (44%) |
| "Easy" share among transferred | 31% |
| "Easy" share among not transferred | 72% |

The conclusion is clear: the "easy" share among transferred customers is less than half of the rest. If the centre halves transfers (with shares inside each group unchanged), the overall figure becomes: 35 transferred (31% easy ≈ 11) and 125 not transferred (72% ≈ 90). Total ≈ 101 / 160 = 63%. One process change could lift the overall result by about 9 points, with no new advertising and no discounts.

Planned fixes: give the front desk authority to solve simple issues, pass customer details to the technician through the CRM card, and replace "we'll call you tomorrow" with an exact time. Re-measure with the same question a month later.

## Turning the result into tasks

If CES stays just a number, it is useless. A simple routine:

1. **Every week**, read all 1–3 answers and tag the reason (transfer, waiting, form, price…).
2. **At month end**, count the tags. The two or three most frequent reasons become next month's tasks.
3. **Give each task** an owner and a deadline. For example, "callback rule: head of sales, by the 15th".
4. **A month later**, measure CES at the same point and compare.
5. **Call customers with low scores** within 1–2 days: apologise and close the issue. This also reduces churn; we wrote separately about [customer churn rate](/en/blog/customer-churn-rate/).

To make the work more precise, split the customer path into stages: a [customer journey map](/en/blog/customer-journey-map/) shows where at each stage to ask for CES.

## Common mistakes

- **One question for everyone.** "Is it easy to work with us?" tells you nothing. Name the task.
- **Asking late.** After a week, customers forget details and rate their general mood.
- **Looking only at the number.** Without free text you will not know what to fix.
- **Punishing staff for CES.** Most effort points sit in the process, not in a person. If there are penalties, staff will send the survey only to happy customers.
- **Conclusions from tiny samples.** A difference across 20 answers may be noise. Aim for at least 80–100 answers per task per month.
- **Keeping fixes quiet.** Telling customers "based on your feedback, returns now take 1 day" raises response rates on later surveys.

## Questions and answers

### How is CES different from CSAT?

CSAT asks "how satisfied were you?" and measures emotion. CES asks "how easy was it?" and measures the process. A customer can be happy with a staff member while the process was still hard: the person was polite, but the customer had to come back three times.

### What counts as a good CES?

There is no universal benchmark: industry, wording and scale all shift the result. Measure your own baseline and improve it month by month. Comparing channels for the same task (phone, bot, office) is more useful than any external "norm".

### Does a small business need CES?

Yes, especially in services: clinics, salons, training centres, repair shops. One task is enough to start, for example booking. One question and one comment field in a Telegram bot or Google Forms.

### What if there are few responses?

Send the question right after the task, allow a one-tap answer and keep the text short. If responses are still few, call 10–15 customers a week and ask the same question by phone.

## Conclusion

CES shows not what upset customers but what wore them out. Start with one task, ask a precise question, read the "hard" answers every week and fix the two or three most frequent causes within a month. If ads bring customers who never come back, the problem is often in exactly these obstacles. In Level Marketing's free audit we walk the path from ad to sale and show where customers get lost.

## More on this topic

- [Customer service standards: 10 rules and how to enforce them](/en/blog/customer-service-standards/)
- [Ecommerce customer support: channels, response times, templates](/en/blog/ecommerce-customer-support/)
- [Setting up a small call center: telephony, CRM, shifts, budget](/en/blog/call-center-setup/)
