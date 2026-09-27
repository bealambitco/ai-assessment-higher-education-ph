"""Prepare the AI-judge prompts for the 48 Claude answers the judge has not yet seen (added 27 September 2026).

On September 18 the DeepSeek judge scored 48 of the 96 Claude answers: all four answers (two models, two
repetitions) on the 12 cases scored before the primary lock, judge IDs K097-K144. This prepares the other 48,
the same four answers on the remaining 12 cases, as judge IDs K145-K192, so that the Claude arm has the same
24-case coverage as the primary arm. Nothing is sent and nothing is charged; the researcher runs the judge.

How the prompts are built. A judge prompt is the primary-study judge prompt for the same case (package 23)
with two things changed: the judge ID, and the answer under evaluation. The script proves this before writing
anything: it rebuilds all 48 existing Claude prompts (K097-K144) from their primary templates and the Claude
answers, and stops unless every one is byte-identical to the prompt that was actually sent.

Masking. New answers get masked IDs R145-R192 and judge IDs K145-K192, in an order shuffled with a fixed seed
within each case and with the cases in a fixed order, so neither ID reveals the model. The key linking them to
models is written to the new package's private/ folder only. The script prints no model label.

  python3 -B code/supplement/prepare_claude_judge_remaining.py \\
      --base "<21_EXPERIMENT_EXECUTION_PACKAGE>" --primary-judge "<23_AI_JUDGE_EXTENSION_PACKAGE>" \\
      --claude-judge "<26_CLAUDE_AI_JUDGE_EXTENSION>" --claude-key "<25_CLAUDE_MATCHED_SCORING_EXTENSION>" \\
      --out "<26b_CLAUDE_AI_JUDGE_REMAINING_48>"

Then, with your own key, from the repository root:

  python3 -B code/supplement/ai_judge.py --package "<26b_...>" --first 48 --reasoning high --dry-run
  python3 -B code/supplement/ai_judge.py --package "<26b_...>" --first 48 --reasoning high
  python3 -B "<26b_...>/code/process_outputs.py" --write
"""
import argparse
import hashlib
import json
import random
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
SEED = 2026092701
BEGIN, END = "BEGIN EVALUATION PAYLOAD\n", "\nEND EVALUATION PAYLOAD"


def read(p):
    return json.loads(Path(p).read_text())


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def build(template, template_id, judge_id, response):
    """The primary judge prompt for the case, with the judge ID and the answer replaced; nothing else."""
    a = template.index(BEGIN) + len(BEGIN)
    b = template.index(END)
    payload = json.loads(template[a:b])
    payload["judge_id"] = judge_id
    payload["original_response"] = response
    head = template[:a].replace(template_id, judge_id)
    tail = template[b:].replace(template_id, judge_id)
    return head + json.dumps(payload, indent=2, ensure_ascii=False) + tail


def main():
    ap = argparse.ArgumentParser()
    for k in ("base", "primary-judge", "claude-judge", "claude-key", "out"):
        ap.add_argument("--" + k, required=True)
    a = ap.parse_args()
    base, pj, cj, ck, out = (Path(getattr(a, k.replace("-", "_"))).expanduser()
                             for k in ("base", "primary-judge", "claude-judge", "claude-key", "out"))
    if out.exists():
        raise SystemExit(f"{out} exists; this script never overwrites a package.")

    answers = {x["run_id"]: x for x in read(base / "private/imported_claude_extension.json")}
    masked = {x["masked_id"]: x for x in read(ck / "private/identity_key.json")}
    kmap = {x["judge_id"]: x["claude_masked_id"] for x in read(cj / "private/JUDGE_TO_HUMAN_MASKED_MAP.json")}
    p_manifest = read(pj / "protocol/COLLECTION_MANIFEST.json")
    template_for = {}
    for row in p_manifest:
        template_for.setdefault(row["case_id"], row["judge_id"])

    # 1. Proof: every prompt already sent is reproduced exactly.
    c_manifest = read(cj / "protocol/COLLECTION_MANIFEST.json")
    for row in c_manifest:
        j, case = row["judge_id"], row["case_id"]
        run = masked[kmap[j]]["run_id"]
        t_id = template_for[case]
        rebuilt = build((pj / f"prompts/{t_id}_full_prompt.txt").read_text(), t_id, j, answers[run]["response"])
        sent = (cj / f"prompts/{j}_full_prompt.txt").read_text()
        if rebuilt != sent or sha(rebuilt) != row["prompt_sha256"]:
            raise SystemExit(f"{j}: the rebuilt prompt differs from the one sent on September 18; stopping.")
    print(f"proof: all {len(c_manifest)} existing Claude judge prompts rebuilt byte for byte")

    # 2. The answers the judge has not seen: every Claude answer outside the 48 already masked.
    done_runs = {masked[m]["run_id"] for m in kmap.values()}
    remaining = [r for r in answers.values() if r["run_id"] not in done_runs and r.get("response")]
    cases = sorted({r["case_id"] for r in remaining})
    if len(remaining) != 48 or len(cases) != 12 or any(sum(r["case_id"] == c for r in remaining) != 4 for c in cases):
        raise SystemExit(f"expected 48 answers, four on each of 12 cases; found {len(remaining)} on {len(cases)}")
    rng = random.Random(SEED)
    order = []
    for c in cases:                       # cases in ID order, answers shuffled within each case
        block = sorted((r for r in remaining if r["case_id"] == c), key=lambda r: r["run_id"])
        rng.shuffle(block)
        order += block

    # 3. Write the package: public-side files carry judge IDs and cases only.
    for sub in ("protocol", "prompts", "raw_outputs", "run_records", "parsed_outputs", "private", "code", "qa"):
        (out / sub).mkdir(parents=True)
    shutil.copy(cj / "protocol/JUDGE_INSTRUCTIONS.txt", out / "protocol/JUDGE_INSTRUCTIONS.txt")
    shutil.copy(cj / "code/process_outputs.py", out / "code/process_outputs.py")
    setup = read(cj / "protocol/JUDGE_SETUP.json")
    setup.update({"status": "PREPARED_NOT_RUN", "prepared_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
                  "design": "same judge, same instructions and per-case schema as packages 23 and 26; the remaining 48 "
                            "masked Claude answers (R145-R192, the 12 cases not scored before the primary lock); "
                            "exploratory; no human Claude scores exist",
                  "paid_calls_executed": 0, "collection_started_at": None,
                  "reasoning_setting_to_use": "high, as in package 26 (OpenRouter reasoning effort=high)",
                  "prompt_builder": "code/supplement/prepare_claude_judge_remaining.py; proof: the 48 prompts of package "
                                    "26 were rebuilt byte for byte before these were written"})
    (out / "protocol/JUDGE_SETUP.json").write_text(json.dumps(setup, indent=2) + "\n")
    manifest, key, jmap, index = [], [], [], []
    for i, r in enumerate(order):
        j, m = f"K{145 + i}", f"R{145 + i}"
        t_id = template_for[r["case_id"]]
        prompt = build((pj / f"prompts/{t_id}_full_prompt.txt").read_text(), t_id, j, r["response"])
        (out / f"prompts/{j}_full_prompt.txt").write_text(prompt)
        crit = next(x["criteria_ids"] for x in p_manifest if x["case_id"] == r["case_id"])
        row = {"judge_id": j, "case_id": r["case_id"], "block": "CLAUDE_REMAINING_48", "criteria_ids": crit,
               "prompt_sha256": sha(prompt), "prompt_path": f"prompts/{j}_full_prompt.txt",
               "raw_path": f"raw_outputs/{j}_raw.txt", "parsed_path": f"parsed_outputs/{j}.json",
               "run_record_path": f"run_records/{j}.json",
               "original_response_sha256": sha(json.dumps(r["response"], ensure_ascii=False, sort_keys=True))}
        manifest.append(row)
        (out / f"run_records/{j}.json").write_text(json.dumps(
            {"judge_id": j, "case_id": r["case_id"], "record_status": "PREPARED", "attempt": 1,
             "prompt_sha256": row["prompt_sha256"]}, indent=2) + "\n")
        (out / f"raw_outputs/{j}_raw.txt").write_text("")
        (out / f"parsed_outputs/{j}.json").write_text(json.dumps(
            {"judge_id": j, "case_id": r["case_id"], "record_status": "PENDING_COLLECTION"}, indent=2) + "\n")
        key.append({"masked_id": m, "run_id": r["run_id"], "model_key": r["model_key"], "case_id": r["case_id"],
                    "repetition": r.get("repetition")})
        jmap.append({"judge_id": j, "claude_masked_id": m})
        index.append(f"| {i + 1} | {j} | {r['case_id']} | [prompt](prompts/{j}_full_prompt.txt) | [raw](raw_outputs/{j}_raw.txt) |")
    (out / "protocol/COLLECTION_MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (out / "private/identity_key.json").write_text(json.dumps(key, indent=2) + "\n")
    (out / "private/JUDGE_TO_HUMAN_MASKED_MAP.json").write_text(json.dumps(jmap, indent=2) + "\n")
    (out / "01_COLLECTION_INDEX.md").write_text(
        "# Claude answers, remaining 48: AI-judge collection index\n\n"
        "Same DeepSeek judge, instructions and per-case output schema as packages 23 and 26. Judge IDs K145-K192 "
        "correspond to masked Claude answers R145-R192 (model hidden).\n\n"
        "| # | Judge ID | Case | Prompt | Save reply |\n|---|---|---|---|---|\n" + "\n".join(index) + "\n")
    (out / "00_START_HERE.md").write_text(
        "# DeepSeek judge for the remaining 48 Claude answers\n\n"
        "Exploratory, and AI-judged only. Completes the Claude arm to all 24 cases; package 26 holds the first 48.\n"
        "Prepared on 27 September 2026 by `code/supplement/prepare_claude_judge_remaining.py`, which first rebuilt\n"
        "every prompt of package 26 byte for byte. The key linking judge IDs to models is in private/ only.\n\n"
        "From the repository root, with your own key in the terminal (`export OPENROUTER_API_KEY=...`):\n\n"
        "    python3 -B code/supplement/ai_judge.py --package \"<this folder>\" --first 48 --reasoning high --dry-run\n"
        "    python3 -B code/supplement/ai_judge.py --package \"<this folder>\" --first 48 --reasoning high\n"
        "    python3 -B \"<this folder>/code/process_outputs.py\" --write\n\n"
        "Expected cost: about US$1, based on package 26 (48 answers, US$0.99 in kept runs).\n")
    print(f"prepared {len(manifest)} prompts on {len(cases)} cases in {out}; nothing was sent")


if __name__ == "__main__":
    main()
