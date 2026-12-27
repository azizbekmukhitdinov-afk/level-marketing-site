---
title: How to connect Claude to Google Drive and Gmail
description: How to connect Claude to Google Drive and Gmail: where to switch it on, what Claude can read and change, safety settings and prompts to copy.
date: 2026-12-27
slug: how-to-connect-claude-to-google-drive-and-gmail
type: article
tags: Claude, Google Drive, Gmail, connectors
key: claude-ni-google-drive-va-gmail-ga-ulash
rubric: biznes
cohort: biz3
---

To connect Claude to Google Drive and Gmail, switch on the two connectors in Claude, sign in to the right Google account and approve access. Claude can then search mail, prepare reply drafts, and find and read files. According to the [official help article](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors), as of December 2026 these connectors are available to all users of Claude and Claude Desktop.

## Steps to connect

The setup takes a few minutes and needs no extra software.

1. Open [claude.ai](https://claude.ai/) or Claude Desktop.
2. Click the plus button in the chat and choose Connectors.
3. Switch on Gmail or Google Drive.
4. Pick the correct account in the Google sign-in window and read the permissions.
5. Test it: "Find last week's emails from our supplier".

On Team and Enterprise plans many new organisations have the connectors enabled already. If not, an organisation owner has to enable them first. If your company uses Google Workspace and access is blocked, the Workspace administrator may need to mark the Claude app as trusted in admin.google.com.

## What Claude can and cannot do

Claude only sees what the connected account can see; it gets no extra rights to other people's files.

| Task | Gmail | Google Drive |
|---|---|---|
| Search and read | Emails and attachments (up to about 12 MB) | Docs, Sheets, Slides, PDFs, images and Office files |
| Create | Drafts, replies, forwards | Folders, file uploads |
| Change | Labels and threads | Sharing, moving and trashing, only for files Claude created |
| Send | Asks for approval by default | — |

When Claude reads a Drive file it extracts text only, so images inside a document are ignored. Live editing of Docs, Sheets and Slides beside the chat uses separate connectors.

## Prompts to copy

A request that names the period, the topic and the output format works better.

1. "List client emails from the past 7 days with no reply: sender, subject, what they ask."
2. "Draft a polite reply to this thread. Do not add prices or dates of your own."
3. "Find the December report in Drive, give five takeaways and name the source file."
4. "List every blank field in our contract template."

Check the output against the source. Claude shows which email or document it used, so open the link and compare amounts and dates.

## One working day, as an example

Picture a small wholesale company: orders arrive in Gmail, price lists and contracts sit in Drive. In the morning a manager asks Claude for order emails since yesterday with no reply, gets a list and opens three of them to verify. Next they ask for the price of one product from the price list and a reply draft, compare the price with the file and send the message themselves. This example is illustrative.

## From Level Marketing's experience: fix ownership first

Level Marketing is a marketing agency in Tashkent with a team of more than 25 specialists and more than 30 brands that trust us. Our reports are presented in person at the client's office every month, and specialists' bonuses depend on the client renewing, so we care about who owns each task. The same applies to an AI connector: decide whose job it is to read the drafts before you switch anything on.

Our own CRM has an AI assistant that checks the quality of sales calls and reminds the team about leads with no call. Based on that general idea, we advise giving Claude one narrow job first, such as finding enquiries that never got an answer, and keeping a person responsible for sending the reply.

If enquiries from your ads get lost between the inbox and the sales team, [request a free audit](/en/request/).

## Safety and privacy

Understand where the data goes before you connect.

- Data retrieved from Gmail and Drive is stored on Anthropic servers with the chat that used it; deleting the chat removes it.
- Anthropic states that it does not train models on connector data. On consumer plans, if you allow training on your chats, text you copy from mail or Drive and answers containing it may be used.
- Sending and similar actions need approval by default. In Auto mode they can run without asking, so keep manual approval for work mail.
- A stranger's email can contain hidden instructions aimed at AI. Reject any action you did not expect.

To disconnect, press Disconnect on the connector page, or remove Claude from the connections list in your Google account.

## If Claude finds nothing

The usual cause is a vague request or the file itself. Add the sender, date range and a keyword. Very large mailboxes may need several calls, and some advanced Gmail filters are not supported. If you are asked to reconnect Drive, disconnect the connector and connect again.

## Agree the rules before the team connects

Each person connects their own account, so write one page: only work mail is connected, who may see folders with personal data, who reads and sends a drafted reply, and who disconnects access when someone leaves. Over-shared files will be found by AI too, so clean up permissions first.

## Questions and answers

### Does it work on the free plan?

Yes. The help article says the Gmail, Calendar and Drive connectors are open to all users. Message limits differ by plan.

### Can Claude send email in my name?

It can, but outside Auto mode it asks for your approval each time by default.

### Why could Claude not delete my Drive file?

It only shares, moves and trashes files it created itself. Change other files in Drive.

### Which account should I connect?

Claude sees only the connected account, so choose the work account for work tasks.

## Bottom line

Connecting is easy; the discipline matters: a work account, one narrow task, manual approval and a source check. Start small for a week, then widen access only if the drafts save time. If your leads are scattered across mail and spreadsheets, sort out the process first, and a [free audit](/en/request/) can help you see the gaps.

## More on this topic

- [How to use Claude for business: plans, Projects and 10 tasks](/en/blog/claude-for-business/)
- [Google Drive for business: folder structure and access rules](/en/blog/google-drive-for-business/)
- [Gmail for business: own-domain email and a 5-person team setup](/en/blog/gmail-for-business/)
