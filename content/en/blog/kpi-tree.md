---
title: KPI tree: break revenue into drivers and find the weak branch
description: How to build a KPI tree: split revenue into traffic, conversion, average order and frequency, give every branch an owner and find the weakest link in money terms.
date: 2026-12-01
slug: kpi-tree
type: article
tags: KPI, analytics, management, sales
key: kpi-daraxti
rubric: biznes
---

"Revenue is 20% below plan" is a fact, not a decision. Who is responsible, and what needs fixing: the ads, the sales team, the price? A KPI tree answers that question. It breaks one big number into the smaller numbers that produce it, assigns an owner to each branch and shows where the problem is in soums. This article explains how to build the tree, how to assign owners and how to find the weakest branch.

## What a KPI tree is

A KPI tree breaks the main metric (usually revenue or profit) into several levels of drivers using formulas. Each level fully explains the one above: multiply or add the numbers below and you get the number above.

We explained what a KPI is in [What is a KPI?](/en/blog/what-is-kpi/). The difference with a tree is that the metrics aren't a separate list but a connected system. So "conversion fell by 2 points" immediately becomes "that cost us this many soums a month".

## The core formula: four revenue drivers

For most businesses the top of the tree looks the same:

**Revenue = Number of customers × Average order × Purchase frequency**

And the number of customers in turn:

**Customers = Traffic (or leads) × Conversion rate**

But a single formula mixes new and returning customers. They have different drivers and different owners, so it helps to split the tree in two at the first level:

| Level | New customer branch | Returning customer branch |
|---|---|---|
| 1 | Revenue from new customers | Repeat revenue |
| 2 | Leads × Conversion × Average order | Active base × Return rate × Repeat order |
| 3 | Leads = Budget / CPL | Active base = buyers from past periods |
| 3 | Conversion = reached × meeting × closed | Return rate = reminders, offers, service |

There's usually no need to go below the third level: nobody reads a tree deeper than 3–4 levels. How to calculate and raise the average order is covered in [Average order value (AOV)](/en/blog/average-order-value-aov/), and the returning branch in [Repeat sales and LTV](/en/blog/repeat-sales-and-ltv/).

## Additive and multiplicative links

A tree has two types of links, and the difference matters:

- **Additive:** Revenue = new + repeat. Growth in one branch doesn't depend on the other.
- **Multiplicative:** Customers = leads × conversion. Here each factor amplifies or cancels the effect of the other.

An important consequence of a multiplicative chain: raising leads by 10% and raising conversion by 10% have the same effect on the branch result. So choosing a driver isn't a question of "which matters more" but "which is cheaper and faster to raise by 10%". Answering leads faster is often cheaper than increasing the ad budget.

## An owner for every branch

The main value of the tree is a clear split of responsibility. The rule: every node has **one** owner. A metric with two owners has no owner.

| Node | Owner | What they control |
|---|---|---|
| Revenue | business owner / director | the whole tree, resource allocation |
| Leads, CPL | head of marketing / agency | channels, creatives, budget |
| Conversion | head of sales | response speed, script, follow-up |
| Average order | head of sales + product lead | pricing, bundles, upsells |
| Return rate | customer care lead | reminders, service, loyalty |

Derive employees' personal KPIs from this tree, so that everyone's bonus is linked to the shared result. More on that in [KPIs for employees](/en/blog/kpis-for-employees/). Push plan numbers down from the top of the tree, from the revenue target to the number of leads, just as when [building a sales plan](/en/blog/sales-plan/).

## Illustrative example: finding the weak branch in money terms

Illustrative example. A furniture store's monthly revenue plan is 600 million soums; actual revenue is 480 million soums. Plan and actual across the tree:

| Node | Plan | Actual | Variance, % |
|---|---|---|---|
| Leads | 1,000 | 1,000 | 0% |
| Lead-to-sale conversion | 10% | 8% | −20% |
| New customers | 100 | 80 | −20% |
| Average order (new) | 5 mln | 5 mln | 0% |
| Revenue from new customers | 500 mln | 400 mln | −20% |
| Active base | 500 | 500 | 0% |
| Return rate | 5% | 4% | −20% |
| Repeat purchases | 25 | 20 | −20% |
| Repeat order | 4 mln | 4 mln | 0% |
| Repeat revenue | 100 mln | 80 mln | −20% |
| **Total revenue** | **600 mln** | **480 mln** | **−20%** |

Two nodes show the same −20% variance: conversion and return rate. But their money impact is different:

- Conversion: (8% − 10%) × 1,000 leads × 5 mln = **−100 million soums**
- Return rate: (4% − 5%) × 500 × 4 mln = **−20 million soums**

So the weakest branch is conversion in the new customer branch, and its owner is the head of sales. The ads hit their plan this month: 1,000 leads. Without the tree, the first reaction is often "the ads don't work, let's cut the budget" — which then reduces leads next month as well.

The next step is to open the conversion node one level down: what share of leads got a reply within 30 minutes, how many conversations happened, how many reached a meeting. That's usually where the cause shows up.

## Finding the weak branch: 4 steps

1. **Write down plan and actual for every node.** A node without a plan can't be judged — at minimum you need the same month last year for comparison.
2. **Calculate variance in percent.** This shows which node is "sagging".
3. **Convert variance into soums.** This shows which node is costing the most. Decisions are made on soums, not percentages.
4. **Open the most expensive node one level down** and agree on one specific action with its owner: who, what, by when.

How to keep a plan vs actual table every month is covered in [plan vs actual analysis](/en/blog/plan-vs-actual-analysis/), and the reverse calculation from a revenue goal in [funnel math](/en/blog/funnel-math-from-revenue-goal/).

## Building the tree in one day

- **Hour 1. Choose the root.** Revenue or contribution margin — one of them. The period is a month.
- **Hour 2. Split into two branches** and open each with a formula to the second level. The formula is easy to check: plug in last month's actual numbers — multiplying the lower ones should give the upper one. If it doesn't, a driver is missing or the data is wrong.
- **Hour 3. List the data sources.** Leads come from the ad account and CRM, conversion from the CRM, order value from the till or accounting. Calculate a node without a source by hand for now, but mark it as such.
- **Hour 4. Assign owners** and agree plan numbers with them. If an owner doesn't agree with the plan for their node, it isn't a plan but an order.
- **Once a month.** Fill in plan vs actual, calculate variance in soums and agree on one action for the most expensive node — 30–40 minutes.

An important nuance: the tree doesn't answer "why", only "where". Finding the cause is the node owner's job.

## Mistakes when working with the tree

- **A tree that's too deep.** Nobody reads a 40-node tree. Keep 3–4 levels at the top and open the relevant branch downwards when you're looking for a problem.
- **A link without a formula.** An arrow "followers → revenue" is drawn, but there's no formula. Such a node doesn't belong in the tree — it's a separate metric to monitor.
- **A node with two owners.** "Conversion belongs to marketing and sales" means it belongs to nobody.
- **Looking only at percentages.** A large variance in a small branch can cost less than a small variance in a big one.
- **Rebuilding the tree every month.** Keep the structure stable for at least six months, otherwise you can't compare months.

## Questions and answers

### How does a KPI tree relate to a North Star metric?

The North Star can be the root of the tree or a node close to it. The tree shows what moves that main number. More in [North Star metric](/en/blog/north-star-metric/).

### Should I start with profit instead of revenue?

If margins differ a lot between products, yes: put contribution margin at the root and track "margin per customer" instead of average order. A revenue tree is enough to start with.

### Does a small business with a team of 5–10 need this?

Yes, just simpler: 2 levels and 5–6 nodes. One person can own several nodes; what matters is that every node has a known owner.

### Where is it convenient to keep the tree?

Google Sheets is enough: one tab with the tree and formulas, another with the monthly plan and actuals. A one-page view for the owner is covered in [Business owner dashboard](/en/blog/business-owner-dashboard/).

## Conclusion

A KPI tree turns the worry "revenue is down" into a specific decision: "conversion cost us 100 million soums, the owner is the head of sales, the action is a reply within 30 minutes". You can build it in a day, and its value shows up in every monthly review. At Level Marketing's free audit we'll look at your ad and sales numbers with this logic and find together the branch that is losing the most money.

## More on this topic

- [What is a KPI? Key metrics for marketing and sales](/en/blog/what-is-kpi/)
- [North Star metric: one key number for a small business](/en/blog/north-star-metric/)
- [Sales plan: how to build one from a revenue target back to leads](/en/blog/sales-plan/)
