---
title: Website indexing: why a page is not in Google
description: What indexing is, crawled vs indexed pages, why pages don't get indexed, how to check with URL Inspection and Yandex Webmaster, and realistic timelines.
date: 2026-11-30
slug: website-indexing
type: article
tags: indexing, SEO, Google Search Console, Yandex Webmaster
key: sayt-indeksatsiyasi
rubric: target
---

Website indexing is the process in which a search engine finds a page, reads it and adds it to its database (the index). A page that is not in the index does not appear in search at all: not in first place, not on page ten. This article explains the difference between "crawled" and "indexed", the main reasons pages stay out of the index, how to check in Google and Yandex, and what timelines are realistic.

## The path a page takes to search

To show up in results, a page goes through several stages. It can get stuck at any of them:

| Stage | What happens | Where it gets stuck |
|---|---|---|
| 1. Discovery | The robot learns about the URL from a link or a sitemap | No link points to the page |
| 2. Crawling | The robot downloads the page | Blocked in robots.txt, server returns an error |
| 3. Rendering | Text, links and JavaScript are processed | Content loads only via script, and late |
| 4. Indexing | The page is added to the database, or not | noindex, duplicate, low quality |
| 5. Ranking | A position for a specific query | Competition, poor match to the topic |

Most people worry about stage five (rankings), but the problem often sits in stages one to four. The overall logic of SEO is covered in [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/).

## Crawled vs indexed: what's the difference

This is the most common confusion. Crawling means the robot has read the page. Indexing means Google decided the page is worth showing in search. Google says plainly: don't expect every URL on your site to be indexed, and it does not guarantee that all pages make it into the index ([Google help: Page indexing](https://support.google.com/webmasters/answer/7440203)).

Common statuses in the **Page indexing** report in Search Console:

| Status | What it means | What to do |
|---|---|---|
| Crawled – currently not indexed | Google read it but did not add it to the index | If the page matters, strengthen content and links |
| Discovered – currently not indexed | URL is known but not crawled yet | Often site load or queueing; check internal links |
| Duplicate without user-selected canonical | A duplicate with no canonical set; Google picked another URL | Set a canonical to the main URL |
| Duplicate, Google chose different canonical than user | Google did not accept your canonical | Check whether the pages really are the same |
| Alternate page with proper canonical tag | A variant page with a correct canonical | Nothing, this is normal |
| Excluded by 'noindex' tag | The page has a noindex | Check whether it was set on purpose |
| Blocked by robots.txt | Crawling is disallowed | If the page is needed, fix robots.txt |

According to Google, "Crawled – currently not indexed" is common and not always a problem. But if a service, pricing or main category page sits in that status, it is a serious signal. Handling duplicates is covered in [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/).

## Why a page isn't indexed: a checklist

The causes are ordered from technical to content-related. Check them one by one:

| Cause | How to spot it | Fix |
|---|---|---|
| noindex meta tag or X-Robots-Tag | URL Inspection, page source | Remove it (in site builders, the "hide from search" checkbox) |
| Blocked in robots.txt | URL Inspection: "Blocked by robots.txt" | Fix the Disallow rule |
| Server error (5xx) or soft 404 | URL Inspection, Crawl stats | Hosting, the page's status code |
| Canonical points to another page | URL Inspection: "User-declared canonical" | Self-canonical, or point to the right page |
| Duplicate content | Several pages are nearly identical | Merge them or make the text unique |
| Thin content | Two or three sentences, template text | Add genuinely useful information |
| Orphan page | No link to it anywhere on the site | Link from the menu, a category or articles |
| New site | Launched a few days ago | Submit a sitemap and wait |
| Content loads late via JavaScript | URL Inspection → "Test live URL" → screenshot | Serve the main text in HTML |

**Decision rule:** if a page is not indexed, first rule out technical blocks (noindex, robots.txt, status code, canonical). That takes ten minutes. If everything is technically clean, the question is content and links. Choosing the right topic and queries for a page is covered in [Keyword research: building a keyword list for Google Ads and SEO](/en/blog/keyword-research/).

## How to check in Google: URL Inspection

For a specific page, the main tool is **URL Inspection** in Search Console. Enter the page address in the bar at the top and you get an answer: whether the page is on Google, when it was last crawled, which canonical Google chose, and how the mobile version looked.

A practical sequence:

1. Enter the URL and read the status: "URL is on Google" or "URL is not on Google".
2. In the "Page indexing" section, look at the reason.
3. Use "Test live URL" to check the current state. If you fixed something, look at this rather than the old data.
4. If everything is fine, click "Request indexing".

According to Google's guide, requesting a recrawl of the same URL multiple times does not speed it up, there is a quota for individual URLs, and crawling can take anywhere from a few days to a few weeks. If you have many pages, submit a sitemap instead ([Google: ask Google to recrawl](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)).

Connecting Search Console and its other reports is covered in [Google Search Console guide for business owners](/en/blog/google-search-console-guide/).

The `site:site.uz` operator gives a quick estimate, not an exact count. Take your numbers from Search Console and Yandex Webmaster.

## How to check in Yandex

Yandex Webmaster has several indexing tools:

| Tool | Where | What it shows |
|---|---|---|
| Searchable pages | Indexing → Searchable pages | Pages in search and excluded pages, with the reason |
| Check URL status | Indexing section | Whether the page is in search and the response code at the last crawl |
| Reindex pages | Indexing → Reindex pages | Sends a page to the robot for an out-of-turn crawl |
| Important page monitoring | Indexing section | Notifies you when the status of chosen pages changes |

According to Yandex help, URL check results can lag: even if a page gets into search quickly, the data in Webmaster usually updates within a few days ([Yandex: check URL](https://yandex.ru/support/webmaster/en/service/check-url)). Reindex pages has a daily limit that resets every day, and a "request processed" status does not mean the page has been indexed ([Yandex: Reindex pages](https://yandex.com/support/webmaster/en/robot-workings/site-reindex)).

Part of your audience, especially people searching in Russian, may use Yandex, so connect both panels for a bilingual site. To track traffic on the site, see [How to set up Yandex Metrica: counter, goals and Webvisor](/en/blog/how-to-set-up-yandex-metrica/).

## Illustrative example: a 40-page clinic website

A dental clinic website in Tashkent, in Uzbek and Russian (illustrative example). Data from Search Console and Yandex Webmaster:

| Metric | Value |
|---|---|
| Pages on the site | 40 (20 uz + 20 ru) |
| In Google's index | 24 |
| "Crawled – currently not indexed" | 9 |
| "Excluded by 'noindex' tag" | 5 |
| "Duplicate without user-selected canonical" | 2 |

Diagnosis (illustrative example):

- **5 pages with noindex**: the site builder's "hide page from search" checkbox was ticked during testing and never unticked. Fix: untick it and request indexing via URL Inspection.
- **9 crawled but not indexed**: service pages such as "Implants", "Braces", "Whitening". Each has three sentences and no prices. Fix: 400–600 words of unique text per service (who it suits, steps, timing, price range, the doctor), a Q&A block and internal links.
- **2 duplicates**: the same page also opened with `?utm_source=...`. Fix: a self-referencing canonical.

Expected result: technical fixes show within one or two weeks; the content-dependent part takes from several weeks to a month or two. Having 38–40 of 40 pages indexed is a good result. 100% is not required: a "Thank you" page, for example, should not be in the index.

## Timelines: how long is normal

There is no officially guaranteed timeline. As a guide:

| Situation | Guide | When to worry |
|---|---|---|
| New page on an existing site, with internal links | A few days to one or two weeks | Still missing after 3–4 weeks |
| A brand-new domain | Several weeks | Only a handful of pages after 1–2 months |
| Fixed noindex or robots.txt | A few days to a few weeks | Page recrawled but status unchanged |
| "Not indexed" page with strengthened content | Several weeks | No change after 1–2 months |

The table is a guide based on Google's stated "few days to a few weeks" range, not a guarantee.

## Common mistakes and myths

- **Clicking "Request indexing" every day.** It doesn't speed anything up and only uses your quota.
- **Trying to get every page indexed.** Cart, "Thank you" and internal search result pages don't belong in the index.
- **Leaving a test domain open.** A developer's `test.site.uz` version gets indexed and duplicates the main site.
- **Checking only Google.** For a Russian-speaking audience, the state in Yandex is a separate story.
- **Confusing indexing with rankings.** Being indexed is only the start. Traffic types and how to measure them: [Types of website traffic: organic, paid, direct and AI referrals](/en/blog/types-of-website-traffic/).

## Questions and answers

### What is the fastest way to know whether a page is indexed?

URL Inspection in Search Console is the most accurate. For Yandex, use the URL status check in Webmaster. The `site:` operator only gives an approximate result.

### How do I get a new page indexed faster?

Link to it from busy parts of the site (home page, menu, category), add it to the sitemap and request indexing once. For Yandex, use Reindex pages. Then wait.

### Is "Crawled – currently not indexed" a penalty?

No. It means Google read the page but has not added it to the index for now. If the page matters, make it more useful: unique text, specific answers, prices, internal links.

### Do sites built on a site builder get indexed worse?

The builder itself is not the cause. But builder sites often have noindex checkboxes, duplicate URLs and empty template pages. Check those and the result won't differ from other sites. Choosing a platform: [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/).

## Conclusion

Indexing is the front door of SEO: a page outside the index brings no leads. Rule out technical blocks first, then strengthen important pages with content and links, and review the Google and Yandex panels once a month. If you want to know how well your site is indexed and what to fix first, book a free audit with Level Marketing.

## More on this topic

- [Crawl budget: when it matters and how to stop wasting it](/en/blog/crawl-budget/)
- [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
