---
title: How to connect Claude to ad accounts for reporting
description: How to connect Claude to ad accounts: Meta's official connector, steps and permissions, the Google Ads option, ready prompts and safety checks.
date: 2026-12-27
slug: how-to-connect-claude-to-ad-accounts
type: article
tags: Claude, Meta ads, ad reporting, MCP, artificial intelligence
key: claude-ni-reklama-kabinetiga-ulab-hisobot-olish
rubric: target
cohort: biz3
---

How to connect Claude to ad accounts in Meta: add a custom connector in Claude with the address `https://mcp.facebook.com/ads` and authorise it through your Facebook account. After that you can ask for campaign figures in plain language. Start with read access only, with no rights to change campaigns or budgets.

## What the Meta connector is

On 29 April 2026 Meta announced AI connectors for advertising in open beta ([Meta announcement](https://www.facebook.com/business/news/meta-ads-ai-connectors)). They are built on an MCP server and a command line tool. According to the announcement, the MCP connection needs no developer credentials or coding. Capabilities include reporting and insights, creating and editing campaigns, catalogues and signal diagnostics. What MCP is, is explained in [What is an MCP server: connecting AI to your CRM and Sheets](/en/blog/what-is-mcp-server/).

Beta means terms can change. Open the setup link in the announcement before connecting.

## Steps in Claude

A plain warning first: we found no official step-by-step guide for this exact pairing of Claude and the Meta connector. Meta's documentation gives the server address and shows setup for other clients, while the [Claude help page](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) explains how to add any custom connector. The steps below combine the two.

1. Open the connectors page in Claude, click "+ Add", then "Add custom connector". The free plan allows one custom connector. On Team and Enterprise an owner adds it in the organisation settings.
2. Enter `https://mcp.facebook.com/ads` as the server address ([Meta documentation](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started)), click "Continue" and check the name.
3. Under "Sign-in method" choose OAuth, click "Add" and log in with Facebook.
4. We suggest using a profile that already has access to the ad account you need.
5. Read the requested permissions and deny the unnecessary ones.

If sign-in fails, open [Meta's article on the connectors](https://www.facebook.com/business/help/1456422242197840), where the company sends readers for supported platforms. For Claude Code, Meta describes a different route: your own Meta app and its ID in the command that adds the server. A typical business owner does not usually need that.

## Permissions and limits

The documentation lists `ads_mcp_management` plus `ads_read` or `ads_management` as the minimum. Read access is enough for reports, while management rights allow changes to campaigns and budgets. Meta also offers rules that restrict agent actions, such as blocking budget increases or new ads, though these are in limited availability ([rules documentation](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices.md)).

| Task | Right needed | Risk |
|---|---|---|
| Weekly report | read | low |
| Comparing creatives | read | low |
| Creating a campaign | manage | medium |
| Changing a budget | manage | high |

Claude lets you switch off writing tools and approve each call. Do not choose "always allow" at the start.

## From Level Marketing's experience: know where numbers come from

Level Marketing is a marketing agency in Tashkent that has managed over $600,000 of budgets in Meta ad accounts. Our reporting rests on comparing plan with actual result, and the monthly report is presented in person at the client's office. So we advise against treating an AI table as the final report: it sees the ad account, not the sales.

Lead cost in an account depends strongly on the niche: across our ad accounts it averages $0.49 in clinics and $2.02 in real estate. These are advertising figures, not sales. The AI assistant in our CRM reminds the team about leads with no call, and we suggest you keep your ad report next to your CRM too. We can check your report together in a [free audit](/en/request/).

## Ready prompts

> Make a table for each campaign over the last 7 days: spend, leads, cost per lead. Compare with the previous 7 days. Change nothing.

> Show the 5 active ads with the highest cost per lead. Add spend and impressions. Mark separately those with too little data to judge.

> Write a 10-line report for a manager: what changed, a likely cause, what to check. Label the cause as a hypothesis.

Sample result (illustrative): "In one of three campaigns cost per lead rose from 30,000 to 45,000 soums; frequency is up, the creative may be tired, worth checking."

## The Google Ads option

Google also has an official open-source MCP server ([documentation](https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server)). It needs developer setup: a Google Cloud project, Python and authentication. Note that according to the documentation the server is not read-only by default; it includes some tools that make changes. If you only need reports, disable the change sections in its configuration file. Hand this to a developer.

## How to check the result

In the first week compare the total spend and lead count in Claude's answer with Ads Manager. State dates, time zone and currency in the request. If the model names a cause, it is a hypothesis: verify it. Do not paste customers' phone numbers or other personal data into the chat. Never give account access to unknown servers: Anthropic also advises connecting only to those you trust. If you stop using the connection, revoke it.

## Questions and answers

### Can Claude change campaigns by itself?

If management rights were granted, yes. Keep read-only access for reports.

### Is it free?

Meta's announcement names no price. Claude's plan limits apply, and the free plan allows one custom connector.

### Does it work from Uzbekistan?

The connector is in open beta. Check availability for your ad account and Claude account yourself.

### Can I just export the data?

Often yes: download a CSV and ask Claude to analyse the file with no connection at all.

## Conclusion

Start with read access, reconcile numbers with the account and add sales from your CRM. AI speeds up the report, while the decision stays yours. To find what is lost between the ad account and the sale, start with a free audit.

## More on this topic

- [What is an MCP server: connecting AI to your CRM and Sheets](/en/blog/what-is-mcp-server/)
- [Analysing ad reports with AI: anomalies, CPL and decisions](/en/blog/ai-ad-report-analysis/)
- [What an advertising report should include](/en/blog/what-an-ad-report-should-include/)
