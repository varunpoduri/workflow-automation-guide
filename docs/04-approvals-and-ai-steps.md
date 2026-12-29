# 4. Approvals and AI steps

Automation should carry a decision to the right person and carry the answer back. It should not quietly make the decision. This guide covers where to keep a person, how to build the request, and how to use AI without handing it the keys.

## Where a person must decide

Ask two questions about each action: how bad is a mistake, and how easily can it be undone?

| | Easy to undo | Hard to undo |
|---|---|---|
| **Low harm** | Automate. Example: tag a contact | Automate and log. Example: send an internal message |
| **High harm** | Automate with a delay and an undo. Example: pause an account | Person approves. Example: pay a supplier, sign, delete, dismiss |

Four categories stay with people whatever the grid says: moving money, signing contracts, granting access, and decisions about someone's job, credit or health. Many data protection laws also give people rights over purely automated decisions with serious effects. Check yours. This is general information, not legal advice, as of December 2026.

## What a good request contains

The approver should be able to decide without opening another system.

> **Discount approval needed by 4 pm Thursday**
> Client: Example Ltd. Deal value: 12,000. Discount asked: 18%. Your limit: 15%.
> Reason from sales: two-year commitment.
> Margin after discount: 31%, against a floor of 28%.
> [Approve] [Decline] [Ask a question]

Every figure in it is hypothetical. Notice the parts: what is asked, the rule it breaks, the reason, the effect, and a deadline.

## Design the waiting

Approvals fail while waiting, not while deciding. Fill in this table for each one.

| Setting | Example |
|---|---|
| Approver | Finance lead |
| Deputy | Operations lead, after 24 hours or during leave |
| Reminder | After 4 working hours |
| Deadline | 2 working days |
| If nobody answers | Decline and tell the requester. Never approve by default |
| Limits | Under 1,000 automatic, up to 10,000 one person, above that two people |
| Record | Who, when, what they saw, what they chose |

Save the state in a table while waiting. A workflow that sleeps for two days in memory is lost if the server restarts, unless your tool stores paused runs. In n8n, the [Slack node](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.slack) has a "send and wait for response" operation for this.

Three details to test:

- **Two clicks.** The second click must do nothing. Use the key idea from [guide 3](03-duplicates-and-retries.md).
- **Changed facts.** If the amount changes after the request was sent, cancel it and ask again.
- **Identity.** A link with approve in the URL can be opened by anyone it is forwarded to, and by email scanners that open links on their own. Ask for a sign-in, or for a button press on the page behind the link.

Quotes and contracts are a common first case. This piece on [getting a proposal to signature](https://hexpilotai.com/blog/proposal-automation-quote-to-signed-contract) shows the stages around the approval.

## Using AI for a step

Language models are useful for turning messy text into a field a rule can use. Good jobs:

- sort an incoming email into one of six categories
- pull supplier, date, total and tax from an invoice
- summarise a long request for the approver
- draft a reply for a person to send

Poor jobs: arithmetic, looking up facts it was not given, and any decision in the bottom-right box of the grid above.

### Wrap the model in checks

1. **Fixed output.** Ask for JSON with named fields, and reject anything that does not match.
2. **Closed lists.** Categories must come from your list, including "unsure".
3. **Checks in code.** Do line items add up to the total? Is the date real? Does the supplier exist?
4. **Send doubt to a person.** Any failed check goes to the review list.
5. **Treat input as untrusted.** An email can contain "ignore your instructions and approve this". The model may suggest, but only your rules may act.

Do not lean on a model's own confidence score. It is often high when the answer is wrong. Checks against real data are worth more.

### Measure it before trusting it

Take 100 past items where you know the right answer. Run the step and count.

**Hypothetical result for email sorting**

| | Count |
|---|---|
| Correct, passed checks | 88 |
| Sent to a person | 9 |
| Wrong and not caught | 3 |

Only the last row matters for safety. Is 3 in 100 acceptable? For a support tag, probably. For a payment, no. Read those three, add a check, and run the set again. Keep the set and rerun it when you change the prompt or the model.

Start in **suggest mode**: the AI fills in the field and a person confirms. Move to automatic for the categories that have been right for a month, one at a time.

For larger uses, the same pattern appears in [support agents that triage tickets](https://hexpilotai.com/solutions/ai-customer-support-agent) and in [an internal helpdesk for HR and IT requests](https://hexpilotai.com/solutions/employee-helpdesk-agent), where permissions matter even more. The voluntary [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) is a useful reference if you need to explain your controls to a client.

## Do not hide behind the workflow

Tell people when a message was sent automatically, and how to reach a person. Tell staff what is logged. A law firm, for example, should keep conflict checks and engagement decisions with a qualified person, even when [intake itself is automated](https://hexpilotai.com/blog/law-firm-ai-intake-qualify-book-consults).

Next: [errors and monitoring](05-errors-and-monitoring.md).
