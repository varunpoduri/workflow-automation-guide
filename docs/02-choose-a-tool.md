# 2. Choose a tool

n8n, Make and Zapier can all move a record from one app to another. They differ in how they charge, where they run and how much they let you handle failure.

First check whether you need any of them. If both ends of the process live in one product, that product's own rules are simpler and free with your plan. A CRM's assignment rule beats an external workflow that does the same job.

## Side by side

| | Zapier | Make | n8n |
|---|---|---|---|
| Way of working | List of steps | Visual canvas | Visual canvas plus code |
| You pay for | Successful tasks | Credits, usually one per module action | Whole runs, whatever their length |
| Free tier | 100 tasks a month | 1,000 credits a month, 15-minute minimum schedule | Self-hosted community edition |
| Entry paid plan | From 19.99 US dollars a month, billed yearly, for 750 tasks | 9 US dollars a month | 20 euros a month, billed yearly, for 2,500 runs |
| Self-hosting | No | No | Yes |
| Suits | Short workflows, many different apps | Branching logic at medium volume | Long workflows, code, data you want on your own server |

Prices come from the [Zapier](https://zapier.com/pricing), [Make](https://www.make.com/en/pricing) and [n8n](https://n8n.io/pricing/) pricing pages, checked in December 2026. All three change their plans often, so open the page before you budget.

One correction to a common claim: n8n is not open source in the strict sense. Its [licence](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) lets you use and change it for your own internal business purposes, but restricts reselling it. For most companies that makes no difference. For a software vendor it can.

## The billing unit matters more than the price

**Hypothetical workload:** a workflow with one trigger and four actions, running 3,000 times a month.

| Tool | Units used | How it is counted |
|---|---|---|
| Zapier | 12,000 tasks | 3,000 x 4 actions. Triggers, filters and formatting steps are not counted |
| Make | About 15,000 credits | 3,000 x 5 module actions, at one credit each |
| n8n Cloud | 3,000 executions | One per run |

So the same work sits above Zapier's 10,000-task tier (129 US dollars a month on Professional, billed yearly), at roughly 27 US dollars on Make if the listed 1.80 per 1,000 credits holds at that volume, and on n8n's Pro plan (50 euros), because Starter stops at 2,500.

Now change the workload to one action, 300 times a month. Zapier's smallest paid plan covers it, setup takes minutes, and the differences above stop mattering. Work out your own units before comparing.

Two traps:

- **Polling triggers.** On some tools, checking for new items costs units even when there are none. Prefer webhooks.
- **Loops.** One run over 200 invoice lines may be one execution, or several hundred units.

## What to check besides price

| Question | Why it matters |
|---|---|
| Does it have your least common app? | The big ones are everywhere. The regional accounting tool is not |
| Does the connector support the exact action? | "Integrates with X" may mean "can create a contact" and nothing more |
| Can you call any API directly? | This is your way out when a connector falls short |
| What happens after repeated errors? | Some tools switch the workflow off. See [guide 5](05-errors-and-monitoring.md) |
| Can you export the workflow? | Needed for backup, review and moving away |
| Where is the data processed and stored? | Contracts or law may restrict this |

Test the hardest step first, using a trial account. If the odd step in the middle works, the rest will.

## Self-hosting n8n: count the whole cost

The community edition has no subscription fee, but somebody must handle the server, updates, backups, certificates and access. If nobody on the team already runs servers, the cloud plan is cheaper than it looks. Good reasons to self-host are data that must stay on your infrastructure, very high volume, or systems reachable only from inside your network.

Our [webhook-to-calendar walkthrough for n8n](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow) lists which credentials behave differently on cloud and self-hosted versions.

## When plain code is better

Write a script or a small service when:

- the logic has more branches than you can see on one screen
- you need automated tests and code review
- volume is high and each step is simple
- a developer will maintain it for years

A mix is normal: a visual tool for joining apps, with code for the one difficult part. The team at one end of the scale is often a solo founder with Zapier, and at the other a [software or e-commerce business with order volume](https://hexpilotai.com/industries/ecommerce-d2c) that needs queues.

## A quick decision

1. Everything inside one product? Use its built-in rules.
2. Under about 1,000 actions a month, common apps, no developer? Zapier.
3. Several branches, no wish to run servers? Make or n8n Cloud.
4. Long workflows, custom code, or data that must stay with you? n8n.
5. Core to your product? Write code.

If you want this built for you, we work remotely with [teams in the United States](https://hexpilotai.com/locations/united-states/workflow-automation) and [teams in India](https://hexpilotai.com/locations/india/workflow-automation). The steps above still come first, whoever builds it.

Next: [duplicates and retries](03-duplicates-and-retries.md).
