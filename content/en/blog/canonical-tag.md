---
title: Canonical tag: how to consolidate duplicate pages
description: What a canonical URL is, where duplicates come from (UTM, filters, http/https, www), rel=canonical vs redirect, Google and Yandex rules, and the most common errors.
date: 2026-11-30
slug: canonical-tag
type: article
tags: canonical, duplicate pages, SEO, redirects, technical SEO
key: canonical-teg
rubric: target
---

A canonical URL is the version a search engine treats as the main one among several addresses with the same or nearly the same content. The `rel="canonical"` tag is a marker in the page code that tells the search engine: "the main address of this page is this one". This article covers where duplicates come from, when to use canonical and when a 301 redirect, Google's and Yandex's rules, how to check your site, and the most common mistakes.

## Why canonical matters

To a person, `site.uz/prices/` and `site.uz/prices/?utm_source=instagram` are one page. To search robots they are two different URLs. When such variants multiply, three problems appear:

- **Signals get split.** Links and other signals go not to one page but to several copies of it.
- **The wrong version shows in search.** For example, an address with UTM or a sort parameter.
- **Crawling is wasted.** The robot reads the same content over and over. This matters most for large sites: [Crawl budget: when it matters and how to stop wasting it](/en/blog/crawl-budget/).

Google detects duplicates on its own and picks one version as canonical. The canonical tag is your say in that choice: you state which version is the main one.

The tag sits in the page's `head` and contains the full address, for example: `<link rel="canonical" href="https://site.uz/prices/">`. Most site builders and CMSs add it automatically. What matters is checking that they add it correctly.

## Where duplicates come from

The most common sources on small business sites in Uzbekistan:

| Source | Example | Usual fix |
|---|---|---|
| UTM and ad parameters | `/prices/?utm_source=telegram` | Canonical to the clean URL |
| http and https | `http://site.uz/` and `https://site.uz/` | 301 to https |
| www and non-www | `www.site.uz` and `site.uz` | 301 to one variant |
| Trailing slash | `/contact` and `/contact/` | 301 to one variant |
| Filters and sorting | `/sofas/?sort=price` | Canonical to the category, or robots.txt |
| One product in several categories | `/men/sneaker-x/` and `/sport/sneaker-x/` | One main URL plus canonical |
| Print or AMP version | `/article/?print=1` | Canonical to the original page |
| Test or old domain | `test.site.uz` | Block it or 301 |

Important: language versions (uz, ru, en) are not duplicates. Each language version is canonical to itself. Google's guide also advises that when you use hreflang, the canonical should point to a page in the same language.

More on UTM tags themselves: [UTM tags: how to know where every customer came from](/en/blog/utm-tags/).

## Canonical, redirect and sitemap: which signal is strongest

Google's official guide ranks the methods of consolidating duplicates by strength ([Google Search Central: consolidate duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)):

| Method | Google's rating | What the user sees | When to use |
|---|---|---|---|
| 301 redirect | Strong signal | Taken automatically to the main page | The duplicate is no longer needed: http, www, an old URL |
| rel=canonical | Strong signal | The variant page stays available | The variant is useful to users: UTM, filter, category variant |
| Listing in the sitemap | Weak signal | Nothing changes | As a supporting signal, not instead of the main method |

**Decision rule:** does the variant page need to exist for users? If not, use a 301 redirect. If yes (a UTM link is needed for ad reporting, a sorted list is useful to shoppers), use rel=canonical.

A few more rules from Google's guide:

- Use a **full (absolute) address** in canonical, not a relative one.
- The canonical page itself should also carry a **self-referencing** canonical.
- Don't specify **different canonicals** for the same page via different methods.
- Don't use robots.txt or noindex for canonicalisation: Google can't see a canonical on a page blocked by robots.txt, and noindex removes the page from search entirely.
- Point internal links to the canonical URL, not to a duplicate.
- Other things being equal, Google prefers the HTTPS version as canonical; bad SSL certificates and HTTPS-to-HTTP redirects break that.

## How Yandex reads canonical

Yandex treats canonical as a **recommendation**, not a directive, and ignores it in some cases ([Yandex Webmaster help: canonical](https://yandex.ru/support/webmaster/en/robot-workings/canonical)). The rules from Yandex help:

| Rule | What it means |
|---|---|
| Within one domain | A canonical pointing to another domain or subdomain is not honoured |
| Full address | An absolute URL such as `https://site.uz/prices/` |
| Content must be similar | If pages differ significantly, canonical is ignored |
| The canonical page must be accessible | Don't point to an address that redirects or is closed from indexing |
| One canonical | Several canonicals or canonical chains don't work |

For parameter duplicates, Yandex also offers the `Clean-param` directive in robots.txt ([Yandex: Clean-param](https://yandex.ru/support/webmaster/en/robot-workings/clean-param)). According to Yandex help, it removes some tracking parameters such as `utm_source`, `utm_medium` and `utm_campaign` on its own.

## Illustrative example: a furniture store selling through Instagram

A furniture store website (illustrative example): 120 products, 12 categories, ads coming from Instagram and Telegram with UTM-tagged links. Search Console shows this picture:

| Metric | Value |
|---|---|
| Useful pages | ~150 |
| URLs known to Google | ~640 |
| "Duplicate without user-selected canonical" | 210 |
| "Duplicate, Google chose different canonical than user" | 35 |
| Pages showing in search with a UTM address | 6 |

Causes and fixes (illustrative example):

| Problem | What was found | Fix |
|---|---|---|
| UTM URLs | No canonical at all | Self-referencing canonical on every page |
| Both www and non-www open | No redirect set up | 301 to the non-www https version |
| Product in 2–3 categories, each with its own URL | 120 products became ~300 URLs | One main URL per product, the rest with canonical |
| Canonical to the home page | Template gave every product `https://site.uz/` | Template fixed, each page points to itself |
| Duplicates in the sitemap | Sitemap listed every category variant | Only canonical URLs kept |

The fourth row deserves special attention: pointing every page's canonical at the home page is the most dangerous mistake. It tells Google "this site has only one page". Google usually notices such a faulty signal and picks a different canonical itself, which is exactly why the "Google chose different canonical" status appeared.

Expected result: within one or two months, the number of URLs Google knows approaches the number of useful pages, and UTM addresses disappear from search. The exact timing depends on site size and crawl frequency.

## How to check your site

**1. In the page code.** Open the page in a browser, view the source (Ctrl+U or Cmd+Option+U) and search for "canonical". Check that the address is full, uses https and points to the right page. A page should have only one canonical.

**2. In Google Search Console.** In URL Inspection, compare two fields: "User-declared canonical" (yours) and "Google-selected canonical" (Google's). If they don't match, your signals conflict. In the Page indexing report, look at the "Duplicate without user-selected canonical" and "Duplicate, Google chose different canonical than user" statuses. Working with reports: [Google Search Console guide for business owners](/en/blog/google-search-console-guide/).

**3. In Yandex Webmaster.** Under **Indexing → Searchable pages**, open the list of excluded pages: pages excluded as non-canonical show up there.

**4. Checking redirects.** Type the `http://`, `www.` and no-trailing-slash variants into the browser. All of them should lead to one address in a single hop.

Indexing statuses and what they mean are covered in detail in [Website indexing: why a page is not in Google](/en/blog/website-indexing/).

## Common mistakes

- **Canonical to the home page on every page.** A template error, and the most dangerous one.
- **A relative address** (`/prices/`) or a canonical to the **http** version on an https site.
- **Canonical to a page that returns 404, redirects or has noindex.** The signals contradict each other.
- **Two canonicals on one page**, for example one from the template and one from an SEO plugin.
- **Canonical, sitemap and internal links contradict each other.** Canonical points to A, the sitemap and menu to B.
- **Using canonical to "merge" different content.** Pointing different service pages to one page via canonical may be ignored by Google and Yandex when the pages differ noticeably, and useful pages risk dropping out of search.
- **Canonicals between language versions.** If the Russian page is canonicalised to the Uzbek one, the Russian version may disappear from search.

## Questions and answers

### If I have canonical, do I still need a 301 redirect?

They do different jobs. For technical duplicates such as http/https and www, a 301 is better: both the user and the robot land on one address. When the variant page should stay available (UTM, filter), use canonical.

### Is canonical a directive or a hint?

Google calls it a strong signal but picks the final canonical itself, taking other signals into account. Yandex explicitly calls it a recommendation. So canonical, redirects, the sitemap and internal links should all point the same way.

### Do UTM links hurt SEO?

With a correct canonical, usually not. The problem appears when there is no canonical and UTM links are used inside the site. Use UTM only for external links and ads.

### Does a small 10-page site need canonical?

Yes, in a simple form: a self-referencing canonical on every page and a 301 redirect for http/www. It is one-off work, and it protects you from duplicates once ad UTMs appear. Ask for it at the build stage: [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/).

## Conclusion

Canonical is how you tell a search engine which address on your site is the main one. Close technical duplicates with a 301, consolidate user-facing variants with canonical, and check in Search Console and Yandex Webmaster that all signals point the same way. If you want to know how many duplicates your site has and how they affect search, book a free audit with Level Marketing.

## More on this topic

- [Website indexing: why a page is not in Google](/en/blog/website-indexing/)
- [Crawl budget: when it matters and how to stop wasting it](/en/blog/crawl-budget/)
- [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/)
