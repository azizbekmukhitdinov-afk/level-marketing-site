---
title: What is Google News and how to use it: getting a site in
description: Google News is a news service and search news blocks. How a site gets in, a news sitemap example, publishing requirements and where to follow the results.
date: 2026-12-26
slug: what-is-google-news-and-how-to-use-it
type: article
tags: seo, google news, news, website
key: google-news-nima-va-qanday-ishlatiladi
rubric: target
cohort: biz2
---

Google News is Google's news service: it gathers content it identifies as news and shows it in feeds and in the news blocks of search. No separate application is required, because Google finds eligible content automatically. You must follow the content rules, and appearing is never guaranteed.

## Who benefits from Google News

Publications with regular news, industry portals and a company's events and announcements section. Do not expect much from a shop that posts one article a week. A Tashkent construction firm that reports handovers, tenders or changes to industry rules in good time may be seen as a news source.

## Where content appears

| Place | What it shows |
|---|---|
| Google News app and site | topic feeds |
| "Top stories" in Search | news for current queries |
| Google News Showcase | a separate format for participating publishers |

According to [Google's help page](https://support.google.com/news/publisher-center/answer/9607025), results come from eligible content that is automatically identified as news-related. Automated systems handle ranking.

## Preparing a site: checklist

1. Each article shows an author and publication date.
2. About, contact and editorial details are open.
3. Headlines match the content, with no misleading sensation.
4. Each story has its own stable address.
5. Advertising and editorial text are clearly separated.
6. The Article type is marked with [schema markup](/en/blog/schema-markup/).
7. The page loads quickly and reads well on a phone.

A Publisher Center account is not required to appear in Google News and does not guarantee inclusion.

## The news sitemap

A site with frequent news benefits from a separate [news sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap). It holds only articles created in the last two days and at most 1,000 `news:news` entries per file. Example (address and name are placeholders):

```xml
<url>
  <loc>https://example.uz/news/new-branch/</loc>
  <news:news>
    <news:publication>
      <news:name>Sample Business</news:name>
      <news:language>en</news:language>
    </news:publication>
    <news:publication_date>2026-12-26</news:publication_date>
    <news:title>The company opens a new branch</news:title>
  </news:news>
</url>
```

The publication name must match exactly how it appears on Google News. For the ordinary map see our [XML sitemap article](/en/blog/xml-sitemap/).

## From Level Marketing's experience: news and enquiries

Level Marketing is a marketing agency in Tashkent: more than 30 brands have trusted us, and our team has over 25 specialists. A news item brings no customers by itself, so think about what the reader does next.

We advise putting a clear next step under a story, such as a service page, a subscription or an enquiry form, in a separate block so it is not mistaken for editorial copy. Judge the result by comparing plan with actual rather than by one number: our process has six steps with a strategy at the start and a report at the end. Answering enquiries fast matters too — we aim to reply to a lead within 30 minutes. To check how your site and advertising connect, [request a free audit](/en/request/).

## How to track results

The Google News performance report in [Search Console](/en/blog/google-search-console-guide/) is the best way to see whether your content is being shown. Look at impressions, clicks and pages. If the report is empty, check indexing, technical errors and policy compliance.

## Google News versus Discover

News is a news service, while [Discover](/en/blog/what-is-google-discover-and-how-to-use-it/) is a personalised interest feed where older useful articles can appear too. A site with no news may still show up in Discover, and a news portal can work in both.

## How to structure a news item

A company announcement should also be short and clear. A template you can copy:

| Part | What to write | Example (illustrative) |
|---|---|---|
| Headline | who did what | "Sample Clinic opens a branch in Chilanzar" |
| Lead | what, where, when | branch address and opening date |
| Relevance | what it gives the reader | opening hours, specialities |
| Quote | a responsible person's view | with name and position |
| Boilerplate | two sentences on the company | activity and contacts |

Check figures and dates, and avoid unproven claims such as "the best" or "the first". If you find a mistake, correct it and show the date of the change.

## Common mistakes

- Every promotion is announced as news.
- No date, or an old article is given a fresh one artificially.
- Text is copied from another site.
- Author and editorial details are hidden.
- Sponsored material is unlabelled.
- The headline promises more than the text delivers.

All of this erodes reader trust and can cause policy problems.

## A weekly routine for a small publication

Monday: the News report in Search Console and unindexed pages. During the week: two or three fact-checked stories with clear sources. Friday: confirm the sitemap holds only articles from the last two days. At month end compare which topics were read and how many readers moved on to the site and an enquiry. Reliability beats volume: one accurate, sourced article helps more than ten shallow notes.

## Questions and answers

### Does it cost anything to appear in Google News?

No, eligible content needs no payment.

### Can a company blog get in?

It can, if the material is genuinely news and follows the rules. There is no guarantee.

### Can I publish press releases?

Yes, but write them as factual announcements rather than ad copy, and label sponsored material openly.

## Conclusion

First sort out authors, dates, contacts and honest headlines, then add a news sitemap and watch the Search Console report. If the site brings few enquiries, start with a [free audit](/en/request/).

## More on this topic

- [What is Google Discover and how to use it for your site](/en/blog/what-is-google-discover-and-how-to-use-it/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
- [XML sitemap: what to include and how to submit it](/en/blog/xml-sitemap/)
