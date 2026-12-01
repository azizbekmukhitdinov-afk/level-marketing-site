---
title: Attribution in Uzbekistan: Telegram, phone calls and cash
description: Customers see an ad on Instagram, write on Telegram and pay in cash. How to link sales to channels anyway: signals, the source question, promo codes and a merge rule.
date: 2026-12-01
slug: attribution-in-uzbekistan
type: article
tags: attribution, analytics, Telegram, CRM, promo codes
key: ozbekistonda-atributsiya
rubric: target
---

Textbook attribution is built on the chain "click → website form → online payment". In Uzbekistan a typical buyer sees an ad on Instagram, opens the profile, writes on Telegram, then calls, and finally pays in cash at the store. Half of that chain is invisible to any ad account. This article sets out a practical system for linking sales to channels in local conditions: which signals to collect, how to combine them and what to do with the part that stays unknown.

## Why standard attribution breaks here

Ad platforms count only the actions they can see: clicks, forms, website events. [Attribution models](/en/blog/attribution-models/) such as last click, first click or data-driven all work inside that visible part. The problem is not the model, it is missing data. The table below shows the usual links of the local chain and what gets lost at each.

| Link | What happens | Visible in the ad account? | What is lost |
|---|---|---|---|
| Instagram ad or Reels | A person sees it and opens the profile | Partly (views, profile visits) | Who wrote to you afterwards |
| Message on Telegram | Via the profile link or search | No | Which ad it came from |
| Phone call | Number taken from the profile or 2GIS | No | The source is not recorded at all |
| Recommendation from a friend | "My friend told me" | No | Which purchase started the referral |
| Cash or card terminal payment | In the store or office | No | The sale is not linked to the lead |

As a result, the ad account shows one number, the CRM another and the cash register a third. The technical reasons behind these gaps are covered in [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/). Here the question is different: how do you rebuild the broken chain accurately enough to make decisions?

## Six signals: what to collect and how reliable each is

No single tool solves this. Instead you collect several cheap signals and combine them in a fixed order. Split them into two types: "hard" signals, recorded technically, and "soft" signals, taken from what the customer or the manager says.

| Signal | Type | What it catches | Weak spot |
|---|---|---|---|
| UTM-tagged link + website form | Hard | Source of the click that reached the site | Lost when the person moves to Telegram or a call |
| Telegram bot link with a start parameter | Hard | Which post or ad brought the person into the bot | Only for people who write through the bot |
| Separate phone number per channel | Hard | Which channel the call came from | Mixed up when the number is passed to a friend |
| Channel-specific promo code | Hard | The source at the moment of payment | Codes leak and spread online |
| "How did you hear about us?" question | Soft | The source the customer remembers | Memory picks the last or most vivid contact |
| Manager's note in the CRM | Soft | Context of the conversation | Managers often choose the default option |

A few technical details. UTM parameters (utm_source, utm_medium, utm_campaign and others) and their values are case-sensitive: Google Analytics help notes that `google` and `Google` show up as two different sources ([Google Analytics help](https://support.google.com/analytics/answer/10917952)). A Telegram bot link can carry a start parameter made of Latin letters, digits, underscores and hyphens, up to 64 characters ([Telegram documentation](https://core.telegram.org/bots/features#deep-linking)). So you can create a separate link such as `t.me/your_bot?start=ig_reels_december` for each ad or channel post and record where every person entered the bot from. The method is described in detail in [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/).

Promo codes are the strongest bridge for cash payments, because they work at the till too. How to assign them to channels and protect them from leaking is covered in [Promo codes in marketing: boosting sales and measuring channels](/en/blog/promo-codes-marketing/).

## Asking "how did you hear about us?" properly

This is the cheapest signal, but often the worst collected. The manager either skips the question or clicks the first option in the list. Four rules make it work.

- **Timing.** Ask at the start of the first conversation, after the name and the need. Ask after the sale, and the customer remembers only the last contact.
- **Open question, closed record.** Do not read options to the customer; let them answer in their own words. The manager then picks from a fixed CRM list: Instagram ad, Instagram profile, Google search, Telegram channel, 2GIS, recommendation, street advertising, other.
- **A follow-up question.** After "Instagram": "Did you see an ad, or did you find our page yourself?" After "recommendation": "Who recommended us?" — which you also need for a [word-of-mouth](/en/blog/word-of-mouth-marketing/) programme.
- **No empty answers.** The field is mandatory, with "don't know" as a separate option. The share of "don't know" is itself a metric to watch.

## Combining signals: a priority rule

One lead can carry several signals, and they can contradict each other. For example, a customer entered the Telegram bot through a link in a Google ad but answered "I saw you on Instagram". Which one do you trust? We recommend this order:

1. If there is a hard signal, it is the primary source (promo code, start parameter, separate number, UTM).
2. If there is no hard signal, use the customer's clarified answer.
3. If there is neither, the lead stays "unknown"; do not record the manager's guess.
4. If a soft signal contradicts a hard one, keep both: the hard one as primary and the other in an "assisting source" field. This shows how channels help each other.

Once a month, unknown leads are distributed in proportion to the leads with a known source. There is one condition: if the unknown share is above 25%, fix the collection process first. Otherwise you are distributing guesses, not data.

## A worked example

Illustrative example. A furniture showroom in Tashkent spent 20 million soums on ads in a month: 12 million on Instagram ads, 5 million on Google search and 3 million on posts in Telegram channels. It made 120 sales that month, most paid in the showroom in cash or by card.

CRM data: 45 sales have a hard signal (promo code, bot start parameter or separate number), 55 have only the customer's answer, and 20 have nothing (an unknown share of 17%, below the threshold).

| Channel | Hard signal | Customer answer | Total known | Share of unknown | Final sales | Spend | Cost per sale |
|---|---|---|---|---|---|---|---|
| Instagram ads | 22 | 30 | 52 | 10 | 62 | 12 mln | ~194k soums |
| Google search | 10 | 8 | 18 | 4 | 22 | 5 mln | ~227k soums |
| Telegram channels | 13 | 7 | 20 | 4 | 24 | 3 mln | 125k soums |
| Recommendation | 0 | 10 | 10 | 2 | 12 | 0 | — |
| **Total** | **45** | **55** | **100** | **20** | **120** | **20 mln** | **~167k soums** |

The 20 unknown sales were distributed by each channel's share of the 100 known sales: Instagram had 52%, so 10.4 ≈ 10 sales, and so on.

What does the table show? Relying only on customer answers, Google would seem to have brought just 8 sales, at more than 600,000 soums each. The hard signals show that some people who came through Google say "I saw you on Instagram": they had seen the brand before but arrived through search. Telegram channels gave the cheapest sales, but the 3 million soum budget is small, and there is no guarantee that doubling it would double the result. The decision for next month: raise Telegram step by step to 5 million and watch how the cost per sale changes.

## Three typical mistakes

- **Treating the ad account number as the truth.** Platforms count within their own attribution window, and two channels can both claim the same sale. Ad account data is one signal among several.
- **Using "Instagram" for everything.** Most customers will have seen the brand on Instagram, so this answer hides the contribution of search, 2GIS and recommendations. Without a follow-up question this channel always looks bigger than it is.
- **Not linking sales to leads.** A cash payment is recorded at the till, the lead lives in the CRM. If they are not linked by phone number or deal number, you know where leads come from but not which source brings money. Sending CRM sales back to the ad system is covered in [Meta offline conversions: sending CRM sales back to your ads](/en/blog/meta-offline-conversions/).

## Questions and answers

### Does a small business need all of this?

With fewer than 50 leads a month, two things are enough: a mandatory "how did you hear about us" field and a separate Telegram link or promo code for each channel. Add the other signals as lead volume grows.

### How far can you trust the customer's answer?

For direction, yes; for precise accounting, with care. Customers usually remember the most vivid or the last contact. That is why the answer is checked against hard signals and contradictions are stored separately: they show which channels work together.

### What cost should be assigned to the recommendation channel?

There is no direct ad spend, but it is not free either: service quality and referral bonuses are its cost. The key is to track the share of recommendations month by month. If it falls, check the service before you check the ads.

### Does this method show the real effect of advertising?

No. It shows who came from which channel. Whether the sale would have happened without the ad can only be answered by a test, described in [Incrementality and lift tests: would the sale happen anyway?](/en/blog/incrementality-lift-test/)

## Conclusion

Attribution in Uzbekistan is not one tool but the disciplined collection of several cheap signals: UTM tags, Telegram start parameters, separate numbers, promo codes and a properly asked question. Combine them with a clear priority rule, keep the unknown share below 25% and link every sale to a lead. Then budget decisions rest on numbers, not guesses. If you do not know which channels your sales come from, book a free audit with Level Marketing and we will look together at what can be recovered from your current data.

## More on this topic

- [Marketing data quality: a 20-minute monthly audit](/en/blog/marketing-data-quality/)
- [How to measure offline advertising: QR codes, promo codes, CRM](/en/blog/measure-offline-advertising/)
- [Telegram CRM integration: what to send, how, and how fast](/en/blog/telegram-crm-integration/)
