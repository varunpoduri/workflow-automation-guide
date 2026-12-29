# Workflow launch checklist

Workflow: ____ Version: ____ Owner: ____ Checked by (not the builder): ____ Date: ____

## Process

- [ ] Steps that nobody needs have been removed
- [ ] The finish line is written in one sentence
- [ ] Each shared field has one system that owns it
- [ ] Every known exception has a default, a question or a stop

## Duplicates and retries

- [ ] Each event has a key, and storage refuses a second copy
- [ ] The same event sent twice gives one set of records
- [ ] Timeouts, 429 and 5xx errors are retried with a limit
- [ ] Bad data goes to review without retries
- [ ] A rerun continues from the failed step

## Decisions

- [ ] Payments, contracts, access and deletions need a person
- [ ] Each approval has a deputy, a reminder and a deadline
- [ ] No answer means no
- [ ] AI output is checked against fixed lists and rules

## Failure

- [ ] Errors reach a named person with a link to the record
- [ ] Silence triggers an alert too
- [ ] A daily check compares the systems with each other
- [ ] Each connected system was switched off once in testing
- [ ] A real alert was received during testing

## Security

- [ ] Connections use business accounts, not personal ones
- [ ] Each connection has the smallest access that works
- [ ] Incoming webhooks require a secret or signature
- [ ] No secrets in URLs, code steps, notes or exports
- [ ] Logs and alerts hold no unnecessary personal data

## Handover

- [ ] The register row is complete
- [ ] The handover note explains how to do the job by hand
- [ ] The deputy has paused and restarted it without help
- [ ] The current version is exported and stored
- [ ] A review date is in the calendar

---

Checklist from the Workflow Automation Guide by [HexPilot AI](https://hexpilotai.com). Licensed CC BY 4.0.
