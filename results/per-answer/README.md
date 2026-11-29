# Per-answer scores

Published on 29 November 2026, in the revision for EDUNINE 2027 paper 142, after every blind review had ended
(stop date 27 November 2026). Until then they were withheld so that the independent reviewers could not see the
researcher's judgments. The decision to publish is recorded in [../../CHANGELOG.md](../../CHANGELOG.md) (1.2.0)
and [../../docs/extension-deviations.md](../../docs/extension-deviations.md) (D2-24).

These are the researcher's locked scores of the 96 primary answers (24 cases × 2 configurations × 2
repetitions). They are unchanged: the first 48 were locked on 18 September 2026 at 13:09 +08:00 and the other 48
were completed by 27 September 2026 ([../scoring-completion-record.json](../scoring-completion-record.json)
fixes both score files by SHA-256). Nothing a later reviewer said has been written back into them.

## Files

| File | One row per | Columns |
|---|---|---|
| [per_answer_scores.csv](per_answer_scores.csv) | answer (96) | `run_id` (case, configuration, repetition), `checks_decision` (what the frozen checks did on the controlled pathway; on the direct pathway every answer is released), `acceptable`, `severity` (None, Minor, Major, Critical), `serious` (Major or Critical), `criteria_correct` of `criteria_total`, `failure_classes` (see [../../docs/failure-classes.md](../../docs/failure-classes.md); recorded only for the second set, which used the extension scoring tool; the first 48 were scored without failure classes, as [../../docs/method.md](../../docs/method.md) states), `score_set`, `scored_date` |
| [per_criterion_judgments.csv](per_criterion_judgments.csv) | criterion judgment (360) | `run_id`, `case_id`, `criterion` (number in [../../benchmark/answer-keys/](../../benchmark/answer-keys/)), `judgment` (Correct, Incomplete, Incorrect), `failure_classes` |

In short: 94 of 96 answers acceptable; 2 serious (both Luna, case W1-08, rated Major for omitting a governing
provision); 339 of 360 criterion judgments Correct and 21 Incomplete.

## Check that they reproduce the paper

```bash
python3 -B code/supplement/check_per_answer_scores.py
```

Expected: `Per-answer scores: 96 answers, 360 criterion judgments; all four rows of primary_outcomes.csv reproduced`.
It rebuilds acceptability, serious errors released and withheld, useful release, acceptable answers withheld and
every check decision count in [../aggregate/primary_outcomes.csv](../aggregate/primary_outcomes.csv) (Table 3 of the
working paper, Table II of the EDUNINE version) from these rows.

## What is still not published

- The written evidence and reasons the researcher recorded for each criterion. They quote the model answers at
  length and are working notes.
- The masking key from masked answer IDs (R001 to R096) and judge IDs (J001 to J096) to these run IDs, and the
  timing and repeat assignments. The masked IDs were only needed to keep scoring blind.
- Every returned reviewer file. Reviewer results are published as aggregates only
  ([../aggregate/further_reviewer_agreement.csv](../aggregate/further_reviewer_agreement.csv),
  [../aggregate/answer_key_review_summary.csv](../aggregate/answer_key_review_summary.csv)).
