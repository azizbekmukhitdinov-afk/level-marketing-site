---
title: Yandex Tracker explained: SLA timers, queues and billing (2026)
description: What Yandex Tracker is, who needs it, how access is billed, a step-by-step 30-minute first-response SLA and a neutral table against Jira, YouGile and Planfix.
date: 2026-12-12
slug: yandex-tracker-for-business
type: article
tags: Yandex Tracker, issue tracker, SLA, kanban, Yandex 360
key: yandex-tracker-biznes-uchun
rubric: biznes
---

Yandex Tracker is Yandex's tool for managing tasks and projects: queues, kanban and scrum boards, configurable statuses and an SLA timer for response time. It comes with Yandex 360 for Business plans or can be enabled separately through Yandex Cloud. This article is dated December 2026; I could not read the live price list, so there are no sums here. Check the official pages before paying.

## What Yandex Tracker is and who needs it

Tracker is less a to-do list than a tool for a **flow of requests**. Every request, task or bug is a separate card (an "issue") that lands in a queue and gets an owner and a deadline. Yandex's help describes two ways of working: kanban and scrum boards, and queues where you configure statuses, transitions, access rights and automation per queue.

It fits a team of 5 to 50 people with plenty of incoming requests: a support desk, an agency, an IT department, shop operations. It is overkill for a team of two or three, which is fine with a simple board; see [What is Trello: 3 ready boards for a small business](/en/blog/trello-for-business/) for that.

Language: the documentation exists in Russian and English. I could not confirm an Uzbek interface from official pages, so do not count on one; test on a trial organization.

## Yandex Tracker pricing and the free tier (as of December 2026)

I could not read an exact price on the official site: the old Yandex Cloud price page now redirects into the help centre, and the plan grid sits on the Yandex 360 plans page. So below are only the rules confirmed by the help:

| Rule | What the help says |
|---|---|
| Yandex 360 for Business | An organization of up to 250 employees can enable a plan that includes Tracker, and everyone can use it |
| Large organization or only some people | A plan without Tracker plus Tracker as an add-on for chosen employees |
| Payment account | Charges come off the account balance; at the start of the month the estimate uses the number of full-access users on the first day |
| Mid-month changes | Add users and this month's charge rises; remove them and it does not fall: you pay for the peak |
| Debt | Not paid by the 15th: Tracker goes read-only |
| Read-only | Full access and read-only are counted separately: viewing tasks needs no paid seat |

Yandex Cloud documentation used to state "free for up to 5 users with full access", but I could not confirm that on the current pages. Verify it before building a team around a free tier.

**Important:** I could not confirm from official pages how a company registered in Uzbekistan can pay for Yandex 360 or Yandex Cloud. Ask the seller in writing about payment method, contract and invoices before you buy.

## Does Yandex Tracker have AI

I could not confirm a "neuro" button inside a queue, so I do not describe one. The official help does document something else: the **Tracker MCP server**. It connects an external AI assistant (any client that supports MCP) to your tasks, projects and goals. The address is `https://mcp.tracker.yandex.net/mcp`, access by OAuth or IAM token. The assistant acts with the token owner's rights, so what you cannot see, it cannot see either.

The help lists limits too: attachment contents are not passed through, a file uploaded via MCP must be 256 KiB or smaller, and bulk operations run asynchronously. A practical rule: give AI **reading and drafts**, and confirm deletions and bulk changes by hand. For Yandex's AI in general: [YandexGPT and Alice AI for business: prices, API, limits](/en/blog/yandexgpt-alisa-for-business/).

## Yandex Tracker SLA: a 30-minute first-response rule

An SLA here is a deadline for the **first response** and a timer that watches it. The official steps:

1. In queue settings open "SLA rules" and create a rule.
2. Name it and pick a work schedule, so the timer runs only in business hours.
3. Create an issue group, enter the first-response limit (the help's example is `2h 30m`; yours is `30m`) and a warning time.
4. Under time-limit notifications choose "Missing a deadline" → by email and name the responsible person.
5. Timer conditions: **start** when the issue is created; **stop** when a response from the queue team is received.
6. Save the rule.

The timer starts when the request is created and stops when a queue team member sends a comment or email from the issue page. A queue can hold several rules.

**Illustrative example.** An online shop gets 40 requests a day. Schedule: 09:00–19:00. Rule: reply within 30 minutes, warning at minute 20, manager notified on a miss. In week one, 6 of 40 requests broke 30 minutes, that is 15%. The report shows every breach fell in the lunch hour, 13:00–14:00. The fix is staggered lunches, which should bring misses down to 1–2. The numbers are invented for the example; put in your own week of data.

## From Level Marketing's experience: the 30-minute rule belongs in a timer, not on paper

Level Marketing is a marketing agency in Tashkent. We have worked for 3 years, run more than 200 projects and managed over $700,000 of ad budgets in Meta ad accounts. Our rule is simple: reply to a lead within 30 minutes. If paid ads bring an enquiry and it sits unanswered, the difference in lead cost stops mattering.

Average cost per lead across our ad accounts (Meta lead-form ads; these are ad numbers, not sales):

| Niche | Average cost per lead |
|---|---|
| Education: schools, centres, courses | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Furniture and interior | $4.39 |

The practical conclusion: in interior design one lead costs about $4.4, so every request that breaks a 30-minute SLA throws that money away. In an SLA report look first at the **number of breaches**, not the average reply time: with a 12-minute average, three requests can still wait four hours.

Second rule: put the timer on the **first response**, not on closing. The client feels the first; the second is internal work. And decide in advance who in the queue is the person who answers.

Third: shorten the process to six steps — brief (point A), strategy, content, launch, optimisation, report (point B). If queue statuses mirror that chain, the team does not get lost, and at month end comparing plan with actual is easy. We present the report to the client in person at their office, so the numbers must sit in the table ready.

To check how fast leads from your ads get answered, [request a free audit](/en/request/).

## 3 ways to use Yandex Tracker

### 1. A support queue with an SLA

Queue SUPPORT, statuses: New → In progress → Waiting for customer → Closed. In "Waiting for customer" the timer can be paused (the help describes pause and restart settings). That way requests the customer does not answer do not spoil your statistics.

### 2. A marketing content board

Kanban: Idea → Script → Shoot → Edit → Approval → Publish. One card per video, deadline = publishing date. Set a WIP limit: no more than 3 cards in "Edit" at once, so delay shows immediately. Other options: [What is YouGile: free for 10 users, pricing and board rules](/en/blog/yougile-for-business/), [What is Planfix: plans, free for 5 users and MCP](/en/blog/planfix-for-business/).

### 3. Development sprints

A scrum board, two-week sprints, an estimate on every task. Here Tracker resembles Jira; if your team already lives in Jira there is little reason to move. For comparison: [What is Jira: a plain-words guide for business owners](/en/blog/jira-for-business/).

## Yandex Tracker vs Jira, YouGile and Planfix

Compared by criteria; check prices on the official pages:

| Criterion | Yandex Tracker | Jira | YouGile | Planfix |
|---|---|---|---|---|
| Strength | queues, SLA, ties to Yandex 360 | software teams, complex workflows | simple board, fast start | tasks + CRM in one place |
| Learning curve | medium | steep | gentle | medium |
| SLA timer | yes (in queue settings) | depends on plan and add-ons | check | check |
| Payment from Uzbekistan | not confirmed, ask | check | check | check |

Decision rule: if request flow and reply deadlines matter, Tracker or Jira. If you only need to see who does what, YouGile or Trello is enough. For reports on task data, see [DataLens explained: a marketing dashboard from Google Sheets](/en/blog/datalens-for-business/).

## When you do not need Yandex Tracker

Three cases. The team is small and sits together: a Telegram group and a shared sheet will do. You cannot confirm payment: better to start in a tool you can certainly pay for than stop later. The team does not want to move to Yandex 360 mail and disk: Tracker is most convenient inside that ecosystem.

Data safety: requests hold customer phone numbers and contract details. When someone leaves, close access at once, hand out read-only widely, and keep queue permissions as a written list.

## Questions and answers

### Is Yandex Tracker free?

I could not confirm a free tier on the current help pages. Earlier documentation said "free for up to 5 users with full access"; check the current condition on the Yandex 360 plans page. Read-only access is counted separately.

### Can I download Yandex Tracker or is it online only?

It is a web service and the main work happens in the browser. I could not confirm from the official help whether a separate install exists.

### Can I connect Yandex Tracker through an API or MCP?

An MCP server exists (`mcp.tracker.yandex.net`), with OAuth or IAM token access, and the assistant acts with the token owner's rights. For the plain API, look in the documentation; I did not check its details here.

### Does Yandex Tracker work from Uzbekistan?

Test whether the service opens with a trial organization; payment and legal terms are a separate question that I could not confirm. Get a written answer from the seller.

## Conclusion

Tracker is strong where you need to control a flow of requests and a reply deadline: the SLA timer turns the 30-minute rule into a number. A small team is fine with a simple board. First step: one queue, one SLA rule, one weekly report. And to check how fast leads from your ads get answered, ask for Level Marketing's free audit.

## More on this topic

- [What is Jira: a plain-words guide for business owners](/en/blog/jira-for-business/)
- [What is YouGile: free for 10 users, pricing and board rules](/en/blog/yougile-for-business/)
- [What is Planfix: plans, free for 5 users and MCP](/en/blog/planfix-for-business/)
