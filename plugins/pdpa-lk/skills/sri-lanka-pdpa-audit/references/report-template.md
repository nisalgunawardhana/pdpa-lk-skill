# Report template

Write for the project owner, who may not be a lawyer or the developer. Plain language first, section numbers beside it. Keep the headings and their order; drop rows that are `N/A` from the detail sections but keep them in the checklist.

```markdown
# Sri Lanka PDPA readiness report: <project>

**Date:** <date> · **Legal position as of:** <date> · **Verdict:** <Not ready | Partly ready | No gaps found in what was checked>

> Engineering review of the repository. Not legal advice and not a certification of compliance. Have a Sri Lankan lawyer confirm the conclusions that matter.

## Commencement
**Main commencement day: 1 January 2027** — <N days from the report date | in force since then>

| Provisions | Commencement day |
|---|---|
| Sections 2 and 3, Part I (processing), Part III (controllers and processors) | 1 January 2027 (Gazette 2498/16) |
| Part II (rights), Part IV (marketing messages), Part VII (penalties) | Not yet appointed |
| Part V (Data Protection Authority) | 17 July 2023 |

## Summary
<3-6 sentences: what the system does with personal data, the biggest risks, what to do first.>

## Scope and assumptions
- Applies because: <s. 2 ground>
- Role: <controller / processor / both>
- Special categories or children: <...>
- Assumed (unconfirmed): <...>
- Not examined: <skipped folders, live systems, contracts, ...>

## Data map
| Data | About whom | Collected at | Purpose | Lawful basis | Stored | Shared with (country) | Kept for |
|---|---|---|---|---|---|---|---|

## Fix first
1. <action> (<ID>, s. <n>)

## Gaps in duties applying from 1 January 2027

### <ID> <short title> · <Critical|High|Medium|Low> · <GAP|PARTIAL>
- **Requirement:** <plain words> (PDPA s. <n> / Schedule <n>)
- **Found:** <what, with `path:line`>
- **Why it matters:** <effect on people or the owner>
- **Fix:** <concrete change in this codebase, or the document or contract needed>

## To confirm outside the code
| ID | Question for the owner | Evidence that would close it |
|---|---|---|

## Readiness for duties not yet dated
| ID | Item | Status | Note |
|---|---|---|---|

## Processors and cross-border register
| Service | Data received | Location | Contract (s. 21) | Transfer basis (s. 26) |
|---|---|---|---|---|

## Full checklist
| ID | Check | Status |
|---|---|---|
<every ID: S1-S4, P1-P10, C1-C7, R1-R6, M1-M3, E1>

## Sources
Personal Data Protection Act, No. 9 of 2022; Amendment Act No. 22 of 2025; Gazette Extraordinary 2498/16 of 22 July 2026; https://dpa.gov.lk/
```
