---
title: Crawl budget: when it matters and how to stop wasting it
description: Crawl budget is the set of URLs Google can and wants to crawl on your site. When it matters, how filters and duplicates waste it, and how to check it in Search Console.
date: 2026-11-30
slug: crawl-budget
type: article
tags: crawl budget, SEO, Google Search Console, indexing, online store
key: kraul-byudjet
rubric: target
---

Crawl budget is the set of URLs on your site that Google can and wants to crawl within a given time. Put simply: how much "time and effort" Googlebot gives your site and which pages it spends it on. This article covers when crawl budget really matters, why it is usually a non-issue for small sites, how filters and duplicates in online stores eat it up, and how to check it in Search Console.

## How crawl budget works

According to Google's official guide, crawl budget has two parts ([Google Search Central: crawl budget](https://developers.google.com/crawling/docs/crawl-budget)):

| Part | What it means | What it depends on |
|---|---|---|
| Crawl capacity limit | How many requests Googlebot can send without overloading your server | Server speed and stability; errors push the limit down |
| Crawl demand | How much Google "wants" to crawl your site | Site size, update frequency, page quality and popularity |

So the budget is capped from two sides: the load your server can handle and Google's interest. A slow server that often returns 5xx errors gets crawled less. A site whose pages repeat each other attracts less interest.

One key point: crawling does not guarantee indexing. Google may read a page and still leave it out of the index. That difference is covered in detail in [Website indexing: why a page is not in Google](/en/blog/website-indexing/).

## Who should care, and who should not

Google's guide says openly who it is written for: large sites of roughly 1 million+ unique pages that change about once a week; medium sites of 10,000+ pages with content that changes daily; and sites where many URLs sit in the "Discovered – currently not indexed" status in Search Console. Google adds that these are not exact thresholds.

The practical takeaway for a business in Uzbekistan:

| Site type | Typical size | Will crawl budget be a problem |
|---|---|---|
| Service site (clinic, training centre, agency) | 10–100 pages | Almost never |
| Landing page | 1–5 pages | No |
| Blog or media site | 200–5,000 pages | Rarely, if there are technical errors |
| Online store with filters | Few products, but tens of thousands of URLs | Yes, if filters are uncontrolled |
| Marketplace or classifieds site | Hundreds of thousands of URLs | Yes, ongoing work |

**Decision rule:** if your site has a few hundred pages and new pages get indexed within a week or two, forget about crawl budget. Spend your effort on content quality and the basics from [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/). If you have tens of times more URLs than real pages, budget is leaking.

## What eats the budget

The problem is almost never "too many pages" but "too many useless URLs". The main sources:

- **Filter and sort parameters.** Combinations like `?color=black&size=42&sort=price`. Five filters with six values each means thousands of possible variants in theory, each a separate URL.
- **Duplicates.** http and https, www and non-www, trailing slash or not, links with UTM tags. How to consolidate them is covered in [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/).
- **Soft 404s.** A product is sold out, the page says "not found", but the server returns a 200 code. Google keeps crawling such pages again and again.
- **Long redirect chains.** A → B → C → D: every hop is a separate request.
- **Infinite spaces.** Calendars, endless pagination, session IDs inside URLs.
- **A slow server.** When response time grows, Google reduces its crawl rate on its own.

Google's official recommendations point the same way: consolidate duplicates, block URLs you don't need crawled with robots.txt, fix soft 404s, return 404 or 410 for removed pages, keep sitemaps up to date and avoid long redirect chains.

## Noindex vs robots.txt: a common mix-up

Many site owners put `noindex` on useless filter pages and think they have saved crawl budget. Google's guide says the opposite: Google still requests a noindex page and only then drops it, so the crawl time is already spent. For URLs that should not be crawled, use `Disallow` in robots.txt.

| Tool | Stops crawling | Removes from index | When to use |
|---|---|---|---|
| robots.txt Disallow | Yes | Not guaranteed | Infinite filters, sorting, internal search results |
| meta noindex | No | Yes | Page stays open but should not appear in search |
| rel=canonical | May reduce it over time | Consolidates signals on the main URL | Duplicates and variants |
| 301 redirect | Old URL fades gradually | Yes, passes to the new URL | Page has moved |
| 404 / 410 | Drops over time | Yes | Page removed for good |

One more caveat: Google advises against using robots.txt to "temporarily free up" budget for other pages. Budget is reallocated only when a site is already hitting its crawl capacity limit.

Google has a separate guide for filtered pages ([faceted navigation](https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation)). Its key ideas: block filter URLs you don't need indexed with robots.txt, or implement filters with URL fragments (`#`); always keep the filter order the same; return a 404 for filter combinations with no results. Canonical helps too, but according to the guide it is the less effective route.

## Illustrative example: an online store with 900 products

A shoe store website in Tashkent (illustrative example). The data:

| Metric | Value |
|---|---|
| Products | 900 |
| Categories | 30 |
| Useful pages in total (products + categories + blog) | ~1,000 |
| Filters in each category | size, colour, brand, price, sort |
| URLs known to Google (per Search Console) | ~38,000 |
| Crawl requests per day | ~2,500 |
| Share of parameter URLs | ~75% |

The maths: of 2,500 daily requests, about 1,875 go to filter and sort pages, leaving ~625 for useful pages. When a new collection goes live, Google gets to it in turn, and new products show up in search weeks late.

What was done (illustrative example):

1. Sorting (`?sort=`) and combinations of two or more filters were blocked in robots.txt.
2. Single-filter pages with real demand (for example "men's sneakers size 42") kept a clean URL and their own text, because they are useful for keywords.
3. Sold-out products: a 301 to a similar product or a genuine 404 instead of a soft 404.
4. Internal links were pointed only at clean (canonical) URLs.
5. The sitemap was trimmed to the ~1,000 useful pages.

Expected result: within one or two months the share of parameter URLs falls and more requests go to products and categories. Exact numbers differ for every site, so track the change month by month in Crawl stats.

## How to check it in Search Console

Google's main tool is the **Crawl stats** report. In Search Console it opens via **Settings** (the gear icon) → **Crawl stats**, and it is available only for root-level properties: a Domain property or a URL-prefix property like `https://site.uz/` ([Google help: Crawl Stats](https://support.google.com/webmasters/answer/9679690)).

What to look at in the report:

| Metric | What to look at | Warning sign |
|---|---|---|
| Total crawl requests | Overall trend | A sharp drop, or a spike driven by useless URLs |
| Average response time | Server speed | Steady growth |
| Host status | robots.txt, DNS, server connectivity | Anything other than green |
| By response | Share of 200, 301, 404, 5xx | Growing 5xx and redirects |
| By purpose | Discovery (new) vs Refresh (recrawl) | Too little discovery means new pages are not being found |
| By Googlebot type | Smartphone, Desktop and others | Unexpected share of other bots |

Also watch the **Page indexing** report to see whether the number of "Discovered – currently not indexed" URLs is growing. General work with the tool is covered in [Google Search Console guide for business owners](/en/blog/google-search-console-guide/).

In Yandex, similar data lives under **Indexing → Crawl statistics**: which pages the robot crawled and with what response codes ([Yandex Webmaster help](https://yandex.com/support/webmaster/en/service/site-indexing)). For parameter duplicates, Yandex supports the `Clean-param` directive in robots.txt, which tells the robot to ignore unneeded parameters ([Yandex: Clean-param](https://yandex.ru/support/webmaster/en/robot-workings/clean-param)).

If you have access to server logs, they are the most accurate source: you see directly which bot came to which URL and how often. A simple method: load one week of logs into Google Sheets and group URLs into "with parameters / without parameters".

## Common mistakes and myths

- **"To increase crawl budget, you need to write to Google."** There is no such button. You influence it through server speed, site quality and popularity.
- **"More pages means more traffic."** Auto-generated filter pages bring waste, not traffic.
- **Blocking everything in robots.txt.** If you block CSS and JS files, Google cannot render the page properly.
- **Treating noindex as a budget tool.** As shown above, a noindex page still gets crawled.
- **Blaming crawl budget on a small site.** If a 50-page site is not indexed, the cause is almost always something else: duplicates, quality, a technical block or a lack of links.

## Questions and answers

### How can I increase crawl budget?

There is no direct setting. The practical route: speed up the server and remove 5xx errors, block useless URLs, give useful pages internal links and improve site quality. Then Google spends the same "budget" more usefully.

### Does a 100-page service site need this?

Usually not. For such a site it matters more that each page is unique, with a proper title, fast loading and a place in the sitemap. If pages still don't get indexed, look for the cause in the indexing report.

### Crawl requests dropped sharply in Crawl stats. Is that a penalty?

Not necessarily. First check host status and server response time: if the server slowed down or returns errors, Google cuts crawling on its own. Also check whether robots.txt was changed recently.

### Do ad UTM tags eat crawl budget?

If UTM-tagged links spread across the site itself or in public places, Google may discover them as separate URLs. Use UTM tags only in ads and external links, and set canonical tags correctly. More on tags in [UTM tags: how to know where every customer came from](/en/blog/utm-tags/).

## Conclusion

Crawl budget is a concern for large sites and online stores with filters. On a small service site, focus on quality and indexing instead of optimising it. If your store has many times more URLs than pages, it is time to tidy up the filters, consolidate duplicates and check Crawl stats every month. If you want to know where your site stands, book a free audit with Level Marketing: our specialists will review the technical state and traffic sources and tell you where to start.

## More on this topic

- [Website indexing: why a page is not in Google](/en/blog/website-indexing/)
- [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/)
- [Online store marketing: sales from Instagram, Telegram and ads](/en/blog/marketing-an-online-store/)
