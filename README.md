# Sri Lanka PDPA audit skill for Claude

[![Follow me on GitHub](https://img.shields.io/github/followers/nisalgunawardhana?label=Follow&style=social)](https://github.com/nisalgunawardhana)
[![Star this repo](https://img.shields.io/github/stars/nisalgunawardhana/pdpa-lk-skill?label=Star&style=social)](https://github.com/nisalgunawardhana/pdpa-lk-skill)

Point Claude at your project and get a readiness report against Sri Lanka's **Personal Data Protection Act, No. 9 of 2022** (amended by Act No. 22 of 2025): what is missing, in which file, which section asks for it, and what to do.

**Last updated:** 8 December 2026

> **Unofficial project.** This is not an official tool of the Data Protection Authority or the Government of Sri Lanka. It was created to make the Act easier to work with. Always check the official documents ([copies in this repo](docs/official/), [Data Protection Authority](https://dpa.gov.lk/)), as the law and its rules may have changed since the last update.
>
> **Not legal advice.** The skill reviews what can be seen in a repository. It cannot certify that a project or organisation is compliant. Confirm important conclusions with a Sri Lankan lawyer.

## Commencement dates

**Main commencement day: 1 January 2027.** It covers part of the Act, not all of it.

| Part of the Act | Commencement day (as of 8 December 2026) | Gazette |
|---|---|---|
| Part V (Data Protection Authority, including its directive powers) | 17 July 2023 | [2341/59](docs/official/gazettes/Gazette-2341-59-2023-07-21-EN.pdf) |
| Parts VI, VIII, IX, X (staff, fund, miscellaneous, definitions) | 1 December 2023 | [2366/08](docs/official/gazettes/Gazette-2366-08-2024-01-08-EN.pdf) |
| Sections 2–3, Part I (processing), Part III (DPO, processors, breaches, impact assessments, cross-border) | **1 January 2027** | [2498/16](docs/official/gazettes/Gazette-2498-16-2026-07-22-commencement-EN.pdf) |
| Part II (people's rights), Part IV (marketing messages), Part VII (penalties) | Not yet appointed | — |

The earlier date of 18 March 2025 was [repealed](docs/official/gazettes/Gazette-2427-34-2025-03-14-EN.pdf) and no longer applies. The skill reports each group separately.

## Install

**Claude Code in the terminal**, inside a Claude Code session:

```
/plugin marketplace add nisalgunawardhana/pdpa-lk-skill
/plugin install pdpa-lk@pdpa-lk-skills
```

**Claude Code in VS Code:** type `/plugins` in the chat box, add the marketplace `nisalgunawardhana/pdpa-lk-skill`, then install `pdpa-lk`.

**If you see `/plugin isn't available in this environment`**, run these in your system terminal instead (needs the [Claude Code CLI](https://code.claude.com/docs/en/setup)):

```bash
claude plugin marketplace add nisalgunawardhana/pdpa-lk-skill
claude plugin install pdpa-lk@pdpa-lk-skills
```

Then start a new conversation so the skill is loaded.

**Or copy the folder** for a single user:

```bash
git clone https://github.com/nisalgunawardhana/pdpa-lk-skill.git
mkdir -p ~/.claude/skills
cp -R pdpa-lk-skill/plugins/pdpa-lk/skills/sri-lanka-pdpa-audit ~/.claude/skills/
```

**Claude apps (claude.ai):** zip the skill folder, upload it under Skills in settings (code execution must be on), then attach your project files.

```bash
cd pdpa-lk-skill/plugins/pdpa-lk/skills
zip -r sri-lanka-pdpa-audit.zip sri-lanka-pdpa-audit -x '*/evals/*'
```

## Use

Open your project and ask:

```
Check this project against the Sri Lanka PDPA and write the report.
```

Claude scans the code, asks a few questions that code cannot answer, and writes `pdpa-lk-audit-report.md`. The report lists weaknesses, so do not commit it to a public repository. More ready-made prompts: [prompts/PROMPTS.md](prompts/PROMPTS.md).

Python 3 is used for the first-pass scanner. It runs locally, uses only the standard library, makes no network calls and prints file locations, not file contents. Your code is read by Claude as in any Claude session, under your own Claude data settings.

## Repository layout

| Path | Contents |
|---|---|
| [plugins/pdpa-lk/skills/sri-lanka-pdpa-audit/](plugins/pdpa-lk/skills/sri-lanka-pdpa-audit/) | The skill: instructions, checklists, report template, scanner, law text, test cases |
| [docs/official/](docs/official/) | Official PDFs: Act, amendment, gazettes, circular, drafts ([sources](docs/official/SOURCES.md)) |
| [prompts/](prompts/) | Prompts you can copy |

## Keeping it current

Several details (breach deadline, DPO thresholds, transfer instruments) await final rules from the [Data Protection Authority](https://dpa.gov.lk/). When they appear, or when a new commencement gazette is published, update `references/law-status.md`, `obligations-*.md` and `drafts.md`, and bump `version` in `plugin.json`. Issues and pull requests are welcome; please cite the section or gazette.

## Licence

MIT for the skill, scripts and prompts. Official government texts are included for reference and are not covered by the licence.
