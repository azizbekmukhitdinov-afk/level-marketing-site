---
title: Domain authority myths: what DA, DR and Yandex SQI really mean
description: What DA, DR and Yandex's site quality index are, why none of them is a Google ranking, which myths cost money and which metrics really show your SEO results.
date: 2026-11-30
slug: domain-authority-myths
type: article
tags: seo, domain authority, yandex sqi, seo metrics
key: domen-reytingi-afsonalari
rubric: target
---

A domain rating is a score that squeezes a website's "strength" into a single number. SEO tools calculate it (for example Moz's Domain Authority or Ahrefs' Domain Rating), and so does Yandex with its site quality index (IKS in Russian, often shortened to SQI in English). The numbers are handy, but many business owners confuse them with Google rankings and pay to "boost DA". This guide explains what each score actually measures, which myths are expensive and which metrics really show SEO results.

## What "ratings" exist

| Metric | Who calculates it | What it is based on | Does Google use it |
|---|---|---|---|
| Domain Authority (DA) | Moz | The link profile the tool has found, 1–100 scale | No, it is the tool's own estimate |
| Domain Rating (DR) | Ahrefs | External links in the tool's index, 0–100 scale | No, it is the tool's own estimate |
| Other tools' scores | Various SEO platforms | Each has its own formula | No |
| Site quality index (IKS/SQI) | Yandex | Audience size, user satisfaction, data from Yandex services | Unrelated to Google |
| Google | — | No public "domain score" | — |

The key difference: DA and DR are **estimates** by outside companies, based on links their own crawlers collected. They cannot see Google's internal data. Ahrefs itself stresses that DR is purely link-based, measured on a logarithmic 0–100 scale, and that Google ranks pages, not websites ([Ahrefs: Domain Rating](https://ahrefs.com/blog/domain-rating/)). A logarithmic scale means moving from 20 to 30 is far easier than moving from 60 to 70. That is also why the same site can get very different numbers in different tools.

## What Google actually looks at

In its guide to ranking systems, Google lists many systems: analysis of links between pages (including PageRank), how relevant content is to the query, helpful content, page experience and more ([Google: guide to ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide)). Note that links are only one signal on that list, and they work at page level, not as "one score for the whole domain".

The practical conclusion: if your "air conditioner installation in Chilanzar" page sits below a competitor, the cause is usually not DA but the page text, its match with the query, reviews and technical condition. The overall logic of SEO is in [what is SEO](/en/blog/what-is-seo/).

## A closer look at Yandex's site quality index

Yandex describes the index as a measure of how useful and convenient a site is for users. It takes into account audience size, user satisfaction and data from Yandex services, and a new site gets a score roughly a month after it appears in search ([Yandex Webmaster: site quality index](https://yandex.ru/support/webmaster/ru/site-quality-index)).

Key points:

- The index reflects results. When more people come and leave satisfied, it grows. It does not work the other way round.
- If Yandex detects attempts to inflate the index artificially, it reserves the right to change the calculation or reset the score.
- A drop in the index is a reason to check your site, not to panic.

## Seven myths that cost money

- **Myth 1: "High DA means high Google rankings."** Rankings for a query depend on the page. A niche specialist's site with a modest DA often outranks a large portal.
- **Myth 2: "We will raise your DA to 40 in three months."** The score can be inflated with purchased links, but that breaks Google's link spam rules and brings no customers.
- **Myth 3: "The competitor's DR is higher, so we cannot win."** For local queries, page quality, your map listing and reviews often matter more.
- **Myth 4: "Raise the Yandex index and we will rank higher in Yandex."** The index is a consequence of audience and satisfaction. Traffic and customer satisfaction have to grow first.
- **Myth 5: "Buy an old domain with high DA and rank fast."** If the domain's history and topic do not match your business, search engines may ignore the old signals.
- **Myth 6: "DA dropped, so something is wrong with the site."** More often the tool has updated its formula or index. Check your traffic in Search Console.
- **Myth 7: "Only links from high-DA sites are worth having."** A link from a small but relevant, live site is more useful if it brings customers.

## What to track instead

| Metric | Where | Why it matters | Decision rule |
|---|---|---|---|
| Clicks from non-brand queries | Google Search Console | New customers search for the service, not your name | No growth in 3 months: review pages and keywords |
| Impressions and average position | Search Console, Yandex Webmaster | Which queries the page appears for | Many impressions, few clicks: improve title and description |
| Indexed pages | Search Console, Yandex Webmaster | A page that is not visible gets no traffic | An important page not indexed is task number one |
| Leads from organic search | GA4, Yandex Metrica, CRM | The main result of SEO | Leads not growing: traffic quality is poor |
| Relevant linking sites | Search Console → Links | Real links | Judge topic and traffic, not the count |
| Yandex index trend | Yandex Webmaster | Audience trend | A sharp drop: look for the cause |

To count organic leads you need goals set up; we cover this step by step in [how to set up Yandex Metrica](/en/blog/how-to-set-up-yandex-metrica/) and [Google Analytics 4 basics](/en/blog/google-analytics-4-basics/). Separating organic traffic from other sources is covered in [types of website traffic](/en/blog/types-of-website-traffic/).

## A worked example

Illustrative example: two plumbing services in Tashkent. Company A paid 6 million soums for a "DR boost" package; company B spent the same money on service pages.

| Metric (after 6 months) | Company A | Company B |
|---|---|---|
| Domain Rating | 38 | 11 |
| Service pages on the site | 4 | 25 (one per service and district) |
| Non-brand clicks per month | 150 | 1,100 |
| Organic leads per month (3% conversion) | 4–5 | 33 |
| Cost per lead (spend ÷ 6 months ÷ leads) | ~220,000 soums | ~30,000 soums |

The arithmetic (illustrative example): 6 million soums ÷ 6 months = 1 million a month. For A, 1 million ÷ 4.5 leads ≈ 222,000 soums; for B, 1 million ÷ 33 leads ≈ 30,000 soums. A's score is three times higher, but customers go to B, because B answers every service-and-district query with its own useful page. Deciding which queries need a page happens at the [keyword research](/en/blog/keyword-research/) stage.

## When a rating is useful

Third-party scores are not worthless. Use them for the right jobs:

- **A quick check of a partner or media site.** If the score is very low and there is no traffic, look more closely before investing in PR through that site.
- **Comparing competitors.** What matters is not the competitor's score but which sites link to them; that is a source of ideas.
- **Tracking your own trend.** Year-on-year change within one tool works as an internal benchmark.

The rule: never make a score your goal or KPI. In a contract with an SEO contractor, the KPIs should be non-brand organic clicks and leads.

## How to check it in practice

1. In Search Console, open the Performance report and filter out queries that contain your brand name.
2. Compare the last 3 months with the previous 3: clicks, impressions, average position.
3. In Yandex Webmaster, look at the site quality index chart and the search queries report.
4. Record the number of organic leads in GA4 or Metrica.
5. Put the figures in a monthly Google Sheets table and add DA/DR only as a note.

## Questions and answers

### Does Google have no "Domain Authority" at all?

Google does not publish a public domain score. DA and DR are the tools' own metrics. Google uses links and other signals internally, but you cannot see them as one public number.

### If my Yandex index is low, will Yandex ads cost more?

There is no official information about such a rule. Prices in Yandex Direct depend on the auction and ad quality. For specific questions, check Yandex's help centre.

### My SEO contractor's report only shows DA growth. What should I do?

Ask for non-brand clicks, the number of indexed pages and organic leads. If those are not growing, DA growth is not a business result.

### My new site's Yandex index is zero. Is that bad?

No. A new site needs time to receive a score after it appears in search. Focus first on getting pages indexed and traffic coming in.

## Conclusion

DA, DR and the Yandex index are thermometers, not medicine. They show a trend, but money spent on "boosting" them brings no customers. Track non-brand organic clicks, indexed pages and leads from organic search, because those are the business results. If you want to see in numbers where your site stands in SEO, book a free audit with Level Marketing.

## More on this topic

- [Backlinks explained: what counts and how to earn them safely](/en/blog/backlinks-explained/)
- [Internal linking: how to connect the pages of your website](/en/blog/internal-linking/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
