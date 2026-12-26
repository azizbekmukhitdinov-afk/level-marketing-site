---
title: How to plan delivery routes with AI: a small shop method
description: How to plan delivery routes with AI: the order table, time windows, prompts to copy and a fuel saving calculation in so‘m for a shop in Tashkent.
date: 2026-12-27
slug: how-to-plan-delivery-routes-with-ai
type: article
tags: AI, delivery, logistics, route planning
key: ai-bilan-yetkazib-berish-marshrutini-rejalashtirish
rubric: biznes
cohort: biz3
---

To plan delivery routes with AI, give it order locations, time windows and vehicle capacity, and ask it to split orders between couriers and propose a visiting sequence. A chatbot is good at grouping stops and checking constraints; real road distances and traffic must come from a mapping service.

## Chatbot, map app or routing software

They solve different problems. A chatbot does not measure roads, so any kilometres it quotes are a guess.

| Tool | What it does | When it is enough |
|---|---|---|
| Chatbot such as ChatGPT | groups by district, checks constraints | 10–20 orders a day, one courier |
| Map app | shows the real path and time | confirming each route |
| Routing software | optimises many vehicles and windows | dozens of daily stops, several vehicles |

Before choosing software, check the price on its official page and test its Uzbekistan map coverage in a trial.

## Preparing the order table

Each row needs what is required to plan the stop, not the customer's personal profile:

| Order | District, landmark | Window | Volume | Payment |
|---|---|---|---|---|
| B-101 | Chilonzor, near the metro | 10:00–13:00 | 2 boxes | cash |
| B-102 | Yunusabad, opposite a school | 14:00–18:00 | 1 box | prepaid |
| B-103 | Sergeli, by the market | any | 4 boxes | cash |

An order number replaces the name and phone. Give the location as a landmark and keep the exact pin in the courier system.

## Prompts to copy

State where the warehouse is, the working hours and every limit:

1. "Split these orders between two couriers. The warehouse is in Yakkasaray. No more than 20 boxes per vehicle. Keep neighbouring districts on one route."
2. "Build a visiting order that respects the time windows. List separately any order that cannot fit."
3. "Do not invent distances. Propose a sequence by district; I will send minutes from the map next."
4. "If we run late, which customers should be warned? Draft a short message."

Example result (illustrative): "Courier 1: Chilonzor → Sergeli, 9 stops. Courier 2: Yunusabad → Mirzo Ulugbek, 8 stops. B-117 does not fit its window."

## From Level Marketing's experience: match ad geography to delivery

Level Marketing is a Tashkent agency trusted by more than 30 brands, with over 20 projects in furniture, interiors and home goods. In our ad accounts, a lead for ready-made furniture or mattresses costs between $0.2 and $3, while the average across the whole furniture category is $4.39. In most niches, showing ads to Tashkent alone costs more than targeting the whole country. Cheaper enquiries may therefore come from the regions, yet serving them costs something different. Limit ad delivery to places you can actually reach, and state the delivery charge by region in the ad or in your first reply. We can compare your ad areas with your routes [in a free audit](/en/request/).

Review this monthly, because the set of districts that order from you can shift with the season.

## Calculating the saving in so‘m

Saving = (old distance − new distance) ÷ 100 × fuel use per 100 km × fuel price. Illustrative example: daily driving falls from 120 to 96 km, the vehicle uses 10 litres per 100 km and a litre is assumed to cost 13,000 so‘m.

| Measure | Before | After |
|---|---|---|
| Distance | 120 km | 96 km |
| Fuel | 12 l | 9.6 l |
| Daily cost | 156,000 so‘m | 124,800 so‘m |

The difference is 31,200 so‘m a day, or 811,200 so‘m over 26 working days. Courier time and late arrivals are not included, so track them separately and use your own fuel price.

## Checking the route

Open every suggested route on a map and look at the time. A chatbot may not know about bridges, one-way streets or truck restrictions. In the first week, record planned and actual times, then add the average time spent at a stop to your prompt. For districts that do not justify your own courier, see [Fargo delivery for business: rates, COD and pickup points](/en/blog/fargo-for-business/). Broader options are compared in [Delivery for an online store: couriers, post and pickup points](/en/blog/ecommerce-delivery-options/).

## Time windows and order priority

A route should not only be short but also arrive when promised. Give every order a priority and ask ChatGPT to respect it.

| Priority | Type of order | How to place it |
|---|---|---|
| 1 | fixed time (office, wedding, opening) | first, fitted to the window |
| 2 | cash on delivery, customer waiting | in the confirmed window |
| 3 | flexible time | fills the gaps |

Avoid promising a window shorter than two hours; morning and evening traffic in Tashkent can break a plan, and your own records show which hours. Close orders in the evening, build the route, check it on a map and let the courier mark actual times. After a week, give those notes to the model and ask which districts are always late.

## Questions and answers

### Will ChatGPT find the shortest route?
There is no guarantee without map data. It offers a sensible grouping; confirm distances in a mapping service.

### When should the courier call the customer?
Confirming the window before setting off helps reduce refusals. See [Cash on delivery: what refusals cost and how to reduce them](/en/blog/cash-on-delivery/).

### Can I start with one courier?
Yes. Work with a table and a prompt for a week, and move to software when order volume grows.

## Conclusion

A clean table, explicit limits and a map check are a solid start for a small shop. Which areas are worth advertising to is something we can work out together in an audit.

## More on this topic

- [Delivery for an online store: couriers, post and pickup points](/en/blog/ecommerce-delivery-options/)
- [Cash on delivery: what refusals cost and how to reduce them](/en/blog/cash-on-delivery/)
- [Fargo delivery for business: rates, COD and pickup points](/en/blog/fargo-for-business/)
