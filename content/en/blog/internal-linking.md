---
title: Internal linking: how to connect the pages of your website
description: What internal links are, how hub pages, anchor text and orphan pages work, a ready plan for a 20-page service website, ways to check it and the common mistakes.
date: 2026-11-30
slug: internal-linking
type: article
tags: seo, internal links, site structure, anchor text
key: ichki-havolalar
rubric: target
---

Internal links are links from one page of a website to another page of the same website: the menu, breadcrumbs, links inside the text and "related services" blocks. They help a customer reach the right page quickly, and they help a search crawler discover every page and understand which ones matter most. This guide shows how to build internal linking as a system, how to find mistakes, and what a concrete plan looks like for a 20-page service website.

## Why internal links matter

An internal link does three jobs, and each one is worth judging separately.

- **Navigation.** From the "Dental implants" page a customer gets to "Prices" or the free consultation form in one click. The shorter the path, the higher the chance of a lead.
- **Page discovery.** Google and Yandex crawlers move through a site by following links. Google's guidance recommends that every page you want indexed has at least one link from another page on your site ([Google Search Central: link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)).
- **Topic and importance signal.** The link text (anchor) tells the crawler what the target page is about, and a page that receives many internal links looks important to the site.

We covered the basics of search optimisation in [what is SEO](/en/blog/what-is-seo/). Here we focus only on the mechanics of connecting pages.

## How a crawler "sees" a link

Google generally follows links built with an `<a>` element that has an `href` attribute. If a "link" is really a button and the page only opens through JavaScript, the crawler may miss it. This is common on sites made with page builders: a nice card is clickable, but there is no ordinary link in the code.

When an image is the link, its alt text works as the anchor. So give images on service cards alt text like "Dental implants", not "img1".

## Types of internal links

| Type | Where | Main job | Typical mistake |
|---|---|---|---|
| Main menu | Every page | Path to the key sections | A 30-item "everything" menu |
| Breadcrumbs | Above the heading | Show the hierarchy | Missing or not clickable |
| In-text link | Articles and service copy | Topical connection, anchor | An empty "here" |
| "Related services" block | Bottom of the page | Lead the customer to the next step | Random, off-topic pages |
| Footer | Bottom area | Contacts, policy, key pages | A long list of district names |
| Hub page | Section page | Gather pages on one topic | Headings only, no text |

In-text links send the strongest signal: the surrounding sentences give the crawler context, and the customer connects the link with what they are looking for.

## The hub page: centre of a section

A hub (or "pillar") page gathers all pages on one topic and links to each of them. For example, "Dental services" links to implants, braces, cleaning and whitening, and each of those pages links back to the hub.

A good hub page has:

- a short 300–600 word introduction: which service suits whom and how they differ;
- one or two sentences of explanation and a descriptive link for each child page;
- a price range or a comparison table;
- one clear action: a form or a call button.

The hub turns a topic into a "cluster" for the crawler and strengthens the whole section, not just one service page. To decide in advance which page answers which query, start with [keyword research](/en/blog/keyword-research/): one query, one page.

## What good anchor text looks like

The anchor is the visible text of a link. Google's advice is simple: the text alone should make it clear where the link goes, yet it should be short and natural, not stuffed with keywords.

| Weak anchor | Why it is weak | Better anchor |
|---|---|---|
| here | Says nothing | implant prices |
| read more | Ten identical ones on a page | types of braces and treatment time |
| cheap dental treatment Tashkent best | Looks like spam | our Chilanzar branch |
| https://site.uz/service/3 | Means nothing to a customer | professional teeth cleaning |

A practical rule: anchors pointing to the same page should vary a little ("implants", "cost of a dental implant", "single-tooth implant"). The exact same words everywhere look unnatural.

## Orphan pages

An orphan page exists on the site, but no internal link leads to it. People can reach it only through the sitemap, an ad or a direct link. Orphans usually appear when:

- a separate landing page was built for ads and never added to the menu;
- a blog article was published, but nothing links to it;
- the site was rebuilt and old pages dropped out of the menu.

An ad landing page can be an orphan on purpose (for example, only for a test). But every page you expect search traffic from must not be an orphan. We covered the structure of ad pages in [a landing page that converts](/en/blog/landing-page-that-converts/).

## How many internal links you need

There is no ideal number. Google's guidance does not give one either, only a warning along the lines of "if a page seems to have too many links, it probably does". So work with decision rules rather than a number:

- every important page gets at least **3** internal links: from the hub, from a neighbouring service and from at least one article;
- in body text, **1–2** contextual links per 300–400 words, a density that does not get in the reader's way;
- do not put several links side by side in one sentence; customers cannot tell them apart;
- an important page sits no more than **3 clicks** from the home page.

These are working benchmarks from practice, not search engine rules: on a small site they are easy to meet, and you can see the result in Search Console.

## A plan for a 20-page service website

Illustrative example: a dental clinic in Tashkent has a 20-page website. The audit found 6 orphan pages, service pages received 1.2 internal links on average, and blog articles linked to no service at all.

| Page group | Count | Gets links from | Links to |
|---|---|---|---|
| Home page | 1 | Every page via the logo | Hub, 3 main services, prices |
| "Services" hub | 1 | Menu, home page, every service | 8 service pages |
| Service pages | 8 | Hub, 2 neighbouring services, 1–2 articles | Prices, doctors, contacts, 2 neighbouring services |
| Branch pages | 2 | Contacts, footer, services | Services hub, map |
| Prices, doctors, contacts | 3 | Menu, services | Related services |
| Blog articles | 5 | Blog hub, service pages | 1–2 services and 1 article each |

The arithmetic (illustrative example): each of the 8 services gets links from the hub, from 2 neighbouring services and from at least 1 article, which means at least 4 contextual links each, 32 in total. Orphans drop from 6 to 0, and every service is 2 clicks from the home page. It is a day or two of work, yet it can speed up indexing and move even an ad visitor towards the next step.

The workflow:

1. List every page in Google Sheets (URL, group, main query).
2. For each page, fill in "incoming links" and "outgoing links" columns.
3. Mark pages with zero incoming links as orphans and fix them first.
4. Write the hub page or enrich the existing one with text and explanations.
5. Add a "Related services" block to the end of every service page.
6. Link each article to at least one relevant service.

If the site is still being built, make this table before the design: changing the structure later costs more. On choosing a platform, see [how to build a business website](/en/blog/how-to-build-a-business-website/).

## How to check it in practice

| Tool | What it shows | How to use it |
|---|---|---|
| Google Search Console → Links | Pages with the most internal links | If key services sit at the bottom, add links |
| Yandex Webmaster → Broken links | Faulty links inside the site | Fix links that lead to a 404 |
| Browser (right-click → "View page source") | Whether a link uses `<a href>` | Check button-style links |
| Google Sheets table | Count of incoming and outgoing links | Finding orphans |

Keep in mind that the Search Console links report is a sample, not a complete list ([Search Console Help](https://support.google.com/webmasters/answer/9049606)). We walk through the tool step by step in the [Google Search Console guide](/en/blog/google-search-console-guide/).

## Common mistakes and myths

- **"The more links, the better."** A hundred links in the footer do not strengthen pages; they dilute the signal and confuse customers.
- **Pointing every link at the home page.** The home page already gets the most links. Point links at service pages, because they bring the leads.
- **Nofollow on internal links.** For your own pages it makes no sense; if a page is not meant for crawlers, close it in another way.
- **Forgetting old URLs after a redesign.** Old addresses return 404, and internal links to them "die".
- **"Internal links are only for SEO."** In fact they also hold on to ad visitors: someone looking for a price who finds it in one click does not leave.

Links from other websites are a separate topic, covered in [backlinks explained](/en/blog/backlinks-explained/).

## Questions and answers

### Will internal links quickly lift my rankings in Google?

They are not a magic button. Internal links speed up the discovery of new and orphan pages and explain to the crawler how pages relate. The effect usually shows in Search Console impressions after a few weeks, but if the page text is weak, links will not carry it to the top.

### Can I link to the same page twice?

Yes, if it helps the customer: for example, once early in the text and once as a button at the end. Two links to the same page in one paragraph add nothing, though.

### How should a multilingual site (uz/ru/en) be linked?

Each language version links within itself: an Uzbek article points to the Uzbek service page, a Russian one to the Russian page. A separate language switcher handles moving between languages.

### Do links from Instagram or Telegram count as internal links?

No. An internal link is only a link within one website. Links from social networks bring traffic, but they are external links.

## Conclusion

Internal linking is one of the cheapest SEO jobs: it needs no new content and no budget, only order. List your pages, remove orphans, write a hub and link every article to a relevant service. If you want to know where your site structure is losing leads, book a free audit with Level Marketing and we will review your website and ads together.

## More on this topic

- [Backlinks explained: what counts and how to earn them safely](/en/blog/backlinks-explained/)
- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
