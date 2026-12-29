# Workflow Automation Guide

How to connect business tools so that work moves by itself, and so that you find out when it stops. This guide is for operations people choosing a first workflow, and for builders whose workflows run well in the editor and badly in real life. It covers n8n, Make and Zapier, and includes tested Python, an n8n example, a process map and a launch checklist.

Maintained by [HexPilot AI](https://hexpilotai.com), who design [workflows that connect CRM, finance and project tools](https://hexpilotai.com/solutions/workflow-automation).

## Start here

A process is ready to automate when four things are true:

1. It happens often. Weekly is usually the least that pays back.
2. The steps are the same each time, and you can write the exceptions on one page.
3. The data already exists in a system, not only in someone's memory.
4. A named person will own the workflow after launch.

If the third or fourth is missing, fix that first. If the task takes ten minutes a month, keep doing it by hand.

Building the normal path is the quick part. Most of the value is in what happens when a tool is slow, an event arrives twice, or a manager is on leave. Four of the six guides are about that.

## Contents

| # | Guide | The question it answers |
|---|---|---|
| 1 | [Map the process](docs/01-map-the-process.md) | What really happens today, and what should we delete? |
| 2 | [Choose a tool](docs/02-choose-a-tool.md) | n8n, Make, Zapier or plain code, and what will it cost? |
| 3 | [Duplicates and retries](docs/03-duplicates-and-retries.md) | How do we avoid two invoices for one client? |
| 4 | [Approvals and AI steps](docs/04-approvals-and-ai-steps.md) | Which decisions stay with a person? |
| 5 | [Errors and monitoring](docs/05-errors-and-monitoring.md) | How will we know it broke? |
| 6 | [Credentials and handover](docs/06-credentials-and-handover.md) | What happens when the builder leaves? |

**Copy and use**

| File | What it is |
|---|---|
| [Process map](templates/process-map.md) | One page to fill in before building |
| [Launch checklist](templates/launch-checklist.md) | Tick every box before switching on |
| [Workflow register](templates/workflow-register.csv) | One row per live workflow, with owner and alert |
| [Reliable workflow](examples/reliable_workflow.py) | Claims, saved steps and retries, standard-library Python with tests |
| [n8n lead intake](examples/n8n-lead-intake.json) | Eight-node example with validation and an error path |

The n8n file is valid JSON, and its parameter names were checked against n8n's public source code in December 2026. It has **not** been run on a live n8n instance. Treat it as a starting point and test it in yours.

## The shape of a workflow that lasts

```mermaid
flowchart LR
  A[Event arrives] --> B{Seen before?}
  B -->|Yes| Z[Stop, no harm done]
  B -->|No| C[Check the data]
  C -->|Bad data| R[Review list with an owner]
  C -->|Good| D{Needs a decision?}
  D -->|Yes| P[Person approves or declines]
  D -->|No| E[Update each system]
  P -->|Approved| E
  E -->|Temporary fault| F[Wait, then retry]
  F --> E
  F -->|Still failing| R
  E --> G[Log result, count the run]
```

Compare this with the workflow you have now. The boxes people most often lack are "Seen before?", "Review list" and "count the run".

## Seven rules worth keeping

1. **Delete steps before automating them.** The fastest step is the one you no longer do.
2. **Assume every event arrives twice.** Give it a key and let a database refuse the second copy.
3. **Retry faults, not mistakes.** A timeout may clear. A missing email address will not.
4. **Money, contracts and access need a person's yes.** Write down who, and who covers for them.
5. **Alert on silence too.** A workflow that never starts sends no error.
6. **Keep each workflow small enough to explain in a minute.** Join small ones together.
7. **No personal accounts.** Connections belong to the business, not to whoever set them up.

## Common mistakes

| Mistake | What goes wrong | Better |
|---|---|---|
| Automating the process as described by a manager | Real exceptions break it in week one | Watch three real cases first |
| Checking "does it exist?" and then creating | Two copies pass the check together | A unique key enforced by the database |
| Retrying everything | Bad records loop, and services get flooded | Retry temporary faults, with a limit |
| Alerts to a shared channel nobody owns | Everyone assumes someone else looked | One named owner per workflow |
| Building one giant workflow | A small change breaks unrelated steps | Several workflows, each with one job |

## Further reading

**From our site**

- [What copy-paste work costs a small team](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste)
- [Step-by-step n8n agent that offers calendar slots](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow)
- [How to pick your first automation](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit)
- [Moving a quote to a signed contract](https://hexpilotai.com/blog/proposal-automation-quote-to-signed-contract)
- [Definitions of webhook, idempotency and other terms](https://hexpilotai.com/glossary)

**Primary sources**

- [n8n documentation](https://docs.n8n.io/), [Make help centre](https://help.make.com/) and [Zapier help centre](https://help.zapier.com/hc/en-us)
- [Timeouts, retries and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter), from Amazon's engineers
- [Idempotent requests in the Stripe API](https://docs.stripe.com/api/idempotent_requests), a clear model to copy
- [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/), from Google's SRE book

**By type of business:** [law firms](https://hexpilotai.com/industries/law-firms), [property teams](https://hexpilotai.com/industries/real-estate), [online shops](https://hexpilotai.com/industries/ecommerce-d2c) and [training and coaching companies](https://hexpilotai.com/industries/education-coaching).

## Contributing

Corrections are welcome, above all when a vendor changes a price or a default. Open an issue with a link to the source. Prices and vendor behaviour here were checked in December 2026.

## About

HexPilot AI is an automation agency based in India that works with teams worldwide. You can do everything here without us, and a first workflow is a good thing to build yourself. If you get stuck, [describe the process to us](https://hexpilotai.com/contact) or read [how our projects run](https://hexpilotai.com/process).

## Licence

Text and templates: CC BY 4.0. Code: MIT. See [LICENSE.md](LICENSE.md).
