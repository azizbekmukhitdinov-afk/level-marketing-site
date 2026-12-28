---
title: Screaming Frog SEO Spider: first crawl, price and error table
description: What Screaming Frog SEO Spider does, its free 500-URL limit and licence price, a first crawl step by step and a priority table for fixing errors on uz/ru sites.
date: 2026-12-13
slug: screaming-frog-for-business
type: article
tags: Screaming Frog, SEO audit, technical SEO, crawler, hreflang
key: screaming-frog-biznes-uchun
rubric: biznes
---

Screaming Frog SEO Spider is a desktop program that walks through your website's pages the way a search robot does and collects each page's address, response code, title, description and links into one table. The free version checks up to 500 URLs, which is often enough for a small company site in Tashkent. Below is a first crawl step by step and the order in which to fix what it finds.

## What Screaming Frog SEO Spider does

The program opens your site from your own computer, follows internal links and records data about every page. Instead of opening 300 pages by hand you get one table and can filter "pages without a title" or "links that return 404" in a second.

An important difference: this is not a database of competitors and queries, it is an **internal mirror of your own site**. Services such as Ahrefs or Semrush give outside data (backlinks, search volume); Screaming Frog shows what is wrong on the site itself. They complement each other, and the outside view is covered in the [Ahrefs article](/en/blog/ahrefs-for-business/).

Versions exist for Windows, macOS and Linux, and the official site is screamingfrog.co.uk. Download only from there: a search for "screaming frog download" often shows other sites with questionable installers.

## Screaming Frog price and the free version limit

According to the official site (as of December 2026) the free version crawls up to 500 URLs, while a paid licence costs £199 per year (for 1–4 licences, per user). A licence lasts one year and is then renewed. The price, currency and discounts can change, so check the [official pricing page](https://www.screamingfrog.co.uk/seo-spider/pricing/). There is no guarantee that payment from Uzbekistan will go through, so test your payment method first.

Which option fits:

| Situation | Free version | Paid licence |
|---|---|---|
| Brochure site, 30–100 pages | Enough | Not needed |
| Online shop, 1,000+ products | Not enough (500 URL limit) | Needed |
| One-off audit | Usually enough | Only for a large site |
| Agency with many clients | Not enough | Needed |

Note that the 500 URLs can be used up by images, CSS and script files. Switch them off in the settings and the limit goes only to HTML pages.

## Your first crawl: 7 steps

After installing, work in this order.

1. Open the program, type the full site address in the top field (for example `https://example.uz/`) and press **Start**.
2. Wait until progress reaches 100 %.
3. In the right-hand Overview panel open **Response Codes**: you will see the 2xx, 3xx, 4xx and 5xx groups.
4. In **Page Titles** and **Meta Description** click the filters "Missing", "Duplicate", "Over 60 characters" one by one.
5. In **Canonicals** check "Missing" and "Non-Indexable Canonical".
6. In **Hreflang** (if the site is multilingual) check the language pairs.
7. For each filter use **Export** to CSV.

If the site sits behind a login or is drawn by scripts (JavaScript), you will need to switch on rendering in the settings. For an ordinary company site the default mode is enough.

## What to check first

Not every problem found matters equally. This priority table helps to order the work.

| Problem | Why it hurts | Priority | Who fixes it |
|---|---|---|---|
| Internal links returning 404 | Visitors and robots land on a dead page | High | Developer / content |
| 5xx errors | The site is down from time to time | Critical | Developer |
| Long redirect chains (301 → 301 → 200) | Speed and signals are lost | Medium | Developer |
| Duplicate titles | Pages look alike | Medium | Content |
| Missing descriptions | Snippet is built from random text | Low–medium | Content |
| Wrong or missing canonical | Duplicates enter the index | High | Developer |
| Important page set to noindex | The page never shows in search | Critical | Developer |

A common story: a page was set to noindex during edits and nobody switched it back. A crawl finds it in a minute; other reasons pages drop out of the index are in the article on [website indexing](/en/blog/website-indexing/).

## How Screaming Frog finds 404 errors

In Response Codes choose the "Client Error (4xx)" filter. The **Inlinks** panel at the bottom shows which page holds the broken link. Fix it on the page that carries the link, and the problem disappears completely. A redirect alone is not enough: the internal link should point straight to the new address.

## Checking hreflang on an Uzbek and Russian site

If the site has `/` (Uzbek) and `/ru/` (Russian) versions, every page must carry hreflang links to both, and they must return to each other: the Uzbek page points to the Russian one and the Russian page must point back. The Hreflang section filters exactly these missing return links and wrong language codes. Theory and setup are in the article on a [multilingual website and hreflang](/en/blog/multilingual-website-hreflang/).

A practical rule: for each language pair filter "Missing Return Links" and keep fixing until the count is zero. Even one error on the list can spoil the language signal.

## From Level Marketing's experience: turning an audit table into work

Level Marketing is a marketing agency in Tashkent, three years old. More than 25 specialists (targeting, SMM, video, analytics) have worked on 200+ projects and managed over $700,000 of ad budgets in Meta accounts. These numbers relate to advertising, not to site SEO results.

One rule from that practice: a crawl table does nothing by itself, it has to become a task list. We run advertising projects in 6 steps: brief and point A, strategy (plan versus actual), content, launch, optimisation, report and point B. A technical audit follows the same logic: first record point A (how many pages, how many 404s, how many duplicate titles), and after the fixes take the same numbers again.

A second rule: when the site is the landing page for ads, technical errors hit the cost of a lead directly. Across our ad accounts the average lead-form cost is $1.59 in education and about $0.49 for clinics and medicine. These are lead-form ad numbers only. If a page loads slowly or returns 404, that budget is wasted.

Third: spread the fixes over weeks rather than one meeting. Week one is 5xx, noindex and canonical; week two is 404 and redirects; week three is titles and descriptions. We present the report in person at the client's office and our specialists' bonus depends on the client renewing, so the advice is simple: show change in a report, not just a count of errors.

If you would rather have someone check the site for you, [request a free audit](/en/request/).

## Exporting to Google Sheets and setting priorities

Export the result to CSV, import it into Google Sheets and add columns: "Issue type", "Pages", "Priority", "Owner", "Deadline". Put each export on its own sheet of one spreadsheet.

Illustrative example: on a 220-page clinic site the crawl found this.

| Finding | Count | Priority | Deadline |
|---|---|---|---|
| Internal links to 404 | 14 | High | Week 1 |
| Duplicate titles | 31 | Medium | Week 2 |
| Pages without description | 48 | Low | Week 3 |
| Missing canonical | 9 | High | Week 1 |

Simple arithmetic: the 23 most urgent fixes (14 + 9) take one working day, and the other 79 go to a content manager over two weeks. The site has 102 problems in total, but only 23 directly affect how pages appear. You need a priority column to see this. For clinic site structure see [website for a clinic](/en/blog/website-for-a-clinic/).

## Screaming Frog and AI

Screaming Frog itself is a crawler, not an AI product. If the program offers ways to connect external AI services, they change from version to version: check the current list in the release notes on the official site and do not rely on features you have not confirmed.

ChatGPT, Claude or Gemini work well next to it. Copy the titles column from the CSV and ask: "Below are 30 page titles. Each must be no longer than 60 characters, with the main query first and no repeats. Suggest a new version for each." Do not paste the result onto the site without checking it against the page, and do not send confidential data (client lists, contracts): only public text and addresses from the site.

## Who needs Screaming Frog and who does not

- **Needs it:** an owner who runs the site, a marketer who handles SEO, a client accepting a site from a developer.
- **Does not need it:** a business without a site that sells only through Instagram and Telegram.
- **Be careful:** crawling a large site loads the server, so start it in the evening rather than in peak hours.

No technical background is needed to run it, but the fixes usually need a conversation with a developer. That is why the priority table and a list of links should be in your hands. Use it together with the [website SEO audit checklist](/en/blog/seo-audit-checklist/), and [Google Search Console](/en/blog/google-search-console-guide/) will show the real picture in search.

## Questions and answers

### Is Screaming Frog free?

There is a free version limited to 500 URLs. Unlimited crawling and many extra features need the paid licence. The current price is on the official site.

### Where is it safe to download Screaming Frog?

Only from the official site screamingfrog.co.uk. Do not run installers from other sites.

### Does Screaming Frog measure site speed?

That is not its main job. Speed needs a separate tool, covered in the article on [website speed](/en/blog/website-speed/).

### Will Google penalise me for crawling?

No. The program just opens and reads your site and sends nothing to a search engine. Crawl only your own sites or ones you have permission for.

## Conclusion

In one pass Screaming Frog shows the technical problems inside a site: dead links, duplicate titles, wrong canonical and hreflang. The free 500 URLs are usually enough for a small business. The real work is ranking the findings by priority and re-crawling after fixes. If you lack the time to do it yourself, use Level Marketing's free audit.

## More on this topic

- [SEO audit checklist: a step-by-step guide for small business](/en/blog/seo-audit-checklist/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [Ahrefs for business: prices, free tools and how to read DR and UR](/en/blog/ahrefs-for-business/)
