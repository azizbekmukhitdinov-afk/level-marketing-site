---
title: Birthday marketing campaigns: dates, offers and message templates
description: Birthday campaigns for customers: collecting dates with consent, a 7-days-before-and-after window, offers by niche, message templates and measuring real impact.
date: 2026-12-01
slug: birthday-marketing-campaigns
type: article
tags: birthday marketing, loyalty, CRM, repeat sales
key: tugilgan-kun-aksiyasi
rubric: sotuv
---

A birthday is the most natural reason to message a customer: they expect to hear from you, they are in a festive mood and ready to spend on themselves and the people close to them. Yet in many businesses the campaign is a single text saying "Happy birthday! Enjoy 10% off", and nobody measures what it did. Here is how to collect dates, when to write, what to offer, and how to tell whether the campaign actually made money.

## Why birthday campaigns work

A normal broadcast goes to everyone at once and reads as "more advertising". A birthday message is personal: it has a reason and arrives once a year. That is why it gets more attention than usual.

There are three reasons:

- **The timing is right.** People prepare for the day: they book a table, look for a gift, an outfit or a treatment. Your offer arrives when the need already exists.
- **The reason is clear.** The customer does not wonder "why am I getting a discount?". Unlike a general sale, it does not damage trust in your prices — see our piece on [sales discount policy](/en/blog/sales-discount-policy/).
- **Costs stay under control.** You give the offer not to your whole base but to roughly one twelfth of it each month.

But the campaign only works under two conditions: your database really contains birthdays, and you measure results against a control group. Otherwise you may be handing gifts to people who would have come anyway.

## Collecting dates with consent

A date of birth is personal data. Under Uzbekistan's Law No. ZRU-547 "On Personal Data", collecting it requires the data subject's consent, obtained in a form that can be proven ([lex.uz](https://lex.uz/docs/4396419)). In addition, since 1 November 2026 advertising SMS and calls require the subscriber's prior consent ([lex.uz](https://lex.uz/docs/8329406)). More detail: [customer database and personal data](/en/blog/customer-database-personal-data-uzbekistan/) and [SMS advertising rules](/en/blog/sms-advertising-rules-uzbekistan/).

Practical rules:

- **Ask only for day and month.** You do not need the year for the campaign. Less data means less risk, and customers answer more easily.
- **Ask for consent separately.** "I agree to receive birthday greetings and a gift" — a separate checkbox that is not pre-ticked, or a button in the bot.
- **Record when and where consent was given.** Your CRM needs "consent date" and "source" fields.
- **Explain why.** A note like "so we can give you a birthday gift" noticeably increases the number of answers.

| Channel | How to ask | Watch out for |
|---|---|---|
| Till / reception | A short form or tablet after the first purchase | Make the question part of the front-desk standard |
| Telegram bot | A sign-up step: "Your birthday (dd.mm)" | A bot can only message people who pressed Start |
| Lead form / website | An optional field | A required field cuts the number of leads |
| Loyalty card | When the card is activated | Put the consent wording in the programme rules |

One important technical detail: a Telegram bot cannot message a user first — the customer must have started the bot themselves ([core.telegram.org](https://core.telegram.org/bots)). That makes the bot the most convenient place to collect dates: you can send the greeting from the same place later.

## The timing window: 7 days before and 7 days after

Sending the message exactly on the birthday is a common mistake. By then the celebration is already planned: the restaurant booked, gifts bought. So tie the campaign to a window, not a single day.

| When | Message | Goal |
|---|---|---|
| D−7 | "Your big day is coming, we've prepared a gift" | Catch the planning stage |
| D0 | A short, warm greeting, with no selling or just a gift reminder | Relationship |
| D+5 | "Your gift is valid for 2 more days" | Bring back the latecomers |

The offer is valid from D−7 to D+7, so 14 days. That is enough for the celebration to fall on a weekend and for the customer to meet friends. A longer period turns it into a "permanent discount"; a shorter one means many people miss it.

Do not send more than three messages. Overdoing bot broadcasts leads to blocks — we covered this in [Telegram bot broadcast rules](/en/blog/telegram-bot-broadcast-rules/).

## Offers by niche

The best offer is not a percentage discount but a gift that gives the customer a reason to come and costs you little. High value to them, low cost to you.

| Niche | Offer | Why it works |
|---|---|---|
| Restaurant, café | A cake or dessert with a table booking for 4+ | The average bill grows with the group |
| Beauty salon | A free add-on treatment with the main service | Fills empty slots |
| Clothing store | A fixed amount off a purchase above a threshold | The threshold protects margin |
| Clinic, dentistry | A gift towards a preventive check-up or hygiene | Starts a new visit and treatment |
| Fitness club | A free guest day for a friend | A new customer comes too |
| Flowers and gifts | A reminder service for loved ones' birthdays | Several dates from one customer |

Rule: instead of a percentage, give a fixed gift or amount with a minimum spend. "20% off" on an expensive purchase becomes a large cost, whereas "50,000 soums off a purchase of 200,000 or more" is a cost you know in advance.

## Message templates

The call to action in the templates is a link or a booking button. Do not ask people to type a code word in comments: it makes the action harder and breaks tracking.

**D−7 (Telegram bot):**

> Hello, Dilnoza! Your birthday is a week away — happy birthday in advance. We've prepared a gift: 50,000 soums off a purchase of 200,000 soums or more. Valid until 8 December. To claim it, tap the "Book" button below.

**D0 (short greeting):**

> Dilnoza, happy birthday! Wishing you health and joy. Your gift is still waiting for you — it's valid until 8 December.

**D+5 (reminder):**

> Dilnoza, your gift is valid for 2 more days. Pick a convenient time here: [link].

For SMS, shorten the text to name, gift, deadline and link. Give each customer a personal promo code (for example, BD-4821) so you know exactly who came.

## The maths: an illustrative example

The figures are an illustrative example; your business will differ.

A beauty salon has 4,000 customers in its database, 2,400 of them with a birthday and consent on file. About 200 people have a birthday each month.

| Metric | Value |
|---|---|
| Birthdays this month | 200 |
| Control group (no messages), 10% | 20 |
| Received messages | 180 |
| Redeemed the gift | 36 (20%) |
| Came on their own from the control group | 1 (5%) |
| Would have come anyway (180 × 5%) | 9 |
| Incremental visits | 36 − 9 = 27 |

The average bill is 350,000 soums with a 45% gross margin, so 157,500 soums per visit. The gift costs 50,000 soums. Profit per incremental visit is 107,500 soums; for 27 visits, 2,902,500 soums. Subtract the gifts given to the 9 people who would have come anyway: 9 × 50,000 = 450,000 soums. The result is about 2.45 million soums of extra profit a month, close to 29 million a year.

Without a control group you would have credited all 36 visits to the campaign and overstated its effect by almost 30%.

## Measuring results

Your CRM needs these fields: birthday (dd.mm), consent date, group (message / control), promo code, redemption date and bill amount.

Check four numbers every month:

- **Redemption rate** — redeemed / received a message.
- **Incremental effect** — the difference between the message group and the control group.
- **Average bill** — campaign bills versus normal bills.
- **Unsubscribes and blocks** — if they rise, change the number or tone of messages.

A bonus metric is a repeat visit within the next 60 days. A birthday campaign can wake up a dormant customer, and it pairs well with [customer reactivation](/en/blog/customer-reactivation-calls/).

## Common mistakes

- **A one-day offer.** Customers have no time to change their plans.
- **The same 10% for everyone.** Expensive on big purchases, unnoticed on small ones.
- **Writing dates down by hand at the till.** Paper forms never reach the CRM, so nothing is automated.
- **A gift with an asterisk.** Lots of conditions and exclusions spoil the good feeling.
- **Measuring without a control group.** The campaign looks more profitable than it is.

## Questions and answers

### Should we ask for the year of birth?

Not for the campaign. Age can be useful for segmentation, but every extra field lowers response rates and increases the amount of personal data you store. Start with day and month.

### What if a customer gives a false date?

It rarely happens, and the gift comes once a year. Allow the date to be changed only once a year, and for expensive gifts you can ask for an ID.

### What if we have few birthdays in the database?

Run one campaign: "Tell us your birthday and we'll prepare a gift", with a link to the bot. Add the birthday question to the till staff's standard. Within a few months the database fills up noticeably.

### Does a birthday campaign replace a loyalty programme?

No, it is part of a [loyalty programme](/en/blog/loyalty-program/). The programme gives a regular reason to come back; the birthday is a personal reason once a year.

## Conclusion

A birthday campaign is a low-cost, automatable repeat-sales channel. Collect dates with consent, use a 14-day window and three messages, give a fixed gift instead of a percentage, and measure the result against a control group. Level Marketing offers a free audit of your customer base and repeat sales — we'll work out together which campaign will earn you the most.

## More on this topic

- [Repeat sales and LTV: more revenue from existing customers](/en/blog/repeat-sales-and-ltv/)
- [Types of customers: new, repeat, loyal — how to work with each](/en/blog/types-of-customers/)
- [Cashback marketing: mechanics, maths and how it beats discounts](/en/blog/cashback-marketing/)
