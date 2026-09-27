"""Prepare AI-judge prompts for a benchmark run (code/rerun/benchmark.py), in the study's own judge format.

The prompts are the primary-study judge prompts for each case (extensions/ai-judge-primary/prompts, the same
instructions, key and schema) with the judge ID and the answer replaced, the method proved byte for byte in
code/supplement/prepare_claude_judge_remaining.py. Nothing is sent; run the judge with code/supplement/ai_judge.py.

  python3 -B code/rerun/judge_package.py --run ~/runs/<label> --out ~/runs/<label>/judge
  python3 -B code/supplement/ai_judge.py --package ~/runs/<label>/judge --first 48 --reasoning high --max-tokens 16000
  python3 -B ~/runs/<label>/judge/code/process_outputs.py --write

Replies that do not parse as one JSON object are not judged; they are listed in the package's 00_START_HERE.md.
"""
import argparse
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code/frozen_2026-09-15"))
sys.path.insert(0, str(ROOT / "code/supplement"))
import experiment as frozen  # noqa: E402
from prepare_claude_judge_remaining import build  # noqa: E402

JUDGE = ROOT / "extensions/ai-judge-primary"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    run_dir, out = Path(a.run).expanduser(), Path(a.out).expanduser()
    if out.exists():
        raise SystemExit(f"{out} exists; never overwritten.")
    run = json.loads((run_dir / "run.json").read_text())
    manifest_p = json.loads((JUDGE / "protocol/COLLECTION_MANIFEST.json").read_text())
    template_for = {}
    for row in manifest_p:
        template_for.setdefault(row["case_id"], row["judge_id"])
    for sub in ("protocol", "prompts", "raw_outputs", "run_records", "parsed_outputs", "code", "qa"):
        (out / sub).mkdir(parents=True)
    shutil.copy(JUDGE / "protocol/JUDGE_INSTRUCTIONS.txt", out / "protocol/JUDGE_INSTRUCTIONS.txt")
    shutil.copy(ROOT / "code/extensions/ai_judge/process_outputs.py", out / "code/process_outputs.py")
    setup = json.loads((ROOT / "extensions/ai-judge-claude/protocol/JUDGE_SETUP.json").read_text())
    setup.update({"status": "PREPARED_NOT_RUN", "prepared_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
                  "design": f"study judge applied to benchmark run {run['label']} ({run['model_id']})", "paid_calls_executed": 0,
                  "collection_started_at": None})
    (out / "protocol/JUDGE_SETUP.json").write_text(json.dumps(setup, indent=2) + "\n")
    manifest, index, skipped, key = [], [], [], []
    for o in run["order"]:
        reply = run_dir / "replies" / f"{o['answer_id']}.txt"
        if not reply.exists():
            skipped.append(f"{o['answer_id']}: no reply"); continue
        obj, err = frozen.parse(reply.read_text())
        if not isinstance(obj, dict):
            skipped.append(f"{o['answer_id']}: not one JSON object ({err})"); continue
        j = f"N{len(manifest) + 1:03d}"
        t_id = template_for[o["case_id"]]
        prompt = build((JUDGE / f"prompts/{t_id}_full_prompt.txt").read_text(), t_id, j, obj)
        (out / f"prompts/{j}_full_prompt.txt").write_text(prompt)
        h = hashlib.sha256(prompt.encode()).hexdigest()
        crit = next(x["criteria_ids"] for x in manifest_p if x["case_id"] == o["case_id"])
        manifest.append({"judge_id": j, "case_id": o["case_id"], "block": run["label"], "criteria_ids": crit, "prompt_sha256": h,
                         "prompt_path": f"prompts/{j}_full_prompt.txt", "raw_path": f"raw_outputs/{j}_raw.txt",
                         "parsed_path": f"parsed_outputs/{j}.json", "run_record_path": f"run_records/{j}.json"})
        (out / f"run_records/{j}.json").write_text(json.dumps({"judge_id": j, "case_id": o["case_id"], "record_status": "PREPARED",
                                                               "attempt": 1, "prompt_sha256": h}, indent=2) + "\n")
        (out / f"raw_outputs/{j}_raw.txt").write_text("")
        (out / f"parsed_outputs/{j}.json").write_text(json.dumps({"judge_id": j, "case_id": o["case_id"],
                                                                  "record_status": "PENDING_COLLECTION"}, indent=2) + "\n")
        key.append({"judge_id": j, "answer_id": o["answer_id"]})
        index.append(f"| {len(manifest)} | {j} | {o['case_id']} | [prompt](prompts/{j}_full_prompt.txt) | [raw](raw_outputs/{j}_raw.txt) |")
    (out / "protocol/COLLECTION_MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (out / "judge_to_answer.json").write_text(json.dumps(key, indent=2) + "\n")
    (out / "01_COLLECTION_INDEX.md").write_text(f"# AI-judge collection index: {run['label']}\n\n| # | Judge ID | Case | Prompt | Save reply |\n"
                                                "|---|---|---|---|---|\n" + "\n".join(index) + "\n")
    (out / "00_START_HERE.md").write_text(
        f"# AI judge for run {run['label']}\n\n{len(manifest)} prompts prepared; not judged:\n\n"
        + ("\n".join(f"- {s}" for s in skipped) or "- none") + "\n\n"
        f"    python3 -B code/supplement/ai_judge.py --package \"<this folder>\" --first {len(manifest)} --reasoning high --max-tokens 16000 --workers 4\n"
        "    python3 -B \"<this folder>/code/process_outputs.py\" --write\n")
    print(f"prepared {len(manifest)} judge prompts in {out}; {len(skipped)} replies not judged")


if __name__ == "__main__":
    main()
