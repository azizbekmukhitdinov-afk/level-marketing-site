---
title: How to optimize delivery routes: tools and method
description: How to optimize delivery routes: maps, routing services and developer libraries, selection criteria, a two-week trial and a savings calculation in soums.
date: 2026-12-27
slug: how-to-optimize-delivery-routes
type: article
tags: routing, courier, logistics, software, delivery
key: kuryerlar-marshrutini-optimallashtirish-dasturlari-qanday
rubric: sotuv
cohort: biz3
---

To optimize delivery routes, use one of three tool types: map apps with several stops, routing services that handle time windows and load capacity, and libraries for developers. A few addresses are fine with a map; several couriers with delivery windows justify testing a routing service.

## Which tools exist

| Group | Example | For |
|---|---|---|
| Map app | Google Maps: several destinations | 1 courier, simple run |
| Routing service | Yandex Routing (API and service) | Several couriers, time windows |
| Open library | Google OR-Tools | Developers building their own system |
| CRM or order system module | What your CRM offers | If orders already live there |

Google's help page says you can add multiple destinations in Maps for all travel modes except public transport and flights ([help](https://support.google.com/maps/answer/144339?hl=en)). Yandex Routing documentation describes route calculation for one or several couriers ([official page](https://yandex.com/dev/routing/vrp/)). OR-Tools is an open source optimisation suite with an example of routing with time windows ([Google](https://developers.google.com/optimization/routing/vrptw)). Check price, payment from Uzbekistan and map coverage on the service's own page (as of December 2026).

## Selection criteria

- Address accuracy in Tashkent and the regions.
- Time windows, weight and volume.
- Works on the courier's phone and offline.
- Uses traffic data.
- Connects to your CRM or sheet.
- Pricing per courier, order or request.
- Where customer data is stored.

A customer's phone and address are personal data: send only what is needed and read the terms.

## A two-week trial

1. Measure today: trips, km, hours, delays.
2. Give the new tool to one courier; others work as before.
3. Compare like days and districts.
4. Note the courier's remarks: wrong address, closed road.
5. Extend or try another tool based on the results.

## From Level Marketing's experience: delivery and ads in one plan

Level Marketing is a three-year-old marketing agency in Tashkent. We advise a standard of answering enquiries within 30 minutes, and a delivery plan as precise as that makes the promised window realistic. In our ad accounts a Meta lead-form lead for electronics and tools stores averaged $0.39, and a Tashkent-only audience costs more than country-wide in most niches, medicine being the exception.

Before widening your ad audience, check the delivery area and lead time: an enquiry from a region you cannot serve is money wasted. We can look at the plan in a [free audit](/en/request/).

During the trial, ask customers briefly whether the promised window held: this can matter more than saved kilometres, because repeat orders depend on it.

## Calculating savings: an illustrative example

A courier visits 25 addresses a day: 120 km now, 96 km after optimisation. Fuel use is 9 litres per 100 km at 12,000 so‘m a litre.

| Measure | Before | After |
|---|---|---|
| Distance, km/day | 120 | 96 |
| Fuel, litres | 10.8 | 8.64 |
| Fuel, so‘m/day | 129,600 | 103,680 |

The daily difference is 25,920 so‘m, or 673,920 over 26 working days for one courier. Time is saved too: 24 km at 20 km/h is 1.2 hours. If the service costs more than this, there is no net gain. Use your own figures.

## Order before software

Good software cannot fix bad data. Take an address with a landmark, check the phone, ask the time window when ordering and load the van in reverse route order, the last stop first. Splitting the city into zones is a simple, useful trick: one area per courier per shift.

## Common mistakes

- Choosing the shortest path without time windows.
- Ignoring return and loading time.
- Ignoring vehicle capacity.
- Not asking the courier's experience.

Delivery options are covered in [delivery for an online store](/en/blog/ecommerce-delivery-options/).

## Building a route by hand

A simple routine works before any software.

1. In the evening, collect tomorrow's orders and group addresses by district.
2. Mark strict time windows as anchor points.
3. Give a courier one or two neighbouring districts.
4. Order the stops as a loop and remove backtracking.
5. Leave slack every 8 to 10 addresses.
6. Send customers an approximate window in the morning.

This is enough for one or two couriers. When orders run into dozens a day and sorting takes over half an hour, think about automation. Pick orders in route order and number the boxes, and at the end of the day note addresses that always cause delay.

## Preparing the data

Any tool builds a route from what you give it. Put addresses in one format: district, street, building, landmark and recipient phone. Add a time window, rough volume and payment method to each order, and note handover minutes, which differ between a walk-up flat and an office reception.

Before the first run, check a few addresses on the map by hand, since one wrong pin sends a courier across the city. Keep corrected locations of regular customers.

## Questions and answers

### Is a free tool enough?
Often for small volumes. If manual sorting takes long, test a service.

### Do tools account for traffic?
Some do; check the description and watch it in the trial.

### Can I do it without a developer?
Yes, with services that have an interface. APIs and OR-Tools need a developer.

### May the courier change the route?
Yes, but note why; that improves the next plan.

## Conclusion

Measure kilometres and hours first, then trial one courier. Scale up if savings exceed the service's price.

## More on this topic

- [What is last-mile delivery? The costliest step](/en/blog/what-is-last-mile-delivery/)
- [Delivery for an online store: couriers, post and pickup points](/en/blog/ecommerce-delivery-options/)
- [What is logistics? Types, Incoterms, delivery cost formula](/en/blog/what-is-logistics/)
