---
title: Meta special ad categories: credit, jobs, housing and politics
description: What Meta special ad categories are, which businesses they cover, what changes in targeting, and when an advertiser in Uzbekistan should declare a category.
date: 2026-12-01
slug: meta-special-ad-categories
type: article
tags: paid social, meta ads, special ad categories, ad policy
key: meta-maxsus-toifalar
rubric: target
---

When you create a campaign in Ads Manager, the first screen has a field called Special Ad Categories. Many people scroll past it without reading, while others tick it "just to be safe" and then wonder why their audience suddenly became so broad. This article covers which businesses fall into these categories, what exactly changes in targeting, and how a business in Uzbekistan should decide.

## What special categories are and why they exist

Meta treats some kinds of ads separately because they affect a person's life opportunities: getting a job, finding a home, getting a loan or a financial service. If such an ad is shown only to men, or only to people aged 25–35, everyone else never learns about the opportunity. So in these categories Meta restricts targeting settings that could lead to discrimination. The underlying rule is in Meta's [discriminatory practices policy](https://transparency.meta.com/policies/ad-standards/unacceptable-content/discriminatory-practices/).

The current list of categories (per the [Meta Marketing API documentation](https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category)):

| Category | What it covers | Examples in Uzbekistan |
|---|---|---|
| Financial products and services | Loans, credit cards, banking, insurance, investments | Bank card, microloan, car loan, installment plan |
| Employment | Job openings, hiring, career opportunities | Recruiting agency, a company's vacancies |
| Housing | Selling and renting homes, mortgages, home insurance | New residential complex, realtor listings |
| Social issues, elections or politics | Contested public topics, election ads, political calls to action | Civic initiative, environmental campaign |

The third category used to be called simply "Credit". In January 2025 Meta replaced it with the broader "Financial products and services", which now covers banking, insurance and investment services as well as credit.

## What changes in targeting

For the financial, employment and housing categories, Meta's documentation lists these restrictions:

| Setting | Regular campaign | Special category |
|---|---|---|
| Age | Any range | Generally fixed at 18–65+ |
| Gender | Men, women or all | All only |
| Location | City, district, pin, radius | Minimum radius, no exclusions |
| Detailed targeting | Interests, demographics, behaviours | Approved interests only, no exclusions |
| Lookalike | Available | Not available |
| Custom audiences | Available | Available with limits |

In practice this means you can no longer build a precise segment such as "women aged 25–40 in Tashkent interested in parenting". The audience becomes broad, and the creative, copy and form do the filtering.

The social issues and politics category works differently. It checks the advertiser rather than the targeting: in many countries you must complete Meta's authorization and add a "Paid for by" disclaimer to the ad. Requirements vary by country, and the list is kept in [Meta's rules on social issue and political ads](https://transparency.meta.com/policies/ad-standards/SIEP-advertising/SIEP/).

## Is it mandatory for a business in Uzbekistan

This is where most of the confusion lies. According to Meta's documentation, the strict restrictions in the financial, employment and housing categories are mandatory for businesses located in the US, Canada or Europe, or reaching audiences there. Advertisers outside these regions can choose whether to opt in.

That leads to three practical rules:

- **If your ads target only Uzbekistan**, Meta does not require you to declare the financial, employment or housing category. That does not mean ad policy no longer applies: discriminatory copy and references to "personal attributes" will still be rejected.
- **If your audience includes the US, Canada or Europe** (for example, selling Tashkent apartments to the diaspora abroad, or job offers for work in Europe), you must declare the category. Without it the ad will be rejected or stopped later.
- **Social and political topics** are a separate case. If your ad touches a contested public topic, Meta may classify it into this category and require authorization. Check the current requirement in Meta's help centre each time.

Local law applies too. Uzbekistan's legislation sets its own requirements for credit and installment ads; we covered them in detail in our articles on the [loan advertising risk warning](/en/blog/loan-advertising-risk-warning-uzbekistan/) and [installment advertising rules](/en/blog/installment-advertising-rules/). A Meta category does not replace those requirements.

## Is opting in voluntarily worth it

Some media buyers reason: "it's a financial topic anyway, let's tick it". You need to weigh both sides.

**The upside:** review is more predictable and the compliance risk is lower. If the business later expands to foreign audiences, the campaigns are already set up correctly.

**The cost:** you lose age, gender and lookalikes. For example, a lender that only serves customers aged 21 and over will pay to reach 18–20 year-olds as well.

Decision rule: if the audience is entirely in Uzbekistan and the ad content complies with policy, you can run without the category, but build targeting so it does not discriminate. If a foreign audience is added or Meta asks you to declare a category, declare it right away.

## How to work with restricted targeting

Once a category is declared, you filter the audience with other tools instead of settings.

**1. Creative is the main filter.** The algorithm learns whom to show the ad to from who responds. In a job ad, show the role, location, salary range and schedule in the first seconds. People who do not fit will scroll past on their own.

**2. Form questions.** One or two precise questions in the lead form cut out low-quality leads; see our article on [lead form questions](/en/blog/lead-form-questions/). Note that forms in special categories may limit collecting data such as age or gender, so build questions around skills or needs.

**3. Location.** Work at city or region level. Pinpoint district targeting is often not available in these categories.

**4. Custom audiences.** Website visitors and engagement audiences work with limits, but lookalikes do not. So building your own warm audience matters more.

## A worked example

Illustrative example. A recruiting agency in Tashkent advertises a warehouse worker vacancy. Budget: 6,000,000 soums a month.

| Metric | Precise targeting (if allowed) | With special category |
|---|---|---|
| Audience | Ages 22–45, men | 18–65+, all |
| Cost per lead | 15,000 soums | 11,000 soums |
| Leads | 400 | 545 |
| Share of suitable candidates | 30% | 18% |
| Suitable candidates | 120 | 98 |
| Cost per suitable candidate | 50,000 soums | 61,000 soums |

In the broad audience a lead is cheaper but a suitable candidate costs more. The agency reworked the creative: the opening of the video shows working conditions, shifts and the heavy-lifting requirement, and the form gained the question "Do you have warehouse or cargo-handling experience?". The suitable share rose to 26%, about 140 candidates at around 43,000 soums each. The takeaway: with restricted targeting, results depend on how precise the message is, not on settings. More on job ads in our article on [recruiting agency marketing](/en/blog/recruiting-agency-marketing/).

## Common mistakes

- **"It mentions credit, so it needs the category."** A furniture store's installment promotion may be a product ad, not a financial service. Look at what the core offer is.
- **Declaring a category and then removing it.** After launch the category either cannot be changed or learning restarts. Create a new campaign instead.
- **Referring to personal attributes.** Questions like "Are you in debt?" or "Lost your job?" are rejected regardless of category.
- **Discriminatory job copy.** "Women under 30 only" breaks Meta's policy and is risky under labour law.
- **Pinpoint district targeting in real estate.** If the category is mandatory, that setting will not work. For housing ad strategy, see our article on [real estate agency marketing](/en/blog/marketing-a-real-estate-agency/).

## Pre-launch checklist

| Question | If yes |
|---|---|
| Is the offer credit, banking, insurance or investment? | Financial category may apply |
| Is it a job opening or hiring? | Employment category may apply |
| Is it about selling or renting homes, or a mortgage? | Housing category may apply |
| Does the audience include the US, Canada or Europe? | Category is mandatory |
| Does it touch a social or political topic? | Check the authorization requirement |
| Does the copy refer to personal attributes? | Rewrite the copy |

## Questions and answers

### Will my account be blocked if I don't declare a category?

Not declaring a category for financial, job or housing ads aimed only at Uzbekistan is not in itself a reason for a block. But if the content breaks policy, or the audience includes regions where the category is mandatory, the risk of rejection and restrictions grows.

### Can I change the category after launch?

The safe route is to create a new campaign. Changing the category in a live campaign forces broader targeting, and results can no longer be compared.

### Does a social project or charity fall into the political category?

If the ad is about a contested public topic, it can. A simple fundraiser or event announcement does not always. Check the current list in Meta's help centre before launch.

### Does Advantage+ audience work in a special category?

Targeting in a special category is already broad, so the difference is smaller. The main work stays with the creative and the form.

## Conclusion

A special ad category is not a penalty, just different rules. In financial, job and housing ads you filter the audience with a precise message, the right form and warm audiences rather than settings. For a business in Uzbekistan the key questions are whether the audience includes regions where the category is mandatory and whether the content complies. If you are not sure your campaigns are set up correctly, request a free audit from Level Marketing and we will review the account and point out the risky spots.

## More on this topic

- [Ad account blocked: what to do and how to prevent it](/en/blog/ad-account-blocked/)
- [Advantage+ audience: when broad targeting works and when not](/en/blog/advantage-plus-audience/)
- [Advertising law in Uzbekistan 2026: bans, fines, changes](/en/blog/advertising-law-uzbekistan/)
