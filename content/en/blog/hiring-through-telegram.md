---
title: Hiring through Telegram: job posts, screening bot, cost per hire
description: How to hire through Telegram: job channels, a candidate bot with screening questions, employer brand posts and calculating the cost of hiring one employee.
date: 2026-12-01
slug: hiring-through-telegram
type: article
tags: Telegram, HR, hiring, job posts, employer brand
key: telegram-hr-xodim-qidirish
rubric: biznes
---

In Uzbekistan, many businesses looking for a cashier, a sales assistant, a courier or a sales manager post the vacancy on Telegram first. The problem is that the post brings 200 messages, half of them asking "what's the salary?", and HR spends the day typing the same answer. Turn Telegram hiring into a system, with a clear post, a screening bot and a measurable funnel, and you get more suitable candidates in less time. Below we build that system step by step.

## Where candidates come from

On Telegram the candidate flow has four main sources, and each suits different roles.

| Source | Cost | Speed | Best for |
|---|---|---|---|
| Job channels (by city or industry) | Paid post | 1–3 days | Volume roles: sales assistant, cashier, courier |
| Your own channel and clients | Free | Slow | Someone who already knows the brand |
| Employee referrals (via link) | Bonus | Medium | Managers, specialists |
| Industry groups and communities | Often free | Medium | Developers, designers, accountants |

Employee referrals are often overlooked. Give every employee a personal bot link and announce a clear bonus, for example paid once the new hire passes probation. Employees then recommend only people they will vouch for, and you see whose link brings people who stay. Write the bonus conditions down upfront to avoid disputes.

Before buying a post in a job channel, vet it like any ad placement: real views, the format of past vacancies, comments. How to vet and measure: [advertising in Telegram channels](/en/blog/buying-ads-in-telegram-channels/).

## The job post: what to write

On Telegram a person looks at a post for 5–10 seconds. In that time they need answers to three questions: how much it pays, where and on what schedule, and what to do next.

Post structure:

- **Role and location**: "Sales consultant, Chilanzar, furniture store".
- **Salary range**: "4–7 million soums: base + commission". Without a range this becomes the most common question, and strong candidates scroll past.
- **Schedule**: "6 days on, 1 off, 9:00–19:00".
- **3–4 duties**: specific, no filler.
- **Requirements**: only the truly mandatory ones. List ten and even suitable people decide they "don't measure up".
- **One action**: "Apply in the bot, 3 minutes" plus the bot link.

Don't ask people to comment "+" or to DM you "job": candidates scatter across messy chats and nothing can be measured.

## The candidate bot: screening questions

The bot is a filter between the vacancy and HR. It collects the same data from every candidate in the same order, and HR sees only screened applications. How to build a bot: [how to create a Telegram bot](/en/blog/create-a-telegram-bot/); the lead-collection logic: [collecting leads with a Telegram bot](/en/blog/telegram-bot-for-leads/).

Split questions into two types: **knock-out** (a wrong answer means a polite rejection) and **scoring** (they add points).

| Question | Type | Rule |
|---|---|---|
| Does a 6-on/1-off schedule suit you? | Knock-out | "No" means a polite rejection |
| Which district do you live in? | Scoring | Nearby district: +2 points |
| How many years of sales experience? | Scoring | Over a year: +2 points |
| Expected salary? | Scoring | Within the range: +1 point |
| 30-second voice message about yourself | Scoring | Speech and manner |
| CV (optional) | Info | File or link |

The voice message is the most useful question for sales and operator roles: in 30 seconds you hear speech, politeness and language level. You can accept CVs through the bot, but under the Bot API a bot can download files of up to 20 MB ([Bot API docs](https://core.telegram.org/bots/api#getfile)), so ask candidates for a PDF.

At the end the bot states the next step clearly: "Application received. We'll reply within 2 working days." Then keep that promise: in hiring, as in sales, [response speed](/en/blog/lead-response-time/) decides the outcome, and a good candidate will take another job within a week.

### Personal data

An application is personal data. Uzbekistan has a Law on Personal Data ([lex.uz](https://lex.uz/docs/4396419)). Add a consent step to the bot, restrict access to applications, and check retention periods and current requirements with a lawyer.

## Employer brand posts

Candidates choose like clients do: they want to know "what is it like to work there?". Two to four posts a month about your people in your channel answer that:

- a new employee's first week: who trained them, what was hard;
- a growth path: from cashier to shift lead;
- how pay is calculated: the general formula, no personal amounts;
- a short video with the team: real people, the real workplace.

This content also builds client trust; more in [employees in your content](/en/blog/team-content-employees/). Get an employee's consent before featuring them in a post.

## Example: the cost of one hire

Illustrative example. An appliance store in Tashkent needs 3 sales assistants. It buys posts in 2 job channels and publishes the vacancy in its own channel.

| Funnel stage | Count | Conversion |
|---|---|---|
| Started the bot | 180 | — |
| Completed the application | 110 | 61% |
| Passed the knock-out question | 70 | 64% |
| Invited to interview (high score) | 25 | 36% |
| Came to the interview | 17 | 68% |
| Received an offer | 5 | 29% |
| Started work | 4 | 80% |
| Passed probation | 3 | 75% |

Costs: 2 posts, 1.6 million soums; HR time, 25 hours at 40,000 soums an hour, 1 million soums. Total 2.6 million soums.

- **Cost per hire who started**: 2.6 million / 4 = 650,000 soums.
- **Cost per hire who passed probation**: 2.6 million / 3 ≈ 867,000 soums.

The second number matters more: an employee who leaves after two weeks wipes out the hiring cost and the training time. Give each source its own bot link (with a [start parameter](https://core.telegram.org/bots/features#deep-linking)) and you will see which channel delivers people who pass probation. It is calculated just like customer acquisition cost in marketing.

## Step-by-step plan

1. Write the role profile: duties, salary range, 2–3 mandatory requirements.
2. Set up the bot: knock-out questions, scores, voice message, consent.
3. Create a separate bot link for each source.
4. Vet job channels and buy a test post in 1–2 of them.
5. Review applications daily and reply within 2 working days.
6. Hold interviews in blocks, for example Tuesday and Thursday 15:00–18:00.
7. At month end fill in the funnel table and add budget to the source with the lowest cost per hire who passed probation.

With many candidates, track them by stage in a CRM or a simple spreadsheet; on choosing a system see [what a CRM is and which one suits a small business](/en/blog/crm-for-small-business/).

## Common mistakes

- **Hiding the salary.** This is where most questions and lost time come from.
- **"DM us".** HR's phone fills with chats, candidates get lost, there are no stats.
- **Not replying.** A rejection is a reply. A candidate left hanging tells their friends.
- **Judging only by a cheap post.** 100 applications and nobody who passes probation makes an expensive source.
- **15 questions in the bot.** Every extra question raises drop-off. 5–7 is enough; ask the rest at the interview.
- **Posting in every channel at once.** Test 1–2 channels first, then expand.

If you constantly need to fill many roles, there are specialised firms; we wrote about their marketing in [recruiting agency marketing](/en/blog/recruiting-agency-marketing/).

## Questions and answers

### Can I skip the bot and just use a Google Form?

You can, but leaving Telegram for a form is an extra step, and it is harder to message the candidate later. A bot keeps the candidate inside Telegram, where you can send the next message.

### How much is normal to pay for a post in a job channel?

There is no single right figure. Judge a post not by its price but by cost per hire who passed probation: a cheap post can turn out expensive.

### Should the salary be an exact number?

A range is enough: "4–7 million soums". It screens candidates by itself and cuts the "how much?" questions.

### How should I write a rejection?

Briefly and respectfully: thanks, the decision, and the option to keep the application for future vacancies (if the candidate agrees). The bot can send it automatically.

## Conclusion

Hiring on Telegram doesn't end with a post: a clear job text, a screening bot, fast replies and measuring cost per hire who passed probation turn it into a managed process. Employer brand posts make the next vacancies cheaper. If you want your channel and bot to bring in clients as well as staff, book a free audit with Level Marketing.

## More on this topic

- [Hiring a salesperson: the job ad, interview and first month](/en/blog/hiring-a-salesperson/)
- [Employees in your content: how showing the team builds trust](/en/blog/team-content-employees/)
- [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/)
