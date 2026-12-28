---
title: Bitrix24 CoPilot explained: plans, call analysis and limits
description: What Bitrix24 CoPilot does, how many requests a call costs, cloud vs box, a 20-call test rule for Uzbek and Russian speech, and a boost calculation for a sales team.
date: 2026-12-10
slug: bitrix24-copilot-for-business
type: article
tags: bitrix24 copilot, bitrix24 ai, call analysis, crm ai, bitrixgpt
key: bitrix24-copilot-biznes-uchun
rubric: sotuv
---

Bitrix24 CoPilot is the AI assistant inside Bitrix24: in the CRM it turns a call into text, writes a short summary, fills in card fields, and also helps in tasks and chats. The number of free requests depends on your plan, and extra ones are bought as "boosts". The key question for us is how accurately CoPilot understands the Uzbek and Russian speech of your managers.

## What Bitrix24 CoPilot is and what it does

CoPilot is Bitrix24's AI assistant, working in the CRM, tasks, chat, feed and sites. The [official CoPilot page](https://www.bitrix24.com/features/copilot.php) lists:

| Module | Capabilities |
|---|---|
| CRM | call audio to text, call summary, filling deal fields, ideas and texts |
| Tasks and projects | task description, checklist, summary, comments |
| Chat | ideas, writing texts |
| Sites and stores | copy and images, translation |
| Feed | thread summaries, writing replies, editing and translation |
| Video calls | transcription, analysis, summaries and recommendations |

The word "scoring" does not appear on that page, but the Bitrix24 help centre says AI speech analytics in the CRM gives recommendations and a score for a call. So scoring exists, but confirm it in the help centre for your plan.

## Bitrix24 CoPilot plans and limits: what a request is

In Bitrix24 AI is measured in requests. According to the help centre ([boosts in the cloud version](https://helpdesk.bitrix24.ru/open/21288486_77f013b882a88b410405f3e34ea51d1db868afa5b444c0e9d5fd77b7a82dbb9b/)):

| Action | Requests |
|---|---|
| Call processing in the CRM (text + summary + fields) | 3 |
| AI speech analytics in the CRM (text, recommendations and score) | 2 |
| Both | 4 |
| Running scoring after processing | 1 |
| A question to CoPilot in chat | 1 |
| CoPilot Follow-up: chat with 4+ participants | free |
| CoPilot Follow-up: fewer than 4 participants | 10 |

The free package "depends on the plan"; the page gives no exact numbers. If you need more, you buy a boost: one boost is 1,000 requests a month; the annual boost is 16% cheaper and consists of 12 monthly ones. Important: buying CoPilot boosts makes the free package unavailable. So calculate the boost price on the plans page together with the loss of the free package.

Requests are pooled across the company: everything spent in the CRM, tasks, chats, feed and sites comes out of one account. There is more: per the help centre, from 11 March 2026 a BitrixGPT + Marketplace subscription can also be taken for box versions and gives unlimited BitrixGPT requests; the trial is 15 days, on paid plans only. It is a product separate from the boost system, and its price and terms change, so check the current state in the Bitrix24 help centre. We give no prices here: we did not find current plan prices for December 2026 on the pages we read.

## Cloud or box: where CoPilot works

In cloud Bitrix24, CoPilot works under the boost and free-package rules above. For the box version, the help centre says boosts follow the licence agreement and unused requests are cancelled when the extension term ends. We did not see the full picture for the box on one page, so before deciding get written confirmation from the selling partner: which plan includes CoPilot, how many requests and for what term.

Purchase, payment and support for Bitrix24 in Uzbekistan may differ; we could not confirm this and do not say it "works". For an overall look at costs see [How much a CRM really costs: licences, setup and 12-month TCO](/en/blog/crm-cost/).

## Bitrix24 CoPilot in practice: 3 jobs

**1. Call summary and fields.** The manager talks, CoPilot produces the text, a summary and fills card fields. The benefit: the manager does not type by hand and the head can read the gist. For the first week compare summaries by hand before trusting fields like "agreed / not agreed".

**2. Call analysis.** AI speech analytics gives recommendations and a score. Set your own criteria, for example:

```
Score the call on these criteria: 1) greeted and introduced themselves; 2) asked about the customer's need; 3) stated the price; 4) set the next step (date and time). For each criterion write "yes/no" and one recommendation.
```

More on the approach in [AI call analysis: how to keep your sales team on track](/en/blog/ai-call-analysis/).

**3. Tasks and chats.** CoPilot builds a task checklist and shortens a long discussion. Prompt:

```
From the discussion below pull out 5 tasks: who does what, by when. If no deadline is named, write "no deadline", do not invent one.
```

Recording calls and passing them to AI may require customer consent; we covered the legal side in [Call recording consent: what Uzbek law expects from sales](/en/blog/call-recording-consent/).

## From Level Marketing's experience: call analysis rests on speed and accountability

Level Marketing is a marketing agency in Tashkent, 3 years old: 25+ specialists, more than 200 projects, over $700,000 of ad budgets in Meta accounts. We talk about tools like Bitrix24 CoPilot as practitioners: we have too often seen an ad lead get lost before the call.

Averages across our ad accounts (lead-form ads, to November 2026; these are ad numbers, not sales):

| Niche | Average cost per lead |
|---|---|
| Electronics and tool stores | $0.39 |
| Education | $1.59 |
| B2B and production | $1.89 |

Our rule: in B2B a call button often works better than a form, so the number of calls grows and listening to all of them becomes impossible. That is where AI analysis earns its place: from 100 calls it finds the 10 problem ones. Replying to a lead within 30 minutes is our own internal standard.

Our CRM also has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call; we also transcribed about 3,000 of our own ad videos. What follows from this: AI points out who has a problem, but the conversation with the manager and the fix stay with a person, and rewards must be tied to results (for us, specialists' bonuses depend on the client renewing).

For an electronics example see [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/). To review your lead flow and call control together, ask for a [free audit](/en/request/).

## Uzbek and Russian speech quality: a 20-call test rule

The official pages do not say which languages CoPilot transcribes calls in. So test, do not trust promises. This is our recommended rule:

1. Take 20 real calls: 10 in Uzbek, 10 in Russian or mixed.
2. In each, mark 5 key items by hand: name, phone number, price, address, agreed date.
3. Count how many of those 100 items CoPilot got right.
4. If numbers and prices are not almost error-free (say, below 90%), do not write summaries into fields automatically: use them as a draft only.
5. Record the result per language: Russian is often better, and Uzbek and mixed speech worse. That is an assumption, check it on your own calls.

Cost of the test: 20 × 3 = 60 requests (processing only), a small part of one boost.

## Example: boost calculation

An illustrative example (numbers are not research). 3 managers, 20 calls a day each, 22 working days: 3 × 20 × 22 = 1,320 calls.

| Option | Calculation | Requests per month | In boosts |
|---|---|---|---|
| Processing only | 1,320 × 3 | 3,960 | ≈ 4 boosts |
| Processing + analysis | 1,320 × 4 | 5,280 | ≈ 5.3 boosts |
| Only the 3 most important calls a day | 3 × 3 × 22 × 4 | 792 | 1 boost |

Conclusion: selective analysis instead of processing every call cuts consumption 5–7 times. Take the boost price from the plans page and multiply by the boosts you need.

## Limits and risks

- **Recognition errors.** A wrongly written price or name lands in the CRM. Check before auto-filling important fields.
- **Privacy.** A call contains the customer's personal data. Decide who may listen and where recordings are stored.
- **Requests run out.** All modules draw on one account: many chat questions can take requests away from call analysis.
- **Not a substitute for supervision.** An AI score does not replace a conversation with the manager.

## Conclusion

Bitrix24 CoPilot speeds up call summaries, scoring and tasks in the CRM, and everything is priced in requests and boosts. Test Uzbek and Russian speech quality on 20 calls, then count volume. If you hesitate over a CRM, Level Marketing's free audit can help.

## Questions and answers

### Is Bitrix24 CoPilot free?

There is a free package of requests, but its size depends on the plan. If you need more, you buy a boost of 1,000 requests a month; once you buy a boost the free package is no longer available.

### Does Bitrix24 CoPilot understand Uzbek?

We found no exact language list on the official pages. Test it on 20 real calls and judge the result before allowing auto-filling.

### Does CoPilot work in box Bitrix24?

The help centre says boosts in the box follow the licence agreement, and some AI subscriptions are also issued for the box. Get the plan and term from the seller in writing.

### Does Bitrix24 CoPilot score calls?

The help centre says AI speech analytics in the CRM gives recommendations and a score, costing 2 requests. Set the criteria yourself and compare results by hand.

## More on this topic

- [AI call analysis: how to keep your sales team on track](/en/blog/ai-call-analysis/)
- [Call recording consent: what Uzbek law expects from sales](/en/blog/call-recording-consent/)
- [How much a CRM really costs: licences, setup and 12-month TCO](/en/blog/crm-cost/)
