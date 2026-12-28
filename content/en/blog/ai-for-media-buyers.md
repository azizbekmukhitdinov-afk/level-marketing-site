---
title: AI for media buyers: hooks, report analysis, hypotheses
description: AI for media buyers in Uzbekistan: hook and creative variants, report analysis, audience hypotheses, Advantage+ vs external assistants. Prompts and a worked example.
date: 2026-12-10
slug: ai-for-media-buyers
type: article
tags: media buyer, AI, Meta Ads, creatives, ad report
key: targetolog-uchun-suniy-intellekt
rubric: target
---

AI for a media buyer is an assistant that quickly drafts ad ideas, hook variants and report conclusions. It saves a few hours a week, but it does not decide budgets, audiences or when to stop a campaign. The best results come from "AI proposes, the media buyer chooses by the numbers".

## What a media buyer actually speeds up with AI

A media buyer's week has four parts: creative ideas, campaign setup, reading the report and talking to the client. AI helps most with the first and the third; for the second Meta has its own automation; in the fourth AI only writes a draft.

| Task | Tool type | What a human still checks |
|---|---|---|
| 10–20 hook variants | Chat assistant | Is the promise true, is the Uzbek/Russian natural, Meta policy |
| Ad copy (primary text, headline) | Chat assistant | Price, deadline, offer terms |
| Video script (hook + 3 steps + offer) | Chat assistant | Does it sound spoken, can it be shot |
| Reading a report table | Chat assistant + Excel/Sheets | Source of numbers, logic of the conclusion |
| List of audience hypotheses | Chat assistant | Size, fit with the customer portrait |
| Draft of the weekly client message | Chat assistant | Real numbers only |
| Idea or background for a static creative | Image generator | Product accuracy, text errors, rights |
| Client call summary | Transcription + chat | Agreed amounts and dates |

The rule is simple: AI is the first draft, the media buyer is the editor. Never send a client a sentence with figures you haven't checked against your own account.

## Hooks and creative variants: where AI helps

AI writes hooks fast, but it writes the average: phrases everyone has heard. To get more out of it, give it your client's real objections and one specific difference of the product. More on hooks: [10 Reels hooks: how to hold attention in the first 3 seconds](/en/blog/reels-hooks/).

Copy and use:

```
Role: you are a media buyer running lead-form ads in Uzbekistan.
Context: business — [niche, city]. Customer — [who, age, problem].
Three most common objections: [1], [2], [3].
Our one specific advantage: [fact, numbers optional].
Task: write 12 hooks (first 8 words) for a video ad.
4 answer an objection, 4 are questions, 4 show a result.
Rules: spoken language, no "best" or "unique".
Format: numbered list, with the hook type next to each.
```

Then pick 4 of the 12 and attach them as different openings to the same video. Why variety matters: [Meta Andromeda: why creative diversity now decides results](/en/blog/meta-andromeda-creative-diversity/). How to compare variants fairly: [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/).

For copy there is a separate method: [Ad copy with AI: variants, quality checks and a test plan](/en/blog/ai-ad-copy/). If prompts are still hard, start with [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/).

## Analysing an ad report with AI

Report analysis is where AI saves the most time: it reads a 30–50 row table in a minute and answers which creative ate the budget without delivering leads. But give it not only Ads Manager numbers but also CRM results, otherwise it will call a cheap but useless lead "good".

Prompt:

```
Below is a 7-day Meta report (creative, spend, leads, CPL, CTR, hook rate).
The last columns come from the CRM: who we spoke to, how many qualified.
Task: 1) what share of spend went to the two weakest creatives;
2) a separate ranking by CPL and by cost per qualified lead;
3) do not tell me to stop anything — give 3 hypotheses and which
numbers we need to test them.
Do not invent data that is not in the table; if data is thin, say so.
```

**Illustrative example.** Lead-form campaign, 7 days, 3 500 000 soums in total:

| Creative | Spend (soums) | Leads | CPL (soums) | Qualified leads (CRM) | Cost per qualified lead (soums) |
|---|---|---|---|---|---|
| A | 1 000 000 | 100 | 10 000 | 12 | 83 333 |
| B | 1 000 000 | 80 | 12 500 | 14 | 71 429 |
| C | 800 000 | 40 | 20 000 | 4 | 200 000 |
| D | 700 000 | 20 | 35 000 | 1 | 700 000 |
| Total | 3 500 000 | 240 | 14 583 | 31 | 112 903 |

AI will correctly notice that C and D took 43% of the budget (1 500 000 / 3 500 000) and gave only 25% of the leads (60 / 240). The second conclusion appeared only after the CRM column was added: on CPL, B is more expensive than A, on cost per qualified lead it is cheaper. If reading the report by hand takes 3 hours, an AI draft takes 40 minutes plus 30–40 minutes of checking, about 1 hour 15 minutes. Full method: [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/).

## From Level Marketing's experience: AI, creatives and numbers

Level Marketing is a marketing agency in Tashkent: 3 years in business, more than 200 projects and over $700 000 of ad budgets managed in Meta accounts. Three practical conclusions for media buyers come from that.

First: in video analysis, your own numbers decide, not AI. We transcribed about 3 000 of our own ad videos and compared hook rate, hold rate and lead cost; our rules on hooks and video length come from there. AI sped up the work, but the conclusion was confirmed by the real lead cost in the table.

Second: lead cost varies strongly by niche, so don't ask AI "what is a good CPL". Averages across our ad accounts (lead-form ads, ad numbers, not sales):

| Niche | Average CPL |
|---|---|
| Clinics and medicine | $0.49 |
| Education | $1.59 |
| B2B and production | $1.89 |
| Real estate and construction | $2.02 |
| Furniture and interior | $4.39 |

In most niches a Tashkent-only audience costs more than the whole country (for example courses $1.58 vs $0.55); medicine is the exception. When you hand a report to AI, include this background.

Third: fast lead handling. Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call; we reply to a lead within 30 minutes. Our advice: count qualified leads from the CRM, not from the ad account. A real-estate example: [Global Avenue case: 100 apartments sold in 6 months](/en/blog/case-global-avenue/).

We will review your ads for free: [send a request](/en/request/).

## Audience hypotheses: what AI can suggest

AI will not find the audience itself, Meta does that. AI gives hypotheses of "who and with which message", and you attach one creative and a fixed test period to each. First read [Advantage+ audience: when broad targeting works and when not](/en/blog/advantage-plus-audience/): with broad audiences the creative, not the interest, decides.

```
Business: [niche, city]. Current customers: [3–5 real descriptions, no names].
Price: [range].
Task: write 6 audience hypotheses. For each:
who (situation, not age), what problem brings them, which hook,
which number we check and when we stop.
```

Instead of "age 25–34, interest: ..." you get situations like "a family that just bought an apartment and is counting a renovation budget", and that is already a creative idea.

## Meta's own AI (Advantage+) vs external assistants

These are different tools. Advantage+ works inside the ad system: it distributes budget, audience and placements itself. An external assistant such as ChatGPT, Claude or Gemini works outside the account and gives drafts of copy, ideas and analysis. According to Meta's documentation, a leads campaign counts as Advantage+ when three levers are on: budget, audience and placements ([Meta for Developers](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns)).

| Question | Advantage+ | External AI assistant |
|---|---|---|
| What it does | Manages budget and delivery automatically | Gives drafts of ideas, copy, analysis |
| Access to the account | Yes, it works inside | No, you pass a table or text |
| What it needs from you | Creatives, offer, lead-quality signal | Clear context and checking |
| Risk | Low-quality leads, less control | Invented facts, leaks of confidential data |

They are not rivals, they complement each other. More: [Advantage+ leads campaigns: what's automated, what you control](/en/blog/advantage-plus-leads-campaigns/) and [Advantage+ creative: when Meta's AI edits your ads](/en/blog/advantage-plus-creative-ai-edits/). If automatic creative edits are on, check that they suit your brand.

## What not to give to AI

Red lines for a media buyer:

- **Customer databases and phone numbers.** Don't upload lead lists, full names or call recordings to an ordinary chat. Rules: [AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/).
- **Account access and bank cards.** Passwords, tokens, card numbers: never.
- **The decision to raise a budget or switch an ad off.** Even if AI says "switch it off", check the conditions from [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/): is there enough delivery and time.
- **Result promises.** AI will happily write "we deliver 50 leads a day", but you cannot confirm it.
- **Automatic actions.** If you need rules after the report, limit them yourself: [Automated rules in Ads Manager: 5 safe rules to start with](/en/blog/ads-manager-automated-rules/).

## A 2-week start plan

| Day | Task | Result |
|---|---|---|
| 1–2 | Context sheet for one client (niche, objections, advantage) | Reusable start of a prompt |
| 3–4 | 12 hooks, pick 4 | 4 creatives for a new test |
| 5–7 | Read the weekly report with AI (with a CRM column) | A one-page summary |
| 8–10 | 6 audience hypotheses, test 2 | Test plan and stop condition |
| 11–12 | Draft of the weekly client message | A checked template |
| 13–14 | Compare time spent and results | Which steps stay, which go |

After two weeks you will see that the time saved comes from reports and hooks, and mistakes come from conclusions without numbers.

## Questions and answers

### Will AI replace the media buyer?

No. AI gives drafts of copy and conclusions, but it does not know the business goal, the budget or what a qualified lead is. Meta automates a lot, so the media buyer's role shifts from manual setup towards creatives, offer and CRM link-up. On the role itself: [What does a media buyer do: tasks, week and pay](/en/blog/what-does-a-media-buyer-do/).

### Which AI is best for a media buyer?

There is no single best: choose per task. A chat assistant (ChatGPT, Claude or Gemini) is enough for copy and analysis, an image generator for pictures. Plans and prices change often, so check official pages; you can start with [How to use ChatGPT for business: a starter guide for owners](/en/blog/how-to-use-chatgpt-for-business/).

### Can Meta reject ad copy written by AI?

Yes: Meta cares about the content, not the author. Phrases about health, finance and personal attributes can be rejected. How to read the reason: [Meta ad rejected: how to read the reason and get approved](/en/blog/meta-ad-rejected/).

### Is it safe to give AI a customer database?

Not to an ordinary free chat. Remove names and phone numbers and pass only a general table, or use a business plan and internal rules: [A company AI policy: a one-page template and rules](/en/blog/company-ai-policy/).

## Conclusion

AI frees a media buyer's hands: hooks, report drafts and hypotheses arrive faster. But money, audience and the stop decision you judge by the numbers, including qualified leads from the CRM. If you want a fresh look at your reports and creative system, send a request for Level Marketing's [free audit](/en/request/).

## More on this topic

- [What does a media buyer do: tasks, week and pay](/en/blog/what-does-a-media-buyer-do/)
- [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/)
- [Advantage+ leads campaigns: what's automated, what you control](/en/blog/advantage-plus-leads-campaigns/)
