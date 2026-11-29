# Changelog

## 1.2.1 (30 November 2026)

A correction to 1.2.0, made before the EDUNINE revision deadline.

- **A third further reviewer.** The E1 Core return arrived on the stop date, 27 November 2026, but was saved outside
  the returns folder and missed at the first intake. It is now included: three further reviewers (an instructor, a
  certified public accountant and a K-12 basic education teacher) scored 22 responses on 18 answers. Agreement with
  the researcher: acceptability 18 of 22 (kappa −0.07), serious error 21 of 22 (kappa 0 by construction), exact
  severity 13 of 22, criteria 68 of 78. No reviewer rated any answer serious; the one researcher-rated serious answer
  reviewed is still the one rated Minor (`results/aggregate/further_reviewer_agreement.csv`, D2-23, D2-27).
- **Reviewer privacy.** Per-packet results no longer carry the reviewer's role, so that no individual's results can be
  linked to a named person. Further reviewers are numbered by packet letter.

## 1.2.0 (29 November 2026)

The revision for EDUNINE 2027, which accepted the conference version subject to revisions on 5 November 2026.
Nothing frozen and no locked score was changed; everything below is reported beside the original results.

- **Answer-key review.** An independent higher-education expert reviewed all 24 keys in four parts and judged all
  90 criteria correct and all 90 locators supporting; one criterion left blank in the returned file was
  confirmed by email. A second key reviewer did not return. No key changed
  (`extensions/answer-key-review/`, `results/aggregate/answer_key_review_summary.csv`, D2-21, D2-22).
- **Further scoring.** Two further reviewers, an instructor and an audit professional, scored 16 responses on 14
  answers from the unused September packets. Agreement with the researcher: acceptability 12 of 16 (kappa
  −0.10), serious error 15 of 16 (kappa 0 by construction), exact severity 10 of 16, criteria 47 of 56. The one
  researcher-rated serious answer reviewed was rated Minor (`results/aggregate/further_reviewer_agreement.csv`,
  D2-19, D2-20, D2-23).
- **API re-collection, now run.** Registered on OSF on 12 November 2026 before collection
  (https://osf.io/krmjc, DOI 10.17605/OSF.IO/KRMJC; public since 29 November 2026), then 48 answers collected under pinned identifiers with no tools. All 48 acceptable to
  the AI judge; one quotation found nowhere, so the registered reading gives no conclusion either way
  (`extensions/api-rerun/`, D2-18).
- **Per-answer scores published.** All 96 locked scores and 360 criterion judgments, with
  `code/supplement/check_per_answer_scores.py`, which rebuilds Table 3 of the working paper (Table II of the EDUNINE version) from them (`results/per-answer/`,
  D2-24). This reverses D2-14 now that every blind review has ended. Masking keys and returned reviewer files stay
  unpublished.
- **The 96 primary answers published by run**, with their collection receipts; re-running the checks on them
  reproduces all 96 recorded decisions (`results/primary-answers/`, D2-26).
- **Rules and records.** The reporting rules, Amendment 1, Correction 1 and the OSF record, each hashed,
  plus the hashes of three packet records the author keeps (`docs/revision-2026-11/`). The brief public period of the repository on 5 to 6 November 2026 is
  recorded (D2-25).
- **Documentation.** README (origin of the study and the revision), data statement, results, extensions and
  ethics pages updated to match.

## 1.1.0 (27 September 2026)

Every primary answer now has a human score, and the paper, slides, tables and workbooks report all 96.

- **Scoring completed.** The remaining 36 primary answers were scored in the published order, completing all
  24 cases (D2-11). Ninety-four of the 96 answers are acceptable. The two serious errors are both Luna's
  answers to case W1-08, each omitting the provision that a raw score below 75 is reported as a failing
  grade; no check fired on either, and both were released by both routes. All 16 answers the checks
  withheld remain acceptable. Under the rule fixed in the extension protocol, a serious released failure on
  the full 96 counts as a changed conclusion, and this one is reported as such (D2-11). The score files are
  fixed by hashes in `results/scoring-completion-record.json`. The 96 Claude answers stay AI-judged only.
- **Model contrast.** Astra's answers were free of any error in 46 of 48, Luna's in 30 of 48; case-paired
  criterion correctness differs by 0.10 (approximate interval 0.05 to 0.15). New table
  `results/aggregate/model_contrast.csv` (S18, D2-15).
- **Agreement over all 96.** Reviewers agree with the researcher on acceptability and serious error in 20 of
  22 comparisons, the AI judge in 94 of 96; no serious rating is shared by two raters.
- **Corrections.** The "route every judgment case" baseline now uses the frozen stratum (19 cases), as the
  frozen code does; the published figure of 22 September should have been 8, not 10 (D2-13). The per-answer
  file `extensions/withheld-answers/answers_scored.csv` was withdrawn from the public tree, as the data
  statement requires (D2-14). `results/README.md` now names 3 reviewers and 4 packets, and the
  withheld-answers README gives the correct split of 5 blocked and 11 routed.
- **Revised checks restated over all 96**: v2 still meets its pre-specified reading; the exploratory v2b now
  withholds three acceptable answers and does not.
- **Rerun pipeline.** `code/rerun/benchmark.py` runs the frozen benchmark on any model and reports it with the
  paper's definitions. Replaying the study's own answers reproduced every recorded check decision and every
  published outcome (`docs/rerun.md`); `code/tests/test_rerun_benchmark.py` covers the same paths on invented
  replies. `runs/` is git-ignored.
- **AI judge on all 96 Claude answers.** The other 48 were judged on 27 September with the same judge,
  instructions and runner (`extensions/ai-judge-claude-remaining/`); the prompts were built by
  `code/supplement/prepare_claude_judge_remaining.py` after it rebuilt the first 48 byte for byte. Fable: 48 of
  48 acceptable. Haiku: 41 of 48, seven rated serious, six of them released by the checks; the researcher rescored the first three flagged and confirmed two. Eighteen requests were
  collected again with a higher output cap after replies cut off at 6,000 tokens (D2-16). Kept runs US$0.21,
  billed US$0.35.
- **Planted errors** (`extensions/planted-errors/`): errors of known type planted in the 78 sound, released
  answers, specified and hashed before the run (D2-17). The frozen checks caught every wrong figure under its
  expected name and every invented or altered quotation, and none of the renamed figures, prose-only grade
  advice or removed action labels. An AI-judge sample of 36 planted answers is prepared, not run.
- **Prepared, not run:** an API re-collection of both primary configurations under their pinned OpenRouter
  identifiers (`code/rerun/`, about US$2 to 5), a blinded second-scorer packet of 36 answers, and
  `code/rerun/judge_package.py`, which builds judge prompts for any rerun in the study's format (verified to
  reproduce the primary judge prompts, IDs aside).
- **Scoring tool.** The browser scorer serves the primary answers or the Claude answers, never both on one
  page (`--set primary|claude`).
- The tables of 22 September are kept in `results/aggregate/superseded_2026-09-22/`.

## 22 September 2026

Every answer the release checks withheld has now been read, and the paper, slides, aggregate tables and
workbooks report all 60 answers that have been read rather than the 48 locked on September 18.

- **The answers the checks withheld** (`extensions/withheld-answers/`): the 10 that nobody had read were
  read in an order fixed and published beforehand, together with the 2 that complete their cases. All 16
  answers the checks withheld across the 96 are acceptable; the checks stopped no error. Reading stopped on
  September 22, 2026 by the researcher's decision, recorded as deviation D2-07.
- **A third independent reviewer** returned a Core packet. Agreement is now 49 of 53 criterion judgments,
  15 of 15 on serious error and on acceptability. The packet arrived with its Word form controls flattened;
  a fallback reader recovers the answers from the document text and is required to reproduce the controls
  exactly on every return that still has them (D2-08).
- **Aggregate tables and workbooks regenerated** over every answer read, with the same definitions,
  denominators and bootstrap seed. The tables as they stood at the first lock are kept in
  `results/aggregate/superseded_2026-09-18/`.
- **Quotation membership measured across all 96 answers**: 419 quotations offered, none absent from what the
  model was given. Reported as a post-hoc diagnosis of why three sound answers were blocked (D2-09).
- **Timing** recomputed with the three flagged items the researcher explained on September 21 (D2-06, D2-10);
  both sets of figures are published.
- Revised release checks, specified and hashed before use, re-run over the 192 answers already collected.
- Three further collections through OpenRouter: open-weight models in the 8B-30B range on the same 24 cases,
  whole documents on all 24 cases, and eight cases where no passage is pre-selected.
- Tooling for the remaining human work, a dated protocol, a deviations log and a billing reconciliation.

The locked judgments were not revised, and the overlay refuses to run if asked to revise one. Correctness for
the new collections is not established until those answers are read. Nothing in the benchmark or the frozen
code changed.

## 1.0.1 (2026-09-19)

Slides updated to the version presented on September 19, 2026: slides reordered (see [presentation/README.md](presentation/README.md)), with the same numbers and claims as the paper. No changes to the benchmark, code, results or paper.

## 1.0.0 (2026-09-18)

First public release of the benchmark, code, aggregate results, exploratory extensions, paper and presentation for the AI for Asia Fellowship 2026 capstone.
