# November 2026 revision: rules and records

EDUNINE 2027 accepted paper 142 subject to revisions on 5 November 2026. One reviewer asked for independent
evidence on the answer keys and the scores, and for a check that the answers did not depend on the collection
interface. The work to answer those requests was governed by the dated files in this folder, each written
**before** the returns or answers it governs were opened or collected. The `.sha256` files fix each one; check
them with `shasum -a 256 -c *.sha256` from this folder.

Folder names such as `21_EXPERIMENT_EXECUTION_PACKAGE/`, `31_API_RERUN/` or `33_EDUNINE_REVISION_2026-11/`
refer to the author's local working package, which is not part of this repository. Where the material was
published, it is here: the API run in [../../extensions/api-rerun/](../../extensions/api-rerun/), the key-review
packets and their status in [../../extensions/answer-key-review/](../../extensions/answer-key-review/), and the
results in [../../results/aggregate/](../../results/aggregate/) and [../../results/per-answer/](../../results/per-answer/).

| File | Date | What it fixes |
|---|---|---|
| [REPORTING_RULES_2026-11-05.md](REPORTING_RULES_2026-11-05.md) | 5 Nov 2026 | The new work (key review, second scoring, API re-run) and eight reporting rules: frozen materials stay frozen, disputed keys, agreement as counts and kappa, both ratings of the serious errors, the pre-registered reading, partial returns, returns unopened until the stop date (27 November 2026), and weakening results reported |
| [REPORTING_RULES_AMENDMENT_1_2026-11-06.md](REPORTING_RULES_AMENDMENT_1_2026-11-06.md) | 6 Nov 2026 | Unused September packets replace the single second scorer; the order in which they are offered |
| [REPORTING_RULES_CORRECTION_1_2026-11-06.md](REPORTING_RULES_CORRECTION_1_2026-11-06.md) | 6 Nov 2026 | Corrects the rules' statement that no packet had been sent: three packets (A2, C2, D2) had gone out in September 2026 |
| [OSF_REGISTRATION_2026-11-12.md](OSF_REGISTRATION_2026-11-12.md) | 12 Nov 2026 | The OSF registration of the API re-collection (<https://osf.io/krmjc>), made before any answer was collected |

Three operational packet records are kept by the author and not published, because they record working
instructions rather than rules. Their SHA-256 values are listed so that they can be checked if they are released:

| Record | Date | What it records | SHA-256 |
|---|---|---|---|
| F1 packet, first rebuild (Main and Extra) | 6 Nov 2026 | Superseded the same day and never sent | `78ee6cd4e5e27fab097c450c3f2a373b6c5584fee7461e8f7ba8f1cb86ebea27` |
| F1 packet rebuilt as Core (6 answers, including the priority answer in case W1-08 and the two shared answers) and Optional (4) | 6 Nov 2026 | The version sent | `efb463d94f00a525cdedda9c1294f10d5dc42c01e456e5b2e54db93dbda7e234` |
| Answer-key review split into four parts per reviewer | 12 Nov 2026 | The parts sent; their hashes are in [../../extensions/answer-key-review/README.md](../../extensions/answer-key-review/README.md#status) | `052d41d1b55204dca9c7f69baf1927d5a4dca1f426dc06b5e1df990b5d6eaf6b` |

The internal ethics notes of 6 November 2026 are not published. Departures from these rules are listed in
[../extension-deviations.md](../extension-deviations.md), entries D2-18 to D2-27.

## What came back

| Strand | Sent | Returned by the stop date | Result |
|---|---|---|---|
| Answer-key review | 2 reviewers, 4 parts each | Key reviewer 1, all 4 parts | 90 of 90 criteria correct, 90 of 90 locators supporting, no key changed ([summary](../../results/aggregate/answer_key_review_summary.csv)) |
| Further scoring with the September packets | A2, C2, D2 (September); F2 Core and Optional, E1 Core, F1 Core v2 (November) | A2 Core; F2 Core and Optional; E1 Core (an instructor, a certified public accountant and a K-12 basic education teacher) | 22 responses on 18 answers; agreement with the researcher on acceptability 18 of 22 (kappa −0.07), serious error 21 of 22 (kappa 0 by construction), exact severity 13 of 22, criteria 68 of 78. The one researcher-rated serious answer reviewed was rated Minor ([table](../../results/aggregate/further_reviewer_agreement.csv)) |
| API re-collection | 48 answers | 48 of 48 | All acceptable to the AI judge; one quotation found nowhere, so the registered reading gives no conclusion either way ([folder](../../extensions/api-rerun/)) |

These returns are reported separately from the 22 responses returned in September 2026
([../../results/aggregate/reviewer_agreement.csv](../../results/aggregate/reviewer_agreement.csv)). The
researcher's 96 scores were locked before any return was opened and were not changed.
