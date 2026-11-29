# Data statement

## What is published

| Material | Where | Notes |
|---|---|---|
| 24 cases, 24 answer keys, 24 prompts, check profiles, output schema and protocol files, all frozen September 15, 2026 | [../benchmark/](../benchmark/) | The files are byte-identical to the freeze. The scenarios are constructed; there are no real students or student records. |
| Frozen code and the post-freeze analysis code | [../code/](../code/) | |
| Aggregate results | [../results/aggregate/](../results/aggregate/) | Counts and summaries only |
| Per-answer scores: the researcher's locked score of each of the 96 primary answers and its 360 criterion judgments | [../results/per-answer/](../results/per-answer/) | Published on 29 November 2026, after every blind review had ended (D2-24). Keyed by case, configuration and repetition |
| The 96 primary answers, exactly as received, with their collection receipts, keyed by case, configuration and repetition | [../results/primary-answers/](../results/primary-answers/) | Published on 29 November 2026 (D2-26). Each matches the hash recorded at the score lock; re-running the checks on them gives 96 of 96 recorded decisions |
| API re-collection: pre-registration, 48 answers, run records, check results and AI-judge records | [../extensions/api-rerun/](../extensions/api-rerun/) | Collected on 12 November 2026 under the plan registered at <https://osf.io/krmjc> (DOI 10.17605/OSF.IO/KRMJC) |
| Rules and records of the November 2026 revision, and the aggregate results of its answer-key review and further scoring | [revision-2026-11/](revision-2026-11/), [../results/aggregate/](../results/aggregate/) | Each rule file is fixed by SHA-256 |
| The rerun pipeline and its verification record | [../code/rerun/](../code/rerun/), [rerun.md](rerun.md) | Runs any model on the frozen questions; run folders are kept outside the repository, except the November 2026 API re-collection, published in [../extensions/api-rerun/](../extensions/api-rerun/) |
| AI-judge prompts, raw replies and parsed judgments (96 primary answers, 96 Claude answers) | [../extensions/](../extensions/) | These records contain the original model answers, keyed by judge alias IDs |
| Document-evidence prompts, evidence **excerpts**, raw replies and run records | [../extensions/document-evidence/](../extensions/document-evidence/) | The full documents are withheld (see below) |
| Case-development records: construction, revision, human review and AI audit | [provenance/case-development/](provenance/case-development/) | Absolute local paths were replaced (see [path-mapping.md](path-mapping.md)) |
| The researcher's own timing records (24 items) | [provenance/timing_2026-09-17/](provenance/timing_2026-09-17/) | These carry no model or pathway labels |
| Source registers | [../literature/](../literature/) | Links and hashes, no full texts |

## What is withheld, and why

| Material | Reason | Plan |
|---|---|---|
| Masking keys: masked ID to model, repetition and pathway; judge ID to masked ID; timing and repeat assignments; the four private files in the freeze record | The release retains privacy and masking boundaries; repeat scoring was not completed by the cutoff. The per-answer scores and the answers are published by case, configuration and repetition instead, so the keys are not needed to use them. A reader can match judge aliases to runs by the answer text | Any later release requires a separate privacy and reconciliation decision, recorded in [../CHANGELOG.md](../CHANGELOG.md) |
| The researcher's written evidence and reasons for each criterion, and the scoring forms | Working notes that quote the model answers at length. The scores themselves are published (above). Until 29 November 2026 the scores were withheld too, so that the independent reviewers could not see them (D2-14, D2-24) | Not planned |
| Returned reviewer packets, extracted reviewer files and reviewers' emails | They contain the reviewers' names; the reviewers are identified publicly only as Reviewer 1, 2 and 3, and, in the revision, Key reviewer 1 and 2 and Further reviewer 1, 2 and 3. Their results are published as aggregates | Not planned |
| Full institutional documents, including the full-text renderings used in the document-evidence extension | Redistribution rights were not verified. The source register notes "cite; do not redistribute in full". Some HTML snapshots contain institutional contact emails. | Links, access dates and SHA-256 values are in [../literature/institutional-sources.csv](../literature/institutional-sources.csv) |
| OpenRouter activity exports | They contain API key labels | Only aggregate costs are published |
| Chat archives, working drafts and staging workbooks | Internal working material | Not planned |

## Collection facts

- **Scores.** Primary answers were collected by hand through a subscription interface after the September 15, 2026 freeze. The first 48 scores were locked on September 18, 2026 at 13:09 +08:00, with a scoring cutoff of 12:50. The remaining 48 were scored in a second published order and completed on September 27, 2026; [../results/scoring-completion-record.json](../results/scoring-completion-record.json) records the SHA-256 of both score files.
- **Languages.** The cases and answers are in English. The source excerpts are quoted in their original wording.
- **Personal data.** There is no student personal data. The one person whose handling times appear is the researcher. The reviewers are not named in this repository.
- **Source currency.** Institutional rules were retrieved between August 30 and September 2, 2026, and some were rechecked on September 10–13. They may have changed since.
