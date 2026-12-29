# 1. Map the process

The process in the handbook and the process on a busy Thursday are different. Automate the second one, after tidying it. Plan on half a day for this.

## Watch before you draw

Ask the person who does the work to handle three real cases while you watch: an ordinary one, a recent one that went wrong, and the most awkward one they remember. Write down each window they open.

Good questions to ask while watching:

- What made you start this now?
- Where did that number come from?
- How do you know it is right?
- What do you do when that field is empty?
- Who would notice if you skipped this step?

The last question finds steps you can delete. A report that nobody would miss does not need automating.

## Write it as a table

A diagram is good for discussion. A table is better for building, because it forces an answer in every column. Copy the [process map template](../templates/process-map.md).

**Hypothetical example: a new client at a small consulting firm**

| # | Step | Who | System | Input | Output | Minutes |
|---|---|---|---|---|---|---|
| 1 | Notice that a deal is won | Sales | CRM | Email | None | 2 |
| 2 | Create a project | Operations | Project tool | CRM record | Project link | 8 |
| 3 | Create a billing profile | Finance | Accounting | Email from sales | Client number | 6 |
| 4 | Ask for a missing tax number | Finance | Email | None | Tax number | 5, then a wait of days |
| 5 | Tell the team | Operations | Chat | Project link | Message | 2 |

The work adds up to 23 minutes. The elapsed time is about a week, nearly all of it in step 4. Speeding up the typing would save 23 minutes a client. Asking for the tax number on the proposal form would save the week, and needs no automation tool.

Track **working time** and **waiting time** separately. They have different cures.

## Sort the steps

| Kind of step | Example | Treatment |
|---|---|---|
| Nobody uses the result | Weekly export to a folder | Delete |
| Copying | Client name from CRM to accounting | Automate |
| Checking against a rule | Is the VAT number present? | Automate, with a review list |
| Sorting free text | Which team should get this email? | AI suggestion, person confirms at first |
| Judgement with consequences | Approve a 20% discount | Keep with a person, automate the request |
| Relationship | First call with a client | Leave alone |

Often the review itself removes a step or two. That is a real result, even if you stop there.

## Find the source of truth for each field

When two systems hold the same field, one of them has to win. Decide it now, field by field.

| Field | Owner system | Others |
|---|---|---|
| Client legal name | Accounting | Read only |
| Contact email | CRM | Read only |
| Project status | Project tool | Copied to CRM once a day |

Two-way sync sounds convenient, and causes loops where each system keeps "correcting" the other. Prefer one direction per field. If your customer data has no clear owner, look at [cleaning up the CRM pipeline](https://hexpilotai.com/solutions/crm-pipeline-automation) before building anything on top of it.

## List the exceptions

Ask for the last ten cases and count how many followed the table exactly.

| Out of ten | What it suggests |
|---|---|
| 9 or 10 | Good candidate |
| 6 to 8 | Automate the main path and send the rest to a person |
| 5 or fewer | It is several processes. Split it, or standardise first |

These cut-offs are a rule of thumb, not research. The point is to count rather than guess.

For each exception, write what the workflow should do: use a default, ask someone, or stop. "Stop and put it on the review list" is a perfectly good answer for version one.

## Choose the trigger

Prefer an event that means exactly one thing.

- **Good:** the deal's stage changed to Won.
- **Weak:** the deal was updated. This fires for every small edit.
- **Risky:** an email arrives with "won" in the subject. People reply to emails.

If the only option is to poll on a schedule, record the last item processed and overlap a little. The key described in [guide 3](03-duplicates-and-retries.md) makes that overlap harmless.

## Write down the finish line

Before building, agree one sentence: "This works when every won deal has a project, a billing profile and a message within ten minutes, or a named person has been told why not." Test against that sentence later.

If you have a long list of processes and cannot decide between them, score them. [Which automation to build first](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit) describes the approach, and an [outside review of your workflows](https://hexpilotai.com/solutions/business-automation-audit) is an option when teams disagree about how things work.

Next: [choose a tool](02-choose-a-tool.md).
