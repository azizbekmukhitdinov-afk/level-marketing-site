---
title: Meta ad relevance diagnostics: reading the 3 rankings
description: Meta's quality, engagement rate and conversion rate rankings: where to find them in Ads Manager, how to read combinations, an illustrative example and what to do.
date: 2026-11-30
slug: meta-ad-relevance-diagnostics
type: article
tags: Meta Ads, Ads Manager, ad diagnostics, ad creatives
key: meta-relevantlik-diagnostikasi
rubric: target
---

**Meta ad relevance diagnostics** are three rankings in Ads Manager that show how each ad's quality, engagement and conversion compare with other ads competing for the same audience. They help you find the cause when results are poor: is the problem the creative, the website or the audience? They are not a grade of how well an ad performs, but a hint at the question "why is it underperforming?"

## What the three rankings measure

According to Meta's [help page on the diagnostics](https://www.facebook.com/business/help/403110480493160):

| Ranking | What it compares | Compared with |
|---|---|---|
| Quality ranking | The ad's perceived quality | Ads competing for the same audience |
| Engagement rate ranking | The ad's expected engagement rate | Ads competing for the same audience |
| Conversion rate ranking | The ad's expected conversion rate | Ads with the same optimisation goal competing for the same audience |

Key rules from the same source:

- The diagnostics assess the ad's **past** performance in the auction over the date range you select.
- They aren't available for ads with **fewer than 500 impressions**.
- They **aren't inputs into the ad auction**. They reflect results; they don't cause them.

The [quality ranking page](https://www.facebook.com/business/help/303639570334185) explains the values: "Average" represents the 35th to 55th percentile, and "Below average" comes in three levels — bottom 35%, 20% or 10% of ads. For example, "Below average (bottom 20% of ads)" means at least 80% of ads competing for the same audience were perceived as higher quality. Quality ranking isn't available for dynamic creative and is only available for the last 35 days.

## What quality is made of

Meta measures quality through people's feedback (hiding ads) and through low-quality attributes in the ad. Its [page on ad quality best practices](https://www.facebook.com/business/help/1767120243598011) names three main attributes:

- **Withholding information** — forcing a click to understand the full context ("Want to know the price? Click").
- **Sensationalised language** — exaggerated headlines and an unexpected experience after landing on the site.
- **Engagement bait** — pushing people to like, comment and share in an inauthentic way.

The same page lists signals such as hiding the ad, hiding it due to repetition, landing page bounce rate and dwell time. So quality depends not only on the image but on what people see after the click.

Meta states that more relevant ads cost less and see more results. But the rankings themselves don't set the price; they only show how relevant the ad was.

## Reading the combinations

On its [page on how to use the diagnostics](https://www.facebook.com/business/help/436113280262012), Meta recommends reading the three rankings together. Here is a short summary of that approach:

| Quality | Engagement | Conversion | Likely cause | What to do |
|---|---|---|---|---|
| Average or above | Average or above | Average or above | All good | Optimise for your objective |
| Average or above | Average or above | Below average | Not producing conversions | Call to action, landing page or form; a higher-intent audience |
| Average or above | Below average | Average or above | Not spurring interest | A more engaging creative or another audience |
| Below average | Average or above | Average or above | Perceived as low quality | Better creative quality, remove low-quality attributes |
| Average or above | Below average | Below average | Neither interest nor conversions | Both the creative and the post-click experience |
| Below average | Below average | Average or above | Low quality and uninteresting | Rework the creative, change the audience |
| Below average | Average or above | Below average | Clickbait or controversial | Show the product honestly and clearly |
| Below average | Below average | Below average | Room to improve everywhere | Test audience, creative, goal and landing page |

Meta adds two useful points: moving a ranking from below average to average has more impact than moving it from average to above average; and you should seek not the ideal creative or the ideal audience but **the right fit between them**.

## Illustrative example: English courses

Illustrative example. A language centre in Tashkent runs three ads with a lead form; the allowable cost per lead is $4.

| Ad | Quality | Engagement | Conversion | Cost per lead |
|---|---|---|---|---|
| A: "IELTS 7.0 in 4 months, groups of 8" | Average | Above average | Below average (35%) | $6.20 |
| B: "90% of students make this mistake! Click" | Below average (20%) | Above average | Below average (20%) | $9.50 |
| C: a 30-second clip of a teacher's lesson | Average | Average | Average | $3.10 |

Reading:

- **C** meets the goal — no need to chase rankings; shift more budget to it.
- **A** creates interest but doesn't produce leads. The problem isn't the creative but the form and offer: say, seven questions in the form and no price at all. A logical step is cutting the form to three questions and offering a free trial lesson.
- **B** is the "clickbait" case from the table: people click, but the ad and what follows don't match. Replacing it is easier than fixing it.

If the ads haven't reached 500 impressions, this table stays empty — common on small budgets.

## Rankings and neighbouring metrics

| Metric | Type | What it tells you |
|---|---|---|
| Quality ranking | Relative, within the audience | How people perceive the ad |
| Engagement rate ranking | Relative, expected | Whether the ad sparks interest |
| Conversion rate ranking | Relative, within one goal | Whether viewers take the target action |
| CTR | Absolute, actual | What percentage really clicked |
| Cost per lead | Absolute, actual | What a result actually cost |

The rankings are relative: they show how your ad looks next to others. In a highly competitive audience, even a good ad may be rated "average".

A tip from local practice: run the Uzbek and Russian versions of one offer as separate ads. They are often received differently and the rankings will show it, while a single ad with mixed text fits neither audience fully.

## How to check it in practice

1. In Ads Manager, open the **Ads** tab.
2. The rankings are default columns in the Performance preset. In a custom preset, add them via **Columns → Customize columns**: Quality ranking, Engagement rate ranking and Conversion rate ranking.
3. Next to them, put cost per lead, CTR, frequency and the number of qualified leads from your CRM. A ranking isn't a result; the result is a sale in the CRM.
4. Use a date range of at least 7 days and compare only ads with 500+ impressions.
5. Keep a weekly Google Sheets log: a drop from average to below average is often a sign of [creative fatigue](/en/blog/creative-fatigue/), especially if [frequency](/en/blog/ad-frequency/) is rising.

## Decision rules

- **The ad meets its goal** (cost per lead is fine) — leave it alone even with low rankings. Meta itself says high-performing ads sometimes have below-average rankings and that's OK.
- **Poor results, only conversion is low** — check the landing page, form and offer first; make sure [Meta Pixel and Conversions API](/en/blog/meta-pixel-and-conversions-api/) send the right event.
- **Poor results, engagement is low** — change the hook (first 2–3 seconds), visuals and copy; compare variants with an [A/B test](/en/blog/ab-testing-ad-creatives/).
- **Low quality** — remove clickbait, exaggeration and hidden prices; the landing page should be fast and match the promise.
- **Everything low** — don't rescue the ad; make a new creative for a new hypothesis.

## Common mistakes

- **Making rankings a KPI.** Meta says plainly that high rankings shouldn't be your primary goal and don't guarantee more results.
- **Comparing conversion rate ranking across goals.** It's relative only to ads with the same optimisation goal.
- **Drawing conclusions before 500 impressions.** No ranking doesn't mean "bad" — just too little data.
- **Deciding on one ranking.** Meta advises reading all three: high engagement can also be a sign of clickbait.
- **Confusing it with Google Quality Score.** The logic is similar, the structure isn't: Google gives a 1–10 score per keyword, Meta gives three relative rankings per ad. For comparison, read about [Google Ads Quality Score](/en/blog/google-ads-quality-score/).

## Questions and answers

### Why do the ranking columns show a dash?

Most often the ad has fewer than 500 impressions. Quality ranking is also not shown for dynamic creative.

### If a ranking is low, will Meta show the ad less?

The rankings themselves aren't auction inputs. But the relevance they reflect — people's reactions and low-quality attributes — does affect delivery. So it's worth fixing the cause of a low ranking rather than chasing the number.

### What period are the rankings calculated for?

The ad's past auction performance over the date range you select. Quality ranking is only available for the last 35 days.

### Do small budgets need these diagnostics?

Once an ad passes 500 impressions, yes — they point to the cause quickly. But on a small budget, the main measures are still [cost per lead](/en/blog/cost-per-lead-cpl-how-to-lower/) and sales in your CRM.

## Conclusion

Meta ad relevance diagnostics are three relative rankings — quality, engagement and conversion — that point to the cause when an ad underperforms. Read them together, judge only after 500+ impressions, and never change an ad that meets its goal just to improve a ranking. In a free audit, Level Marketing will review the creatives, audiences and post-click experience in your ad account and show where your cost per lead is leaking.

## More on this topic

- [Creative fatigue: when ads burn out and how to replace them](/en/blog/creative-fatigue/)
- [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/)
- [Meta Andromeda: why creative diversity now decides results](/en/blog/meta-andromeda-creative-diversity/)
