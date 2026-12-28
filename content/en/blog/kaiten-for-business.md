---
title: What is Kaiten: plans, kanban boards and a 20-task example
description: What is Kaiten, plans as of December 2026 (free up to 5 users, Standard from 430 RUB), kanban and WIP limits, a cycle-time calculation on 20 tasks and a neutral comparison.
date: 2026-12-12
slug: kaiten-for-business
type: article
tags: kaiten, kanban, task management, wip limit, content board
key: kaiten-biznes-uchun
rubric: biznes
---

Kaiten is a Russian kanban-based service that keeps tasks, projects, documents and reports in one workspace. As of December 2026 its official pricing page lists a free plan for up to 5 users and a Standard plan from 430 RUB per user per month. It suits content production, request handling and hiring if you want work-in-progress limits and flow reports.

## What is Kaiten (and why it is not sushi)

Search for "kaiten" often returns Japanese conveyor-belt sushi (回転). This article is about the task-management service, which the official site describes as a tool for managing projects, tasks, teams and business.

The main blocks are boards with cards, documents and knowledge bases, a CRM, reports, integrations and a mobile app. There are separate modules too: Kanban, Scrum, Automations, Service desk, Time tracking and Restrictions.

The key difference is that the service takes the kanban method seriously, with limits on work in progress and flow reports. If you only need a to-do list, that is overkill. For a general choice, see [task tracking tools](/en/blog/task-tracking-tools/).

## Kanban in plain words: WIP limit and cycle time

Kanban shows work as columns and limits how many tasks are in progress at once. Typical columns: Plan, In progress, Review, Done.

- **WIP limit** is the maximum number of cards in the "In progress" column. When it is full, nobody starts a new task until one is finished.
- **Cycle time** is the days from starting work to done. Counted from the client's request, it is called lead time.
- **Throughput** is how many tasks were finished in a period.

They are linked by Little's law: average cycle time is roughly work in progress divided by throughput. More tasks in progress at the same speed means every task takes longer. The terms follow the flow metrics in [The Kanban Guide](https://kanbanguides.org/) (Coleman and Vacanti).

## Kaiten plans and price (December 2026)

Data from the official [kaiten.ru/tariffs](https://kaiten.ru/tariffs) page, in roubles per user per month:

| Plan | Users | Price | What is included |
|---|---|---|---|
| Free | up to 5 | 0 RUB | up to 3 spaces, up to 5 boards, 5 custom fields, 5 guests, Email and Telegram integrations |
| Standard | up to 250 | from 430 RUB | unlimited spaces and boards, 2 modules of your choice (Kanban, Scrum, Automations and others) |
| Business | unlimited | from 580 RUB | 6 modules, each 25% cheaper than on Standard |
| On-Premises | — | on request | installation on your own servers |

An important detail: the "from" price applies to the longest payment period. On Standard, one month is shown at 580 RUB, one year at 490 RUB and three years at 430 RUB. Extra modules are priced separately: for example, "Service desk" and "Story Mapping" are shown at +80 RUB. When checked, the calculator on the page was marked as temporarily unavailable, so confirm the final sum in the trial or with sales.

## AI in Kaiten: what is confirmed

The official [kaiten.ru/ai](https://kaiten.ru/ai) page describes four directions:

- **AI assistant:** turns a meeting recording into a transcript, a short summary and a task list; you review the proposed tasks and move them to the board in two clicks;
- **AI agents:** in Kaiten chats they find cards, prepare documents and tables and analyse files; you can create your own agent;
- **Kaiten Flow:** creates a space, points out bottlenecks and sets up automation from a description;
- **AI Research:** a search helper across documents and projects.

The page does not say which plan includes AI, what it costs or whether it understands Uzbek, so test it in the trial. Before uploading a meeting recording, think about whether it contains client data.

## Kaiten from Uzbekistan: language, payment, data

The site and help are in Russian; I did not see an Uzbek interface on the pages, so check in the trial. The footer mentions "payment by bank cards", but for a company in Uzbekistan the payment method, contract and closing documents are not described anywhere. Ask the sales team and do not count on payment in advance. The service is Russian, so find out where data is stored before uploading a client base.

## 3 business uses

### 1. A content production board

Columns: Idea → Script → Shooting → Editing → Approval → Published. Put a limit on "Editing" (say 3): the editor cannot take a fourth video until one has moved to approval. On each card: client, publication date, link to the script. For the plan itself, see the [Instagram content plan](/en/blog/instagram-content-plan/).

### 2. A request board (sales)

Columns: New → Contacted → Offer sent → Agreed → Paid. The main metric is the age of cards sitting in "New". Standard has a "Service desk" module that accepts requests through Telegram, but if you need a full CRM, read [what a CRM is and which one suits a small business](/en/blog/crm-for-small-business/).

### 3. A hiring board

Columns: Résumé → Call → Test task → Interview → Offer → Started. Keep contacts and résumés on the card. Restrict access to the board so that candidates' data is not visible to everyone.

## Cycle time of 20 tasks (illustrative example)

*Illustrative example:* a content team finished 20 tasks in 4 weeks (28 days). The cycle time of each in days: 2, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 7, 7, 8, 9, 10, 12, 14, 18, 25.

| Metric | Calculation | Result |
|---|---|---|
| Average | 157 ÷ 20 | 7.85 days |
| Median | 10th and 11th values (6 and 6) | 6 days |
| 85% of tasks | 17th value | within 12 days |
| Throughput | 20 ÷ 4 weeks | 5 tasks a week |
| Average "In progress" | 7.85 × (20 ÷ 28) | about 5.6 cards |

Conclusion: the average (7.85) is above the median (6), pulled up by two tasks of 18 and 25 days. When you promise a client a date, quote the 85% boundary rather than the average: "within 12 days". Then open the 18-day and 25-day cards and find the cause (waiting, delayed approval). If you cut the limit to 4, the average usually drops, because work finishes one after another instead of in parallel.

## From Level Marketing's experience: a board shows speed but does not create it

We are a marketing agency in Tashkent: 3 years in business, 25+ specialists (targeting, SMM, video, analytics) and 200+ projects. A practical rule for a content flow: before adding a column to a board, set a time limit for each one.

Reels are produced in 48 hours. It helps to split such a deadline across the "Editing" and "Approval" columns in hours: if a card sits in approval for more than a day, the guilty column is visible at once. Client approval is usually the longest wait, so give it a column of its own.

Our work with a client has 6 steps: brief and point A, strategy (plan versus actual), content, launch, optimisation, report and point B. On a board each step needs one column and one responsible person. Otherwise a "shared task" ends up belonging to nobody.

Measuring beats guessing: we transcribed about 3,000 of our own ad videos and compared hook rate, hold rate and lead cost, and that is where our rules for hooks and video length come from. Do the same with a board: calculate cycle time from real cards, not from a feeling.

Sales has a different rule: reply to a lead within 30 minutes. Put a 30-minute signal on the "New" column: the constraint keeps you from losing an enquiry. A lead from advertising costs money, and losing it on a board means losing ad budget.

Once a month we present the report to the client in person at their office, so it is convenient when the numbers for it (how many tasks, in how many days) are easy to pull from the board. If you want to review your process together, leave a request for a [free audit](/en/request/).

## Kaiten, Trello, YouGile, Asana: comparison criteria

We do not rate competitors; below are criteria to check yourself:

| Criterion | Kaiten (official page) | Where to check the others |
|---|---|---|
| Free plan | up to 5 users, 3 spaces, 5 boards | [YouGile](/en/blog/yougile-for-business/): up to 10 users |
| WIP limit and flow reports | Kanban module (one of 2 you choose) | our [Trello](/en/blog/trello-for-business/) and [Asana](/en/blog/asana-for-business/) articles |
| Price model | per user plus modules | each service's official page |
| Language | Russian; no Uzbek seen | check in a trial |
| Payment from Uzbekistan | not described | ask the vendor |
| Complex processes | modules and automations | [Planfix](/en/blog/planfix-for-business/) |

Rule: for a team of up to 5 people, price is rarely the deciding factor; the real question is whether the team will actually use WIP limits and reports. If not, a simpler board is enough. For a small team that wants tasks, a CRM and a knowledge base in one place, look at [WEEEK](/en/blog/weeek-for-business/).

## Who it suits and who it does not

- **Suits:** a team of 5–30 people, a content studio, an agency, a support desk, a hiring team; work that moves through sequential stages.
- **Not needed:** a solo owner with a to-do list; a team that will not use limits and reports; a business for whom payment or data location is a blocker.
- **How to start:** the free plan, one board, 2 weeks, then calculate cycle time.

## Questions and answers

### Is Kaiten free?

The official page lists a free plan: up to 5 users, 3 spaces and 5 boards, with no time limit. The Kanban module, automations and other modules come with Standard.

### Does Kaiten work in Uzbekistan?

The service opens in a browser, but I found no official information on payment and contracts for a company in Uzbekistan. Write to the sales team and get confirmation.

### Why use a WIP limit?

It limits how many tasks run at once, so each one finishes faster. A common mistake is to start many things and finish none.

### Would Trello or YouGile be enough instead of Kaiten?

If you do not need flow reports, yes, a simple board is enough. Kaiten makes sense when you need a complex process and reports.

## Conclusion

Kaiten is strong for teams that run kanban seriously, but it does not create order on its own: define columns, owners and a limit first. Two weeks on the free plan and a cycle-time calculation on 20 tasks will show whether you need it. If you want an outside view of your process, ask Level Marketing for a free audit.

## More on this topic

- [What is Trello: 3 ready boards for a small business](/en/blog/trello-for-business/)
- [What is YouGile: free for 10 users, pricing and board rules](/en/blog/yougile-for-business/)
- [Delegating tasks as an owner: what to hand over first](/en/blog/delegating-tasks-as-an-owner/)
