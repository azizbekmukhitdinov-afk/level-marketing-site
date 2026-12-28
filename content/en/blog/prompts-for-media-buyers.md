---
title: Prompts for media buyers: 25 ready templates and checks
description: Prompts for media buyers: hooks, ad copy by funnel stage, audience hypotheses, report reading and client messages. 25 templates, each with a human check.
date: 2026-12-11
slug: prompts-for-media-buyers
type: article
tags: prompts for media buyers, AI for media buyers, ad copy prompts, ad report analysis, audience hypotheses
key: targetolog-uchun-promptlar
rubric: target
---

Prompts for media buyers are ready-made instructions for a chat assistant that take over the routine around paid ads: hook variants, ad copy for each funnel stage, audience hypotheses, report reading and client messages. Below are 25 templates, each with the check the media buyer still does: AI gives drafts and questions, while budget and stop decisions stay with you.

## How to build a media buyer prompt

The general rules (role, context, task, format) are in [how to write prompts](/en/blog/how-to-write-prompts/). Three additions for media buying.

1. **You supply the business facts.** Product, price, who buys and why go into the prompt. Otherwise AI returns the same «high quality and convenient» text everyone gets.
2. **AI does not do the arithmetic.** Calculate CPL, conversion and ROAS in a spreadsheet, then give AI the finished numbers and ask for interpretation. Why: [AI hallucinations](/en/blog/ai-hallucinations/).
3. **Keep client data out.** Phone numbers, names and account logins are not needed; totals and campaign names are enough. More: [AI and data privacy](/en/blog/ai-data-privacy/).

Replace anything in `[brackets]` with your own details. A wider guide: [AI for media buyers](/en/blog/ai-for-media-buyers/).

## Prompts for hooks and creatives

- **1. Hook variants.** «You are a media buyer writing Instagram ads. Product: [product]. Audience: [who, age, city]. Main pain: [problem]. Write 10 hooks of at most 8 words, using 5 techniques: question, number, contradiction, familiar situation, surprising fact.» *Check:* delete hooks that promise more than the product delivers.
- **2. Rewrite a weak hook.** «This hook is weak: [hook]. Keep the meaning and give 6 stronger versions, with one sentence on why each should work.» *Check:* the meaning is intact.
- **3. Objection list.** «What do [niche] customers fear before buying? Write 12 objections and a way to answer each one in an ad.» *Check:* compare with questions real customers ask.
- **4. Video script.** «A 15-second ad script: 0–3 s hook, 3–10 s problem and solution, 10–15 s offer and button. Product: [product]. Offer: [offer].» *Check:* compare the hook with the list in [Reels hooks](/en/blog/reels-hooks/).
- **5. Banner text.** «For a banner: headline (6 words), subline (10 words) and button text, 4 versions.» *Check:* the words fit the layout.
- **6. Test plan.** «Build a test table: 3 hooks × 2 offers = 6 combinations: name, what changes, expected result, stop condition.» *Check:* the budget covers every combination.

## Ad copy by funnel stage

- **7. Cold audience.** «A 60-word ad for someone who does not know the product: problem, solution, one proof point, button. Product: [product].» *Check:* the proof is real, with no unverifiable «No. 1».
- **8. Warm audience.** «3 reminders for a person who opened the page but left no request; each answers a different objection.» *Check:* read it as a customer, is it pushy?
- **9. Lead form text.** «A headline, description and 3 questions for a lead form. Goal: [goal]. The form itself should filter out poor leads.» *Check:* question logic, see [lead form questions](/en/blog/lead-form-questions/).
- **10. Retargeting.** «A 3-message sequence for someone who added to cart and did not buy: reminder, objection answer, limited offer.» *Check:* dates and prices are real.
- **11. Copy variants.** «From the main text, write 5 versions: short, long, with a question, with a number, with a story: [text].» *Check:* offer and price are identical in all. More: [ad copy with AI](/en/blog/ai-ad-copy/).

## Audience hypotheses

- **12. Segments.** «Describe 5 buyer segments for [product]: who, why they buy, where they are found, which message fits.» *Check:* these are hypotheses, not facts; test them in Meta.
- **13. Interests and behaviours.** «Which interests and behaviours could be tested in Meta audience settings for these segments? List them in test order.» *Check:* names must match what is actually available in your account.
- **14. Lookalike source.** «Which columns of a customer base make the best lookalike source? Columns: [names].» *Check:* check privacy before uploading any base.
- **15. Geography.** «A test plan: city-only audience against the whole country. Budget, duration, evaluation criterion.» *Check:* judge by qualified leads in the CRM, not by cost per lead.

## Reading a report

Copy numbers from the spreadsheet, without client names or phones.

- **16. Anomalies.** «The table has columns [columns]. Find campaigns that differ sharply from the rest and give 2 possible reasons for each: [table].» *Check:* the reasons are guesses; you verify them in the account.
- **17. Decision options.** «For each ad set give 3 options: pause, keep, raise the budget. State the criteria.» *Check:* the decision is yours.
- **18. Explain to the owner.** «Explain this report to a business owner in 5 sentences, no jargon.» *Check:* no number that is not in the report. What a report should include: [advertising report](/en/blog/what-an-ad-report-should-include/).
- **19. Account vs CRM gap.** «The account shows 120 leads, the CRM 96. List the causes of the gap and the order to check them.» *Check:* compare with [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/).
- **20. Next week.** «Results: [short table]. Suggest 3 tests and 1 stop decision for next week.» *Check:* the tests fit the budget.

## Messages to the client

- **21. Weekly summary.** «A 6-sentence weekly summary for a client on Telegram: what we did, result, next step. Numbers: [numbers]. Tone: warm, precise.» *Check:* match the numbers with the table.
- **22. Bad result.** «Leads fell this week: [numbers]. Write to the client without blaming anyone: cause and plan.» *Check:* state the cause as a hypothesis if unconfirmed.
- **23. Budget increase.** «A message proposing a budget increase because results are good. Argument: [numbers].» *Check:* promise nothing, say it is a hypothesis.
- **24. Client question.** «The client asked: ‘[question]’. Draft a short, polite reply.» *Check:* your position on price and terms must come from you.
- **25. Brief questions.** «15 questions for a new client before ads start: product, price, margin, past ads, CRM, salespeople.» *Check:* add them to your own brief.

## Worked example: reading a report (illustrative example)

The numbers are invented, not research. Two ad sets ran for a week:

| Ad set | Spend | Leads | CPL | Qualified in CRM | Cost per qualified lead |
|---|---|---|---|---|---|
| A | $120 | 48 | $2.50 | 14 | $8.57 |
| B | $80 | 40 | $2.00 | 6 | $13.33 |

By CPL, B wins. By qualified lead, A is almost 1.5 times cheaper. So add a CRM column to the report prompt and ask: «compare by cost per qualified lead, not CPL». The logic is in [the cheap leads trap](/en/blog/cheap-leads-trap/).

## From Level Marketing's experience: where the numbers behind a prompt come from

Level Marketing is a marketing agency in Tashkent, three years old, with more than 200 projects and over $700,000 of ad budgets managed in Meta. Average numbers from those accounts (lead-form ads, not sales) give a prompt the right context.

Across our ad accounts the average lead cost depends heavily on the niche:

| Niche | Average CPL |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| B2B and production | $1.89 |
| Furniture and interiors | $4.39 |

Two practical rules follow. First, do not ask AI «what is a good CPL?»: give it your own niche average and ask it to judge the deviation. Second, in most niches a Tashkent-only audience costs more than the whole country (courses $1.58 against $0.55), while medicine is the exception. That is where the geography test in prompt 15 comes from.

We studied about 3,000 of our own ad videos, transcribing them and comparing hook rate, hold rate and lead cost; our rules on hooks and video length come from that. A prompt supplies hook variants, and the numbers decide which one works. Our own CRM has an AI assistant that checks sales call quality and reminds the team about leads with no call, so we judge a lead by what happens to it in the CRM, not by CPL. We reply to a lead within 30 minutes.

Want us to look at your ad report with you? [Request a free audit](/en/request/).

## Task → tool → what a human checks

| Task | Tool type | A human checks |
|---|---|---|
| Hook and copy variants | chat assistant | the promise is true, platform rules |
| Audience ideas | chat assistant | availability in the account, test result |
| Report reading | chat + spreadsheet | numbers match the source |
| Banner image | image generator | the product looks like the real one |
| Client message | chat assistant | tone, promises, numbers |

## What not to give AI

- Customers' phone numbers, names and payment details.
- The decision to change a budget or stop an ad.
- Claims about the product (guarantees, results, medical promises) without checking.
- Invented cases and statistics «for persuasion».

A general list: [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/).

## A 2-week start plan

1. **Days 1–3.** Write one «context block» for your niche: product, price, audience, objections. Paste it into every prompt.
2. **Days 4–7.** With prompts 1–6, build 3 hooks and 2 offers for one ad and write the test table.
3. **Days 8–10.** Read the weekly report with prompts 16–17; write the decision yourself and note where it differs from AI's.
4. **Days 11–14.** Write the client message with prompt 21 and compare the outcome. Save the prompts that worked in one document.

## Questions and answers

### Which media buyer prompts are the most useful?

Report reading (16–19): it saves time, and the decision stays yours anyway. Hook prompts help too, but they only supply variants to test.

### Can I write the prompts in Uzbek?

Yes, there is an Uzbek version of this article. Read the result yourself, and if needed add «in plain spoken language».

### Can AI get access to my ad account?

Do not give login details to a chat. Copy the numbers into a table and hand over that.

### Will AI predict which hook works?

No. It gives variants and helps to shortlist ideas; an ad test shows which one works.

## Conclusion

For a media buyer a prompt is an accelerator, not a decision. Write a context block, take numbers from a table, measure quality in the CRM. If you want our specialists to look at your ads, ask Level Marketing for a free audit.

## More on this topic

- [AI for media buyers: hooks, report analysis, hypotheses](/en/blog/ai-for-media-buyers/)
- [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/)
- [What does a media buyer do: tasks, week and pay](/en/blog/what-does-a-media-buyer-do/)
