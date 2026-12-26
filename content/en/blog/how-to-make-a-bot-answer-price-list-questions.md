---
title: How to make a bot answer price list questions in Telegram
description: How to make a bot answer price list questions in Telegram: prepare the sheet, choose a bot type, write instructions, test questions and hand over to staff.
date: 2026-12-27
slug: how-to-make-a-bot-answer-price-list-questions
type: article
tags: Telegram bot, price list, AI, sales
key: katalogdagi-savollarga-telegramda-ai-orqali-javob-berish
rubric: sotuv
cohort: biz3
---

How to make a bot answer price list questions: give it a tidy price sheet, a strict instruction to answer only from that list and a rule for passing unclear questions to a manager. The bot states price and availability, while people handle discounts, agreements and complaints.

## When such a bot helps

When buyers keep asking the same things: "how much", "do you have this size", "do you deliver", "how many days". While a manager is busy, the client writes to another seller. If every item needs an individual quote, let the bot collect the enquiry and not state a price.

## Which option to choose

| Option | How it works | Who it suits |
|---|---|---|
| Button bot | Menu and ready answers | Few products, identical questions |
| AI-connected bot | Understands free text and answers from the list | A large range |
| Bot connected to your profile | Replies appear in your chat | Clients write to you directly |

In 2026 Telegram announced that [any user can connect a bot to their profile](https://telegram.org/blog/ai-bot-revolution-11-new-features): in settings, under Chat Automation, you choose which chats it can access. To start with a separate bot, see [how to create a Telegram bot](/en/blog/create-a-telegram-bot/); builders versus custom work is covered in [no-code bot builders](/en/blog/no-code-telegram-bot-builders/).

## Preparing the price list

Answer quality depends on the table. Replace a scanned PDF with a plain sheet.

| Code | Name | Price, so‘m | Unit | Availability | Updated |
|---|---|---|---|---|---|
| K-01 | Kitchen cabinet 60 cm | 850,000 | piece | in stock | 27.12 |
| K-02 | Kitchen cabinet 80 cm | 1,050,000 | piece | to order, 10 days | 27.12 |
| Y-01 | Delivery in Tashkent | 60,000 | address | — | 27.12 |

This is an illustrative example. One row per product, no merged cells. Add a column of synonyms that clients use.

## The instruction text

```
You are the assistant of [shop name].
Take price and availability only from the table.
If an item is missing, do not guess: say "A manager will confirm".
Never promise a discount, date or warranty on your own.
Keep answers short and end with one clarifying question.
If the client is upset or writes about payment, hand over.
Reply in the language of the question.
```

## The handover rule

State it explicitly: the client types "operator", asks the same thing twice, is ready to order or complains. The manager should see the whole chat and phone number so the client need not repeat themselves. More in [Telegram AI assistant](/en/blog/telegram-ai-assistant/).

## A sample dialogue (illustrative)

With a good instruction the chat looks roughly like this:

| Who | Message |
|---|---|
| Client | Do you have the 80 cabinet? Can you deliver to Yunusabad? |
| Bot | The 80 cm kitchen cabinet is made to order in 10 days for 1,050,000 so‘m. Delivery in Tashkent is 60,000 so‘m. Which colour? |
| Client | White. Any discount? |
| Bot | A manager will answer about discounts; I have passed your question on. May I have your phone number? |

The bot took the price from the table, promised no discount and asked for the next step.

## Price lists differ by trade

A clothing shop adds size and colour columns, a parts seller asks for car model and year, and building materials need a clear unit such as bag, cubic metre or metre. When an answer depends on a parameter, the bot should ask for it before quoting. Keep units in their own column so the model does not confuse a price per piece with a price per pack.

## From Level Marketing's experience: reply speed and lead cost

Level Marketing is a marketing agency in Tashkent, three years old, with over 25 specialists. Our standard is to reply to a lead within 30 minutes. Across our ad accounts the average lead cost for electronics and tool stores is about 0.39 dollars, and 4.39 dollars in furniture and interiors. When such a lead goes unanswered, the money spent on it is lost too.

In the monthly report it helps to look at unanswered enquiries next to ad results, to see what to fix before raising the budget.

Test the bot before launching ads, and check separately how it answers in the evening and at weekends. Tell clients they are talking to a bot. We can look at where your leads stall in a free audit: [send a request](/en/request/).

## A 20-question test

Collect 20 questions from real chats: a listed item, a missing one, a misspelt name, mixed Russian and Uzbek, a discount request and a complaint. Mark each answer correct, incomplete or dangerous. A single dangerous answer, such as an invented price or promise, means fixing the instruction and testing again.

## Keeping the list current

When a price changes, the sheet changes the same day, so name an owner. Weekly, review the questions where the bot said it did not know: they are new rows for the list and material for a website FAQ.

## Security

Never share the bot token or leave it openly in code. If a client types a card or passport number, the bot should not request or keep such data. Limit who can read the chats.

## Measuring results

Track three numbers: questions received, answered by the bot and passed to a manager. Then count how many became orders. Many answers alone do not mean value.

## Common mistakes

A price list sent as an image; outdated prices; a bot posing as a person; a hidden route to a human; trying to automate every question at once.

## Questions and answers

### Does the bot understand Uzbek?
Many models do, but they slip on dialect and mixed text. Include such examples in the test.

### Can it take orders?
Yes, it can collect item, quantity, address and phone. Let a manager give the final confirmation.

### What does it cost?
It depends on the builder subscription, AI usage and setup time. See the factors in [Telegram bot cost](/en/blog/telegram-bot-cost/) and check official pricing.

## The bottom line

A clean sheet, a strict instruction and easy handover let the bot take repeat questions while managers sell. [Book a free audit](/en/request/).

## More on this topic

- [A Telegram AI assistant: replying to leads 24/7](/en/blog/telegram-ai-assistant/)
- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [How much a Telegram bot costs: builder vs custom development](/en/blog/telegram-bot-cost/)
