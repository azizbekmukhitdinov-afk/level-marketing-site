---
title: How to get action items from a call recording with AI
description: How to get action items from a call recording: where to find the Zoom transcript, plan requirements, a ready prompt, an owner table and verification.
date: 2026-12-27
slug: how-to-get-action-items-from-a-call-recording
type: article
tags: call recording, Zoom transcript, AI action items, meetings
key: zoom-yigilishi-yozuvidan-ai-bilan-vazifalar-chiqarish
rubric: biznes
cohort: biz3
---

How to get action items from a call recording: take the text of the recording, either the VTT transcript of a Zoom cloud recording or speech-to-text from the audio, and ask AI to put every task into a table with owner, deadline and timestamp. Then check the rows against the recording.

## Where to get the transcript

First find out which recording you have: cloud or local. According to Zoom's [audio transcription page](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0064927), as of December 2026 cloud recording transcripts are available on Pro, Business, Education or Enterprise accounts and are saved as a separate VTT file.

| Situation | Where the text comes from | Limit |
|---|---|---|
| Paid account, cloud recording | VTT in the recordings section | Uzbek is not listed |
| Free account | Local recording, then speech-to-text elsewhere | Depends on the tool |
| Recording without transcript | Upload audio to AI | Depends on the plan |

Zoom's language list includes English, Russian and others, but not Uzbek. For an Uzbek meeting, use another tool or correct the text by hand. About plans: [Zoom for business](/en/blog/zoom-for-business/). Zoom's own assistant is covered in [Zoom AI Companion](/en/blog/zoom-ai-companion-for-business/).

Free options include the Gemini app, which accepts up to 10 minutes of audio in total per prompt ([Google help](https://support.google.com/gemini/answer/14903178)); audio upload in ChatGPT is a paid-plan feature.

## Preparing the VTT file

VTT is text with timestamps and opens in any editor. Before giving it to AI:

1. Check that participant names are right.
2. Fix mistakes in product and client names.
3. Remove confidential parts such as salaries or personal matters.
4. Split a very long text by topic.
5. Keep the timestamps: you need them for checking.

## A prompt to extract tasks

> Below is a timestamped transcript of a work call. Extract only tasks and decisions. Give two tables. 1) Tasks: what to do, owner, deadline, time in recording. 2) Decisions: decision, who confirmed, time. If an owner or deadline was not named, write "not stated". Do not label suggestions or discussion as decisions. End with open questions. Today's date: [date].

Result (illustrative example):

| Task | Owner | Deadline | Time |
|---|---|---|---|
| Prepare the ad report | Aziza | 30 Dec | 00:12:40 |
| Put the new price on the site | not stated | 5 Jan | 00:27:05 |

The second row has no owner, so one must be named right after the meeting.

## From Level Marketing's experience: report in person, agreements in writing

Our monthly report is taken to the client's office and walked through in person by the Level Marketing team. Hence the advice: move what was said into a written list that same day, or the question resurfaces a month later. Three columns are enough: what is done, who answers for it and by which date.

The rule holds for a Zoom call too: say the decisions aloud at the end so they are clear in the transcript. We reply to a lead within 30 minutes, and we also advise not to delay meeting follow-ups, because participants forget details quickly.

If you want your reporting and follow-up routine reviewed, [book a free audit](/en/request/).

## Consent to record

Tell participants before you start and do not record if someone objects. Get separate consent from a client or candidate. A voice can be personal data; the law text is [on lex.uz](https://lex.uz/docs/-4396419). Decide beforehand where the file is stored and when it is deleted. Share the recording only with people who have access rights.

## How to verify the result

| Check | How |
|---|---|
| Was the task really said | Jump to the timestamp and listen |
| Are amounts and dates right | Compare figures with the recording |
| Is the owner correct | Separate the speaker from the person assigned |
| Is a decision missing | Compare with the agenda |

A transcript may mix up voices. Confirm the most important task with its owner in a separate message.

## Sharing the list

Send the checked table to the team chat the same day and enter the tasks in your tool. Start the next meeting with the status of old ones. For a minutes format see [AI meeting notes](/en/blog/ai-meeting-notes/).

## Running a meeting that transcribes well

The result depends on recording quality. These rules cost nothing: let everyone join from their own device with a microphone, state the agenda at the start, have the moderator repeat each decision aloud, ask people not to talk over each other and use names instead of "he" or "this".

Illustrative example: a 40-minute meeting produced 9 tasks. On checking, one turned out to be only discussion and another had a misheard deadline. Ten minutes of review stops a wrong instruction from spreading.

## Questions and answers

### Does free Zoom have transcripts?

Cloud transcription is for paid accounts. On a free one you can record locally and convert with another tool.

### Will Zoom transcribe an Uzbek meeting?

Uzbek is not on the official language list. You need another tool and a manual check.

### How do I give a VTT file to AI?

Paste the text or upload the file; upload limits depend on the plan.

### Can AI decide who owns a task?

Only if it was said. The manager assigns the rest.

## Conclusion

Get the transcript, clean it, request a task table with timestamps, verify it against the recording and share it the same day.

## More on this topic

- [AI meeting notes: consent, transcription and a minutes template](/en/blog/ai-meeting-notes/)
- [Zoom AI Companion: what it is, pricing and how to turn on](/en/blog/zoom-ai-companion-for-business/)
- [Zoom for business: free 40-minute limit, plans and security](/en/blog/zoom-for-business/)
