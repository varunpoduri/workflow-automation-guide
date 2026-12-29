# 6. Credentials and handover

Workflows outlive the people who build them. The usual end of a forgotten workflow is an expired login, a departed employee and a week of missing records. An hour of housekeeping prevents it.

## Credentials

**Use accounts that belong to the business.** Connect through an address such as `automation@yourcompany.example`, with its own sign-in protection. When a workflow uses a person's own account, it has all of that person's access, and stops when they leave.

**Give each connection the least it needs.** A workflow that reads calendar slots does not need to delete events. Where the vendor offers scopes, choose the smallest set, and use separate keys for separate workflows so that you can switch one off.

**Keep secrets in the credential store.** Never in a URL, a note, a code step or a spreadsheet. OWASP's [secrets management cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) covers rotation and storage in depth.

**Check exports before sharing.** n8n's exported JSON contains credential names and IDs, and HTTP nodes imported from cURL can contain authentication headers ([n8n docs](https://docs.n8n.io/build/manage-workflows/export-and-import), December 2026). Read the file before it goes into a ticket or a public repository.

**Back up the encryption key if you self-host n8n.** It encrypts stored credentials. Lose it and they cannot be decrypted, even with a database backup ([n8n docs](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/set-a-custom-encryption-key)).

**Protect incoming webhooks.** Anyone with the address can post to an open one. Require a secret header or check the sender's signature.

### When a credential leaks

1. Revoke it first. Investigate second.
2. Create a new one and update every workflow in the register that uses it.
3. Check the vendor's log for use you do not recognise.
4. Work out how it leaked, and close that path.

This takes ten minutes with a register and a day without one.

## The register

[templates/workflow-register.csv](../templates/workflow-register.csv) has one row for each live workflow: purpose, owner, deputy, trigger, systems touched, credentials used, alert target, manual fallback and review date. Two example rows show the level of detail. Delete them before you use it.

Update it in the same sitting as any change. If it lives in a wiki that only the builder can find, it will be wrong within a month.

## Test and release

Treat a workflow like any other change to the business.

| Stage | What to do |
|---|---|
| Copy | Keep a test version with test accounts. Never test against live clients |
| Normal cases | Run three real past examples |
| Bad cases | Missing field, very long text, accents, two currencies, a duplicate |
| Broken cases | Switch off each connected system in turn |
| Parallel run | Do it by hand and by workflow for one or two weeks, and compare |
| Switch over | Pick a quiet day with the owner present. Not a Friday |

Export each version to a repository with a one-line note on what changed. When something breaks, the first question is always "what changed?".

Dates deserve a test of their own. Set the time zone explicitly, store full timestamps with an offset ([RFC 3339](https://www.rfc-editor.org/rfc/rfc3339)), and test the week the clocks change.

## The handover note

One page per workflow, written for a colleague who has never seen it:

- What it does, in two sentences
- What starts it, and how often
- What "finished" looks like, and where to check
- The three most likely failures, and the fix for each
- How to pause it safely, and what waits while it is paused
- **How to do the job by hand**, with a link to a real example
- Who to ask

Then test the note. Ask the deputy to pause the workflow, process one case by hand and switch it back on, without help. What they get stuck on is what the note was missing.

## If an agency or freelancer builds it

Settle these before work starts:

- Accounts are in **your** company's name, and you pay the vendors directly.
- You have administrator access from the first day.
- You receive exports, the register and the handover note.
- The contract says who watches alerts after launch, and for how long.
- Contractor access is removed at the end, with keys replaced.

Those are fair terms, and any good supplier accepts them, us included. You can compare them with [how we run a project from audit to handover](https://hexpilotai.com/process) and [who we are](https://hexpilotai.com/about).

Workflows that handle personal data need one more line: where the data goes and how long it is kept. In India, the [DPDP Act and telecom rules](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp) affect workflows that message customers. For US clinics, vendors may need [agreements covering patient data](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics).

## Retiring a workflow

Switch it off, wait a month, then delete it. Remove its credentials on the day you switch it off, not the day you delete it. Note the date in the register, so nobody turns it back on by accident.

Before launch, work through the [launch checklist](../templates/launch-checklist.md) with someone other than the builder.

Back to the [contents](../README.md#contents).
