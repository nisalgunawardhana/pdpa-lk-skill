# Prompts

Copy, adjust the bracketed parts, and run inside your project with the skill installed. In Claude Code you can also start with `/pdpa-lk:sri-lanka-pdpa-audit`.

## Full audit

```
Audit this project against the Sri Lanka PDPA and write the report.
Context: we are a [private company / government department / NGO] in [country].
The product is [one line]. Users are [who], about [number] now and [number] in a year.
Children under 16: [yes / no / unknown]. Hosting: [provider and region].
We already have: [privacy policy / vendor contracts / DPO / breach plan / none].
```

## Quick check before launch

```
Is this ready for users in Sri Lanka under the PDPA? Give me only the Critical and High
gaps in duties that start on 1 January 2027, each with the file and the fix.
```

## One area

```
Using the PDPA skill, check only consent and cookies/tracking (Schedule III, s. 5).
List everything that loads or sends data before the user chooses.
```

```
Check data retention and deletion (s. 9). What happens to each personal data field when
an account is closed, including logs, backups and third-party services?
```

```
Check security of personal data (s. 10): access control, password storage, secrets,
logging and encryption. Evidence with file and line.
```

```
Build the processor and cross-border register (ss. 21 and 26): every outside service that
receives personal data, what it gets, where it is, and which contract terms we need.
```

## After the audit

```
Draft a privacy notice for this project covering every item in Schedule V. Base it only on
what the code really does, and mark everything you need me to confirm with [CONFIRM].
```

```
Fix the findings [IDs] from pdpa-lk-audit-report.md. Show me the plan before changing code.
```

```
Write a personal data breach runbook for this system (s. 23). Label any deadline that comes
from the draft rules as draft.
```

```
Prepare a data protection impact assessment draft (s. 24) for [feature].
```

```
Create a records-of-processing document for our Data Protection Management Programme (s. 12).
```

## If you are a processor (software house or SaaS)

```
We build and host this for our client, who decides what data is collected. Audit our duties
as a processor (s. 22) separately from the client's duties as controller.
```

## Re-check

```
Re-run the PDPA audit and compare with the previous report. First check dpa.gov.lk for new
gazettes, rules or directives since the skill's "as of" date.
```
