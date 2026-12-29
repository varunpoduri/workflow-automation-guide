# 3. Duplicates and retries

Two facts shape every reliable workflow. Events can arrive more than once. A call that timed out may still have worked. Retries deal with lost work, and create duplicates. You need both halves.

An operation is **idempotent** if doing it twice leaves the same result as doing it once. Setting a status to "paid" is. Adding 100 to a balance is not. There is a short definition in our [automation glossary](https://hexpilotai.com/glossary).

## Give each event a key

Build the key from something in the event that never changes.

| Event | Good key | Poor key |
|---|---|---|
| Form submission | The form tool's submission ID | Email address: people submit twice for good reasons |
| Deal won | Deal ID plus "won" | Deal ID alone, if later stages also trigger work |
| Daily report | Report name plus date | Time the job started |
| Uploaded invoice | Supplier plus invoice number | File name |

Then let a database enforce it. A unique column refuses the second copy even when both arrive in the same instant. Searching first and creating afterwards does not, because both copies can search before either creates. In no-code tools, use a table or data store that supports unique keys, and check that it really does refuse a duplicate.

## Decide which faults deserve a retry

| Response | Meaning | Action |
|---|---|---|
| Timeout or dropped connection | Unknown. It may have worked | Retry with the same key |
| 429 | Too many requests | Wait as long as the service asks, then retry |
| 500, 502, 503, 504 | Fault at their end | Retry a few times |
| 400, 422 | Your data is wrong | Do not retry. Send to review |
| 401, 403 | Credentials or permission | Do not retry. Alert the owner now |
| 404 | Not there | Usually review. Retry only if the item was just created |
| 409 | Conflict, often a duplicate | Fetch the existing record and carry on |

## Wait longer each time, with some randomness

If a service is struggling, a hundred workflows retrying on the same second make it worse. Double the wait each time, cap it, limit the attempts, and pick a random point inside the wait. Amazon's engineers explain the reasoning in [timeouts, retries and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter). They also warn against retrying at several layers: three attempts at each of several layers multiply into a flood.

n8n's per-node **Retry On Fail** setting allows up to five tries with at most five seconds between them ([n8n docs](https://docs.n8n.io/integrations/builtin/rate-limits/), December 2026). That covers a blip, not a ten-minute outage. For longer faults, save the item and pick it up from a scheduled workflow.

## The gap that catches people

You ask the accounting tool to create an invoice. It does. The reply is lost. Your workflow records nothing, retries, and creates a second one.

A key in your own database cannot prevent this, because your side never learned about the first success. Three fixes, best first:

1. **Send an idempotency key with the request.** If the service supports it, a repeat returns the first result. Stripe [documents this well](https://docs.stripe.com/api/idempotent_requests): a repeated key returns the saved response, a changed payload causes an error, and v1 keys can be removed after 24 hours.
2. **Write your key into the record.** Put the deal ID in the invoice's reference field, and search for it before each retry.
3. **Reconcile daily.** Compare won deals with invoices and list any mismatch.

When a service offers neither of the first two, do not retry automatically if a duplicate would cost money. Send it to a person.

## Run the example

[examples/reliable_workflow.py](../examples/reliable_workflow.py) creates a CRM record, a project and an invoice against fake services that misbehave on purpose.

```bash
python examples/reliable_workflow.py
```

It shows six situations and checks that each ends with the right number of records:

| Situation | What the code does |
|---|---|
| Two 503 replies, then success | Retries with growing random waits |
| The same event delivered again | Skips it, because the run is finished |
| Reply lost after the work was done | Repeats with the same key and gets the same record |
| Bad data | Stops at once, marks "needs review", continues when fixed |
| Service down for good | Gives up after four tries, marks "retry later" |
| Killed half way | A new worker takes over once the claim expires |

Two ideas do most of the work. A **claim** with an expiry time stops two workers processing one event. A **saved result per step** lets a rerun continue from where it stopped. The claim lasts five minutes, so set it longer than your slowest run. The example runs in one process with SQLite. For several servers, use a shared database such as PostgreSQL.

## In a visual tool

- First step: insert the event key into a table with a unique constraint. If the insert is refused, stop.
- Before each "create": search by your reference, or send an idempotency key.
- Prefer "create or update" actions over "create".
- After each important step: save the new record's ID.
- Rerun from the failed step, not from the start.

The [n8n example](../examples/n8n-lead-intake.json) sends an `Idempotency-Key` header built from the request ID. It only helps if your CRM honours that header, so check its API documents.

The same care pays off in other places: [voice agents that book over the phone](https://hexpilotai.com/solutions/ai-receptionist-inbound-voice-agent), [cash-on-delivery order confirmation](https://hexpilotai.com/blog/cod-confirmation-rto-reduction-d2c) and any workflow that sends messages. A customer forgives a late text more easily than three identical ones.

Next: [approvals and AI steps](04-approvals-and-ai-steps.md).
