# The 96 primary answers

Published on 29 November 2026, after every blind review had ended (D2-26 in
[../../docs/extension-deviations.md](../../docs/extension-deviations.md)). These are the answers the study scored:
24 cases, answered twice by each of the two Codex configurations recorded as Astra and Luna, exactly as received.
The same texts were already published inside the AI-judge prompts in
[../../extensions/ai-judge-primary/](../../extensions/ai-judge-primary/), but only under judge aliases. Here they
are keyed by case, configuration and repetition, so anyone can re-run the frozen checks on them.

## Files

| Path | What it is |
|---|---|
| `astra/rep_1/`, `astra/rep_2/`, `luna/rep_1/`, `luna/rep_2/` | One folder per configuration and repetition |
| `<case>_raw.txt` | The reply exactly as received, unedited |
| `<case>_receipt.json` | The collection record, as the researcher confirmed it: interface (Codex), reasoning effort (medium), fresh chat, prompt unchanged, no tools or attachments used, no follow-up corrections or replacement answers. It also shows what was not recorded: exact times, tokens, cost, and whether tools and memory were disabled. Workspace access was not recorded, which is why the paper cannot exclude it |

Each raw file matches the SHA-256 recorded when the scores were locked, 96 of 96. The scores of these answers are in
[../per-answer/](../per-answer/), under the same case, configuration and repetition.

## Re-run the checks on them

From the repository root. This sends no request and costs nothing; the run folders go outside the repository.

```bash
python3 -B code/rerun/benchmark.py new --run ~/runs/astra-replay --label astra-replay --model-id "codex/astra (replay)" --interface manual
```
```bash
python3 -B code/rerun/benchmark.py import --run ~/runs/astra-replay --from results/primary-answers/astra
```
```bash
python3 -B code/rerun/benchmark.py check --run ~/runs/astra-replay
```

Then the same three commands with `luna` in place of `astra`. Expected: `block 2, release_with_warning 41, route 5`
for Astra and `block 3, release_with_warning 39, route 6` for Luna. Every decision matches `checks_decision` in
[../per-answer/per_answer_scores.csv](../per-answer/per_answer_scores.csv), and the quotations come to 419: 398 in
the excerpt, 21 elsewhere in the prompt and 0 nowhere. The answers were checked this way on 29 November 2026,
96 of 96 matching.

## What these do not include

- The masking key files themselves (masked ID to model, judge ID to masked ID). With the answers published by
  run, a reader can match judge aliases to runs by their text; the key files stay unpublished.
- Timing and repeat assignments.
- The parsed copies (`*_response.json`) kept in the local package; `benchmark.py check` parses the raw files itself.
