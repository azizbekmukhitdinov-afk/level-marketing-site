---
title: What is VirusTotal: checking files and links, privacy rule
description: What VirusTotal is, how to check a suspicious Telegram link or a supplier invoice attachment, how to read the result, APK and API limits, and what never to upload.
date: 2026-12-13
slug: virustotal-for-business
type: article
tags: VirusTotal, antivirus, phishing, cybersecurity, business
key: virustotal-biznes-uchun
rubric: biznes
---

VirusTotal is a free online service that checks a file, link, domain or IP address against more than 70 antivirus scanners and website blocklists at once, according to its official documentation. It belongs to Google. The key warning: an uploaded file can become visible to other users and premium customers, so never upload contracts, client databases or passports.

## How VirusTotal works and who does the checking

VirusTotal does not issue its own verdict. It collects the answers of independent antivirus engines on one page. The official "How it works" page says the service works with over 70 antivirus scanners and URL and domain blocklisting services, does not promote any of them and acts as an aggregator.

There are three ways to check something:

- **Upload a file.** Choose the file in your browser and the service scans it.
- **Paste a link (URL) or a domain.** No file is uploaded, only the address is checked.
- **Search by hash.** If you know the file's fingerprint (hash), you can find an existing report without uploading the file itself. This is the safest route.

There are also browser extensions, desktop uploaders and an API. For anyone searching for a VirusTotal download: nothing needs installing, the service works as a web page. Mobile apps for VirusTotal are community-made, not built by the service itself, and the documentation says the company is not responsible for them.

## VirusTotal privacy: what you must not upload

This is the most important part of the article. According to the official documentation, the basic results for a submitted file or link are shared with the submitter and with the partner engines that examine it, reports are shared with the public VirusTotal community, and the contents of files and pages may also be shared with premium customers ([How it works](https://docs.virustotal.com/docs/how-it-works)).

In practice an uploaded file stops being "only yours". Use this table to decide.

| File or data | Upload to VirusTotal? |
|---|---|
| Installer downloaded from the internet (.exe, .apk) | Yes, usually fine |
| Attachment, ZIP or PDF from a stranger | Yes, if it holds none of your data |
| Contract, invoice, price list | No |
| Client database, Excel report | No |
| Passport, ID card, digital-signature key | No, never |
| Passwords, keys, banking details | No |

The safe order: search by hash first. In Windows PowerShell the command `Get-FileHash file.pdf` prints the SHA-256 hash. Paste it into the VirusTotal search: if someone already uploaded the file, the report opens at once and you send nothing. If there is no report, upload only what contains none of your data.

If you uploaded a confidential file by mistake, the official FAQ tells you to contact VirusTotal through a dedicated contact form ([FAQ entry](https://docs.virustotal.com/docs/accidental-upload)). The outcome is not guaranteed, so do not upload it in the first place. The service also has a separate Private Scanning mode: it does not share files with third parties, but it does not return antivirus verdicts either ([Private Scanning](https://docs.virustotal.com/docs/private-scanning)). Check the current terms and price in the documentation.

## VirusTotal URL check: a suspicious link from Telegram

This is the most common case. A message in Telegram or Instagram says "pay the invoice" or "view the document" and carries a link. Do this:

1. Do **not** click the link. Press and hold it and choose "copy address".
2. Open VirusTotal, go to the "URL" tab and paste the address.
3. Wait for the report. It shows how many engines flagged the address as malicious or phishing.
4. Look at the domain too: the "Details" section may show when it was registered. A "bank" or "delivery" site created a few days ago is a reason for suspicion.
5. If the link is shortened (bit.ly and similar), expand the full address first and check that one.
6. Even with a "clean" result, never enter a password, card number or code on the page.

The last rule matters: a brand-new phishing page may not be known to any engine yet, so "0 detections" does not mean safe.

## A "supplier invoice" attachment: step by step

An accountant receives a ZIP, PDF, Excel or .exe named "invoice", "reconciliation act" or "contract":

1. Check the extension. An invoice does not arrive as .exe, .scr, .js or with a double extension (`invoice.pdf.exe`). Turn on file extensions in Windows.
2. Without opening the file, get its hash and search VirusTotal.
3. If there is no report and the file holds none of your data (for example an unknown installer), upload it. If it might be the real invoice you were expecting, do not upload it: call the sender through another channel first.
4. If the archive is password-protected and the password sits in the same message, be careful: that is a common way to slip past antivirus. Archives are covered in [WinRAR: what it is, 7-Zip and password-protected archives](/en/blog/winrar-for-business/).
5. If the payment details in the "invoice" changed, confirm them by phone. That is fraud aimed at a person, not a file, and VirusTotal will not see it.

## How to read a VirusTotal result

The top of the report shows how many engines out of the total detected something, for example 3/70. The number alone is not enough: the detection names matter too.

| Result (illustrative) | Usual meaning | What to do |
|---|---|---|
| 0/70 | Nobody has flagged it yet | May be a fresh threat; do not run it if the source is doubtful |
| 1–2/70, names like "Generic" | Often a false positive | Check the source, re-check the report later |
| 3–10/70, "Trojan", "Stealer" | Serious suspicion | Do not open, delete |
| 15 or more | Probably malicious | Do not open; if opened, follow the steps below |

Illustrative example: a supplier's installer shows 2/70 and both engines say "Generic" or "Heur". That is usually a heuristic warning: the behaviour looks suspicious but is not proven malicious. Decision: do not install, call the supplier and download from the official site.

If your own file is flagged by mistake, the official guidance is to click "Reanalyse" and then contact the antivirus company that flagged it directly, because VirusTotal cannot change third-party detections ([false positives](https://docs.virustotal.com/docs/false-positive)).

## VirusTotal APK and API: limits for business

**VirusTotal APK.** According to the documentation the service scans any binary content, including Android APKs ([documentation](https://docs.virustotal.com/docs/file-types)). If a supplier sends an .apk saying "install our app", check it. But installing outside Google Play is risky in itself, so a "clean" result is no guarantee.

**VirusTotal API.** Any registered user can get an API key. The public API is limited, though: by default at most 4 requests per minute, and under the official terms it must not be used in commercial products or services or as a substitute for antivirus ([API overview](https://docs.virustotal.com/docs/api-overview)). If your product must check files automatically, ask VirusTotal about paid terms.

**AI.** The documentation has a VirusTotal AI section that serves data about files, URLs, domains and IPs to AI clients. No other AI features of the service are described here. A practical trick next to it: paste only the report text (the address and detection names, no internal data) into ChatGPT, Claude or Gemini and ask for a plain explanation for the employee. Do not send client data or contracts to an AI either.

## From Level Marketing's experience: protect ad access before something happens

Level Marketing is a marketing agency in Tashkent, three years old, with more than 25 specialists. We have managed more than $600 000 of ad budgets in Meta ad accounts, so we know that access to an ad account is a key to money.

Practical rules that follow:

- **Dedicate a separate computer or browser profile to the ad account and Business Manager.** Do not open unfamiliar files and links on it.
- **Search archives with briefs, logos and creatives sent by clients by hash first.** If there is no report and the file holds none of your data, run the check.
- **Answering a lead within 30 minutes** is our rule. An infected computer with your CRM or Telegram breaks that window, so decide in advance on a spare computer and a sign-in method.
- **We present the monthly report in person at the client's office.** Open files for such a meeting from your own cloud, not from an unknown flash drive.

| Ad security layer | Who owns it |
|---|---|
| File and link check (VirusTotal) | Every employee |
| Antivirus and updates | Office and IT |
| Two-step sign-in, access rights | Ad account owner |
| Password-protected archive and backups | Accountant, manager |

A detailed account plan: [Business account security: protecting Instagram and Telegram](/en/blog/business-account-security/). To review office and ad security together, [leave a request for a free audit](/en/request/).

## Phishing protection: 6 rules for staff

1. **Stop before you click.** "Urgent", "we will block you", "last chance" is a signal.
2. **Read the domain.** `kapitalbank.uz` and `kapital-bank.top` are different sites. Open banks and government services only from an address you saved yourself.
3. **Check links and files in VirusTotal**, but do not upload files with personal data.
4. **Give nobody a code, password or card number,** even a "bank employee" or "the director". If the director writes, call back.
5. **Show file extensions.** Do not open `.exe`, `.scr`, `.js` or `.apk` files as a "document".
6. **If in doubt, disconnect the computer from the network** and tell the person in charge; change passwords from another device.

To bring passwords into order, see [What is Bitwarden: a team password manager, pricing and rules](/en/blog/bitwarden-for-business/) and [What is KeePass: free password manager, KeePassXC for teams](/en/blog/keepass-for-business/).

## VirusTotal does not replace antivirus

Limits:

- It is a **one-off check**, not constant protection in the background.
- A new, not yet known threat can pass with "0 detections".
- It does not see **deception of a person**: a harmless PDF with "new payment details" is still fraud.
- A link check and the built-in antivirus of the same company do not always give the same result; the official help treats this as a separate question.

So computers need a permanent antivirus. For a comparison of products by neutral criteria see [What is Kaspersky: small office protection, free tools and a plan](/en/blog/kaspersky-for-business/), [ESET NOD32 explained: office products, keys and update risks](/en/blog/eset-nod32-for-business/) and [Dr.Web explained: CureIt, business products and an infection plan](/en/blog/dr-web-for-business/).

## Questions and answers

### Can VirusTotal be trusted?

The service issues no verdict of its own; it gathers results from many antivirus companies. It is a reliable helper but not a final decision: a "clean" result is not a guarantee, and "1–2 detections" is often a false alarm.

### Can others see a file I upload to VirusTotal?

According to the official documentation, yes: reports are shared with the public community and file contents may be shared with premium customers. Do not upload contracts or personal documents.

### Is VirusTotal free, and can a company use it?

Checking on the website is free for an ordinary user. The documentation states the service is free for non-commercial use, so read the current terms on automation and the API and ask VirusTotal if needed.

### The result shows 1–2 detections. May I install it?

Look at the source. If the program comes from the official site and the detections are of the "Generic" kind, it is probably a false positive. If the source is unfamiliar, do not install.

## Conclusion

VirusTotal is a "second opinion" service: quick and free for checking a link or an unfamiliar file, but unsuitable for confidential files and no replacement for antivirus. Write the rule down for your team: hash first, upload second, confidential documents never. If you want to assess the security of your ads and accounts, ask Level Marketing for a free audit.

## More on this topic

- [What is Kaspersky: small office protection, free tools and a plan](/en/blog/kaspersky-for-business/)
- [ESET NOD32 explained: office products, keys and update risks](/en/blog/eset-nod32-for-business/)
- [Dr.Web explained: CureIt, business products and an infection plan](/en/blog/dr-web-for-business/)
