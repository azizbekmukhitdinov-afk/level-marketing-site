---
title: How to back up business data properly: the 3-2-1 rule
description: How to back up business data properly: the 3-2-1 rule, what to copy and how often, testing a restore and a sample backup routine to adapt.
date: 2026-12-27
slug: how-to-back-up-business-data-properly
type: article
tags: backup, data, security, business
key: kompyuterdagi-malumotlarni-zaxiralash-tartibi
rubric: biznes
cohort: biz3
---

To back up business data properly, follow the 3-2-1 rule: three copies of important files, on two different types of storage, with one kept away from the office. Backups should run automatically, one named person owns them, and at least monthly someone restores a file, because a copy you cannot restore does not count.

## What the 3-2-1 rule is

It is the most widely used simple rule. [CISA's small business guidance](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data) states it as 3 copies, 2 different media types (such as a hard drive and the cloud) and 1 copy off site. It also advises protecting backups and testing recovery.

An example for a small office in Tashkent: working files on the computer, a second copy on an external drive or network storage in the office, a third in the cloud.

## What to copy and how often

Sort data by importance first.

| Data | Frequency (advice) | Storage |
|---|---|---|
| Accounting database | daily | drive and cloud |
| Customer base, CRM export | daily or weekly | cloud with limited access |
| Contracts and documents | daily (automatic) | drive and cloud |
| Design and video sources | at project end and weekly | large drive and archive |
| Website files and database | weekly and before changes | away from the host |
| Passwords and backup codes | when changed | password manager, locked place |

Ask yourself whether you could survive losing a day's work. If not, back up more than once a day.

## How syncing differs from a backup

A synced cloud folder is not a backup: delete a file by mistake, or let malware encrypt it, and the change spreads to other devices. The service may keep old versions and a bin, but only for a limited time, so check your plan's terms. A backup is a separate snapshot you can return to. Macs include [Time Machine](https://support.apple.com/guide/mac-help/back-up-files-mh35860/mac), which backs up automatically. On other systems set up the built-in tool or a trusted program following official instructions.

## Setup steps

1. List important folders and gather files in one place.
2. Register the external drive and cloud account to the company.
3. Switch on a schedule.
4. Enable two-step sign-in on the cloud account.
5. Do not leave every local copy permanently connected: ransomware reaches it too.
6. Send failure alerts to the responsible person.
7. Run the first restore test that same week.

## How much backup space you need

The sum is simple: space = data size + monthly growth × months kept + old versions. Illustrative example: working files of 200 GB grow by 30 GB a month over a 12-month horizon, so 200 + 30 × 12 = 560 GB. Add roughly half again for old versions and you get 840 GB, which makes a 1 TB drive and a matching cloud plan sensible. Video teams grow much faster: move finished projects to a separate archive drive and keep the working copy light. Check cloud prices on the official page of your chosen service.

## From Level Marketing's experience: the video and creative archive

Level Marketing is a three-year-old Tashkent agency. We studied about 3,000 of our own ad videos, transcribing them and comparing their performance and lead cost. That kind of review is only possible when old files and their results have been kept.

So we advise putting the marketing archive into the backup plan. Sources, finished videos, copy and ad reports should sit in clearly named folders with an owner. If you work with a contractor, state in the contract who keeps source files. See [Video footage library: folders, file names and backups](/en/blog/video-footage-library/) for folder order. To look together at which of your ad materials work, [request a free audit](/en/request/).

Also write one line saying who may delete what from the archive and when.

## A sample routine

"Owner: (name), deputy: (name). Daily automatic copy: (folders) at (time). Weekly full copy: Friday, drive (label). Cloud: (service), account owned by the company. Restore test: first Monday of the month, result logged. A missed backup is dealt with that day. Off-site drive: (place)."

## How to test a restore

Restore one random file and one whole folder to a separate location, check they open and note the time taken. Once a year rehearse the loss of a whole computer: can you carry on working on another device from the backup? The wider protection list is in [Cybersecurity checklist for a small business: 20 points](/en/blog/cybersecurity-checklist-for-a-small-business/).

## Laptops and phones

The office computer makes it into the plan while laptops and work phones are often left out. Set a rule: no work file lives on one device only, and it moves to the shared folder at the end of the day. Photos and videos shot on a visit are copied the day you return. Do not treat chat attachments as storage.

Once a week, check that fresh files from laptops have arrived.

## Questions and answers

### Will a USB stick do?

For a while, but it gets lost and fails. It should not be your only copy.

### Is the cloud not enough?

With a blocked account or no internet you cannot reach it. A second medium is needed.

### Should backups be encrypted?

If they hold customer or financial data, yes. Keep the key separately.

### How many old copies should I keep?

Several dates, since a mistake may surface late. CISA advises being able to roll back at least seven days.

## Conclusion

Three copies, two media, one off site and a monthly test. Today, pick your three most important folders and switch on automatic backup.

## More on this topic

- [Cybersecurity checklist for a small business: 20 points](/en/blog/cybersecurity-checklist-for-a-small-business/)
- [Video footage library: folders, file names and backups](/en/blog/video-footage-library/)
- [Google Drive for business: folder structure and access rules](/en/blog/google-drive-for-business/)
