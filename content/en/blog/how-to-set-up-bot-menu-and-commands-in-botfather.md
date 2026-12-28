---
title: How to set up bot menu and commands in BotFather
description: How to set up bot menu and commands in BotFather: /setcommands, the menu button, lists by language and chat type, and a ready command list to copy.
date: 2026-12-27
slug: how-to-set-up-bot-menu-and-commands-in-botfather
type: article
tags: Telegram bot, BotFather, commands, menu
key: telegram-botga-menyu-va-buyruqlar-qoshish-botfather-orqali
rubric: smm
cohort: biz3
---

How to set up bot menu and commands in BotFather: send /setcommands to @BotFather, choose your bot and submit a list with one “command - description” pair per line. The menu button then shows those commands to users. A developer can do the same with the setMyCommands method of the Bot API.

## What commands and the menu button are

A command is a short word after “/”, such as /start, /price or /contact. When a user types “/”, a list appears and a tapped command is sent at once. The menu button sits next to the message field and usually opens that list; it can also launch a Mini App ([Bot Features](https://core.telegram.org/bots/features)).

## Step by step in BotFather

1. Open @BotFather.
2. Send /setcommands and pick your bot.
3. Send the whole list in one message, one command per line.
4. Open your bot, type “/” and check.
5. You can also edit the same settings in the BotFather Mini App, which has a more modern interface.

If you have no bot yet, start with [how to create a Telegram bot](/en/blog/create-a-telegram-bot/).

## Rules for commands

| Field | Rule |
|---|---|
| Command name | 1–32 characters: lowercase English letters, digits and underscores only |
| Description | 1–256 characters |
| Number of commands | up to 100 |

These limits come from the [Bot API](https://core.telegram.org/bots/api), as of December 2026. In practice 5–7 commands are enough, since nobody reads a long list. Names must be Latin, while descriptions can be in any language.

## Ready list for a shop

Copy, adapt and send it to BotFather:

```
start - Start the bot
catalog - Product catalogue
price - Prices and discounts
order - Place an order
delivery - Delivery terms
contact - Talk to an operator
help - Common questions
```

A learning centre could use /courses, /schedule, /trial, /payment and /contact. Keep names short and descriptions specific.

## Menus by language and chat type

The Bot API lets you set different lists for languages and groups of users. Scopes include everyone, private chats, group chats, group administrators and a single chat. For example, an operator sees /stats and customers do not. Uzbek and Russian descriptions are handy for customers in Tashkent. The menu button can be changed with setChatMenuButton. All this needs code; some of it is available in [no-code bot builders](/en/blog/no-code-telegram-bot-builders/).

## From Level Marketing's experience: the menu should shorten the path

We are a marketing agency in Tashkent with more than 25 specialists and over 200 projects. Someone arriving from an ad should find what they need in one tap, so we advise putting “price”, “order” and “operator” among the first three.

In education, where our ad accounts show an average lead cost of $1.59, a free first step makes leads several times cheaper. In a bot that could be a /trial command offering a trial lesson. Take operator requests quickly; our own rule is to answer a lead within 30 minutes.

Test the finished menu with fresh eyes: hand your phone to a friend and ask them to find the price. If they hesitate, rename the command or move it up.

If you want the customer path in your bot reviewed, [request a free audit](/en/request/).

## If the menu does not appear

- Restart Telegram; the list may be cached.
- Check that names have no capitals or spaces.
- Make sure you chose the right bot.
- A list set by code can override the BotFather list, so check scope and language.
- If the bot is silent, see [causes and fixes](/en/blog/telegram-bot-not-responding-how-to-fix/).

A command showing in the list does not mean it works: the code must answer /price. Tap every command yourself.

## Fill in the bot profile

Beyond the menu, the bot page matters. BotFather sets the description, picture and short bio (/setabouttext). Say in one or two sentences what people can do: see prices, order, check hours. On first opening, users see a “Start” button and decide there whether to continue.

If you need order intake, look at the structure of a [Telegram order bot](/en/blog/telegram-order-bot/).

## Designing the menu: customer questions first

Before inventing commands, write down what people ask most: review a week of chats and group the questions. One group gets one command.

| Customer question | Command | What the reply contains |
|---|---|---|
| “How much is it?” | /price | Price table, discount terms |
| “When will it arrive?” | /delivery | Timing, areas, payment |
| “Where are you?” | /contact | Address, hours, phone |
| “Can I try it?” | /trial | Trial terms and a booking button |

Illustrative example: a Tashkent furniture shop gets 100 weekly enquiries, 45 about price, 30 about delivery and 15 about the address. That trio goes first in the menu and the other 10 go to an operator. Review the list after a month.

## What a command reply should look like

Each reply has three parts: concrete information, the next step and a way to reach a person. After /price show prices, an “order” button and an “I have a question” button. Use short blocks and buttons instead of long text, which is easier on a phone. When a price changes, update only the reply text, not the menu.

## Questions and answers

### Can I delete a command?

Yes: send an updated list or remove it via the Bot API. The new list replaces the old one.

### Can the menu button open a Mini App?

Yes, if your Mini App is ready.

### Can command names be written in Uzbek or Russian?

Names must use Latin letters; descriptions can be in any language.

### Is the menu visible in groups?

You can set a separate scope for groups. Because of privacy mode a bot in a group sees only commands addressed to it, so typing /command@botname is handy. Decide which commands the group really needs before adding the bot.

## Summary

A short list, clear descriptions and working replies make a good menu. Start with /setcommands, then tailor by language and role. A [free audit](/en/request/) can review your customer path.

## More on this topic

- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [Types of Telegram bots: which one your business needs](/en/blog/types-of-telegram-bots/)
- [Telegram order bot: menu, cart and the operator's order card](/en/blog/telegram-order-bot/)
