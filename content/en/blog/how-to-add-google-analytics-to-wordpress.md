---
title: How to add Google Analytics to WordPress with Site Kit
description: How to add Google Analytics to WordPress: Site Kit plugin steps, choosing a property, checking data, avoiding double counting and privacy basics.
date: 2026-12-27
slug: how-to-add-google-analytics-to-wordpress
type: article
tags: wordpress, google analytics, site kit, website analytics
key: wordpress-saytiga-google-analytics-ornatish
rubric: sotuv
cohort: biz3
---

How to add Google Analytics to WordPress: the simplest official route is Google's Site Kit plugin. Install and activate it, sign in with Google and choose your existing Analytics property. The site must be public; maintenance mode or a password wall stops the connection.

## Before you start

You need WordPress admin rights with permission to install plugins, a Google account (preferably the company's), a Google Analytics property (create one if needed: [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)) and a live site. The [Site Kit page](https://wordpress.org/plugins/google-site-kit/) describes it as Google's official, free plugin and lists WordPress 5.2+, PHP 7.4+ and an available REST API as requirements (as of December 2026).

## Steps

Following [Google's help article](https://support.google.com/analytics/answer/11898619):

1. In WordPress open Plugins → Add New.
2. Search for Site Kit by Google and click Install Now.
3. Click Activate.
4. Open Site Kit and tick Connect Google Analytics as part of your setup.
5. Click Sign in with Google and choose the account with the property.
6. Grant permissions, verify the site and add it to Search Console.
7. Click Set up Google Analytics, pick the property and finish with Complete Setup.

Menu names may differ by version. Each admin connects their own Google account.

## Other methods

| Method | Who it suits | Note |
|---|---|---|
| Site Kit | Most sites | No code editing |
| Google Tag Manager | Many tags | [Google Tag Manager basics: tags, triggers and clean setup](/en/blog/google-tag-manager-basics/) |
| Manual code | With a developer | May vanish on a theme update |

Use only one, or page views count twice.

## From Level Marketing's experience: set up for the report

Level Marketing is a marketing agency in Tashkent with 3 years of work. Our process has six steps: brief, strategy, content, launch, optimisation and report, where we compare plan with actual.

Our advice from that: before installing, write down what you want the site to tell you, such as which source brings leads or whether people reach the price page. Then mark the matching actions, like form submission or button taps, as key events. Otherwise the dashboard fills with numbers and answers no decision. We can review measurement together in a [free audit](/en/request/).

Record the first month's figures in the report as the starting point, and note the installation date so missing earlier data raises no questions.

## Verifying the installation

1. Open the site on another device or in a private window.
2. Look for yourself in the Analytics realtime report.
3. If nothing shows, wait: the plugin page says data may take a few days after connecting.
4. Confirm with a tag assistant that there is one G- tag.

Then exclude your own visits: [How to exclude internal traffic in GA4: setup guide](/en/blog/how-to-exclude-internal-traffic-in-ga4/).

## Counting leads

Page views alone are not useful. Collect form sends, phone taps and Telegram link clicks as events and tag ad links with UTM: [UTM tags: how to know where every customer came from](/en/blog/utm-tags/). Illustrative: 1,000 visits and 12 leads is a 1.2% conversion. Split by source, it shows where to spend.

## Common mistakes

A tag in both theme and plugin; maintenance mode left on; a cache plugin serving the old page; the property on a staff member's personal account; no mention of analytics in the privacy policy.

## Decide who owns the property

Create the Analytics property in the company's Google account. If a contractor opens it in theirs, the history may stay with them. Record the account, the administrators, the contractor's role and the date.

## If no data appears

Check that the site is publicly reachable; the plugin is active and Google connected; the right property is selected; the cache is cleared; a cookie banner is not holding the tag back; you tested without an ad blocker; and Site Health shows no REST API error.

## The first month

Once a week answer four questions: where most visits came from, which pages were opened most, where people left and how many leads arrived. If there are many visits but no leads after the price page, shorten the form or explain pricing better, one change at a time. State data collection in your privacy policy and never send names or phone numbers to Analytics.

## Updates and backup

Back up the site before updating the plugin, theme or WordPress. Afterwards open the home page and the enquiry form and confirm the visit appears in the realtime report. Tell a developer who moves the site to a new theme where the analytics tag is connected, or the old code may vanish or a second copy appear. Name one person to check monthly that data still arrives.

## When to call a developer

If hosting rights block installation, Site Health shows a REST API error, or no data arrives for days after all checks, do not try plugin after plugin. Send the developer the address, theme, plugin list, a screenshot and the property ID.

## Questions and answers

### Is Site Kit paid?

The plugin is free; individual Google services have their own terms and possible fees.

### Why is data delayed?

Reports need processing; check setup in realtime.

### Is it enough for an online shop?

For basic metrics yes; order and revenue events are set up separately.

## Conclusion

Install one method, check there are no duplicates and collect leads as events. A [free audit](/en/request/) is available.

## More on this topic

- [Google Analytics 4 basics: setup for a small business website](/en/blog/google-analytics-4-basics/)
- [Google Tag Manager basics: tags, triggers and clean setup](/en/blog/google-tag-manager-basics/)
- [How to exclude internal traffic in GA4: setup guide](/en/blog/how-to-exclude-internal-traffic-in-ga4/)
