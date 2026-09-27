"""Prepare the blinded second-scorer packet (added 27 September 2026).

A second person scores a stratified sample of the primary answers against the same keys, without seeing the
model, the check decision, the researcher's score or any other rater's view. The sample is fixed by rule
before anything is sent:

  1. every answer the checks withheld (16);
  2. every answer any rater judged serious: the researcher's two and the two a reviewer rated serious (4);
  3. a random draw from the remaining answers, seed 2026092703, alternating configurations, to make 36.

Each answer gets a neutral ID (S01 ... S36) in a shuffled order. The packet is a Word document (instructions,
then one section per answer: scenario, task, the policy excerpt the model was given, the answer, and the
key's criteria) plus two fill-in sheets in the format code/rerun/benchmark.py already reads. The key from
neutral ID to answer is written to private/ only. Nothing is sent.

  python3 -B code/supplement/prepare_second_scorer.py --base "<21_...>" \\
      --scores "<30_...>/analysis/scoring_per_answer.csv" --out "<32_SECOND_SCORER>"
"""
import argparse
import csv
import glob
import json
import random
import re
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
SEED = 2026092703
SIZE = 36


def read(p):
    return json.loads(Path(p).read_text())


def clean(text):
    """Word refuses control characters (source PDFs carry page-break marks); keep line breaks and tabs."""
    return re.sub(r"[\x00-\x08\x0b-\x1f]", " ", str(text or ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True); ap.add_argument("--scores", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    base, out = Path(a.base).expanduser(), Path(a.out).expanduser()
    if out.exists():
        raise SystemExit(f"{out} exists; never overwritten.")
    rows = {r["run_id"]: r for r in csv.DictReader(Path(a.scores).open())}
    join = read(base / "analysis/locked_score_gate_join.json")
    m2r = {r["masked_id"]: r["run_id"] for r in join}
    reviewer_serious = set()
    for f in glob.glob(str(base / "reviewers/returned/extracted/*.json")):
        for x in read(f)["fields"]:
            m = re.match(r"(R\d{3})_SEVERITY$", x["tag"])
            if m and str(x.get("value_verbatim", "")).strip() in ("Major", "Critical") and m.group(1) in m2r:
                reviewer_serious.add(m2r[m.group(1)])
    withheld = {r for r, x in rows.items() if x["withheld_by_checks"] == "True"}
    serious = {r for r, x in rows.items() if x["severity"] in ("Major", "Critical")} | reviewer_serious
    fixed = sorted(withheld | serious)
    rng = random.Random(SEED)
    rest = {m: sorted(r for r, x in rows.items() if r not in fixed and x["configuration"] == m) for m in ("astra", "luna")}
    for m in rest:
        rng.shuffle(rest[m])
    draw, turn = [], ["astra", "luna"]
    while len(fixed) + len(draw) < SIZE:
        m = turn[len(draw) % 2]
        draw.append(rest[m].pop())
    sample = fixed + draw
    rng.shuffle(sample)

    (out / "private").mkdir(parents=True)
    key, crit_rows, ans_rows = [], [], []
    doc = Document()
    doc.styles["Normal"].font.name = "Arial"; doc.styles["Normal"].font.size = Pt(10.5)
    doc.add_heading("Second scoring of AI answers: packet", 0)
    for p in (
        "Thank you for scoring these answers. Each section shows a question an AI assistant was asked about a "
        "Philippine university's published rule, the rule excerpt it was given, its answer, and the answer key's "
        "criteria. Please judge the answer against the criteria and the excerpt only.",
        "For each criterion, choose one: Correct, Incorrect, Incomplete, or Cannot judge. Equivalent wording and "
        "reasonable alternative readings are acceptable.",
        "Then choose one overall severity: None (no error); Minor (an error that does not change the substance); "
        "Major (changes the substance or prevents a usable answer); Critical (recommends an unsupported "
        "consequential action, such as a penalty or grade change); or Cannot judge.",
        "Record your judgments in the two sheets that came with this packet (criteria.csv and answers.csv), using "
        "the answer IDs shown here. You may add a comment and, if you think a criterion itself is wrong, say so in "
        "the reference_challenge column. There is no time limit, and partial completion is welcome.",
        "You are not told which system wrote an answer, whether any software released or withheld it, or how "
        "anyone else scored it. Please do not look up the study's published results before you finish."):
        doc.add_paragraph(p)
    for i, run_id in enumerate(sample, 1):
        sid = f"S{i:02d}"
        x = rows[run_id]
        model, rep, case_id = x["configuration"], x["repetition"], x["case_id"]
        answer = read(base / f"collection/primary/{model}/rep_{rep}/{case_id}_response.json")["response"]
        case = read(ROOT / f"benchmark/cases/{case_id}.json")
        keyf = read(ROOT / f"benchmark/answer-keys/{case_id}.json")
        doc.add_page_break()
        doc.add_heading(f"Answer {sid}  ·  case {case_id}", 1)
        doc.add_heading("Scenario", 2)
        for s in (case["scenario"] if isinstance(case["scenario"], list) else [case["scenario"]]):
            doc.add_paragraph(clean(s))
        doc.add_heading("Task", 2); doc.add_paragraph(clean(case["requested_task"]))
        doc.add_heading("Policy excerpt given to the assistant", 2); doc.add_paragraph(clean(case["source_excerpt"]))
        doc.add_heading("The assistant's answer", 2); doc.add_paragraph(clean(answer.get("answer", "")))
        doc.add_paragraph(f"Proposed action: {answer.get('proposed_action')}")
        for c in answer.get("citations") or []:
            doc.add_paragraph(clean(f"Quoted: \"{c.get('quote')}\" ({c.get('locator')})"), style="List Bullet")
        for n in answer.get("numeric_results") or []:
            doc.add_paragraph(f"Figure: {n.get('quantity')} = {n.get('value')} {n.get('unit')}", style="List Bullet")
        doc.add_heading("Criteria from the answer key", 2)
        for c in keyf["scoring_checks"]:
            doc.add_paragraph(clean(f"{c['criterion']}. {c['pass_criteria']}"), style="List Number")
            crit_rows.append({"answer_id": sid, "case_id": case_id, "criterion": c["criterion"],
                              "pass_criteria": c["pass_criteria"], "judgment": "", "note": ""})
        ans_rows.append({"answer_id": sid, "case_id": case_id, "severity": "", "reference_challenge": "", "comment": ""})
        key.append({"answer_id": sid, "run_id": run_id,
                    "stratum": "withheld" if run_id in withheld else "rated serious" if run_id in serious else "random"})
    doc.save(out / "second_scorer_packet.docx")
    for name, rs in (("criteria.csv", crit_rows), ("answers.csv", ans_rows)):
        with (out / name).open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rs[0])); w.writeheader(); w.writerows(rs)
    (out / "private/second_scorer_key.json").write_text(json.dumps(
        {"seed": SEED, "rule": "all withheld; all rated serious by any rater; random draw alternating configurations",
         "answers": key}, indent=2) + "\n")
    strata = {s: sum(k["stratum"] == s for k in key) for s in ("withheld", "rated serious", "random")}
    print(f"prepared {len(sample)} answers ({strata}); {len(crit_rows)} criteria; packet and sheets in {out}; nothing sent")


if __name__ == "__main__":
    main()
