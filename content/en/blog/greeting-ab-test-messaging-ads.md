---
title: A/B testing the greeting in messaging ads: 6 steps
description: How to A/B test the greeting in messaging ads: one creative, two different first messages, and a comparison of qualified-chat share — 6 steps, hypotheses, a table.
date: 2026-12-01
slug: greeting-ab-test-messaging-ads
type: article
tags: paid social, instagram direct, ab testing, messaging ads
key: salomlashuv-ab-testi
rubric: target
---

With click-to-Direct ads, businesses usually test creatives and audiences, but almost nobody tests the **first message** a person sees after tapping the button. Yet the greeting and the ready-made questions decide who writes, what they write and where the sales rep starts the conversation. This article shows how to A/B test the greeting in messaging ads: one creative, two first messages, and a metric that is not cost per chat but the share of qualified chats.

## Why the first message changes the outcome

When someone taps "Send message", Direct, Messenger or WhatsApp opens with a **message template** the advertiser prepared in advance. The person taps one of the ready-made questions or types their own. So the template decides three things:

- **Who writes.** A single "Hi! Can I get the price?" button brings in the merely curious with one tap. A question like "Which room do you need furniture for?" separates people with a concrete need.
- **What they write.** When a ready-made question is tapped, the rep immediately knows what the customer wants and does not have to ask three times after a generic "hi".
- **How fast the conversation starts.** If the template includes an automatic reply, the person gets information before a rep even answers.

That is why changing the greeting with the same creative and the same audience can change both the number of chats and their quality. You should find this out with a test, not a guess.

## What a message template consists of

Meta's developer documentation says the greeting, the ready-made questions (icebreakers) and the autofill message are all set in one `page_welcome_message` field inside the ad creative ([Meta for Developers: Ads that Click to Messenger](https://developers.facebook.com/documentation/business-messaging/messenger-platform/ads)). This matters: the template is part of the ad, so two different templates mean two different ads.

| Element | What it does | Limit in the documentation |
|---|---|---|
| Greeting text | The first line a person sees in the opened chat | No more than 300 characters |
| Ready-made questions | Buttons sent with one tap | Question title up to 80 characters |
| Auto-reply to a question | The answer that arrives right after the tap | Up to 300 characters |
| Autofill text | A ready phrase in the field where the person types | If no template is set, Meta inserts a default text |

In Ads Manager this block sits at the ad level and is called Message template. The interface changes often, so check the exact button names in your own account.

## What to test: 5 hypotheses

Change one thing per test. Below are the most useful hypotheses for messaging ads, each with a niche example.

| Hypothesis | Variant A | Variant B | Best for |
|---|---|---|---|
| Open vs qualifying question | "Can I get the price?" | "Kitchen or bedroom furniture?" | Furniture store |
| Price button or not | "How much is it?" among the questions | "Which size do you need?" instead | Furniture, appliances |
| Auto-reply or not | Only the rep answers after the tap | A short reply and a next question after the tap | Clinic, training center |
| Number of questions | 2 buttons | 4 buttons | Any niche |
| Greeting length | One short sentence | 2–3 sentences with the offer and opening hours | Clinic, services |

Where to start? If reps complain that people "ask the price and disappear", start with the first and second hypotheses. If there are plenty of chats but replies are late, start with the auto-reply. If there are few chats overall, the problem is usually the creative, not the template: run an [A/B test of your ad creatives](/en/blog/ab-testing-ad-creatives/) first.

### Illustrative example: two variants for a training center

*Illustrative example with no numbers — template text only.*

- **Variant A.** Greeting: "Hello! If you have questions about our courses, write to us." Buttons: "How much is it?", "When does it start?".
- **Variant B.** Greeting: "Hello! We'll find the right group for you." Buttons: "For my child (7–12)", "For myself", "Free trial lesson".

Variant B tells you who will study from the very first tap. But it may bring fewer chats — which is exactly why you test.

## How to A/B test the greeting: 6 steps

### Step 1. Write down the goal and metric in advance

Before the test, write one line: "Variant B will raise the share of qualified chats without making a chat much more expensive." The main metric is the **share of qualified chats**: how many of all conversations met your criteria. The criteria must be written down — we showed how, with a table, in the article on [qualified conversation criteria](/en/blog/qualified-conversation-criteria/).

### Step 2. Keep the creative and audience identical

Both ads have the same image or video, copy, headline, audience, placements and budget. Only the message template differs. If the creative changes too, you will not know where the result came from.

### Step 3. Build the test in Ads Manager

In the Ads Manager A/B test tool you can choose audience, creative, placements and other variables. There is no separate "message template" variable, but since the template is part of the creative, you test it through the **creative** variable: duplicate the ad and change only the template in the copy. This way Meta splits the audience and one person does not see both variants.

If the A/B test tool is not available for this campaign in your account, create two identical ad sets: the same audience, the same daily budget, one ad in each. It is not a clean test (the audiences overlap), but it beats guessing. Do not put both ads in one ad set: the algorithm will quickly push more money to one of them and the comparison breaks.

### Step 4. Name the ads clearly

Make the variant visible in the name: `furniture_dec_template-A_open`, `furniture_dec_template-B_room`. The rep sees which ad a chat came from through the ad label in Direct or the source in the bot, and records it in the CRM. Without this tagging you can only read the test through account numbers, and those do not show sales.

### Step 5. Wait for enough chats

Do not draw conclusions until each variant has at least a few dozen chats, and run the test for at least 7 days to smooth out weekday effects. Estimate in advance how many chats you need with the table in the article on [sample size for tests](/en/blog/sample-size-for-tests/). During the test, do not change the budget, the audience or the reps' shifts.

### Step 6. Pick the winner and move to the next hypothesis

The winner is not the variant with the cheapest chat but the one with a lower cost per **qualified chat** and, if you can track it, per **sale**. Roll the winning template out to all ads and test the next hypothesis. Keep a test log: date, hypothesis, variants, numbers, decision.

## How to measure: the share of qualified chats

The account shows "conversations started" and the cost per conversation. For a greeting test that is not enough, because qualifying questions can reduce the number of chats while raising their quality. So for each variant you need four numbers:

| Metric | Source | Formula |
|---|---|---|
| Number of chats | Ads Manager | — |
| Qualified chats | CRM, rep's tag | — |
| Share of qualified chats | Calculation | qualified ÷ all chats × 100% |
| Cost per qualified chat | Calculation | spend ÷ qualified chats |

### Illustrative example: a furniture store

*Illustrative example — the numbers are made up to explain the method.* Each variant spent 100 dollars.

| | A: "Can I get the price?" | B: "Which room is the furniture for?" |
|---|---|---|
| Chats | 80 | 60 |
| Cost per chat | $1.25 | $1.67 |
| Qualified chats | 24 | 30 |
| Qualified share | 30% | 50% |
| Cost per qualified chat | $4.17 | $3.33 |

By the account numbers, A wins: chats are cheaper. But a qualified chat is cheaper in B, and the rep spends less time on empty conversations. If sales are tracked too, make the final call on cost per sale — we walked through that chain step by step in the article on [evaluating messaging ads](/en/blog/messaging-campaign-evaluation/).

## Watch response speed

A greeting test depends on how reps work. If variant A chats come mostly during the day and variant B chats mostly at night, and nobody answers at night, B loses — not because of the template, but because of the slow reply. So during the test:

- let the same reps answer chats from both variants;
- look at first-response time separately for each variant;
- keep the night auto-reply identical in both variants (unless the auto-reply is what you are testing).

More on reply windows in Direct is in [Click-to-Direct ads: the 7-day window](/en/blog/click-to-direct-ads-7-day-window/).

## 6 common mistakes

1. **Changing the creative and the template at once.** You cannot tell where the result came from.
2. **Picking the winner by cost per chat.** Cheap chats are often people who "just asked the price".
3. **Testing without rep tags.** Without a source and a "qualified" tag in the CRM, quality cannot be measured.
4. **Stopping after 2–3 days.** Weekdays and rep shifts swing the result heavily.
5. **A wrong answer to a ready-made question.** The button says "Free trial lesson" and the rep sends a price list — trust is gone. Write reps a ready answer for every button.
6. **A greeting that is too long.** The first line in a chat should be short; the 300-character limit is a maximum, not a target.

## Questions and answers

**What budget does a greeting A/B test need?**
What matters is the number of chats, not the budget. Multiply your current cost per chat by the number of chats you need per variant — that is your rough test budget.

**Does one template work for Instagram, Messenger and WhatsApp?**
The template is set in the creative, but each messenger's options differ slightly. Run the test in one destination, for example Instagram Direct only, or the results will blur.

**Can I put the winning template into old ads after the test?**
Yes, but editing an ad can send it back into learning. It is often easier to add it as a new ad and pause the old one.

**How do I test if a bot is connected?**
If the bot sends the first message, what you are testing is the bot's first question. Set up a separate entry flow in the bot for each ad and write the source to the CRM.

**When is a template test pointless?**
In a small account with a few chats a week, the test will drag on for weeks. In that case, choose the template by reasoning and spend your time on creative tests.

## Conclusion

In messaging ads, the first message is the bridge between the ad and the sale. Without touching the creative, by testing only the greeting and the ready-made questions, you control who writes and where the rep starts the conversation. The main rule is to pick the winner not by cost per chat but by cost per qualified chat and per sale. At Level Marketing, when we launch messaging ads, we put the template into the test plan alongside creatives and read the result by qualified chats in the CRM.

## More on this topic

- [Evaluating messaging ads: from cost per chat to cost per sale](/en/blog/messaging-campaign-evaluation/)
- [Lead form or Direct messages: which brings more sales](/en/blog/lead-form-or-messages/)
- [A/B testing ad creatives: how to run it](/en/blog/ab-testing-ad-creatives/)
