---
title: How to send website leads to Telegram: step by step
description: How to send website leads to Telegram: create a bot, find the chat ID, add server code, protect the token and test delivery before you go live.
date: 2026-12-27
slug: how-to-send-website-leads-to-telegram
type: article
tags: telegram bot, website leads, lead capture, integration
key: saytga-telegram-orqali-ariza-xabarini-ulash
rubric: biznes
cohort: biz3
---

To send website leads to Telegram you need four things: a bot created in BotFather, a group to receive messages, that group’s chat ID and server code that passes the form data to the sendMessage method of the Telegram Bot API. The bot token must never appear in your page code.

## How the chain works

A visitor submits the form, the data reaches your server, the server validates it and posts a message to the group as the bot. The browser should not call Telegram directly, because the token would be exposed and anyone could write as your bot.

| Method | Suits | Keep in mind |
|---|---|---|
| Your own server code | Sites with a developer | Errors need monitoring |
| Built-in integration of a site builder | Builder landing pages | Depends on the plan |
| Integration service | Linking several systems | Data passes through a third party |

Leads from Meta instant forms take a different route, through an external service; see [Albato explained: Meta lead form to CRM and Telegram, 2026 plans](/en/blog/albato-for-business/).

## Create the bot and find the chat ID

Open @BotFather, send `/newbot`, name the bot and keep the token safe; the full walkthrough is in [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/). Then:

1. Create a private group for leads and add the bot.
2. Send a command to the bot in the group, such as `/start@your_bot_name`.
3. Open `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser.
4. Find `chat` in the response and copy its `id`; group IDs are negative numbers.

If the response is empty, send another command. The method is described in the [official Bot API documentation](https://core.telegram.org/bots/api); getUpdates does not work while a webhook is set.

## Sample server code

This short PHP example reads a name and phone from the form and posts them to the group.

```php
<?php
$token = getenv('TG_TOKEN');
$chat  = getenv('TG_CHAT');
$name  = trim($_POST['name'] ?? '');
$phone = trim($_POST['phone'] ?? '');
if ($name === '' || $phone === '') { http_response_code(400); exit; }
$text = "New lead\nName: $name\nPhone: $phone";
$ch = curl_init("https://api.telegram.org/bot$token/sendMessage");
curl_setopt($ch, CURLOPT_POSTFIELDS, ['chat_id' => $chat, 'text' => $text]);
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
$res = curl_exec($ch);
$ok = $res !== false && !empty(json_decode($res, true)['ok']);
if (!$ok) error_log('Telegram: ' . ($res === false ? curl_error($ch) : $res));
echo $ok ? 'ok' : 'error';
```

Store the token and chat ID in environment variables or a settings file outside the web folder. One message can hold up to 4096 characters, which is plenty for an enquiry.

## From Level Marketing's experience: a message is not a follow-up

Level Marketing is a marketing agency in Tashkent, 3 years old, with more than 25 specialists in targeting, SMM, video and analytics. Our standard is to reply to a lead within 30 minutes. A Telegram alert helps, but a lead sitting in a group chat belongs to nobody until someone takes it.

That is why our CRM has an AI assistant that reminds the team about leads without a call and checks the quality of sales calls. A small business can use a simpler rule: the employee writes “mine” under the lead, and at the end of the day you count what is still open. To review the path from ad to phone call, [request a free audit](/en/request/).

## Security and personal data

Treat the token as a password. Keep it out of page JavaScript, public repositories and screenshots; if it leaks, issue a new one in BotFather. Protect the form against spam with a hidden honeypot field, a rate limit and server-side phone validation. Only people who handle leads should be in the group, and leavers should be removed at once.

Add a consent tick for data processing, since Uzbekistan’s [Law on Personal Data](https://lex.uz/docs/4396419) names consent as one of the grounds for processing (as of December 2026).

## Pre-launch check

The message should contain everything needed to call straight away: subject, name, phone, page, source tag and time. Then test it. Send a lead from your phone, note how long it takes to arrive, check that names with apostrophes display correctly, try empty fields and decide what happens if the bot is removed from the group.

Do not keep enquiries only in the messenger. Write each one to a spreadsheet or CRM at the same time, so a failed message does not lose a customer. If you want a bot that collects details through a chat instead of a web form, see [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/).

## Questions and answers

### Can I set this up without a developer?

Some site builders offer a Telegram integration or a connection through an external service. Check your builder’s help pages.

### Can leads go to a private chat?

Yes, once you have sent the bot /start. A group works better for a team, since someone else can pick up the lead.

### Messages stopped arriving; what should I check?

Whether the token changed, the bot is still in the group, the chat ID is the same and what error Telegram returned to the server.

### Does it cost money?

Telegram does not charge for ordinary message sending through the Bot API; your costs are the server or integration service.

## Conclusion

A bot, a group, a chat ID and server code make up the link. Hide the token, keep a second copy of every lead and name an owner. If leads arrive but sales do not, ask for a [free audit](/en/request/).

## More on this topic

- [Collecting leads with a Telegram bot: a guide for business](/en/blog/telegram-bot-for-leads/)
- [How to create a Telegram bot: from BotFather to your first lead](/en/blog/create-a-telegram-bot/)
- [AI lead response: from form to CRM to first reply](/en/blog/ai-lead-response-automation/)
