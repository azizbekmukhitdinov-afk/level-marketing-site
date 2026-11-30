---
title: Google Ads Quality Score: what 1–10 means for your CPC
description: What Quality Score is in Google Ads: the 1–10 scale, three components, its link to cost per click, what the dash means, an illustrative example and what really improves it.
date: 2026-11-30
slug: google-ads-quality-score
type: article
tags: Google Ads, Quality Score, search ads, CPC
key: google-ads-sifat-balli
rubric: target
---

**Quality Score** is a rating from 1 to 10 that Google Ads gives each keyword. It shows how relevant your ad and landing page are to someone searching for that keyword, compared with other advertisers. The higher the score, the better your ad and page match the search. But one thing matters most: it is a diagnostic tool, not the auction formula.

## How Quality Score is built

Key facts from Google's [Quality Score help page](https://support.google.com/google-ads/answer/6167118):

- The score is given **at keyword level**, on a 1–10 scale.
- It has three components, each rated Above average, Average or Below average.
- The comparison is with advertisers whose ads showed for the exact same search over the last 90 days.
- Quality Score **is not an input in the ad auction**. Google calls it a diagnostic tool showing how your ads affect user experience.
- A dash ("—") in the column means there aren't enough searches that exactly match the keyword to calculate a score.

| Component | What it rates | Typical cause when low |
|---|---|---|
| Expected CTR | How likely people are to click when the ad shows | Generic copy, no offer, nothing different from competitors |
| Ad relevance | How closely the ad matches the search | Keywords on different topics in one ad group |
| Landing page experience | How relevant and useful the page is after the click | Sending traffic to the home page, slow loading, poor mobile view |

The components and Google's advice on improving them are on [a separate page](https://support.google.com/google-ads/answer/6167130).

## Quality Score and cost per click

Although Quality Score doesn't enter the auction directly, it **summarises quality signals that the auction does use**. On its [Ad Rank page](https://support.google.com/google-ads/answer/1722122), Google lists ad and landing page quality among the Ad Rank factors and says this quality is summarised in your Quality Score. The same page says higher-quality ads often lead to lower costs per click.

In practice:

- with good quality you can pay less for the same position;
- with poor quality, even a higher bid may not beat competitors, and sometimes the ad doesn't show at all — this appears as "lost IS (rank)" in the report. We explain it in the article on [impression share](/en/blog/google-ads-impression-share/).

Google doesn't publish an exact CPC formula, so don't trust claims like "+1 Quality Score point = −X% CPC". Besides quality, [CPC](/en/blog/what-is-cpc/) depends on competition, the context of the search and your bid strategy.

## Illustrative example: kitchen furniture

Illustrative example. A furniture workshop in Tashkent advertises on the keyword "custom kitchen furniture". The report shows:

| | Before | After |
|---|---|---|
| Quality Score | 4 | 7 |
| Expected CTR | Below average | Average |
| Ad relevance | Average | Above average |
| Landing page experience | Below average | Average |
| Average CPC | $0.60 | $0.45 |
| Site conversion rate | 3% | 6% |
| Cost per lead (CPC ÷ conversion rate) | $20 | $7.50 |

What changed:

1. Kitchen keywords were moved into their own ad group, separate from "wardrobes" and "bedrooms".
2. The headline got a concrete offer: "Custom kitchens — free measuring visit".
3. Ads were sent not to the home page but to a dedicated kitchen page with work examples, a price range and a form; the page was made faster on phones.

Notice that most of the drop in cost per lead came from conversion rate, not CPC. Work that raises Quality Score usually improves sales at the same time — that is its real value. The numbers are illustrative; results differ for every business.

## Quality Score and neighbouring terms

Quality Score is often confused with other metrics. The difference:

| Term | Level | What it shows | How it is used |
|---|---|---|---|
| Quality Score | Keyword | Fit between ad, keyword and landing page, 1–10 | Diagnostic: what to fix |
| Ad Rank | Every auction | Whether the ad shows and in what position | Inside Google; you don't see it |
| CTR | Ad, keyword | Actual share of clicks | The real result, not an expectation |
| Conversion rate | Campaign, keyword | Clicks turning into leads | Closest to the business result |
| Meta relevance rankings | Ad | Relative quality for the audience | The similar diagnostic in Meta |

## A note for the Uzbekistan market

Here the same service is searched for in Russian, in Uzbek Latin script and in Uzbek Cyrillic. If all three are mixed in one ad group, the ad text fits only part of the searches and ad relevance drops. The practical fix is separate ad groups per language, each with an ad in the language of the search. We describe how people search in [the article on Latin and Cyrillic searches](/en/blog/uzbek-search-latin-cyrillic/). The same logic applies to landing pages: sending a Russian-language search to an Uzbek-language page usually lowers conversion.

## How to check it in practice

1. In Google Ads, open the **Keywords** table.
2. **Columns → Modify columns → Quality Score**: add Quality Score, Exp. CTR, Ad relevance and Landing page exp.
3. Sort keywords by cost. Look at the 10–20 keywords that spend the most — fixing tiny keywords achieves almost nothing.
4. For each low-scoring keyword, note which component is Below average: that tells you what to do.
5. Save the data monthly in Google Sheets: after changes, ratings don't update instantly but as new data accumulates.

## Decision rules: how to fix each component

| Low component | What to do |
|---|---|
| Expected CTR | Sharper offer, put your difference (warranty, lead time, price "from") in the headline, a clear call to action |
| Ad relevance | Split keywords into small themed ad groups, reflect the search phrase in the copy |
| Landing page experience | A dedicated page per intent, the ad's promise visible at once, mobile version and speed — see [a landing page that converts](/en/blog/landing-page-that-converts/) |
| All Average, score 5–6 | Usually enough; time is better spent on conversion and lead quality |
| Dash shown | Too little volume; look for keywords with demand in Keyword Planner or consider Google's advice on broader match types |

The main rule: **fix high-spend, low-score keywords first**. If a keyword scoring 3 spends $5 a month, don't spend time on it.

## Common mistakes

- **Making Quality Score a KPI.** Google itself calls it a diagnostic. A keyword scoring 10 with no sales isn't better than one scoring 6 with steady sales.
- **Deleting keywords for the score.** Removing a low-scoring keyword that brings cheap sales hurts the business.
- **Writing clickbait.** Expected CTR may rise, but if the landing page doesn't deliver on the promise, conversion and lead quality fall.
- **Sending everything to the home page.** A home page rarely answers a specific search.
- **Averaging scores across a campaign.** The score belongs to a keyword; a simple average is distorted by small keywords. If you need one number, use an impression-weighted average.

## Questions and answers

### What is a good Quality Score?

Google gives no official norm. In practice, 7 and above on your main-spend keywords is a good sign, 5–6 is often enough, and 1–4 is a signal to check which component is weak. But the final word always belongs to cost per lead and sales.

### How quickly does Quality Score update?

Ratings are compared against auctions over the last 90 days and change as new data comes in. Don't expect results a day or two after editing an ad or page.

### Does match type change the score?

According to Google, match type doesn't change how the score is calculated. Broader match types only help the keyword enter more auctions and gather data for a score.

### Is there a Quality Score in Meta ads?

Meta has no Quality Score, but it has a similar idea: [Meta ad relevance diagnostics](/en/blog/meta-ad-relevance-diagnostics/), with quality, engagement rate and conversion rate rankings.

## Conclusion

Quality Score is a 1–10 diagnostic of how well a keyword, ad and landing page fit together. It doesn't enter the auction directly, but it reflects the quality that works there: good quality usually means cheaper clicks and a higher conversion rate. Fix the weak components on your highest-spend keywords, not the number itself. In a free audit, Level Marketing will review the keywords, ads and landing pages in your Google Ads account and show where money is being wasted.

## More on this topic

- [Google Ads impression share: how to read lost IS](/en/blog/google-ads-impression-share/)
- [Keyword research: building a keyword list for Google Ads and SEO](/en/blog/keyword-research/)
- [What is search advertising: search and display ads explained](/en/blog/what-is-search-advertising/)
