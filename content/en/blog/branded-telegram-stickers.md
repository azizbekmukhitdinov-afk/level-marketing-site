---
title: Branded Telegram stickers and emoji: how to make and share them
description: How to create a branded Telegram sticker pack and custom emoji set: the official @Stickers bot, file formats and sizes, which stickers people use and how to spread them.
date: 2026-12-01
slug: branded-telegram-stickers
type: article
tags: Telegram, stickers, branding, custom emoji
key: telegram-brend-stikerlari
rubric: brend
---

A branded sticker is a tiny ad that customers send in their own chats. If a sticker is funny or useful, people send it to friends, and your brand shows up in hundreds of conversations every day for free. Yet many companies draw their logo in 20 colours, call it a "sticker pack" and nobody uses it. Below are the technical requirements, how to create a pack and the rules that make stickers actually get used.

## Stickers, custom emoji and group stickers: the difference

A brand has three tools on Telegram:

| Tool | Where it appears | Who can use it | Job for the brand |
|---|---|---|---|
| Sticker set | A separate large image in the chat | Any user | Emotion, humour, a "reaction" |
| Custom emoji set | Inside text and in reactions | Sending requires Telegram Premium | Decorating posts, icons and markers |
| Group sticker set | For group members | Members (depends on boost level) | The community's inside language |

According to the [Telegram FAQ](https://telegram.org/faq), anyone can see custom emoji, but sending them requires Telegram Premium. The same page says group boosts can unlock a custom emoji pack for all members. So for a broad audience the main tool is regular stickers, while custom emoji are mostly for decorating channel posts and a bonus for Premium users.

## Technical requirements

The requirements are on Telegram's official [stickers page](https://core.telegram.org/stickers). The essentials:

| Type | Format | Size | Limits |
|---|---|---|---|
| Static sticker | PNG or WEBP | One side exactly 512 px, the other 512 px or less | Transparent background recommended |
| Animated sticker | TGS (Lottie) | 512×512 px canvas | Up to 3 seconds, 60 FPS, up to 64 KB, looped |
| Video sticker | WEBM, VP9 codec | One side 512 px | Up to 3 seconds, up to 30 FPS, up to 256 KB, no audio |
| Custom emoji | Same formats | Exactly 100×100 px | Must read well at a tiny size |

On set size, the [Bot API](https://core.telegram.org/bots/api#addstickertoset) documentation says emoji sets can have up to 200 items and other sets up to 120. A brand doesn't need to hit the limit: 12–24 strong stickers beat a hundred average ones.

Animated TGS stickers are made in Adobe After Effects with Telegram's Bodymovin-TG plugin, which is a separate designer skill. Video stickers are simpler: export a short animation to WEBM.

## How to create them: the official bot and the in-app editor

There are two routes.

**1. The official @Stickers bot.** The main route for a professional set. The official page says the bot's functions are available through text commands. Open the bot, tap `/start` and choose to create a new set from the menu (static, video or emoji). Then you send each sticker as a file, assign an emoji to it, and finally enter the set's title and a short name for the link. You end up with a link like `t.me/addstickers/name`. The bot's menu changes over time, so check the exact commands in the bot itself.

**2. The in-app sticker editor.** As described on the [Telegram blog](https://telegram.org/blog/sticker-maker), you can make a sticker from a photo inside the app: remove the background in one tap, add text and drawings, then add the result to your own set. It's handy for a quick test (say, a fun set made from staff photos), but for an on-brand set, designer-made files are better.

Important: a set is tied to the account that created it. Create it from an account the company controls, not an employee's personal one, and turn on two-step verification; see our article on [business account security](/en/blog/business-account-security/).

## Which stickers people actually use

A sticker isn't a banner; it replaces a word in a conversation. People send stickers to express themselves, not to advertise you. Hence the rules:

- **Every sticker is a ready-made reply.** "Thanks", "Deal", "Waiting", "On my way", "Congrats", "Wow!", "Swamped". List the 20 phrases people type most often first, then draw.
- **A character, not a logo.** A brand mascot can show emotion; a logo can't. Keep the logo as a small detail.
- **Local language and humour.** Short captions in Uzbek and Russian and local situations (traffic, weddings, tea) make the sticker feel like "ours".
- **Readable at a small size.** Stickers look small in chat: no more than 2–3 words, thick lines.
- **One style.** Colours and lines should match your [brand book](/en/blog/what-is-a-brand-book/) so the sticker builds recognition.
- **Tone of voice.** The phrases should fit your [brand tone of voice](/en/blog/brand-tone-of-voice/): a bank's stickers and a coffee shop's "speak" differently.

| Good sticker | Bad sticker |
|---|---|
| Mascot waving: "Thanks!" | Logo on a white background |
| "On my way": character rushing in a car | Product photo with a price |
| One strong emotion | Three messages in one image |
| 2–3-word caption | A long slogan |

## Illustrative example: a coffee chain

Illustrative example. A chain of 5 coffee shops in Tashkent has 6,000 subscribers on its Telegram channel. It orders 16 static stickers featuring a mascot (a cup character):

- designer fee: 16 stickers × 150,000 soums = 2.4 million soums;
- distribution: a channel post, a QR code at the till, a "gift" in the loyalty bot;
- suppose 1,200 people add the set within 2 months;
- if each active user sends a sticker about 3 times a week and each sticker is seen by 1–2 people, that's roughly 1,200 × 3 × 4 × 1.5 ≈ 21,600 impressions a month.

The cost per impression is very low, but this is an awareness metric, not sales. To tie stickers to sales, hand them out with an offer: for example, "add the sticker pack and show it at the till for 10% off a cappuccino". Then you can count who came in. We wrote in detail about measuring [brand awareness](/en/blog/brand-awareness/).

## Distribution: a sticker pack won't spread by itself

Once the set link is ready, put it where people will see it:

1. An announcement post in the channel: show the 3–4 best stickers and give the link.
2. Add the link to the channel description and pinned post.
3. In your bot: in the welcome message or as a loyalty "gift".
4. Offline: a QR code at the till, on the menu, on bags or receipts.
5. Let staff use the stickers when chatting with customers; it's the most natural demo.
6. Ask customers for sticker ideas: that kind of participation works like [UGC content](/en/blog/ugc-content/) and gives a reason for a new set.

## Pre-launch checklist

- A list of 20 everyday phrases exists, with one sticker for each.
- Every file is checked for size and weight, with a transparent background.
- Every sticker has a matching emoji assigned; Telegram suggests stickers through that emoji.
- The set title includes the brand name, and the link name is short and memorable.
- The set lives on a company account with two-step verification turned on.
- The designer contract transfers rights to the character and files to the company.
- The announcement post, QR code and bot message are ready, and staff know the offer terms (if any).

## Common mistakes

- **A pack of logos.** Nobody sends a friend a logo.
- **Too many stickers at once.** Release 16 strong ones instead of 60 average ones, then add more.
- **Creating from a personal account.** When the employee leaves, control of the set leaves too.
- **Files that break the specs.** Miss the 512 px rule or the size limit and the bot rejects the file.
- **Announce and forget.** Refresh the set with new stickers for holidays.
- **Someone else's character or font.** Using other people's characters is a legal risk; set out the rights in your contract with the designer.

## Questions and answers

### Does creating branded stickers cost money?

Telegram doesn't charge to create or publish a set. The only cost is design: static stickers are cheaper, animated TGS ones cost more and take longer.

### Should I make a custom emoji set?

Yes, if your channel posts use a lot of icons. But remember that sending them requires Premium: for a broad audience, start with regular stickers, then emoji.

### Can I see how often my stickers are used?

The @Stickers bot may offer information on your sets; check its menu. For a business, the reliable method is to tie stickers to an offer or QR code and count the actions.

### Can I add stickers to the set later?

Yes, the creator account can add and replace stickers later. That's why the set should live on an account the company controls.

## Conclusion

A branded sticker is a cheap awareness tool that gets into everyday conversations, but it only works when it is useful and emotional. A character, ready-made phrases, following the technical specs and steady distribution are the key conditions. If you'd like to see how stickers and other brand tools fit your Telegram strategy, ask Level Marketing for a free audit.

## More on this topic

- [What a brand is and how it differs from a logo](/en/blog/what-is-a-brand/)
- [Community marketing: building a community around your brand](/en/blog/community-marketing/)
- [How to grow a Telegram channel from zero](/en/blog/grow-a-telegram-channel/)
