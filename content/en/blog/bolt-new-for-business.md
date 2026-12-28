---
title: Bolt.new for business: prototypes, tokens and limits
description: What Bolt.new is, plans and tokens as of December 2026, how to build a calculator or mini-CRM prototype, and what the limits and security risks are for business owners.
date: 2026-12-10
slug: bolt-new-for-business
type: article
tags: bolt new, ai app builder, prototype, tokens, no-code
key: bolt-new-biznes-uchun
rubric: biznes
---
Bolt.new is an AI builder that runs right in the browser: you write in plain language, and it generates the code for a site or app, connects a database and publishes the result. There is nothing to install. For business it is useful mainly for quick prototypes, calculators and internal dashboards.

## What Bolt.new is and what it builds

Bolt's help center describes it as a builder of websites and apps: marketing sites, portfolios, online stores, dashboards and internal tools, plus presentations (Bolt Slides). A finished project can be published as a live site and you can connect a domain you already own ([help center](https://support.bolt.new/)).

For data there is Bolt Database, and Bolt Cloud bundles hosting, databases and domains. You can also connect Supabase, but that needs a Pro or Teams plan ([Supabase docs](https://support.bolt.new/integrations/supabase)).

The product changes quickly. What follows is accurate as of December 2026; re-read the official page before any decision.

## Bolt.new plans and tokens (December 2026)

Bolt bills in tokens: every prompt and AI action uses some. From the official pricing page ([bolt.new/pricing](https://bolt.new/pricing)):

| Plan | Price per month | Tokens | Main points |
|---|---|---|---|
| Free | $0 | 1M a month; 300K a day (about 3 prompts) | public and private projects, hosting; no custom domain; files up to 10 MB |
| Pro | $25 | 10M a month with rollover; no daily limit | custom domain, Bolt badge removed, SOC 2 Type II data storage, connectors |
| Teams | $30 per seat | 10M per seat | Pro + team admin, central billing, SSO |
| Enterprise | by agreement | by usage | audit logs, dedicated infrastructure |

The 300K daily tokens on Free are gone after a couple of large prompts, so that plan is for trying, not working. For orientation: Pro $25 ≈ 310,000 soums (update at the current rate).

## Does it work in Uzbekistan, and in Uzbek or Russian

We found no list of supported countries on the official pages and nothing about Uzbekistan. We do not promise it works: sign up on Free and test, and find out beforehand whether an international card is needed for payment.

The interface and help are in English. You can write prompts in Russian or Uzbek, but proofread the resulting text yourself: Uzbek suffixes and the letters o‘ and g‘ sometimes break. A good trick is to give the structure in English and the finished text in Uzbek.

## Bolt.new for business: 3 prototypes

### 1. A price calculator

Prompt: "A calculator for an office renovation company in Tashkent: area (m²), renovation type (cosmetic, major, designer), deadline. Price = area × rate; rates in a table. After the result, a form with name and phone." The calculator gives the client a number and gives you a phone number. Ask for the rates to be stored in a separate table rather than hard-coded: when prices change, you edit the table, not the code.

### 2. A mini-CRM: a table of leads

"A lead list: name, phone, source, status (new, called, meeting, contract). Filter by status; a comment field beside each lead." This can become a starter panel for a team of 5–10 people. But leads are real customer data: until login and access rules are set up, do not treat it as finished.

### 3. A proposal generator

"I enter client name, service and price and get a neat proposal page suitable for PDF." You supply the text template; the AI only does layout and the form.

### Illustrative example: how much a mini-CRM saves

This is an illustrative example, not a real result. Suppose 20 enquiries arrive a day and a manager types each into Excel by hand: 2 minutes each, 40 minutes in total. Over a month (26 days) that is ≈ 17 hours. At 30,000 soums per working hour it is ≈ 520,000 soums. The Pro plan (≈ 310,000 soums) pays for the prototype, but only if the panel really works and the errors are fixed. To track where an enquiry came from, see [what is a lead](/en/blog/what-is-a-lead/).

## Rules for saving tokens

1. First ask for one page and one data table, then add the rest.
2. After each step check that it works; if not, write "fix only this".
3. If you cannot fix the same error in three tries, stop: every attempt costs tokens. Describe the problem differently or show it to a developer.
4. Change colours, texts and order at the end, and decide the architecture at the start.

## Your first project: 5 steps

1. **State the task in one sentence.** For example: "A renovation calculator that asks for a phone number." If it does not fit in one sentence, the task is big: split it.
2. **Prepare the data.** Rates, service list and texts should sit in a table. The AI relies on it and does not invent numbers.
3. **Give the prompt and open the result.** Check on a phone: most customers in Tashkent open pages on a smartphone.
4. **Run scenarios.** Enter at least 5 values, including 0, a very large number and an empty field.
5. **Publish and measure.** How many people came and how many filled the form: the formula is in [what is conversion rate](/en/blog/what-is-conversion-rate/).

A prototype is ready in a day, but you need a week of testing before calling it reliable. In that time the Free daily limit may stop you, so plan Pro in advance for serious work. Before launch, go through the [website design checklist](/en/blog/website-design-checklist/) and check [website speed](/en/blog/website-speed/).

## From Level Marketing's experience: revenue comes from reply speed, not from the panel

We are a marketing agency in Tashkent: 3 years of work, more than 200 projects, over $700,000 of ad budgets in Meta. Building a mini-CRM or a calculator is convenient, but we always watch one thing: what happens after an enquiry arrives.

Across our ad accounts (lead forms, periods to November 2026), a lead in B2B and production costs about $1.89 on average: $1.33 in the regions and $2.18 in Tashkent. In B2B a call button often works better than a form, so put one next to your calculator and compare the two. These are ad numbers, not sales.

Our rule is simple: reply to a lead within 30 minutes. That is how we work ourselves. In our own CRM an AI assistant reminds the team about leads with no call and checks the quality of sales calls. So build a reminder into a panel made in Bolt too: "leads whose status has not changed for 2 hours are highlighted red".

| Niche | Projects | Average cost per lead |
|---|---|---|
| B2B and production | 10+ | $1.89 |
| Real estate and construction | 10+ | $2.02 |
| Furniture and interior | 20+ | $4.39 |

When your calculator or panel is ready, [leave a request for a free audit](/en/request/): we will walk through the lead's path from ad to deal.

## Bolt.new limits and security

- **Tokens run out fast**, especially as the project grows; complex fixes are expensive.
- **Security.** AI-generated code may lack access checks. If there is customer data, show the app to a developer. These risks are covered in [what not to delegate to AI](/en/blog/what-not-to-delegate-to-ai/).
- **Privacy.** We could not confirm Bolt's policy on training from data from an official source: read the StackBlitz privacy policy and check the opt-out setting if needed ([AI and data privacy](/en/blog/ai-data-privacy/)). Do not upload real client lists to a prototype.
- **Checking results.** AI can write a calculation wrongly: test the calculator by hand on 5–10 values ([AI hallucinations](/en/blog/ai-hallucinations/)).
- **Data loss.** Connecting Supabase to a project that already has a Bolt Database replaces the connection and data may be lost, so make a copy first.

## Bolt, Lovable or v0

| Task | Choice |
|---|---|
| Calculator, table panel, quick prototype | Bolt.new |
| An app with login and database built by chat | [Lovable](/en/blog/lovable-ai-for-business/) or Bolt |
| Interface and landing page design | [v0 by Vercel](/en/blog/v0-vercel-for-business/) |

A wider comparison: [AI tools comparison for business](/en/blog/ai-tools-comparison/).

## Questions and answers

### What is Bolt.new?

A browser AI builder: you describe the task, and it generates the code for a site or app and publishes it.

### Is Bolt.new free?

There is a Free plan: 1M tokens a month and 300K a day. For your own domain and more volume you need Pro ($25 a month as of December 2026).

### Where do I log in to Bolt.new?

Through the official site bolt.new. Do not enter your password on other sites.

### Can I build a full website in Bolt.new?

Yes, for a simple site and a panel. For payments, warehouse or multi-user systems you need a developer's review. On choosing an approach see [how to build a business website](/en/blog/how-to-build-a-business-website/).

## Conclusion

Bolt.new turns an idea into a working prototype in a day, but tokens, security and mistakes remain your responsibility. Start small, do not upload real data and measure results in numbers. Whether the prototype and the ads work together is something we will look at in the free audit from Level Marketing.

## More on this topic

- [Lovable AI for business: build a site or app, prices](/en/blog/lovable-ai-for-business/)
- [v0 by Vercel for business: landing pages, credits, limits](/en/blog/v0-vercel-for-business/)
- [What AI costs a small business: seats, API and hidden costs](/en/blog/ai-costs-for-business/)
