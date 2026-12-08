# Enacted but not yet dated: readiness checks

Report these in a separate section headed so that nobody reads them as already binding. They do take engineering lead time. See `law-status.md` for why Part II already matters in places.

## Part II: data subject rights (ss. 13–19, as amended)

| ID | Right | Look for |
|---|---|---|
| R1 | Access: confirmation of processing, the data, and Schedule V information, on written request (s. 13) | Export endpoint or documented manual process covering all stores |
| R2 | Withdraw consent (s. 14(1)); object to further processing based on public interest or legitimate interests (s. 14(2)) | Settings toggles that actually stop the processing, including third-party SDKs |
| R3 | Rectify or complete (s. 15) | Edit paths for all data, not only profile name |
| R4 | Erasure where processing breaches Part I, consent is withdrawn, or law or court requires (s. 16) | Deletion reaching primary DB, files, search indexes, caches, analytics, processors; backup expiry |
| R5 | Review of solely automated decisions with irreversible and continuous impact on rights (s. 18; exceptions in 18(2)) | Auto-reject or auto-ban logic with no human review path |
| R6 | Handling: answer within one month (up to three with notice), free, reasons for refusal, tell of appeal; verify identity; allow parents/guardians, authorised persons, heirs for ten years (ss. 17, 19) | A request channel, a tracker with due dates, refusal records (s. 17(3)), identity check |

The right of erasure is not absolute; section 17(2) allows refusal on listed grounds, including legal retention duties.

## Part IV: marketing messages (s. 27)

A "message" is anything written, electronic, oral, pictorial or video that promotes goods, services, a person or organisation, by post, telecom or electronic means, including automated calling. It excludes internet advertisements the person consented to in return for a free service.

- **M1**: send only with consent meeting Schedule III
- **M2**: tell how to opt out, free of charge, **when collecting contact details and in every message**
- **M3**: state the nature of the message and who it is from or on behalf of

Look for: bulk email/SMS/WhatsApp/push senders, campaign tables, unsubscribe links, suppression checks before send, separate transactional and promotional paths.

Until Part IV is dated, marketing is still processing of personal data, so Part I applies from 1 January 2027: it needs a Schedule I basis and must be in the privacy notice. A missing basis is a P1 finding today; a missing opt-out is an M2 readiness item.

## Part VII: penalties (ss. 38–40)

- **E1**: information only. Penalty up to Rs. 10 million for each failure to comply with an Authority directive; additional penalty of twice the amount for repeats; directors, partners and responsible officers liable unless they show no knowledge or due diligence. Section 39 weighs, among other things, the effectiveness of the management programme, mitigation, co-operation and whether the controller reported the matter.

Do not describe this as a fine that applies automatically to each gap, and do not put rupee figures against individual findings.
