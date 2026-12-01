---
title: CRM lead statuses: definitions, entry and exit rules
description: A working set of CRM lead statuses: new, no answer, qualified, junk, lost. The definition of each, entry and exit rules, mandatory loss reasons and how they feed reports.
date: 2026-12-01
slug: crm-lead-statuses
type: article
tags: CRM, leads, sales team, reporting
key: crm-lid-statuslari
rubric: sotuv
---

Plenty of companies have a CRM, but every sales rep reads its statuses differently. One marks a lead who didn't pick up as "Junk", another reserves "Junk" for spam. At the end of the month the report says "40% of leads are junk", and nobody can tell whether that is a marketing problem or a sales problem. This article sets out a working set of lead statuses, the exact definition of each, its entry and exit rule, and how statuses flow into marketing reports.

## Why one shared set of statuses matters

A lead status is not the rep's mood. It is a **verifiable fact** about the lead. If a status is not tied to a fact, the CRM becomes a nice-looking spreadsheet that nobody can make decisions from.

A good status set answers three questions:

- Did we actually make contact with the lead?
- Does the lead fit what we sell (is it qualified)?
- If there was no sale, where is the cause: the ads, the product or the sales team?

People rarely think about this when choosing a CRM, so it helps to read [what a CRM is and which one suits a small business](/en/blog/crm-for-small-business/) first and then set up statuses using the rules below. Note that lead statuses and deal stages are different things. Lead statuses answer "should we work with this person at all?"; deal stages move a qualified customer to payment. The second is covered in [CRM deal pipeline design](/en/blog/crm-deal-pipeline-design/).

## The status set: definition, entry and exit

This set works for most service and retail businesses. You can rename the statuses, but keep their meaning.

| Status | Definition | Entry rule | Exit rule |
|---|---|---|---|
| New | Lead arrived, nobody has contacted it yet | Automatic: form, bot, call | After the first contact attempt |
| No answer | Contact attempted, no two-way conversation yet | No reply to a call or message | Lead replies or attempt limit runs out |
| Contacted | A live call or chat took place | The lead responded | Qualified, junk, lost or later |
| Qualified | Meets the need, ability and timing criteria | Criteria checked with questions | A deal is opened |
| Later | A fit, but not buying now | Lead named a specific time (e.g. in 2 months) | Follow-up on the agreed date |
| Junk | Not a target lead at all | Spam, wrong number, job seeker, other city | Final, never reopened |
| Lost | Target lead who declined or went silent | Reason is mandatory | Final, only a manager can reopen |

### "Junk" vs "Lost"

This is the pair people confuse most. A simple rule: **a junk lead is a marketing problem; a lost lead is a sales or product problem.**

- Someone asked about a job opening, the number is wrong, or they wrote from Samarkand while you only serve Tashkent: that is junk. The ad reached the wrong people or the form misled them.
- Someone needed your service, heard the price and said "too expensive": that is lost. The ad brought the right person; the sale didn't happen.

When a rep marks a price-driven loss as "Junk", they shift their own loss onto marketing. That is why "Junk" also needs a mandatory reason.

### When "No answer" ends

"No answer" must not last forever. Write down the number of attempts and the time limit in advance, for example 5 calls and 2 messages over 3 days. When the limit runs out, the lead moves to "Lost" with the reason "could not reach". How to plan those attempts is covered in [sales follow-up cadence](/en/blog/sales-follow-up-cadence/), and why leads don't pick up in [leads don't answer the phone](/en/blog/leads-dont-answer-the-phone/).

## Mandatory loss reasons

"Lost" without a reason tells you nothing. Configure the CRM so a lead cannot be closed without choosing one. Keep the list short (7–10 items), or everyone will pick "Other".

| Reason | Status | Signal for |
|---|---|---|
| Spam or wrong number | Junk | Marketing: form, audience |
| Job seeker, partnership offer | Junk | Marketing: ad copy |
| Region you don't serve | Junk | Marketing: geo targeting |
| Wanted a different service | Junk | Marketing: clarity of the offer |
| Could not reach (limit reached) | Lost | Sales: speed, call timing |
| Price didn't fit | Lost | Sales and product: value, packages |
| Chose a competitor | Lost | Sales: explaining the difference |
| Not needed now, no date | Lost | Sales: reactivation list |
| Product or terms didn't fit | Lost | Product: range, terms |

Repeat enquiries are a separate case: don't mark them as junk, merge them. We covered that in [duplicate leads in your CRM](/en/blog/duplicate-leads-in-crm/).

## Who changes a status

Where rules are not written down, statuses change "by themselves". Assign the roles:

- **The system (automation):** creates the lead as "New", assigns a rep, and alerts when the response deadline passes. It never moves leads backwards.
- **The rep:** sets "No answer", "Contacted", "Qualified", "Later", "Junk" and "Lost", always with a reason and a comment.
- **The head of sales:** reopens closed leads and once a week spot-checks 10–20 junk and lost leads against call recordings.
- **The marketer:** reads statuses but never changes them. Otherwise there is a conflict of interest.

A useful extra rule: every lead marked "Junk" must have a call recording or a chat screenshot attached. Within the first month the junk share becomes honest.

## How statuses feed marketing reports

When statuses are kept properly, the marketer sees numbers that matter far more than cost per lead (CPL):

| Metric | Formula | What it shows |
|---|---|---|
| Contact rate | Contacted / all leads | Number quality and sales speed |
| Junk share | Junk / all leads | Ad and form quality |
| Qualification rate | Qualified / contacted | Fit between audience and offer |
| Cost per qualified lead | Ad spend / qualified leads | The channel's real cost |

Split these by campaign and source. For that, leads must enter the CRM with UTM tags or the campaign name; otherwise you have statuses but no idea which ad they belong to. If the numbers don't line up, run the check in [Ads Manager leads don't match your CRM](/en/blog/ad-leads-vs-crm-mismatch/).

The next step is sending statuses back to the ad platform. Meta's Conversion Leads optimisation takes stage data from your CRM and trains the algorithm on qualified leads rather than on anyone who fills in a form. [According to Meta's documentation](https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration), you need at least 200 leads a month, data uploads at least once a day, the optimised stage must happen within 28 days of the lead, and its conversion rate should sit between 1% and 40%. In other words, if "Qualified" is set loosely and inconsistently, the tool won't work. More in [Meta offline conversions](/en/blog/meta-offline-conversions/).

## Worked example

Illustrative example. A training centre gets 400 leads a month from two campaigns with a total budget of 12 million soums.

| Metric | Campaign A | Campaign B |
|---|---|---|
| Spend | 6m soums | 6m soums |
| Leads | 250 | 150 |
| CPL | 24,000 soums | 40,000 soums |
| Junk | 75 (30%) | 15 (10%) |
| No answer, limit reached | 50 | 20 |
| Qualified | 60 | 70 |
| Cost per qualified lead | 100,000 soums | ≈ 85,700 soums |

On CPL alone, campaign A looks twice as good. Statuses tell a different story: a qualified lead from campaign B is cheaper. Open the reasons behind A's 75 junk leads and 40 of them turn out to be "wanted a different service", so the ad copy explained the course format badly. That is a concrete task for the marketer, not a vague complaint that "leads are bad".

Without statuses the company would have moved budget to campaign A and ended the month with lots of enquiries and few sales.

## Common mistakes

- **15–20 statuses.** Reps hesitate every time and make mistakes. Six to eight are enough.
- **A vague status like "In progress".** It records no fact, and leads sit in it for months.
- **Closing without a reason.** If the reason field is optional, it is useless.
- **Unchecked "Junk".** If reps are judged on conversion from qualified leads, they are tempted to hide losses as junk. That is why spot checks are needed.
- **Not measuring time in status.** A lead that sat in "New" for 3 hours is a different lead. [Lead response time](/en/blog/lead-response-time/) directly affects sales, so track time to exit "New" separately.

## Questions and answers

### How many statuses should there be?

Six to eight for leads. If you need more, you are probably mixing lead statuses with deal stages. Once a lead is qualified, convert it into a deal and track the next steps in the deal pipeline.

### What do we do with leads in "Later"?

Give each one a task with a specific follow-up date. Without a date it is the same as "Lost: not needed now". Once a month review how many leads sit in "Later" and how many of them turned into sales.

### Can automation change statuses on its own?

Only for fact-based transitions: for example, the lead replies in the bot and moves to "Contacted". Judgements such as qualification and loss reason should be made by a person.

### Should we re-tag old leads?

Re-tagging the last 2–3 months is worth it, because it gives you a baseline. Close older ones as "Lost: historical" and move them to a separate list for reactivation.

## Conclusion

Lead statuses are the shared language of sales and marketing. Give each status a precise definition and an entry and exit rule, make the loss reason mandatory, keep junk and lost apart, and judge campaigns by cost per qualified lead rather than CPL. If your ads bring plenty of leads but you can't tell which campaign is working, Level Marketing's free audit will go through your ad account and CRM numbers together.

## More on this topic

- [CRM deal pipeline design: stages for 3 business models](/en/blog/crm-deal-pipeline-design/)
- [Sales rep conversion: who turns leads into sales](/en/blog/sales-rep-conversion/)
- [Making marketing and sales one team: 7 practical rules](/en/blog/marketing-and-sales-alignment/)
