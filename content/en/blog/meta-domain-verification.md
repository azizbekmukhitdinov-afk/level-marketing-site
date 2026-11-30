---
title: Meta domain verification: DNS record, meta tag or HTML file
description: How to verify a domain in a Meta business portfolio: DNS TXT record, meta tag or HTML file, which method to choose, common errors and why it matters for link control.
date: 2026-12-01
slug: meta-domain-verification
type: article
tags: meta ads, domain verification, dns, business portfolio
key: meta-domen-tasdiqlash
rubric: target
---

Domain verification proves that your website's domain belongs to your Meta business portfolio. It takes five minutes, yet many companies put it off for years and then hit problems with business verification, link editing or a change of agency. Below are the three methods, how to choose between them and the mistakes we see most often.

## What domain verification gives you

According to Meta's developer documentation, once a domain is verified its owner [controls editing privileges for links and content](https://developers.facebook.com/docs/sharing/domain-verification): you decide who can change the headline, image and description of links pointing to your site. That makes it harder for others to use your domain to spread misleading information.

Practical benefits:

- **Control over link previews.** In posts and ads linking to your site, only the portfolios you allow can change the headline and image.
- **Easier business verification.** A verified domain serves as one of the confirmation methods. More in [Meta business verification: documents and refusal reasons](/en/blog/meta-business-verification/).
- **Clear asset ownership.** When you change agency or freelancer, the domain stays in your portfolio.
- **Cleaner event setup.** In late 2020, around the iOS 14 changes, Meta [recommended domain verification](https://developers.facebook.com/blog/post/2020/12/16/preparing-partners-ios-14-mobile-web-advertising) for advertisers whose pixel is used across several portfolios, so that event configuration would not break. Meta later simplified event setup, but if Events Manager still shows a domain warning, verify the domain first.

How to install the pixel itself is covered in [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/).

## Which domain to verify

Meta asks you to verify the main domain, the "effective top-level domain plus one" (eTLD+1). For shop.oilamebel.uz and www.oilamebel.uz, the domain to verify is oilamebel.uz. You do not need a separate procedure for each subdomain.

One important limit: if your site sits on a site builder's free subdomain (something like name.builder.com), you do not control its DNS and cannot verify it as yours. For advertising it is better to own a domain; see also [How to build a business website: site builder, AI or developer](/en/blog/how-to-build-a-business-website/).

If an agency works for a client, Meta's guide says the domain should be [verified in the owner's portfolio](https://developers.facebook.com/docs/sharing/domain-verification/verifying-your-domain), and the owner then shares access with the agency. A domain verified in the agency's portfolio causes trouble when the partnership ends. How to grant access properly: [Giving an agency access to your Meta ad account, the safe way](/en/blog/give-agency-access-meta-ad-account/).

## Three methods: which one fits you

In Business Settings → Brand Safety → Domains, click "Add", enter the domain and choose a method. One method is enough.

| Method | What you do | Best for | Access needed |
|---|---|---|---|
| DNS TXT record | Add Meta's TXT line to the domain's DNS | Anyone with access to the domain panel | Registrar or hosting panel |
| Meta tag | Paste a tag into the head of the home page | Sites on a builder or CMS | Site admin panel |
| HTML file | Upload Meta's file to the site's root folder | Sites on their own server | Hosting file manager or FTP |

We recommend DNS. The record survives a site rebuild or redesign, whereas a meta tag can disappear with an old template. For all three methods Meta asks you to keep the record, tag or file in place, because the check is repeated periodically.

## DNS TXT step by step

1. In Domains, select your domain and open the DNS Verification tab.
2. Copy the TXT value Meta gives you.
3. Go to the DNS settings at your domain registrar or hosting.
4. Add a new TXT record: enter "@" in the Host field if your panel requires it, and paste Meta's string as the value.
5. Save and wait a little.
6. Click Verify in Meta.

Meta's guide says DNS changes usually propagate within minutes but can take up to 72 hours. So if the first attempt says "not verified", do not delete and re-add the record; wait.

## Meta tag and HTML file

With the meta tag method you add Meta's line to the head section of your home page. Many site builders have a field called "page settings", "custom code" or "HTML head" for this. After adding it, open the home page in a browser and view the page source: is the tag really there? Then click Verify.

With the HTML file method you download the file from Meta and place it in the site's root folder, so the file opens at oilamebel.uz/file-name.html. You need access to the hosting root for this, which is why it often does not work on site builders.

## If it fails: common mistakes

| Symptom | Likely cause | What to do |
|---|---|---|
| DNS: "not found" | Change has not propagated yet | Wait 1–24 hours and check again |
| Record exists but no verification | TXT was added to a subdomain (www) | Add the TXT to the root domain (@) |
| Meta tag not found | Tag is in the body or on another page | Move the tag to the home page head |
| Tag was there, then verification dropped | Tag disappeared with a template change | Restore the tag or switch to DNS |
| "Domain is in another portfolio" | An agency or former employee verified it earlier | Ask them to remove the domain from that portfolio |
| HTML file returns 404 | File was uploaded to a subfolder, not the root | Move the file to the root folder |

## After verification

When the domain shows "Verified", the job is not quite done. Build three habits:

- **Tidy up access.** In Domains, check which people and partner portfolios have access to the domain. Give the agency only the level it needs, and remove a departing employee's access immediately.
- **Keep an asset register.** In a simple sheet, note the domain, the verification method, who has access to the DNS panel and the verification date. A year later nobody will remember.
- **Check after site changes.** When you change hosting, registrar or template, look at Domains and make sure the status has not changed. When DNS moves to another provider, the TXT record is often forgotten.

## Illustrative example: a verification plan

Illustrative example. A furniture shop uses two addresses: the main oilamebel.uz and a promo site, sale.oilamebel.uz. The site is built on a site builder and the domain sits with a registrar. The marketer is responsible.

- **1.** What to verify: only oilamebel.uz (eTLD+1); the sale subdomain is covered by it.
- **2.** Method: DNS TXT, because the builder template is updated 2–3 times a year and a meta tag could vanish.
- **3.** Time: adding the record takes 5 minutes; if the record's TTL is 3,600 seconds, a first check after about an hour makes sense.
- **4.** Result: the domain is in the shop's portfolio, and the agency works only through granted access.

The maths is simple: 10–15 minutes of work in total. Compare that with finding out the domain is verified in a former agency's portfolio and spending a week of emails to get it back; for that whole week you have neither control over link previews nor domain-based verification.

## Questions and answers

### Will ads stop working without domain verification?

No. Domain verification is not required to deliver ads. It is needed for link control, business verification and asset ownership, so it is worth doing once and forgetting about.

### Can one domain be verified in two portfolios?

A domain should belong to one portfolio, usually the business owner's. Others, such as an agency or a branch, work through access the owner grants.

### Can I delete the TXT record afterwards?

No. Meta repeats the check periodically, and if the record is missing, verification can be lost. The record does not affect how the site works, so leave it.

### What if our "website" is a link-in-bio page?

You cannot verify such a service's subdomain as your own, because the service controls its DNS. For advertising and verification, get your own domain and put at least one page on it.

## Conclusion

Domain verification is a small technical task that brings order to link control, business verification and asset ownership. Pick the main domain, prefer the DNS TXT method, never delete the record, and verify the domain only in your own portfolio. If you want to check that your portfolio, domain and pixel are set up correctly, book a free audit with Level Marketing.

## More on this topic

- [Meta business portfolio (Business Manager): setup guide](/en/blog/meta-business-portfolio-setup/)
- [Meta attribution window: how to read results in your report](/en/blog/meta-attribution-window/)
- [Ads Manager leads don't match your CRM: 7 causes and a check](/en/blog/ad-leads-vs-crm-mismatch/)
