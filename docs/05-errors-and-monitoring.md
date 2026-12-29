# 5. Errors and monitoring

A manual process fails loudly: somebody complains. An automated one can stop on Friday night and look perfectly calm on Monday. Plan for three kinds of failure, because each needs a different alarm.

| Kind | Example | What catches it |
|---|---|---|
| It failed | The API returned an error | Error alert |
| It never ran | Token expired, trigger switched off | Heartbeat or volume check |
| It ran and was wrong | Right record, wrong currency | Reconciliation |

Most teams build only the first.

## Failed: send an alert someone can act on

An alert should let the owner act without detective work:

> **New client setup failed at "Create billing profile"**
> Record: deal 4821 (link). Run: (link).
> Reason: tax number missing.
> Already done: CRM, project. Not done: billing, team message.
> What to do: add the tax number, then press Rerun.
> Owner: Finance. Third time this week.

Leave personal data out of alerts. A record link is enough, and access to it is controlled.

### How each tool behaves

| Tool | Behaviour to know | Source |
|---|---|---|
| n8n | You can attach an error workflow, which starts with an Error Trigger node. It must be published, and it does not run for manual test runs | [Error Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.errortrigger/) |
| Make | Error handlers can skip, retry, substitute, commit or roll back. Scheduled scenarios are switched off after repeated failed runs, three by default. Instantly triggered ones are switched off straight away | [Error handling overview](https://help.make.com/Overview-of-error-handling) |
| Zapier | Failed runs can be replayed by hand. Automatic replay needs a paid plan | [Replay Zap runs](https://help.zapier.com/hc/en-us/articles/8496241726989-Replay-Zap-runs) |

Checked in December 2026. Make's behaviour deserves attention: one unhandled error can switch off a webhook scenario, and later events may wait or be lost. Add a handler to every step that can fail.

There is a trap in n8n as well. If you set a node to continue on error, the run counts as a success and the error workflow stays quiet. The [example file](../examples/n8n-lead-intake.json) replies to the caller, then ends that branch with a **Stop and Error** node so that the alert still fires. For simplicity it treats every CRM error as "try later". In real use, split 4xx errors off to a review list, as in [guide 3](03-duplicates-and-retries.md).

## Never ran: watch for silence

Two simple checks catch most of it.

**Heartbeat.** Each scheduled workflow writes "finished at" to a table. A separate job, ideally on a different platform, checks the table and complains if a time is too old. If the watcher lives in the same tool, one outage hides both.

**Volume.** Compare today's count with the same weekday in recent weeks.

| Workflow | Normal weekday | Alert if |
|---|---|---|
| Website leads | 15 to 40 | None for 4 working hours |
| Invoice sync | 60 to 90 | Under 30 by 5 pm |
| New client setup | 0 to 3 | No useful volume check. Use a weekly test record |

The ranges are hypothetical. Take yours from a month of runs. Lead flows deserve the tightest limits, because a silent form costs sales. See [replying to enquiries within a minute](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai) for what is at stake.

## Ran but wrong: reconcile

Once a day, ask both systems the same question and compare the answers.

- Won deals yesterday in the CRM: 4. Projects created: 4. Billing profiles: 3.
- List the one that is missing, with a link.

Compare identifiers as well as counts, since one missing and one duplicate cancel out. Compare totals for money. This is the check that finds problems nobody predicted. If you already have [a live dashboard for the business](https://hexpilotai.com/solutions/live-analytics-dashboard), add the mismatch count to it.

## The review list

Everything the workflow cannot finish should land in one table, not in a chat thread.

| Column | Why |
|---|---|
| Workflow and step | Shows patterns |
| Record link | Lets someone open it |
| Reason in plain words | Lets someone fix it |
| Created at | Shows age |
| Owner | Makes it somebody's |
| Status | Open, fixed, ignored |

Agree a time limit, such as one working day. An item older than that alerts the owner's manager. If the list keeps growing, the workflow needs a change, not more patience.

## Keep alerts worth reading

- Send at once only when a person must act now. Put the rest in a daily summary.
- Group repeats. One message saying "42 failures, same cause" beats 42 messages.
- Count how many alerts led to action. If few did, raise the threshold or delete the alert.
- Send a test alert each month. Alert channels break too.

Google's SRE book gives the same advice for much larger systems in [monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/): every page should need a human and be something they can act on.

## A monthly half hour

1. Runs, failures and items sent to review, per workflow.
2. The top three reasons for failure. Fix one.
3. Workflows with no runs. Retire them or find out why.
4. Credentials that expire in the next 60 days.
5. Units used against your plan's limit.

Record the results in the [workflow register](../templates/workflow-register.csv). If the numbers would be useful to more than the owner, this article on [replacing the monthly spreadsheet report](https://hexpilotai.com/blog/live-kpi-dashboard-replace-monthly-reports) covers how to share them.

Next: [credentials and handover](06-credentials-and-handover.md).
