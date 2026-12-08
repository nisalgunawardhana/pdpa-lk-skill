# Duties that apply from 1 January 2027

Paraphrased from the Act as amended. Quote from `law/` when wording matters.

## Contents

- Scope: S1 application, S2 role, S3 public authority, S4 special categories and children
- Part I: P1 lawful basis, P2 special categories, P3 consent, P4 purpose, P5 minimisation, P6 accuracy, P7 retention, P8 security, P9 transparency, P10 management programme
- Part III: C1 DPO, C2 processors and joint controllers, C3 acting as processor, C4 breaches, C5 impact assessment, C6 risk mitigation, C7 cross-border

---

## Scope

### S1. Does the Act apply? (s. 2)
Applies where processing happens wholly or partly in Sri Lanka, or the controller/processor is domiciled, resident, incorporated or established in Sri Lanka, offers goods or services to people in Sri Lanka, or specifically monitors their behaviour there. So a foreign SaaS with Sri Lankan customers is caught; so is a Sri Lankan company serving only foreigners.
Not covered: processing by an individual purely for personal, domestic or household purposes; data that is not personal data (including properly anonymised data).
Signals: `.lk` domains, LKR, `+94`, NIC fields, Sinhala/Tamil locales, Sri Lankan payment gateways, districts/provinces.

### S2. Controller, processor, or both? (ss. 22(2), 56)
A controller decides purposes and means. A processor processes on a controller's behalf and is a separate entity (employees are not processors). A processor that acts outside written instructions or sets its own purposes is treated as controller for that processing. A multi-tenant SaaS is typically processor for tenant data and controller for its own accounts, billing and analytics; assess both.

### S3. Public authority? (ss. 3, 56)
Ministry, Department, Provincial Council, local authority, or a provincial Ministry/Department. Public corporations and companies are excluded from the definition. Affects C1 and C7. A public authority may process under another written law so far as consistent with this Act (s. 3(1)).

### S4. Special categories and children (s. 56)
Special categories: racial or ethnic origin (photographs can reveal it), political opinions, religious or philosophical beliefs, genetic data, biometric data used to uniquely identify, health (physical or psychological), sex life or sexual orientation, offences/criminal proceedings/convictions, and **any personal data of a child (under 16)**.
Financial data (accounts, cards, credit history, salary) is personal data but not a special category in the statute; still treat it as high-risk under P8.
If a service can be used by under-16s and does nothing to know ages, that is itself a finding to raise.

---

## Part I: processing

### P1. Lawful basis for every activity (ss. 4, 5(a), Schedule I)
Each processing activity needs at least one: (a) consent; (b) necessary for a contract with the person or pre-contract steps they asked for; (c) legal obligation under written law; (d) emergency threatening life, health or safety; (e) public interest or statutory duty; (f) legitimate interests, unless overridden by the person's interests, especially a child's. Schedule I(h) mentions clients/staff, reasonable expectations, strictly necessary fraud prevention and network security.
Look for: a record mapping activities to bases; analytics, advertising, enrichment, scraping, AI training or profiling that no contract needs.
Gap: tracking or marketing SDKs run before any choice and no other basis is documented.
Criminal investigation processing: s. 5(d) and Schedule IV.

### P2. Condition for special-category data (s. 5(b), Schedule II)
Needs one of: (a) consent for specified purposes (**for a child, consent of the parent or legal guardian**), unless another law forbids processing anyway; (b) employment, social security, public health, where written law provides safeguards; (c) emergency where the person cannot consent; (d) data manifestly made public by the person; (e) legal claims; (f) written law or public interest, necessary and proportionate with safeguards; (g) medical care by a licensed or authorised health professional; (h) archiving/research/statistics in accordance with law.
**There is no "contract" or "legitimate interests" condition here.** Do not accept either.
Look for: the fields from S4; age gates; parental-consent flow; face or fingerprint login or attendance.

### P3. Valid consent where consent is the basis (s. 5(c), Schedule III, s. 56)
Consent is freely given, specific, informed, unambiguous, by written declaration or affirmative action. All of:
(a) the controller can **demonstrate** it (store who, what, when, notice version, channel);
(b) in a document covering other matters, the request is clearly distinguishable, accessible, in plain language;
(c) not freely given is a live risk where a service is conditional on consent to processing it does not need;
(d) the person is told **before** consenting that it can be withdrawn.
Look for: signup forms, checkbox defaults, cookie banners, consent tables or columns, SDK initialisation order.
Gap: pre-ticked boxes; one "I accept the Terms and Privacy Policy" used as consent for marketing; only a boolean with no timestamp or version; analytics that load before the choice.

### P4. Specified purpose, no incompatible reuse (s. 6)
Purposes are specified, explicit, legitimate; no further processing incompatible with them. Archiving, research and statistics are not incompatible, subject to s. 10.
Look for: production data copied to dev/test/analytics/ML; user content sent to AI providers for new purposes; data shared with advertisers.

### P5. Minimisation (s. 7)
Adequate, relevant, proportionate to the purpose.
Look for: NIC, date of birth, gender, religion, precise location, contacts or device identifiers collected without a visible use; broad mobile permissions; `SELECT *` or whole-user objects returned by APIs; full request bodies stored in logs or audit tables.

### P6. Accuracy (s. 8)
Accurate, up to date; reasonable steps to rectify or erase without undue delay.
Look for: profile editing, admin correction, verification of contact details, propagation to copies and processors.

### P7. Retention limit (s. 9)
Identifiable form only as long as necessary or required. Longer only for archiving/research/statistics.
Look for: a retention schedule; TTL indexes, scheduled purge or anonymise jobs, log retention settings, bucket lifecycle rules, backup expiry; what account deletion really removes (soft delete with `deleted_at` keeps the data).
Gap: no deletion path of any kind.

### P8. Integrity and confidentiality (s. 10)
Appropriate technical and organisational measures, including encryption, pseudonymisation, anonymisation, access controls, to prevent unauthorised or unlawful processing and loss, destruction or damage. The Act names no algorithms: the items below are engineering judgement about what "appropriate" means, so word them that way.
- Authorisation on every route that reads or writes personal data; no object-level access holes; least-privilege admin roles; tenant isolation
- Passwords with a slow salted hash (argon2, scrypt, bcrypt); MFA for admins
- No secrets or database dumps in the repo; env files ignored
- TLS everywhere, certificate checks on; encryption at rest for stores and backups; field-level encryption or masking for NIC, health, financial data
- No personal data, tokens or passwords in logs, URLs, error trackers
- Input validation and injection protection; rate limits; sane CORS and security headers; private storage buckets
- Backups and restore (loss and damage are named in the section)
- Vulnerable dependencies (recommend the ecosystem's audit tool; do not claim results you did not run)

### P9. Transparency: privacy notice (s. 11, Schedule V)
In writing or electronically, concise, intelligible, easily accessible; given at collection. Check each item:
- (a) identity and contact details of controller (and representative)
- (b) DPO contact, where applicable
- (c) purposes **and legal basis**
- (d) the legitimate interest, if relying on it
- (e) categories of data collected
- (f) right to withdraw consent and how
- (g) recipients or third parties
- (h) cross-border transfers
- (i) retention period, or criteria
- (j) existence of Part II rights and how to exercise them
- (k) right to complain to the Authority
- (l) whether providing data is statutory/contractual/necessary, and consequences of not providing
- (m) automated decision-making including profiling, with meaningful information on the logic and consequences

Also: new purpose means a fresh notice (item 2). Data obtained indirectly: also give the source and whether public, within one month, at first contact, or at first disclosure (items 4–5). Exceptions in items 3 and 6.
Look for: privacy page/route and a link to it from every collection point; mobile in-app link. Compare what the notice says with the SDKs and fields you actually found. A mismatch is a finding. Sinhala/Tamil versions are good practice for intelligibility where users need them (not a stated requirement).

### P10. Data Protection Management Programme (s. 12)
Internal controls that: (a) keep catalogued records showing how ss. 5–11 are met; (b) fit the scale, volume, sensitivity; (c) include safeguards based on impact assessments; (d) sit within governance; (e) have internal oversight; (f) receive complaints, run inquiries, **identify personal data breaches**; (g) are updated through monitoring and assessment; (h) facilitate rights under ss. 13–16 and 18.
Usually `CONFIRM`; look for a records-of-processing document, policies, complaint contact, audit logging, alerting.

---

## Part III: controllers and processors

### C1. Data Protection Officer (s. 20)
Required for controllers **and processors**: (a) a Ministry or government department (not judiciary acting judicially); (b) where core activities consist of regular and systematic monitoring at a prescribed scale, special-category processing at a prescribed scale, or risk categories set by Authority guidelines. Scale thresholds were not final (see `drafts.md`).
If required: relevant qualifications, publish contact details, communicate them to the Authority. May be shared across a group or outsourced.
Result is often `CONFIRM`; say which facts decide it.

### C2. Using processors; joint controllers (s. 21)
Use only processors giving appropriate technical and organisational measures, bound by contract (or written law) setting out **subject-matter, duration, nature, purpose, types of data, categories of data subjects, and the controller's obligations**. Joint controllers are jointly responsible.
Look for: every external service that receives personal data (hosting, database, email, SMS, payments, analytics, error tracking, support chat, AI). List them as a processor register and mark each contract `CONFIRM`. Some recipients act as controllers themselves (ad networks, some payment providers); say so where relevant.

### C3. When the project owner is the processor (s. 22)
Process only on written instructions; staff bound by confidentiality; support the controller's audits; erase or return data on instruction at the end of service. Sub-processors carry the same duties and the processor answers to the controller for them.
Look for: tenant data export and deletion, use of tenant data for own purposes (makes them a controller).

### C4. Personal data breaches (s. 23, s. 56)
A breach is any act or omission causing accidental or unlawful destruction, loss, alteration, unauthorised disclosure or access. The controller notifies the Authority in the form and time set by rules; rules also say when to tell affected people. Rules were still draft.
Look for: logging and alerting that would reveal a breach, an incident runbook, contacts, processor notification terms. No way to detect a breach is High. Recommend planning for the draft 72-hour window, labelled as draft.

### C5. Impact assessment before high-risk processing (s. 24)
Required **before**: systematic and extensive evaluation of personal or special-category data including profiling; systematic monitoring of publicly accessible areas or telecommunication networks; other activities named by rules. Done with the DPO's help, redone when method, technology or process changes, given to the Authority on written request.
Look for: scoring, ranking, recommendation, fraud or credit models, employee or student monitoring, CCTV or face recognition, location tracking, message scanning.

### C6. Mitigate risks (s. 25)
Where the assessment shows likely risk of harm to rights under this Act, mitigate before processing. Processing under s. 24(1) relating to national security, public order or public health requires consulting the Authority.

### C7. Cross-border data flows (s. 26 as replaced in 2025)
Applies to any movement of personal data out of Sri Lanka for processing, which includes ordinary foreign cloud regions and US/EU SaaS.
- Main route (26(1)–(2)): comply with Part I, Part II and ss. 20–25, **and** adopt instruments specified by Authority directive that bind the recipient. No final directive yet; the draft predates the amendment.
- Alternatives (26(3)): explicit consent after being told the risks; necessary for a contract with the person or pre-contract steps they asked for; legal claims; public interest; emergency; mere transit through Sri Lanka; other prescribed conditions. These are narrow; "necessary" is strict, and consent bundled into terms is not explicit.
- Public authorities (26(4)–(5)): may not transfer categories the Minister prescribes (check whether any have been).
Do not report "data hosted outside Sri Lanka is illegal". The Act has no general localisation rule for private bodies.
Look for: cloud region config, storage endpoints, third-party SDKs and APIs, AI APIs. Also check the notice says so (Schedule V(h)). Recommend written transfer terms with each recipient and watching for the directive.
