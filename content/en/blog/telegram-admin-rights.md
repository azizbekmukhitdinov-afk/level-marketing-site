---
title: Telegram admin rights: who should get which permission
description: How to assign admin rights in a Telegram channel or group: posting, editing, deleting, adding admins, anonymity, offboarding staff and the rules for transferring ownership.
date: 2026-12-01
slug: telegram-admin-rights
type: article
tags: telegram, security, channel management, team
key: telegram-admin-huquqlari
rubric: biznes
---

A business Telegram channel is usually run by several people: an SMM manager, the sales team, a designer, sometimes an agency. The common problem is that a new employee gets "everything switched on", and when they leave nobody remembers what they can still do in the channel. This guide covers which role needs which right, how to clean up access when someone leaves, and how channel ownership is transferred.

## Why admin rights are a money question

A channel is an asset you paid for. Illustrative example: a channel has 18,000 subscribers, and each one cost about 3,000 soums through ads. Rebuilding it would cost 54 million soums. If an employee with the "Add admins" right leaves on bad terms, or their account gets hacked, they can remove other admins, delete posts or rename the channel. So rights should follow tasks, not levels of trust.

How to protect the accounts themselves is covered in our article on [business account security](/en/blog/business-account-security/). Here we focus on roles inside the channel.

## Where the rights are set

Tap the channel or group name → "Edit" (pencil icon) → "Administrators" → "Add Admin". Once you pick a person, a list of rights opens and each can be switched on or off separately. Menu labels differ slightly between app versions, so go by the wording in your app.

The full list is in the [Bot API documentation](https://core.telegram.org/bots/api#chatadministratorrights). The main ones:

- **Post messages** (channels only) — publish posts and see channel statistics.
- **Edit messages of others** (channels) — edit other admins' posts and pin messages.
- **Delete messages of others.**
- **Change channel info** — title, photo, description and other settings.
- **Invite users via link** — create invite links.
- **Post, edit and delete stories.**
- **Manage video chats and live streams.**
- **Add new admins** — pass a subset of their own rights to others.
- **Remain anonymous** (groups) — the admin's messages appear under the group's name.
- In groups also: **ban and restrict members**, **pin messages**, **manage topics**.

One nuance: according to the Bot API docs, any admin right implies "manage chat" — access to the event log, hidden members and so on. Even someone with the smallest set of rights sees some internal information.

## Rights by role

This table is a starting point for a small or mid-sized business. Adapt it to your team.

| Role | Post | Edit others | Delete | Channel info | Invite links | Add admins |
|---|---|---|---|---|---|---|
| Owner (founder) | yes | yes | yes | yes | yes | yes |
| Backup admin (second manager) | yes | yes | yes | yes | yes | yes |
| SMM manager | yes | yes | no | no | yes | no |
| Copywriter / designer | yes | no | no | no | no | no |
| Sales manager (in the comments group) | no | no | yes (in group) | no | no | no |
| Bot (buttons, scheduling) | yes | yes | if needed | no | if needed | no |
| Agency | yes | yes | by agreement | no | yes | no |

The rule is simple: "Add admins" and "Change channel info" belong only to the owner and one backup person. An agency does not need them either — posting, editing and creating links are enough.

Bots follow the same logic: only what the job requires. A bot that publishes [posts with buttons](/en/blog/telegram-channel-post-with-button/), for example, only needs posting and editing rights.

## Anonymous admins and signatures

When "Remain anonymous" is on in a group, the admin's messages show under the group's name. That suits official announcements but hurts sales: the customer cannot tell which manager they are talking to and cannot find them later. Sales managers who answer in the comments should work under their own names.

Channels are the opposite: posts go out under the channel name by default. If you turn on "Sign messages" in the settings, the author's name appears under each post. That helps internal control because you see at once who published what. For subscribers it is sometimes unnecessary — decide based on your brand style.

## The event log: who did what

Groups and channels have a "Recent Actions" section. According to the [Telegram FAQ](https://telegram.org/faq), it shows what happened in the chat over the last 48 hours: who deleted a post, who added an admin, who changed the title.

48 hours is short. So:

- Checking the log daily, or at least every two days, is the owner's or backup admin's job.
- For important changes (title, photo, links, admin list), take a screenshot and save it in an internal chat.
- Keep your own post archive: a deleted post is visible in the log, but only for 48 hours.

For tracking channel metrics, see [Telegram channel statistics](/en/blog/telegram-channel-statistics/).

## When an employee leaves: a 7-step cleanup

Many companies keep former employees as admins for months. Run this list on their last working day:

1. Remove them from administrators (Edit → Administrators → name → "Dismiss admin").
2. Check the invite links they created and revoke the ones you no longer need. If links were used to track sources, create new ones.
3. Review the admins and bots they added: someone with "Add admins" may have appointed others.
4. Check scheduled posts — make sure anything they queued still makes sense.
5. Remove them from the comments group and other work groups.
6. If they used a shared account or bot tokens, change the passwords and tokens.
7. Watch "Recent Actions" for 48 hours.

Add this list to the HR or office manager's offboarding process so it does not depend on anyone's memory.

## Transferring ownership: the rules

A channel has one owner (creator). To hand it to someone else, first make them an admin, then find the "Transfer ownership" button in the screen where you edit their rights. Telegram asks you to confirm with two-step verification (your cloud password).

Telegram's [official API documentation](https://core.telegram.org/method/channels.editCreator) lists these errors for the ownership transfer method: the transfer is refused if two-step verification is not enabled, if the password was changed less than 24 hours ago, or if the session is newer than 24 hours. The in-app requirements can change, so check them in the app before you transfer.

Practical advice:

- The owner should be the founder's personal account, not an employee's or an agency's.
- Turn on two-step verification now, not on the day you need to transfer the channel.
- A transfer is final: to get ownership back, the new owner has to transfer it to you again.

Initial channel settings are covered in [how to create a Telegram channel](/en/blog/create-a-telegram-channel/).

## Worked example: a clinic's channel

Illustrative example. A dental clinic in Tashkent has a channel with 9,500 subscribers and 6 admins: the head doctor (owner), an administrator, an SMM manager, a designer and two sales managers. An audit found:

- 5 of the 6 had the "Add admins" right;
- an SMM manager who left a year ago was still an admin;
- the sales managers answered comments anonymously, so customers could not tell them apart.

After the changes:

| Metric | Before | After |
|---|---|---|
| Number of admins | 6 | 5 |
| People with "Add admins" | 5 | 2 |
| People with "Change channel info" | 6 | 2 |
| Anonymous sales managers | 2 | 0 |
| Log checks | never | daily, 5 minutes |

People holding critical rights dropped from 5 to 2 — 2.5 times fewer points of risk. The cost: an hour of setup and 5 minutes a day.

## Common mistakes

- **Full rights for everyone.** Rights given "to save time" get forgotten.
- **An employee as owner.** If the SMM manager created the channel, ownership leaves with them.
- **No backup admin.** If the owner loses access, someone trusted must still be able to run the channel.
- **Too many rights for bots.** A breach at a third-party service can hit your channel.
- **Nobody reads the log.** After 48 hours the evidence is gone.

## Questions and answers

### Should I give my agency ownership of the channel?

No. An agency needs posting, editing and link creation. Ownership and the right to add admins should always stay with the company's head.

### If an admin deletes a post, can it be restored?

There is no restore button for a deleted post. But its text is visible in "Recent Actions" for 48 hours, so you can copy it and publish it again.

### Is it risky if one person is an admin in several channels?

The risk lies in the set of rights, not the number of channels. What matters is that each channel has only the necessary rights switched on, and that a departing employee is removed from all channels at the same time.

### What happens if the owner loses their account?

That is exactly why you need a backup admin and two-step verification. You can contact Telegram support about a specific case, but protecting yourself in advance is far more reliable.

## Conclusion

Admin rights are the simplest and most neglected part of channel security. Write the roles into a table, limit "Add admins" to two people, remove departing employees the same day and check the log regularly. If you want to know how well your Telegram channel and ad accounts are protected, book a free audit with Level Marketing — we will review the channel, settings and ads together.

## More on this topic

- [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/)
- [How to create a Telegram channel for business: step by step](/en/blog/create-a-telegram-channel/)
- [Telegram channel statistics: how to read them and report monthly](/en/blog/telegram-channel-statistics/)
