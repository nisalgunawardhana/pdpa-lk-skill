# Where to look in a codebase

The scanner gives pointers. This is what to open and what question to ask of it.

| Area | Typical places | Question | Checks |
|---|---|---|---|
| Data model | `schema.prisma`, `models/`, `entities/`, migrations, `*.sql`, Django/Rails models, Firestore rules | What personal and special-category data exists, and about whom? | S4, P5 |
| Collection | Signup, checkout, profile, contact and application forms; mobile screens and permissions (`AndroidManifest.xml`, `Info.plist`) | Is each field needed? Is the notice linked here? Is consent separate and unticked? | P3, P5, P9 |
| Tracking | HTML head, tag managers, SDK init, cookie code | What loads before any choice? | P1, P3 |
| API | Routes, controllers, serializers, GraphQL resolvers | Can a user read another user's record? Are extra fields returned? | P8 |
| Auth | Password hashing, sessions, tokens, admin roles, MFA | Would this be defensible after a breach? | P8 |
| Logging | Logger config, middleware, error trackers | Do bodies, headers, tokens, emails or NICs get recorded or sent out? | P8, C7 |
| Jobs | Cron, queues, scheduled functions | Does anything ever delete or anonymise? | P7 |
| Deletion/export | Account settings, admin tools | What is really removed, and where do copies remain? | P7, R1, R4 |
| Integrations | Dependency manifests, `.env.example`, webhook handlers, API clients | Who receives personal data, and in which country? | C2, C7 |
| AI features | LLM or vision API calls, embeddings, vector stores | Is personal data in prompts or indexes? For what purpose? Can it be erased? | P4, C5, C7 |
| Infrastructure | Terraform, Docker Compose, CI files, cloud config | Region, public buckets, encryption, backups, secrets handling | P7, P8, C7 |
| Test data | Seeds, fixtures, `*.csv`, `*.sql` dumps | Real people's data in the repo? | P4, P8 |
| Documents | Privacy policy, terms, `SECURITY.md`, runbooks | Does the text match what the code does? | P9, P10, C4 |

## Reading the scanner output

- `personal_data` and `special_category` are matches on identifier names. Confirm each against the schema; names like `race_condition`, `health_check` or `religion` in a lookup list can mislead.
- `possible_secret` pointers need a look; never repeat the value.
- `third_party` comes from dependency names. A listed SDK may be unused; an unlisted HTTP call may send data anyway.
- `presence` entries that are empty mean "no keyword match", not "not implemented". Search for synonyms before reporting a gap.
- Check `coverage`: if files were skipped or the file limit was hit, say so, and scan subfolders separately.

For large monorepos, scan and report per service, then merge the data map.
