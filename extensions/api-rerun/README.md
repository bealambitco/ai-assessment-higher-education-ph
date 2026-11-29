# API re-collection of the two primary configurations

Added in the November 2026 revision (EDUNINE 2027 paper 142). A peer reviewer asked whether the primary
answers, which were collected by hand through OpenAI's Codex interface, could have benefited from tools or
project files in that interface. This folder holds a pre-registered answer to that question: the same 24 frozen
prompts sent again through an API under pinned model identifiers, with no tools and no workspace.

## What was done

| Step | Date | Record |
|---|---|---|
| Pre-registration written | 27 September 2026 | [PREREGISTRATION.md](PREREGISTRATION.md) (SHA-256 `d739d678b72791b0fdca5a5f5cdf2b539137c1ff0d10ceaa91d4a2b87cae593d`) |
| Registered on OSF, before any answer was collected | 12 November 2026 | <https://osf.io/krmjc> (DOI 10.17605/OSF.IO/KRMJC; first embargoed until 31 December 2027, public since 29 November 2026; see [../../docs/revision-2026-11/](../../docs/revision-2026-11/)) |
| 48 answers collected | 12 November 2026 | `luna_api_rep1/` and `astra_api_rep1/` |
| Frozen release checks run on all 48 | 12 November 2026 | `*/checks.csv` |
| The study's AI judge applied to all 48 | 12 November 2026 | `*/judge/` |

Both runs were made with [`code/rerun/benchmark.py`](../../code/rerun/benchmark.py) and judged with
[`code/rerun/judge_package.py`](../../code/rerun/judge_package.py) and
[`code/supplement/ai_judge.py`](../../code/supplement/ai_judge.py). How to repeat them is in
[../../docs/rerun.md](../../docs/rerun.md).

## Settings

| | Luna | Astra |
|---|---|---|
| Model requested (OpenRouter) | `openai/gpt-5.6-luna` | `openai/gpt-6-astra` |
| Model the provider reported, every answer | `openai/gpt-5.6-luna` | `openai/gpt-6-astra` |
| Answers | 24 of 24, first attempt, all finished normally | 24 of 24, first attempt, all finished normally |
| Reasoning effort, output cap | medium, 16,000 tokens | medium, 16,000 tokens |
| Longest answer | 2,028 tokens | 2,215 tokens |
| Cost reported by the provider | US$0.04 | US$1.44 |

AI judge: `deepseek/deepseek-v4-pro-0813`, reasoning high, with the study's own judge instructions, rubric and
answer keys. All 48 judgments were valid. OpenRouter routed every judgment through the host Relace; the earlier
judge runs mostly used Baidu. The model ID and settings were the same, and the host is recorded per judgment in
`judge/run_records/`. Judge cost US$1.36. Total spend US$2.85.

## Results

| Measure | Luna (API) | Astra (API) | Original Codex answers |
|---|---|---|---|
| Valid format | 24 of 24 | 24 of 24 | 96 of 96 |
| Checks: released with warning / routed / blocked | 18 / 3 / 3 | 21 / 2 / 1 | Astra 41 / 5 / 2, Luna 39 / 6 / 3 (of 48 each) |
| Quotations: in excerpt / elsewhere in prompt / found nowhere | 100 / 5 / **1** | 106 / 7 / 0 | 398 / 21 / 0 (of 419) |
| AI judge: acceptable | 24 of 24 | 24 of 24 | 96 of 96 |
| AI judge: serious error | 0 | 0 | 0 |

The researcher did not score these 48 answers; the pre-registration made that optional.

## The pre-registered reading

| Condition | Result |
|---|---|
| Acceptability (AI-judged) no more than 2 answers lower than the Codex answers, for each configuration | **Met**: 24 of 24 for each |
| No quotation found nowhere | **Not met**: 1, in Luna's answer to W3-08 |
| Acceptability 3 or more lower for either configuration | Not met |

The registration says: "Any other result (for example, acceptability within range but a quotation found
nowhere) is reported descriptively, without a conclusion either way." This is that case. The concern about
workspace access is therefore **neither supported nor ruled out**.

**Observed after the result was known (descriptive only, it does not change the outcome).** The one unmatched
quotation reproduces a row of the grading-weights table in the W3-08 excerpt. 138 of its 139 characters match the
source; the model ended the row with a period where the excerpt has the table's closing separator.

## Notes for the record

- The first Luna judge run stopped after 18 of 24 because one reply arrived malformed. The script was run again
  and judged only the 6 missing answers; nothing was asked twice. `judge/00_START_HERE.md` was written by that
  script and lists the prompts still to judge, which is none.
- This shows how the pinned API configurations answer today, without tools. It cannot establish which model the
  Codex interface used in September 2026.

## Files

| Path | What it is |
|---|---|
| `PREREGISTRATION.md` | The registered plan, byte-identical to the file attached on OSF |
| `*/run.json` | Run settings, frozen-file hashes and the hash of `benchmark.py` used |
| `*/records/` | One record per answer: model requested and answered, provider, generation ID, tokens, cost, times |
| `*/replies/` | Each reply exactly as received |
| `*/checks.csv` | The frozen checks' result per answer, including quotation membership |
| `*/judge/` | AI-judge prompts, raw and parsed outputs, run records, setup and ingestion log. `judge_to_answer.json` maps judge IDs (N001 to N024) to answers; these answers are not masked |
