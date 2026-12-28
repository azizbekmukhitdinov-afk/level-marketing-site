---
title: SEO prompts: 22 ready-to-use prompts and a checking list
description: SEO prompts: keyword clustering, search intent, title and description, article outlines, FAQ, internal links, schema and reports. Each with variables and a human check.
date: 2026-12-11
slug: seo-prompts
type: article
tags: SEO, prompts, ChatGPT, keywords, AI
key: seo-uchun-promptlar
rubric: biznes
---

SEO prompts are ready instructions for an AI assistant: grouping search queries, drafting titles and article outlines, writing an FAQ and planning internal links. But AI does not know real search volumes: take the numbers from Search Console and Wordstat, and use AI for analysis and writing.

## SEO prompts: how to use them

Below are 22 prompts in five groups. Replace the words in square brackets with your own data. How a prompt is built (role, context, task, format) is covered in [How to write prompts: role, context, task and format](/en/blog/how-to-write-prompts/).

Three general rules:

1. **You supply the data.** Do not ask AI "which queries are popular in my niche": it guesses. Take a list of queries from Search Console or Wordstat and paste it into the prompt.
2. **Do not ask AI for numbers.** Search volume, competition and rankings come only from tools. AI groups, explains and writes.
3. **Check the result.** Each prompt has a "Check" line: a person does it.

Google does not punish content just because AI helped, but it treats mass production of unhelpful pages as spam ([Google Search Central: generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)). So AI is an assistant, not a content conveyor belt. More in [AI-written SEO articles: Google's rules and a quality checklist](/en/blog/ai-seo-articles/).

## ChatGPT for SEO: keyword clustering prompts (1–5)

- **1. Expanding queries.** "You are an SEO specialist. Business: [niche], city: [Tashkent], service: [service]. Write 40 queries a customer might type into Google and Yandex, in Uzbek (Latin) and Russian, split into questions, price, comparison and 'near me'." Check: look up each query in Wordstat and Search Console, delete the zero-volume ones.
- **2. Clustering.** "Here is a list of queries: [list]. Group them by meaning, name each group and mark the main query. Table: group | main query | other queries." Check: one page answers one group; split mixed groups.
- **3. Search intent.** "For each query mark the intent: learn, compare, buy or a specific brand. Queries: [list]. Table: query | intent | which page is needed." Check: type the query into Google yourself and compare the page types at the top.
- **4. Cannibalisation.** "My pages: [URL | title | main query]. Which pages compete for the same query? Recommend merging or differentiating." Check: in Search Console see whether two URLs appear for that query.
- **5. Mapping queries to pages.** "Existing pages: [list]. Clusters: [list]. For each cluster recommend updating an existing page or writing a new one, with the reason." Check: you make the final decision based on the site structure.

## SEO prompts: titles, descriptions and headings (6–9)

- **6. Title variants.** "Page: [topic], main query: [query]. Write 8 titles up to 60 characters, starting with the query, no clickbait. State the character count of each." Check: count the characters yourself, AI often gets this wrong.
- **7. Description variants.** "Page: [topic]. Write 5 descriptions of 120–155 characters with one clear benefit and one call to action." Check: the promise is really delivered on the page.
- **8. H1 and intro.** "Topic: [topic]. Write an H1 and a 50-word intro: the first sentence answers the question directly." Check: the answer is factually correct.
- **9. Rewriting by CTR.** "Pages from Search Console: [URL | impressions | clicks | CTR | position]. For pages at positions 1–10 with a low CTR suggest a new title." Check: after 2–4 weeks see whether the CTR changed.

## AI for SEO: article and FAQ prompts (10–15)

- **10. Article outline.** "Topic: [topic]. Audience: [who]. Build an outline with H2/H3 headings phrased like real searches and say which useful element (table, calculation, template) each section will contain." Check: type the topic into Google and find the gap in the results.
- **11. FAQ.** "Write 8 real customer questions on [topic] with a 2-sentence answer each. Our niche: [niche], Uzbekistan." Check: find the source of every number and rule in the answers.
- **12. Direct answer.** "Question: [question]. Write a 40–60-word answer where the first sentence is a complete definition." Check: the answer makes sense on its own.
- **13. Gaps in my text.** "My draft: [text]. Which questions on the topic does it leave unanswered? Give only a list of questions, do not write the answers." Check: this is not copying a competitor's text, it is a question list for your own text.
- **14. Local details.** "Topic: [topic]. Which Uzbekistan-specific details (price in soums, law, payment method, city) are needed? Give a list, do not invent anything." Check: confirm law and tax facts on lex.uz or soliq.uz.
- **15. Refreshing an old article.** "Article: [text]. Date: [date]. List the outdated passages, numbers and links that need updating." Check: take the updated figures from an official source yourself.

## Internal links and schema prompts (16–18)

- **16. Internal link plan.** "List of pages: [URL | topic]. For each page give the 3 best internal links (from which page to which) and the anchor text. Table." Check: the link makes sense and the URL exists. [Internal linking: how to connect the pages of your website](/en/blog/internal-linking/) will help.
- **17. Anchor texts.** "Page: [topic]. Write 6 different natural anchors for links pointing to it, none identical." Check: too many repeated anchors look like spam.
- **18. Schema draft.** "Write FAQPage JSON-LD for these questions and answers: [questions and answers]." Check: test the code in Google's Rich Results Test. Note: according to Google's documentation, the FAQ rich result is now shown mainly for well-known government and health sites ([documentation](https://developers.google.com/search/docs/appearance/structured-data/faqpage)). More: [Schema markup: structured data that still works in 2026](/en/blog/schema-markup/).

## Technical checks and reporting prompts (19–22)

- **19. Explaining an audit error.** "This error appeared in the audit report: [error text]. Explain in plain words what it is, how serious it is and how to fix it." Check: before fixing, confirm with the official help page or a developer.
- **20. 301 redirect table.** "Old URLs: [list], new URLs: [list]. Build a table of matching pairs and show the unmatched ones separately." Check: open 10 pairs by hand.
- **21. Analysing a Search Console export.** "Export: [table]. Pick the 10 queries with the most impressions and no clicks and the queries at positions 8–15, and say what to do." Check: make sure the data holds no personal information. About the tool: [Google Search Console guide for business owners](/en/blog/google-search-console-guide/).
- **22. Monthly report for the owner.** "Data for this month and last month: [numbers]. In 5 sentences: what changed, a possible reason, 3 tasks for next month." Check: label the reason as a hypothesis, not a fact.

## Illustrative example: one page, three prompts

Illustrative example: the "dental implant price" page of a dental clinic has 120 impressions and 2 clicks (CTR 1.7%) at position 9. The numbers are invented, for calculation only.

1. We run prompt 9 and get a new title: "Dental implant price in Tashkent: a table by system type".
2. With prompt 11 we get 6 questions; a person fills in the price ranges from the clinic's own price list.
3. With prompt 18 we write FAQ markup and test it.

If the CTR rises to 3% after these changes, 120 impressions give 3.6 clicks. That looks small, but on a page with 1 200 impressions it is 36 clicks. That is why the work starts with pages that already have many impressions: in SEO a lot depends on volume.

## From Level Marketing's experience: measuring SEO by lead cost

Level Marketing is a marketing agency in Tashkent: three years on the market, 25+ specialists, 30+ brands trust us, more than 200 projects, and more than $700 000 of ad budgets managed. These numbers come from our Meta ad accounts; below we take from advertising what helps to judge SEO.

From advertising we can borrow one useful rule: judge SEO by lead cost, not by "traffic". Across our ad accounts the average cost of a lead-form lead depends on the niche:

| Niche | Average lead cost (ads) |
|---|---|
| Education | $1.59 |
| Clinics and medicine | $0.49 |
| Furniture and interior | $4.39 |
| B2B and production | $1.89 |

If SEO brings 20 enquiries a month and an ad lead in your niche costs $4, you can compare: SEO delivers about $80 of value a month. This is a yardstick for comparison, not a guarantee, because the quality of an ad lead and an organic lead differs. To keep the comparison fair, count site enquiries separately: form, call and messenger.

One more practice: the AI assistant in our CRM checks call quality and reminds the team about leads with no call. Neither organic traffic nor ads turn into money if nobody answers the enquiry, so our rule is to reply to a lead within 30 minutes. We also transcribed about 3 000 of our own ad videos and compared hook rate, hold rate and lead cost. The advice for SEO is the same: compare pages and queries by numbers, not by feel, and once a month write down which page brought enquiries.

Which queries bring your site money, we will look at in a free audit: [leave a request](/en/request/).

## Risks of using prompts

- **Invented numbers.** AI may write "5 400 searches a month". Do not use a number without a source. The reason: [AI hallucinations: why AI invents facts and how to check them](/en/blog/ai-hallucinations/).
- **Mass pages.** 200 near-identical pages raise the spam risk.
- **Confidential data.** Do not paste client names, phone numbers or internal reports into the chat ([AI and data privacy: what never to paste and which plan to use](/en/blog/ai-data-privacy/)).
- **Identical text.** If every page opens with the same sentence, its value drops: add your own experience, prices and photos to each page.

## Questions and answers

### Do ChatGPT prompts for SEO work?

They work for certain tasks: grouping, drafts, FAQ and explanation. They do not work for search volume and rankings: for those you need Search Console, Wordstat and Keyword Planner.

### Will an article written by AI rank in Google?

Google punishes unhelpfulness, not AI as such. A useful, correct and original text can rank; mass template pages are risky.

### Which AI tool is best for SEO?

It depends on your task: a chat assistant for text, a tool that handles tables for analysis. Prices and features change fast, so check them on the official site before using one.

### What should you not expect from AI in SEO?

A ranking guarantee, exact numbers from competitor analysis and facts about the law. Take those from a tool or an official source.

## Conclusion

A good SEO prompt gives AI data, asks for a clear format and leaves the result to a human check. To start, pick prompts 9, 11 and 16: they quickly improve pages that already have impressions. If you want to know which step in SEO or advertising will bring you more leads, ask for a free Level Marketing audit. For a map of the road, [What is SEO? How to rank a website in Google and Yandex](/en/blog/what-is-seo/) is also useful.

## More on this topic

- [AI-written SEO articles: Google's rules and a quality checklist](/en/blog/ai-seo-articles/)
- [GEO: getting your business into ChatGPT and Google AI answers](/en/blog/geo-ai-search-visibility/)
- [Google Search Console guide for business owners](/en/blog/google-search-console-guide/)
