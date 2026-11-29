#!/usr/bin/env python3
"""Recompute the primary outcomes (Table 3 of the working paper, Table II of the EDUNINE version) from the published per-answer scores.

Reads results/per-answer/per_answer_scores.csv and per_criterion_judgments.csv, rebuilds every count in
results/aggregate/primary_outcomes.csv that depends on scores and check decisions, and exits non-zero on any
difference. Standard library only; run from the repository root:

    python3 -B code/supplement/check_per_answer_scores.py
"""
import collections
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ANSWERS = ROOT / "results/per-answer/per_answer_scores.csv"
CRITERIA = ROOT / "results/per-answer/per_criterion_judgments.csv"
OUTCOMES = ROOT / "results/aggregate/primary_outcomes.csv"
RELEASED = {"release", "release_with_warning"}


def main():
    answers = list(csv.DictReader(ANSWERS.open()))
    criteria = list(csv.DictReader(CRITERIA.open()))
    problems = []
    if len(answers) != 96 or len({a["run_id"] for a in answers}) != 96:
        problems.append(f"expected 96 distinct answers, found {len(answers)}")
    per_answer = collections.Counter(c["run_id"] for c in criteria)
    correct = collections.Counter(c["run_id"] for c in criteria if c["judgment"] == "Correct")
    for a in answers:
        if per_answer[a["run_id"]] != int(a["criteria_total"]) or correct[a["run_id"]] != int(a["criteria_correct"]):
            problems.append(f"{a['run_id']}: criterion rows do not match the answer row")
        if (a["severity"] in ("Major", "Critical")) != (a["serious"] == "True"):
            problems.append(f"{a['run_id']}: serious flag does not match severity")
    for row in csv.DictReader(OUTCOMES.open()):
        group = [a for a in answers if a["configuration"] == row["model"]]
        controlled = row["pathway"] == "controlled"
        released = [a for a in group if not controlled or a["checks_decision"] in RELEASED]
        decisions = collections.Counter(a["checks_decision"] for a in group) if controlled else {"release": len(group)}
        got = {
            "scored": len(group),
            "acceptable": sum(a["acceptable"] == "True" for a in group),
            "serious_released": sum(a["serious"] == "True" for a in released),
            "useful_release": sum(a["acceptable"] == "True" for a in released),
            "acceptable_withheld": sum(a["acceptable"] == "True" and a not in released for a in group),
            "serious_withheld": sum(a["serious"] == "True" and a not in released for a in group),
            "decisions_release": decisions.get("release", 0),
            "decisions_release_with_warning": decisions.get("release_with_warning", 0),
            "decisions_route": decisions.get("route", 0),
            "decisions_block": decisions.get("block", 0),
        }
        for key, value in got.items():
            if int(row[key]) != value:
                problems.append(f"{row['model']} {row['pathway']} {key}: table {row[key]}, recomputed {value}")
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print(f"Per-answer scores: 96 answers, {len(criteria)} criterion judgments; "
          "all four rows of primary_outcomes.csv reproduced")


if __name__ == "__main__":
    main()
