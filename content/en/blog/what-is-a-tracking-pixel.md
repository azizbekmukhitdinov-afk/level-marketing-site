---
title: What is a tracking pixel: how it works
description: What is an advertising tracking pixel: website code, events, browser versus server sending, installation steps, testing, privacy and common mistakes.
date: 2026-12-25
slug: what-is-a-tracking-pixel
type: article
tags: tracking pixel, advertising, conversions, analytics
key: piksel-nima
rubric: target
cohort: biz
---

**A tracking pixel** is a small piece of code on a website that tells an ad platform what a visitor did: opened a page, added to the basket, left an enquiry or bought. With that data the platform measures ad results, builds audiences and looks for people similar to your buyers.

## How a pixel works

The code runs when a page loads and sends a signal from the browser to the platform's server, stating which **event** happened and which visit it belongs to. Meta, Google, TikTok and Yandex each have their own pixel or tag, and one does not replace another.

| Event | When it is sent | Why it matters |
|---|---|---|
| Page view | on every load | building audiences |
| Product view | on a product page | spotting interest |
| Add to basket | on click | recovering abandoners |
| Enquiry sent | after a successful form | measuring lead cost |
| Purchase | after payment is confirmed | measuring revenue |

## Why you need it

Without a pixel the account sees the click and nothing after it. With one you can optimise for results, run [repeat ads](/en/blog/how-retargeting-works/) to visitors and see which advert produced enquiries.

## Browser pixel and server sending

Ad blockers, browser limits and user settings lose some browser signals. Platforms therefore offer server-side sending, which Meta calls the Conversions API. If both run, they need a shared event ID so nothing is counted twice. See [Meta Pixel and Conversions API](/en/blog/meta-pixel-and-conversions-api/) for setup.

## Example: setting up the enquiry event

Illustrative case: a course site has a form. Set correctly, the event fires after the visitor presses "Send" and sees a success message. Set wrongly, it fires on the click even with an invalid number, so the account shows 120 enquiries while the CRM has 80. The test is easy: try sending an empty form, and no event should go.

| Check | Expected result |
|---|---|
| Open the page | one page view |
| Send an empty form | no enquiry event |
| Send a valid form | one enquiry event |
| Refresh the page | the enquiry is not counted again |

## From Level Marketing's experience: when the pixel matters

Our Tashkent agency has managed over $600,000 of Meta ad budgets. A reminder: not every project sends people to a website. For many, the enquiry stays in a Meta lead form, so the platform sees the result itself.

In our accounts the average lead-form cost is $0.49 for clinics, $1.59 in education and $1.89 in B2B and production. If you do use a site, we advise testing events before launch: submit the form and confirm the event arrives, or the budget will optimise on a wrong signal. We can review your site tracking in a [free audit](/en/request/).

One more tip: record who set up the tracking and which ad account it is connected to, and keep ownership of access with the business owner.

## Installation steps

1. Create a pixel or tag in your ad account.
2. Add the code directly or through a tag manager; many site builders have a ready integration.
3. Mark the key events: enquiry, call button, purchase.
4. Verify your domain if the platform asks.
5. In test mode, submit a form and watch the event arrive.
6. A week later compare the account figures with your CRM.

Button and menu names change, so take exact steps from the platform's official help.

## Privacy

A pixel passes visitor actions to a third party. Say so in your privacy policy and check that sensitive data such as diagnoses or document numbers never enter URLs or event parameters. See [lex.uz](https://lex.uz) for personal data rules.

## Common mistakes

- the code installed twice, doubling events;
- the enquiry event firing when the form opens;
- test visits counted in reports;
- the code disappearing after a site update;
- the wrong pixel connected to the account.

Recheck events monthly. If enquiries in the account suddenly drop to zero or jump, look at the code and recent site changes first.

## Using the data

Collected events serve three jobs. First, audiences, such as people who viewed prices but did not enquire. Second, exclusions: buyers are not shown the offer for newcomers. Third, measurement: you see which advert brings real enquiries rather than cheap views.

With little traffic an audience may be too narrow, so lengthen the window or use a broader event. With few events automated optimisation learns slowly, and optimising for enquiries rather than purchases can be more practical.

## Who installs it

On a simple site builder the owner can connect it. On a custom site a developer adds the code and the media buyer checks the event logic. Write the task down: which button, which page, which event.

## Questions and answers

### Is a pixel free?
Platforms provide it free; installation may take a specialist's time.

### Do you need one without a website?
No. Lead form and message campaigns work without a site.

### Is a pixel the same as UTM?
No. UTM writes the source into a link, while a pixel reports actions on the site. [UTM tags](/en/blog/utm-tags/) and a pixel work well together.

## Conclusion

A pixel connects advertising with behaviour on your site. Set up a few correct events and test them after every change.

## More on this topic

- [Meta Pixel and Conversions API: 2026 setup guide and changes](/en/blog/meta-pixel-and-conversions-api/)
- [Retargeting: how to bring back people who didn't buy](/en/blog/how-retargeting-works/)
- [UTM tags: how to know where every customer came from](/en/blog/utm-tags/)
