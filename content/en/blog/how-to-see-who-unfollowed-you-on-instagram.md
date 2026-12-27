---
title: How to see who unfollowed you on Instagram, without apps
description: Find who stopped following you with the official data export and a spreadsheet, why password-asking apps are risky, and a follower tracking example.
date: 2026-12-27
slug: how-to-see-who-unfollowed-you-on-instagram
type: article
tags: Instagram, followers, data export, analytics
key: instagramda-kim-profilingizni-kuzatishdan-chiqqanini-bilish
rubric: smm
cohort: biz3
---

To see who unfollowed you on Instagram you have to compare follower lists, because the app sends no notification about it. Export your information twice through the official tool and compare the two lists in a spreadsheet. Avoid "who unfollowed me" apps that ask for your password.

## Why Instagram does not tell you

You get a notice about a new follower but not about one who left. On the profile you only see the number go down, while a public account can also follow the trend in free insights: according to the page on [Instagram insights](https://help.instagram.com/788388387972460), audience demographics need a reach of more than 100 accounts. Insights give totals, not names.

## Compare with the official export

Instagram lets you [export a copy of your information](https://help.instagram.com/181231772500920/). As of December 2026 the path is: profile menu, Meta Account (or Accounts Center), Your information and permissions, Export your information, Create export, choose the profile, Export to device. Menus may look different on some accounts.

Then:

1. In the export, choose only the data you need (followers and following, if offered).
2. Download the file when it is ready; you have 4 days to get it (the link itself can take up to 30 days to arrive).
3. Paste the follower list into a sheet and note the date.
4. Repeat the export a week or a month later.
5. Find names that are in the old list but not in the new one.

In Google Sheets, with the old list in column A and the new one in column B, put this in C2 and drag it down:

> =IF(COUNTIF(B:B; A2)=0; "unfollowed"; "")

Depending on your locale the separator may be a comma.

## How to read the result

A missing name does not always mean an unhappy customer. The account may have been deleted, deactivated, blocked or renamed. A renamed person shows up as both gone and new.

So look at totals rather than names. Illustrative example:

| Week | Start | New | Left | End | What was posted |
|---|---|---|---|---|---|
| 1 | 4,000 | 120 | 40 | 4,080 | Useful carousels |
| 2 | 4,080 | 90 | 55 | 4,115 | Promotions |
| 3 | 4,115 | 300 | 180 | 4,235 | Giveaway |

Churn rate is followers lost divided by followers at the start, times 100. In week three 180 / 4,115 × 100 is about 4.4 %. Some people who came for the prize may have left after it, so watch the following weeks.

## From Level Marketing's experience: enquiries beat the counter

Level Marketing is a three-year-old marketing agency in Tashkent. We present the monthly report in person at the client's office, and the last step of our process compares the result with the starting point. Our advice follows from that: read unfollows as one indicator among others, not as a drama of its own.

Across our ad accounts the average lead-form lead costs $1.59 in education and $4.39 in furniture and interior. A budget is spent to get enquiries, not a follower number. If the audience shrinks while enquiries and sales hold, do not panic; if enquiries fall too, review the content and the offer. To go through this together, [request a free audit](/en/request/). The audit is free and you do not need to prepare an export for it.

## Why third-party apps are risky

Services that promise to show unfollowers usually ask for your login and password. Handing the password to a stranger invites a hack or an account restriction. The rule is simple: the Instagram password is entered only in Instagram's own app and website. If you have typed it elsewhere, change it, turn on two-factor authentication and review connected apps; see [business account security](/en/blog/business-account-security/).

## Why people leave and what to do

Common reasons are posting far too often or too rarely, a change of topic, nothing but sales posts, or the end of a giveaway. Do not chase names: look at what went out in the week with most unfollows and change one thing. For growth, read [how to grow Instagram followers](/en/blog/grow-instagram-followers/), and for terms the [insights metrics glossary](/en/blog/instagram-insights-metrics-glossary/).

## If unfollows jump suddenly

Check three things first: Instagram may have removed fake or inactive accounts, a giveaway or promotion may have ended, or your topic or posting frequency changed that week. If none fits, look at reach and comments on recent posts and wait for the next export before rewriting the whole content plan.

## Questions and answers

### How do I check one specific person?

Search your follower list for the name, or look at whom they follow if their profile is public.

### Should I export every day?

No. Once a month is enough for a business; note the total once a week.

### Is it bad when bots leave?

No. Fewer empty profiles bring your statistics closer to reality.

### Will someone who unfollowed still see my ads?

Following is not a condition for being shown an ad, so they may see it.

### Do I have to use a spreadsheet?

For a small account you can compare two lists by hand, but a formula is faster and keeps the history in one file.

## The short version

An export and a spreadsheet give you the names, with no password shared. For a business the bigger question is how the number of enquiries is changing.

## More on this topic

- [How to grow Instagram followers: 9 ways without buying them](/en/blog/grow-instagram-followers/)
- [Instagram Insights metrics: a glossary and weekly table](/en/blog/instagram-insights-metrics-glossary/)
- [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/)
