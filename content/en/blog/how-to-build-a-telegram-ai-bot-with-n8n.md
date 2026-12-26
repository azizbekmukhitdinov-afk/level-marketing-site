---
title: How to build a Telegram AI bot with n8n in 7 steps
description: How to build a Telegram AI bot with n8n: BotFather token, Telegram Trigger, AI node, memory, operator alert and testing, with a ready system instruction.
date: 2026-12-27
slug: how-to-build-a-telegram-ai-bot-with-n8n
type: article
tags: n8n, Telegram bot, artificial intelligence, automation
key: n8n-yordamida-telegram-bot-qurish
rubric: biznes
cohort: biz3
---

To build a Telegram AI bot with n8n, get a token from BotFather, add a Telegram Trigger node, pass the message to an AI node and send the reply back with a Telegram node. No coding is required, but you need n8n on a public HTTPS address and an API key for the model.

## What to prepare

With four things ready, the bot takes an evening.

- **n8n:** a cloud account or your own server, see [how to self host n8n](/en/blog/how-to-self-host-n8n-step-by-step/).
- **A Telegram bot** and its token.
- **A model key**, for example [an OpenAI API key](/en/blog/how-to-get-an-openai-api-key-safely/) or [a Gemini key](/en/blog/how-to-get-a-free-gemini-api-key/).
- **A fact page** with prices, address and terms.

Plans and features are covered in [n8n explained](/en/blog/n8n-for-business/).

## Create the bot in BotFather

Send `/newbot` to [@BotFather](https://core.telegram.org/bots/features#botfather), set a name and a username ending in "bot", and you receive a token. It gives full control of the bot, so never paste it into chats, screenshots or public files. If it leaks, issue a new one with `/token`.

In a private chat the customer writes first. In a group, a bot with privacy mode on only sees messages addressed to it.

## The workflow in n8n

The logic is receive, think, reply.

| No. | Node | Job |
|---|---|---|
| 1 | Telegram Trigger | receives a new message |
| 2 | If | is there text, is "operator" in it |
| 3 | Basic LLM Chain or AI Agent | drafts the answer |
| 4 | Telegram (Send Message) | replies to the customer |
| 5 | Telegram (to staff) | alert when needed |

1. Add Telegram Trigger, choose the "message" event and save the token as a credential.
2. In If, check the text is not empty.
3. Add the AI node. [AI Agent](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent) needs at least one tool connected; for a simple answer with no conversation memory, Basic LLM Chain is enough.
4. Connect a chat model with your own API key.
5. To remember the conversation, use AI Agent (chains have no memory) and connect Simple Memory with chat ID as the session key, or customers' chats will mix.
6. After the AI node add a second If: on OPERATOR alert the staff, otherwise run Send Message. There, take the Chat ID from the incoming message.
7. Publish (activate) the workflow.

## Test address versus live address

Telegram registers only one webhook per bot. The test and production URLs therefore overwrite each other, so pressing test can silence your live bot ([n8n common issues](https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.telegramtrigger/common-issues)). Create a second bot for testing.

A webhook needs public HTTPS. Behind a reverse proxy, tell n8n its external address (`WEBHOOK_URL` in older versions, `N8N_WEBHOOK_URL` in newer ones).

## A system instruction to adapt

> You are the assistant of [company]. Answer only from this data: [prices and terms]. If the answer is missing, say "Our manager will confirm this". Do not promise discounts or deadlines. No more than 4 sentences, in the customer's language. If they ask for an operator, complain or write about payment, do not answer; return only the word OPERATOR.

When the second If sees OPERATOR, a staff member gets the customer's name and message. The full rule set is in [when a chatbot should hand over](/en/blog/when-a-chatbot-should-hand-over-to-a-human/).

## From Level Marketing's experience: the bot is one step of the lead path

Level Marketing is a marketing agency in Tashkent, three years old and trusted by more than 30 brands. Our standard is to reply to a lead within 30 minutes.

A bot helps keep it at night, but a person closes the sale. Across our ad accounts the average lead-form cost is $1.59 in education and $0.49 for clinics. We suggest logging everyone who writes, with the source, so you can see which ad leads to conversation.

In B2B a call button often works better than a form, so keep a "call me back" option in the bot. The AI assistant in our CRM reminds the team about leads with no call. To review your enquiry path, [request a free audit](/en/request/).

Also flag chats that stopped after the price: they make a ready call list for the next day.

## Check before launch

Test from two phones.

- Do two customers' chats stay separate?
- Does the flow survive a photo, sticker or voice note?
- Does the bot keep its rules when told to forget them?
- What does the customer see if the model fails?
- Are you notified of errors?

The full question set is in [how to test an AI chatbot](/en/blog/how-to-test-an-ai-chatbot-before-launch/). Set a monthly limit on the API key and do not send the model needless history.

## Where the cost comes from

Three items: wherever n8n runs, model requests and your time. Each message is billed for the instruction, the history and the reply, so long prompts and large memory raise the bill. Run it for a week and divide API spend by conversations to get a cost per chat. Take exact rates from the provider's official pricing page.

## Questions and answers

### Can I do it without coding?

Yes, a simple bot is built from nodes, and values like chat ID are picked from a list.

### Is n8n on my laptop enough?

Telegram webhooks need public HTTPS, which a plain local install lacks.

### Can the bot message first?

Not until the customer has started it.

### Where do I store replies?

Add a Google Sheets or CRM node and do not collect more personal data than needed.

## The short version

Build a small bot for one task, test it, then expand. People most often forget the route to an operator and a spending limit. A free audit helps connect ads to the bot.

## More on this topic

- [n8n explained: business automation, pricing and lead → CRM flow](/en/blog/n8n-for-business/)
- [How to build an AI agent: a first no-code agent for your business](/en/blog/build-an-ai-agent/)
- [Telegram order bot: menu, cart and the operator's order card](/en/blog/telegram-order-bot/)
