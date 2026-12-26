---
title: What is Vertex AI and how to use it: new name and pricing
description: What is Vertex AI? Google Cloud’s AI platform, now called the Gemini platform: who it is for, how to set it up and how costs add up.
date: 2026-12-26
slug: what-is-vertex-ai-and-how-to-use-it
type: article
tags: vertex ai, google cloud, gemini, ai agents
key: vertex-ai-nima-va-qanday-ishlatiladi
rubric: biznes
cohort: biz2
---

Vertex AI is Google Cloud's platform for building, running and governing models and AI agents. In April 2026 Google renamed it Gemini Enterprise Agent Platform, and the current documentation [calls it the Gemini platform](https://docs.cloud.google.com/gemini/platform/name-changes). So a search for "Vertex AI" now leads to the renamed documentation and console. It is designed for teams with developers.

## What Vertex AI is used for

It connects models to your product at company level, with access control, logs, cost management and many models in one place. According to [Google Cloud's announcement](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform), the platform is for building, scaling, governing and optimising agents. Its catalogue includes Gemini and other vendors' models. Typical tasks:

- an assistant answering customer questions from company documents;
- extracting fields from invoices and applications;
- generating images and video;
- evaluating model quality on your own data.

## What the rename changed

| Old name | April 2026 | Now |
|---|---|---|
| Vertex AI Platform | Gemini Enterprise Agent Platform | Gemini platform |
| Vertex AI Studio | Agent Studio | Studio |
| Vertex AI Agent Engine | Agent Runtime | Agent Runtime |

Google says Vertex AI services and roadmap now continue inside the new platform, not as a standalone service. Older tutorials may show the previous menu names.

## Vertex AI vs Google AI Studio

| Criterion | Google AI Studio | Vertex AI (Gemini platform) |
|---|---|---|
| Purpose | experiments and prototypes | company products |
| Start | quick, little setup | cloud project, billing, roles |
| Governance | simple | roles, logs, region, limits |
| Example | testing a prompt | running an internal assistant |

It is easiest to try an idea first in [Google AI Studio](/en/blog/google-ai-studio-for-business/).

## How to start

1. Create a Google Cloud account and project and enable billing.
2. Open Agent Platform and enable the APIs you need.
3. Give staff only the roles they need.
4. Test a model in Studio with real questions.
5. Set a budget and spending alerts.
6. A developer connects your app through the SDK or API.

The [free trial page](https://cloud.google.com/free) says new Google Cloud customers get $300 of credit; read the terms there. We found no official statement about Uzbek bank cards.

## How costs add up

You pay for usage: input and output tokens for text models, output units for images and video, and resources for agents. Prices change, so take figures from the official pricing page. An illustrative estimate: 200 questions a day at 2,000 tokens each is 400,000 tokens daily and 12 million a month. Split into input and output and multiply by their prices. Never start without a budget alert, since a leaked key can run up a bill quickly.

## From Level Marketing's experience: measure first, platform second

Level Marketing is a marketing agency in Tashkent trusted by 30+ brands. The AI assistant in our own CRM checks sales call quality and reminds the team about leads with no call. We will not name what it runs on; the lesson is the task.

Before moving to a powerful platform, pick one metric, such as unanswered enquiries or time to first reply. Our standard is 30 minutes. With a few dozen enquiries a month, a sheet with reminders is often enough; a cloud platform pays off when you have volume, security needs and a developer. A clear metric also tells you later whether the platform paid for itself, instead of leaving that to impressions. To examine your process, [request a free audit](/en/request/). Write it down before the pilot starts.

## Example: an assistant over internal documents

An illustrative case: clinic receptionists in Tashkent ask about procedures and the service list. The team tidies the documents, the agent searches them and shows the source, and 30 test questions are compared with expected answers. Diagnoses and patient data stay out of this design; check personal data rules with a lawyer.

## Running a pilot

Keep the first project to four weeks. Write the task and 30 to 50 test questions with approved answers, compare two or three models in Studio, give the best one to a few staff and log errors, then decide to continue, change or stop. Write the acceptance thresholds, for example at least 27 correct answers of 30 and no dangerous ones, before the pilot rather than after.

Decide early who can access the project, which data is uploaded and how long logs are kept, and anonymise documents with personal data before testing.

## Alternatives

If you already use AWS, [Amazon Bedrock](/en/blog/what-is-amazon-bedrock-and-how-to-use-it/) is the closer choice; in a Microsoft environment it is Microsoft Foundry. For simple agents there are no-code options described in [AI agents for business](/en/blog/ai-agent-for-business/).

## Questions and answers

### Was Vertex AI shut down?

No. It continues as the Gemini platform.

### Can I use it without a developer?

You can experiment in Studio, but production integration and security need technical help.

### Is there a free plan?

New Google Cloud customers receive credit, then pay for usage.

### Do my data train models?

Read Google Cloud's data terms and check your contract settings.

## Conclusion

Vertex AI is now the Gemini platform, aimed at company-grade agent projects. Start with a small test and a budget cap. If you are unsure which process needs AI, start with a [free audit](/en/request/).

## More on this topic

- [Google AI Studio: what it is and how to use it for business](/en/blog/google-ai-studio-for-business/)
- [AWS for business: Free Tier, EC2, S3, Lightsail, budgets](/en/blog/aws-for-business/)
- [AI agents for business: what they are and how they work](/en/blog/ai-agent-for-business/)
