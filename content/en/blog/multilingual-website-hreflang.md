---
title: Multilingual website and hreflang: Uzbek, Russian, English
description: How to build a uz/ru/en website so Google and Yandex show the right version: separate URLs, hreflang, x-default, Latin or Cyrillic Uzbek and common mistakes.
date: 2026-12-01
slug: multilingual-website-hreflang
type: article
tags: seo, multilingual website, hreflang, uzbek language
key: kop-tilli-sayt-hreflang
rubric: target
---

In Uzbekistan a website in one language loses part of the demand: some customers search in Uzbek, others in Russian, and foreign partners in English. But three languages on a site are not a "UZ / RU / EN" switch in the header. They are three sets of pages that a search engine has to understand and show to the right person. This article covers how to structure the URLs, how hreflang works, how to decide between Latin and Cyrillic Uzbek, and the mistakes we see most often.

## The main rule: one language, one URL

Search engines index addresses, not "modes" of a site. If the language changes through a cookie or a script while the URL stays the same, Google sees only one version. [Google's guide to multi-regional sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) is clear: use a separate URL for each language version, and do not rely on cookies, browser settings or IP to choose the language. Googlebot does not send an Accept-Language header, so "smart" language detection often hides two of your three versions from it.

URL structure options:

| Structure | Example | Pros | Cons |
|---|---|---|---|
| Subfolders | site.uz/ru/, site.uz/en/ | One domain, all link equity together, easy to maintain | Templates need careful setup |
| Subdomains | ru.site.uz | Versions can live on different platforms | Users can't tell if it means language or country; more work |
| Separate domains | site.uz and site.com | Clear separation | Expensive, each domain grows on its own |
| Parameters | site.uz/?lang=ru | Easy for the developer | Not recommended by Google |

For small and mid-sized businesses, subfolders on one domain are almost always the best choice. Keep the main language at the root (site.uz/) and put the others in /ru/ and /en/. Our own site works this way.

## How hreflang works

Hreflang is a hint to the search engine: "this page has a version in another language, here is its address." Google uses it to show users the right version in results. Important: the markup itself does not set the page language. According to [Google's documentation](https://developers.google.com/search/docs/specialty/international/localized-versions), Google detects language from the text, not from hreflang or the lang attribute.

The key requirements from Google's documentation:

- **Three equivalent methods.** Link tags in the head, HTTP headers or the XML sitemap. Choose one; using all three adds work and no benefit.
- **Each version lists itself and all the others.** The set of links is identical on every language version of a page.
- **Return links are required.** If page A points to B but B doesn't point back to A, the tags are ignored.
- **Fully qualified URLs.** Include the protocol: https://site.uz/ru/uslugi/, not /ru/uslugi/.
- **ISO 639-1 language codes.** uz, ru, en. A region is added with a hyphen (ru-UZ), and so is a script (uz-Cyrl). A country code alone, without a language, is not valid.
- **x-default.** The fallback for languages you don't support, usually the home page or a language selector.

An example block for a service page; these four lines sit in the head of all three versions:

- `<link rel="alternate" hreflang="uz" href="https://site.uz/xizmatlar/">`
- `<link rel="alternate" hreflang="ru" href="https://site.uz/ru/uslugi/">`
- `<link rel="alternate" hreflang="en" href="https://site.uz/en/services/">`
- `<link rel="alternate" hreflang="x-default" href="https://site.uz/xizmatlar/">`

Yandex supports hreflang too, but according to [Yandex Webmaster help](https://yandex.ru/support/webmaster/yandex-indexing/locale-pages.html) only through tags on the page; it no longer reads language versions from the sitemap. For the Uzbek market, where both search engines matter, link tags in the head are the safest option.

## Canonical and hreflang: don't mix them up

A common mistake is to set the canonical of the Russian and English versions to the Uzbek page as "the main one". That tells the search engine "this page is a duplicate, index the other one", and the translations drop out of the index. The rule is simple: each language version's canonical points to itself, and hreflang describes the link between languages. More on the tag itself in [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/).

## Translation or a separate text for each language

Hreflang solves a technical problem but doesn't make a translation useful. Queries in different languages differ in behaviour, not just words. A Russian-speaking customer in Tashkent types "air conditioner repair price" in Russian, an Uzbek speaker types "konditsioner tamirlash", often with typos and no apostrophes, and a foreigner searches "aircon service Tashkent". These are three different keyword sets.

An approach that works:

- **Keep structure and facts identical:** prices, services, addresses, guarantees.
- **Fit headings, titles and wording to the queries in each language.** We covered how to collect them in [Keyword research](/en/blog/keyword-research/).
- **Machine translation is only a draft.** AI speeds things up, but a native-speaking editor is a must; see [AI translation for business: Uzbek, Russian and English texts](/en/blog/ai-translation-for-business/).
- **Don't translate only the menu.** Google warns that translating only the header and buttons while the main text stays in another language is a poor user experience. It's better not to open such pages for indexing at all.

## Latin or Cyrillic for the Uzbek version

This decision is specific to Uzbekistan. The official alphabet is Latin, but part of the audience still reads and searches in Cyrillic, and queries are mixed. More on how users behave in [Uzbek search: Latin, Cyrillic and Russian-language queries](/en/blog/uzbek-search-latin-cyrillic/).

| Situation | Decision |
|---|---|
| Small business, limited content budget | Latin only, plus a Russian version |
| Audience over 40, regions, public sector, medicine | Consider a Cyrillic version as a separate language |
| A Cyrillic version exists | Separate URLs and uz-Latn and uz-Cyrl codes in hreflang |
| Automatic on-the-fly transliteration | Don't: two identical versions with no benefit and a duplicate risk |

Our rule: a third Uzbek version makes sense only if you are ready to maintain it as well as the main ones, with updated prices and new pages. An abandoned Cyrillic version with last year's prices does more harm than not having one.

## Illustrative example: what each version costs

Illustrative example. A clinic in Tashkent has 20 service pages in Russian and decides to add Uzbek and English versions.

| Cost item | Uzbek | English |
|---|---|---|
| Translating and adapting 20 pages | 20 × 150,000 = 3,000,000 soums | 20 × 120,000 = 2,400,000 soums |
| Keyword research for the language | 1,500,000 soums | 1,000,000 soums |
| Monthly updates | 2–3 editor hours | 1 hour |

If after six months the Uzbek version brings, say, 300 search visits a month at a 2% conversion rate, that is 6 enquiries a month. With a clinic's average bill, that investment pays back in a few months. The English version for the same clinic may bring a handful of visits; build it only if you really treat foreign patients. Decide by demand, not "just to have it".

## Common mistakes

- **Automatic redirect by browser language or IP.** A user with a Russian-language phone can't open the Uzbek page, and Googlebot sees only one version. Instead of redirects, put a visible language switcher on every page.
- **The switcher leads to the home page.** Someone on the "Dental implants" page clicks RU and lands on the home page. The switcher must lead to the same page in the other language.
- **Missing return links in hreflang.** A new Russian page was added, but the tag wasn't added to the Uzbek page, so the link doesn't work.
- **Relative URLs and wrong codes.** "uz-UZ" is fine, but "UZ" without a language, or "ua" instead of "uz", is an error.
- **Different page sets.** 40 pages in Russian, 12 in Uzbek, the rest lead to a 404. If there's no translation, don't point hreflang at an address that doesn't exist.
- **One sitemap without the languages.** Make sure every version is in the sitemap and open in robots.txt.

## How to check that everything works

- **Search Console.** The indexing report by /ru/ and /en/ folders and URL inspection for individual pages; see our [Google Search Console guide for business owners](/en/blog/google-search-console-guide/).
- **Source code.** Open 3–5 pages and confirm the hreflang block is identical on all versions and every address returns a 200 status.
- **Search results.** Search for the company name in Uzbek and Russian; the right language version should appear.
- **Metrica and GA4.** Split traffic by folder to see which version actually brings enquiries.

## Questions and answers

### Do I need hreflang if I only have Uzbek and Russian?

Yes. Even for two languages it helps the search engine show the right version. Without it Google often works things out, but it may show the Russian page to an Uzbek-speaking user and vice versa.

### Can I make one page in two languages at once?

You can, but it is weak for SEO: the page won't match either set of queries precisely, and it's awkward to read. Google advises against side-by-side translations on one page.

### Should I specify the region, for example ru-UZ?

If the site serves only Uzbekistan, language codes are enough: uz, ru, en. Regions are needed when you have different versions for different countries, such as separate prices for Kazakhstan.

### How long before new language versions get traffic?

Indexing takes from a few days to a few weeks, and rankings grow over months. Plan for 3–6 months and watch the Search Console reports.

## Conclusion

A multilingual site works when every language has its own URLs, full content and a correct hreflang set, and canonical doesn't contradict it. Start with the two languages where real demand exists, and add a third when you're ready to maintain it. If you want to know whether your site's language versions are set up correctly, order a free audit from Level Marketing: we'll check indexing, hreflang and keywords for each language.

## More on this topic

- [Uzbek search: Latin, Cyrillic and Russian-language queries](/en/blog/uzbek-search-latin-cyrillic/)
- [Canonical tag: how to consolidate duplicate pages](/en/blog/canonical-tag/)
- [On-page SEO checklist: 25 points for a service page](/en/blog/on-page-seo-checklist/)
