---
title: FileZilla explained: FTP, SFTP and uploading files to hosting
description: FileZilla is a free FTP/SFTP client. Where to download it, FTP vs SFTP, replacing a banner, backing up a site, and giving a freelancer a separate account.
date: 2026-12-13
slug: filezilla-for-business
type: article
tags: filezilla, ftp, sftp, hosting, website security
key: filezilla-biznes-uchun
rubric: biznes
---

FileZilla is a free, open-source program (an FTP/SFTP client) that moves files between your computer and a hosting server. A business owner needs it to replace an image on the website, keep a backup copy or hand files to a developer. Below: where to download it, how the protocols differ, step-by-step guides and safety rules.

## What FileZilla is and why you need it

Hosting is a computer where your site's files live. To copy them without a control panel, people use a program that connects over FTP or SFTP. FileZilla is one such program: your computer on the left, the server on the right, and you move files with the mouse.

Three names are often confused:

| Name | What it is | Who needs it |
|---|---|---|
| FileZilla Client | the program that sends files, free | anyone who uploads files to a website |
| FileZilla Server | server software that receives files | a technical person with their own server |
| FileZilla Pro | paid version: cloud storage besides FTP and SFTP | people who work with several services |

The official product page lists Amazon S3, Google Drive, OneDrive, Dropbox, WebDAV and other cloud protocols for Pro ([filezillapro.com](https://filezillapro.com/filezilla-pro/)). Check prices on filezilla-project.org and filezillapro.com: they change, so this article gives no sums. For most small businesses the free client is enough.

## FileZilla download: only from the official site

Download FileZilla Client only from the project's official site, filezilla-project.org. Other sites may wrap the installer in their own downloader and offer extra programs. So:

1. A search for "filezilla download" often shows ads at the top, so check the address in the browser bar.
2. If an unexpected extra offer appears during installation, decline it or stop the installation.
3. Versions exist for Windows, Mac and Linux; choose yours.

Read for yourself what the official site says about the installer, and do not click "Next" in windows you do not understand. The same rule applies to the searches "filezilla server download" and "filezilla client download".

## FTP, SFTP and FTPS: what is the difference

All three transfer files; the difference is safety.

| Protocol | Encryption | Usual port | Advice |
|---|---|---|---|
| FTP | none: the password travels in the open | 21 | only if nothing else is offered |
| FTPS | yes (SSL/TLS) | 21 or 990 | good if hosting supports it |
| SFTP | yes (over SSH) | 22 | first choice |

In plain words: ordinary FTP is a postcard, SFTP and FTPS are a sealed envelope. Your hosting company tells you which one you have (usually in the welcome email or in the panel). If SFTP is available, choose it. Hosting and domain basics: [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/).

## Site Manager: set it up once

In "Site Manager" (File → Site Manager) FileZilla stores your list of servers. When you add a new one you enter:

- **Host:** the address from your hosting company (for example ftp.yoursite.uz or the server IP);
- **Protocol:** SFTP or "FTP with TLS";
- **Port:** usually left empty or 22/21;
- **Logon type:** "Normal", with user name and password.

Take the details from the hosting email; the panel has a section for FTP accounts (if you use cPanel, see [cPanel explained for a business owner](/en/blog/cpanel-for-business/)).

## Step by step: replace a banner on the website

1. Connect through Site Manager; the server folders appear on the right.
2. Find the site folder: often `public_html` or `www`.
3. Open the images folder (for example `images` or `wp-content/uploads`).
4. Note the old banner's name and first download it to your computer: that is your backup.
5. Drag the new image with the same name from left to right and confirm the overwrite.
6. Refresh the site in the browser with Ctrl+F5.

Illustrative example: the old banner is 2.4 MB, the new one is compressed to 300 KB. At 5 Mbit/s, 2.4 MB takes about 4 seconds and 300 KB about 0.5 seconds, so the home page becomes noticeably faster. More on speed: [Website speed: how a slow page wastes your ad leads](/en/blog/website-speed/).

## Step by step: back up the site

Before a developer starts work, take the whole folder.

1. Connect and open the site's root folder.
2. On the left create an empty folder `backup_2026-12-13`.
3. Drag the server folder to the left.
4. Watch the "Failed transfers" and "Successful transfers" tabs: if there is an error, send those files again.
5. The database (for example in WordPress) is not copied over FTP: export it from the hosting panel.

Illustrative example: a 1.2 GB site is about 9,830 Mbit. At 40 Mbit/s copying takes about 4 minutes, at 5 Mbit/s about 33 minutes. Make the copy in advance, without hurry.

## From Level Marketing's experience: order when handing over a site

Level Marketing is a marketing agency in Tashkent, 3 years old; 30+ brands trust us and we have run 200+ projects. Uploading files is technical work, but the business result sits behind it: people from ads land on that page.

Practical rules for an owner that follow from our facts:

- **A 6-step process:** brief and point A → strategy (plan vs actual) → content → launch → optimisation → report and point B. Apply it to a site: do not tell a freelancer "change the banner"; first write down the result you expect (for example, the lead button on the first screen).
- **Fast reply.** We answer a lead within 30 minutes. If the lead form on the site breaks, there is nobody to answer, so after each file replacement send a test request yourself.
- **Reels in 48 hours.** We produce video quickly, so the banner on the site and the ad creative should not drift apart: the banner text should match the ad.

| What changed | What to check at once |
|---|---|
| Banner | loading and text legibility on a phone |
| Lead form | did the test request arrive |
| Phone number | does it dial on tap |

Our specialists' bonus depends on the client renewing; tie every change on your site to a result too, because a broken site loses leads. Takeaway for an owner: do not leave file replacement to "someone will do it". Have answers to three questions: who replaced it, when, and how it was checked. When working with a freelancer, the criteria in [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/) help.

If you want to know whether your site loses ad leads, [leave a request for a free audit](/en/request/). A public case: [iComfort case: Instagram and paid ads for an electronics store](/en/blog/case-icomfort/).

## Safety: password, SFTP and a freelancer's access

The right to upload files to a site is also the right to break it. So:

- **Use SFTP.** Ordinary FTP sends the password in the open, which is especially risky on public Wi-Fi.
- **Saved passwords.** FileZilla can store passwords in its own files. Whoever gets into your computer gets into your site. On a shared computer do not save the password, and close the connection when done. Password handling: [What is KeePass: free password manager, KeePassXC for teams](/en/blog/keepass-for-business/).
- **A separate account for a freelancer.** Do not give the main hosting password. Create a separate FTP account in the panel and, where possible, restrict it to the needed folder. After the job delete the account and change the password.
- **A work log.** Write down who changed what and when.
- **Backup before work.** Copy before every task.

General account safety: [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/). For the DNS and protection layer in front of a site: [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/).

## Common FileZilla mistakes

| Mistake | Result | How to avoid |
|---|---|---|
| File uploaded to the wrong folder | the site does not update | check the path inside `public_html` |
| Overwriting without a copy | cannot go back | download it first |
| Connecting over plain FTP | the password can be intercepted | choose SFTP or FTPS |
| Browser cache | the new banner is not visible | refresh with Ctrl+F5 |
| Letter case in the file name | the image does not open | on Linux `Logo.png` and `logo.png` are different files |
| Main password given to a freelancer | unlimited access | a separate account, delete it afterwards |

The worst mistake is the unnoticed one: the transfer broke off and a half-uploaded file stayed on the site. After work always check the failed-transfers tab at the bottom of the window.

## What to agree with a freelancer before work starts

If a developer or designer works with site files, agree in writing: which folders change, by when, whether the account is deleted afterwards, and who keeps the backup. Help with the brief: [AI for a technical brief (TZ): interview prompts and example](/en/blog/ai-technical-brief-writer/). Budget and scope: [Website cost in Uzbekistan: landing page, corporate site, store](/en/blog/website-cost/).

## Three uses for an owner

### 1. Save a backup of the site

Before working with a new developer, download the whole folder to your computer or a separate drive. A copy lets you restore the site after a breakage.

### 2. Replace a banner, picture or PDF

A promotion ended and the banner must change. The panel can do it, but in FTP it is faster to keep the file name and overwrite.

### 3. Hand files to a developer or designer

For big files (video, layouts) a cloud link is enough for a freelancer. For site files, use a separate SFTP account: free, supervised and closed afterwards.

## FileZilla and alternatives

| Criterion | FileZilla Client | Hosting file manager | Cloud (Drive etc.) |
|---|---|---|---|
| Price | free | included in hosting | depends on plan |
| Bulk upload | convenient | slow, in the browser | browser or app |
| Straight to the server | yes | yes | no |
| Installation needed | yes | no | no |

For a few files the panel is enough; for many or large files FileZilla is more convenient.

## Questions and answers

### Is FileZilla free?

FileZilla Client is free and open source. The Pro version is paid; check the price on the official site.

### What is FileZilla Server?

It is not a client but the receiving side: it runs an FTP/SFTP server on your computer. An ordinary owner does not need it; a technical person sets it up.

### Which to choose, FTP or SFTP?

SFTP if possible. If hosting offers FTPS, that is good too. Plain FTP is a last resort.

### What should I do when a freelancer's job is finished?

Delete their FTP account, change the main hosting password and check the site.

## Conclusion

FileZilla is a simple, free tool that works with any hosting. Download it only from the official site, use SFTP, give a freelancer a separate account and delete it after the job. To check how your site receives ad leads, use Level Marketing's free audit.

## More on this topic

- [What are a domain and hosting? Costs and checklist](/en/blog/what-are-domain-and-hosting/)
- [What is Cloudflare: DNS, SSL and site protection setup](/en/blog/cloudflare-for-business/)
- [What is KeePass: free password manager, KeePassXC for teams](/en/blog/keepass-for-business/)
