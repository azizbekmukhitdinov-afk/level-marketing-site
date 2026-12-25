---
title: What is the Pareto principle? The 80/20 rule with numbers
description: What the Pareto principle is and how to test the 80/20 rule on products, customers and ads, with a filled table in so‘m, a formula and a decision list.
date: 2026-12-25
slug: what-is-the-pareto-principle
type: article
tags: Pareto principle, 80/20 rule, analysis, sales
key: pareto-tamoyili-nima
rubric: biznes
cohort: biz
---

The Pareto principle is the observation that a large share of results often comes from a small share of causes, commonly called the 80/20 rule. For example, a few products or customers may bring most of the revenue. It is not an exact law, but a hypothesis worth testing on your own data.

## Where the Pareto principle comes from

The Italian economist Vilfredo Pareto noticed at the end of the 19th century that most land in Italy belonged to a small share of the population. The quality specialist Joseph Juran later applied the idea to production as the "vital few and trivial many". The figures need not be 80 and 20: 70/30 or 90/10 are also possible.

## How to run a Pareto analysis

It takes five steps and works in ordinary Google Sheets. Share formula: item share = item revenue ÷ total revenue × 100%, then add the shares cumulatively.

1. Collect a list of products or customers.
2. Enter revenue or profit for each.
3. Sort from largest to smallest.
4. Calculate the cumulative share.
5. Mark rows until the cumulative share reaches 80%.

## Example: a confectionery's monthly revenue

The figures are an illustrative example for a confectionery in Fergana.

| Product group | Revenue, so‘m | Share | Cumulative |
|---|---|---|---|
| Custom cakes | 48,000,000 | 48% | 48% |
| Sweets for weddings and events | 30,000,000 | 30% | 78% |
| Daily baked goods | 10,000,000 | 10% | 88% |
| Gift sets | 7,000,000 | 7% | 95% |
| Other (8 items) | 5,000,000 | 5% | 100% |

Two groups bring 78% of revenue. Before acting, check profit too, because a big seller may have a thin margin. A [profitability calculation](/en/blog/what-is-profitability-ratio/) will show it.

## From Level Marketing's experience: uneven ad results

Level Marketing is an agency in Tashkent that has managed more than 600,000 dollars of budgets in Meta ad accounts. Across our ad accounts the average lead cost varies sharply by niche: about $0.49 in medicine, $1.59 in education and $4.39 in furniture and interior. These are lead-form advertising figures, not sales.

The practical rule is not to trust one overall average, and to read results separately by audience, region and ad. In education, for instance, the average is $1.27 in Tashkent and $2.13 in the regions. We compared about 3,000 of our own ad videos by hook rate, hold rate and lead cost, so we also advise measuring creatives one by one.

We can check together which part of your campaign delivers in a [free audit](/en/request/).

## Decision table after the analysis

A ranked list changes nothing by itself; each group needs an action.

| Group | Sign | Decision |
|---|---|---|
| High revenue, good profit | Main driver | Strengthen ads and stock |
| High revenue, low profit | Keeps you busy | Review price or costs |
| Low revenue, good profit | Hidden chance | Test a separate offer |
| Low revenue, low profit | Dead weight | Consider cutting |

To split customers in more depth use [RFM analysis](/en/blog/rfm-analysis/), and for products [ABC analysis](/en/blog/abc-analysis/), which applies the same idea with three categories.

## When to be careful

Pareto describes past data and does not guarantee the future. A low-revenue item may be what brings people into the shop, a new product may still be growing, and seasonal goods are misjudged from one month. Compare several months. You can analyse your time the same way and combine it with the [Eisenhower matrix](/en/blog/what-is-the-eisenhower-matrix/).

## Google Sheets formulas

With names in column A and revenue in column B, three formulas are enough. Sort by column B from largest to smallest, then:

| Column | Formula (row 2) | What it calculates |
|---|---|---|
| C: share | =B2/SUM($B$2:$B$100) | The row's part of total revenue |
| D: cumulative share | =SUM($C$2:C2) | Running total down to this row |
| E: label | =IF(D2<=0.8,"core","rest") | Rows up to the 80% line |

Format C and D as percentages. Depending on your locale, the separator may be a semicolon.

## Other places to use it

The analysis also works for complaints, returns and delivery delays. In an illustrative shop where 41 of 60 monthly complaints are about late delivery, the courier schedule is the place to start. Test a change for a month before dropping any product, and alter one thing at a time.

## How often to repeat the analysis

A one-off calculation ages quickly. Update it every quarter and check whether groups have swapped places. Count holiday months such as Navruz, 8 March and New Year separately, or temporary demand will look like a permanent driver. Show the team one page with the group to strengthen, the owner and the next review date.

## Questions and answers

### Is the 80/20 ratio always true?
No. It is a rough observation. Rely on the ratio your own data shows.

### What if I have little data?
Start recording sales by product and source. After a few months you will be able to compare.

### Should I rank by revenue or profit?
Calculate both. The order by profit often differs from the order by revenue.

### How is Pareto different from ABC analysis?
Pareto is a general observation, while ABC is a specific method that splits a list into A, B and C groups by share.

## Summary

The Pareto principle points attention to the part that brings the most result. Begin with one month of sales, then account for profit and season. If your ad spend is unevenly effective, book a free audit.

## More on this topic

- [ABC analysis: a 10-product example with Sheets formulas](/en/blog/abc-analysis/)
- [What is the Eisenhower matrix? Four boxes and an example](/en/blog/what-is-the-eisenhower-matrix/)
- [What is time management? Methods, example and weekly plan](/en/blog/what-is-time-management/)
