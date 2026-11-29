# Results

This folder holds aggregate tables (counts, rates and summaries by model, pathway, workflow group or packet) and, since 29 November 2026, the researcher's per-answer scores in [per-answer/](per-answer/) and the 96 answers in [primary-answers/](primary-answers/). It contains no masked-ID-to-model mapping and no reviewer identities. The CSV tables also contain no masked answer IDs. The workbook names only the three Claude answers that were confirmation-scored (R117, R120, R130), with their case, as amendment D30 does, and without model labels. The tables were written by [../code/supplement/export_public_tables.py](../code/supplement/export_public_tables.py) from the analysis over all 96 primary answers: the 48 locked on September 18, 2026 at 13:09 +08:00, and the 48 scored afterwards, by September 27, 2026, in the order fixed in [../docs/scoring-plan.md](../docs/scoring-plan.md). The locked judgments were not revised, and [scoring-completion-record.json](scoring-completion-record.json) fixes the completed score files by their SHA-256 hashes.

The primary conditions are `astra` or `luna` × `direct` or `controlled`. Each condition has 48 scheduled answers, and all 48 have been scored.

## Workbook

[Analysis_Workbook_FINAL.xlsx](Analysis_Workbook_FINAL.xlsx) presents all of these results in one spreadsheet: a dashboard, primary outcomes, workflows, checks, sensitivity, timing, agreement, the Claude and document extensions, costs and time, source cross-checks, and a data dictionary. It was built from the same analysis outputs as the tables below and cross-checks 29 of its figures against a second source. In the public copy, the four timing-item IDs in the *Timing* sheet's "Flagged item excluded" column were replaced with "1 (ID withheld)", because they would reveal which condition those masked items belonged to. Nothing else was changed.

[Analysis_Workbook_Supplement_v2.xlsx](Analysis_Workbook_Supplement_v2.xlsx) adds two exploratory analyses: a dated project timeline from design to the first score lock (calendar spans, not hours worked; the paper's Figure D1 extends it to the end of scoring), and the AI judge's ratings of the 24 document-evidence answers (all acceptable, no serious error; see [../extensions/ai-judge-documents/](../extensions/ai-judge-documents/)).

## Extension

[Analysis_Workbook_Extension.xlsx](Analysis_Workbook_Extension.xlsx) presents the extension collections and the
revised release checks: a dashboard, the before-and-after comparison of the checks, the low-resource,
whole-document and rule-discovery arms, costs reconciled against the provider's billing export, and a data
dictionary. Correctness for the new arms is not established until the answers are scored; every sheet says so.

## Primary study

| File | Contents |
|---|---|
| [aggregate/coverage.csv](aggregate/coverage.csv) | 96 scheduled, 96 scored, 0 cannot judge; 48 scored after the first cutoff; the date of the last judgment; 4 reference challenges recorded at the lock |
| [aggregate/model_contrast.csv](aggregate/model_contrast.csv) | Astra minus Luna, case by case on the direct route: criterion correctness, answers with no error, acceptable and serious, with approximate intervals from the frozen bootstrap |
| [aggregate/primary_outcomes.csv](aggregate/primary_outcomes.csv) | Paper Table 3: acceptable, serious released, useful release (with an approximate case-resampled 95% interval), acceptable answers withheld (routed or blocked), and release decisions per condition |
| [aggregate/outcomes_by_workflow.csv](aggregate/outcomes_by_workflow.csv) | The same measures for W1, W2 and W3 |
| [aggregate/paired_case_summary.csv](aggregate/paired_case_summary.csv) | Direction of the direct-versus-controlled comparison, case by case; repetition consistency; inappropriate delegation (Critical); criterion correctness |
| [aggregate/check_status.csv](aggregate/check_status.csv) | How each check ended over all 96 answers (pass, fail, not applicable, triggered) |
| [aggregate/checks_by_outcome.csv](aggregate/checks_by_outcome.csv) | Which check fired and which one withheld each scored answer, by score class |
| [aggregate/block_causes.csv](aggregate/block_causes.csv) | Why answers were blocked. The four unit-label rows come from two acceptable answers; one answer can fail several quantities |
| [aggregate/sensitivity_analyses.csv](aggregate/sensitivity_analyses.csv) | Sensitivities and comparison policies over all 96 answers, including leaving out each institution and each repetition, the two interpretation-sensitive cases, the exposure sensitivities and the three baseline policies |
| [aggregate/timing_summary.csv](aggregate/timing_summary.csv) | Paper Table G2: decision time (median and range), the number of items needing correction and their correction time. The first columns exclude one flagged item per condition; the clarified columns include the three items the researcher later explained |
| [aggregate/handling_vs_score.csv](aggregate/handling_vs_score.csv) | The researcher's handling decision during timing, set against the later locked score class |
| [aggregate/metered_costs.csv](aggregate/metered_costs.csv) | Metered API costs of the kept extension runs. Billed totals, including replaced or failed attempts, are in the workbook's *Costs and time* sheet. The primary model cost was not measured |

## Consistency checks

| File | Contents |
|---|---|
| [aggregate/reviewer_agreement.csv](aggregate/reviewer_agreement.csv) | Agreement between the independent reviewers and the researcher: criterion 71/81, serious error 20/22, acceptability 20/22, exact severity 14/22, each with its two-by-two counts |
| [aggregate/reviewer_agreement_by_packet.csv](aggregate/reviewer_agreement_by_packet.csv) | Coverage per packet. There are 3 reviewers and 4 packets; Reviewer 2 returned two packets |
| [aggregate/further_reviewer_agreement.csv](aggregate/further_reviewer_agreement.csv) | November 2026 revision: three further reviewers against the researcher, 22 responses on 18 answers: acceptability 18/22 (kappa −0.07), serious error 21/22 (kappa 0 by construction), exact severity 13/22, criteria 68/78, by packet |
| [aggregate/answer_key_review_summary.csv](aggregate/answer_key_review_summary.csv) | November 2026 revision: the independent review of all 24 answer keys by one higher-education expert: 90/90 criteria correct, 90/90 locators supporting, with the overall answers and comment counts |
| [aggregate/ai_judge_primary_agreement.csv](aggregate/ai_judge_primary_agreement.csv) | AI judge against the researcher on all 96 answers: acceptability 94/96, serious error 94/96, exact severity 77/96, criterion judgments 342 of 360 |
| [aggregate/ai_judge_primary_distribution.csv](aggregate/ai_judge_primary_distribution.csv) | AI-judge labels over all 96 answers (96 valid) |

## Exploratory extensions

| File | Contents |
|---|---|
| [aggregate/claude_extension_checks.csv](aggregate/claude_extension_checks.csv) | The frozen checks applied to the 48 matched answers per model: released 41 (Astra), 39 (Luna), 38 (Fable), 37 (Haiku). Also a sensitivity that uses the desktop interface only |
| [aggregate/claude_extension_ai_judge.csv](aggregate/claude_extension_ai_judge.csv) | AI judge on all 96 Claude answers, by set (48 on 18 September, 48 on 27 September) and in all: Fable 48/48 acceptable, Haiku 41/48 with seven rated serious. The researcher's confirmation scoring (not blind) covered the three answers flagged in the first set and confirmed two as serious |
| [aggregate/document_extension_runs.csv](aggregate/document_extension_runs.csv) | One row per run for Gemini 3.1 Pro Preview and Kimi K3 (excerpt or full document): provider, latency, tokens, OpenRouter-reported cost, and quotations found word for word (43/43 and 80/80) |

## Notes

- Intervals are case-resampled percentile bootstraps. They describe sensitivity to which cases were included, not uncertainty about a population.
- The per-item timing records (researcher's own, no model or pathway labels) are in [../docs/provenance/timing_2026-09-17/](../docs/provenance/timing_2026-09-17/).
- Per-answer scores are in [per-answer/](per-answer/), published once every blind review had ended; `python3 -B code/supplement/check_per_answer_scores.py` rebuilds Table 3 from them. The masking keys stay withheld (see [../docs/data-statement.md](../docs/data-statement.md)).
- The API re-collection of November 2026 is in [../extensions/api-rerun/](../extensions/api-rerun/), with its own results table.

## Files kept for the record

`aggregate/superseded_2026-09-18/` holds the tables exactly as they stood when the first 48 answers were
locked, and `aggregate/superseded_2026-09-22/` the tables when 60 had been scored. Both are superseded by the
tables above, which cover all 96 answers; they are kept so each change is visible rather than silent.
