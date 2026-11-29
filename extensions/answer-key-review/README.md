# Answer-key review

**Status, 29 November 2026: done, with one of two reviewers.** In the November 2026 revision the packets were split into four parts per reviewer and sent to two reviewers. Key reviewer 1, a higher-education expert, returned all four parts and judged all 90 criteria correct and all 90 locators supporting (one criterion, left blank in the file, was confirmed by email). Key reviewer 2 did not return by the stop date. Results: [`../../results/aggregate/answer_key_review_summary.csv`](../../results/aggregate/answer_key_review_summary.csv); details under [Status](#status) below. No key was changed.

*Earlier status, kept for the record:* **21 September 2026: prepared and held.** The packets, instructions and intake are ready, and the
four-packet split covers all 24 cases, but they have not been sent. Independent reviewer effort in this round
goes to scoring model answers instead. Until these are sent and returned, the study continues to state, as it
does now, that the answer keys were drafted with AI assistance and settled by one person, with no independent
expert validation.

Extension ("v2") work, prepared September 20, 2026, and sent and returned in November 2026 (see [Status](#status)).

## Why this exists

The 24 cases in [`benchmark/cases/`](../../benchmark/cases/) each have an answer key in
[`benchmark/answer-keys/`](../../benchmark/answer-keys/): a reference answer and a numbered list of
scoring criteria, each with a locator pointing into the quoted rule. The 24 keys carry 90 criteria.

The keys were drafted with AI assistance, revised by the researcher against the sources, and challenged by a
supplementary AI audit. One person settled every disagreement. Independent expert review of the keys was
planned and did not happen before the freeze
([`docs/method.md`](../../docs/method.md), [`docs/deviations.md`](../../docs/deviations.md) D12, D25).
Every correctness number in the primary study rests on those keys. This is the study's largest stated limitation.

This folder prepares the review that was missed. Two independent Philippine higher-education experts read
the keys and say, criterion by criterion, whether each one states the quoted rule correctly and whether its
locator points at text that supports it.

## What this can and cannot establish

It can establish:

- Whether each criterion is a correct reading of the rule that was quoted to the model.
- Whether each locator points at text that supports its criterion.
- Whether a registrar or faculty member would accept each reference answer under the quoted rule.
- Where two independent readers disagree about a key, and on what.

It cannot establish:

- That any AI answer was scored correctly. Reviewers never see a model answer, a model name or a score.
  A validated key does not validate a scoring decision made against it.
- That the keys are right about the current rule. Reviewers judge the key against the excerpt the study
  supplied. A rule that has since changed is recorded as a concern, not as a key error.
- That the keys are representative of Philippine higher education. Two reviewers are two readings.
- Inter-rater reliability in any strong sense. Two returns support a description of agreement and a list of
  disputed criteria. They do not support a reliability claim across the benchmark.

Reviewers are chosen for their background, not sampled. This is purposive allocation, the same limit that
applies to the primary-study response reviewers.

## Generating packets

Python 3.12, plus `python-docx` from [`code/requirements.txt`](../../code/requirements.txt). No network
calls. Run from the repository root.

```bash
# named cases
python3 -B code/extensions/review/key_review_packets.py \
    --cases W1-01,W2-03,W3-01 --out ../key-review-out --packet-label A,B

# a reproducible sample, drawn with a fixed seed and printed in the run summary
python3 -B code/extensions/review/key_review_packets.py \
    --sample 6 --out ../key-review-out --packet-label A,B

# every case
python3 -B code/extensions/review/key_review_packets.py \
    --all --out ../key-review-out --packet-label A,B
```

One `.docx` is written per label, so `--packet-label A,B` gives two reviewers the same cases independently.
Each packet opens with a cover and a short guide, then gives each case two pages-worth of sections: a
reading section and a review form.

The reading section holds the case id and workflow group, the scenario, the task, the supplied policy
excerpt reproduced verbatim in a shaded inset, the full answer key, and the source document's title, link
and SHA-256 from [`literature/institutional-sources.csv`](../../literature/institutional-sources.csv)
together with the frozen case-file hash from
[`benchmark/protocol/source_trace.json`](../../benchmark/protocol/source_trace.json). The review form
that follows carries the numbered criteria with their locators and the yellow answer fields.

The packets contain no model answers, no model names, no scores and no reviewer names. The reviewer types
their own name on the cover.

### Packet design

The packets use the same document design as the primary-study reviewer packets that were sent to the independent
scorers, so a reviewer who has seen one of those recognises this one. Concretely:

- A4, 0.68 in side margins, Arial 11 pt body on a dark ink colour, headings at 23 / 16 / 12 / 10.5 pt.
- A white-on-blue running band at the top of every page. The cover band names the study and the packet; each
  case's band names the packet, the case position and the case id.
- Pale blue section labels ("Read the scenario", "Your judgments") instead of unshaded sub-headings.
- Policy excerpts and the reference answer set in Georgia 10 pt in a shaded inset; the excerpt inset also
  carries a left rule. Grading tables inside an excerpt are rendered as real tables, without changing the
  stored wording.
- Centred tables with a repeating blue header row, banded rows and hairline borders.
- Each case is its own Word section with its own running header, and each case heading carries a `case_N`
  bookmark that the "Jump to a case" links on the cover point to.
- Answers are yellow Word content controls sitting inline after a bold question, one per line. The cover
  collects the reviewer's name, role, institution, date, approximate minutes, free notes and acknowledgement
  consent. Dropdowns hold the listed options; comment boxes are multi-line text.

If the dropdowns do not work in a reviewer's copy of Word, the packet tells them to type the option beside
the field, and intake reads what they typed.

Output is deterministic. The same cases and labels produce byte-identical files, and the run prints the
SHA-256 of each one. Record those hashes before sending, so a returned file can be compared with what was
issued. Two stored excerpts (W3-02, W3-05) hold a page-break character from the original document; it is
rendered as a line break and the packet says so on the page.

**Generated `.docx` files are not kept in this repository.** Write them outside the repo tree, or to a
`private/` folder, and publish only the hashes and the aggregate results.

## Returning and intake

Reviewers save their own copy, fill the yellow fields in Word and send the file back. Put the returned files
in one directory, then:

```bash
python3 -B code/extensions/review/key_review_intake.py \
    --packets ../key-review-returned --out ../key-review-returned/intake
```

That writes two files and prints a summary:

| File | Contents |
|---|---|
| `key_review_responses.csv` | One row per judgment: packet, case, criterion, judgment, locator judgment, comment. Overall acceptance and rule-version concerns are rows with `criterion` set to `overall` and `rule_version_concern`. |
| `key_review_disagreements.csv` | One row per point where returns differ, where a criterion was challenged, or where a locator was doubted. |

The intake script reads the answer fields with `python-docx`, keyed on each field's tag
(`<case>_C<n>_JUDGMENT`, `_LOCATOR`, `_COMMENT`, and `<case>_ACCEPT`, `_ACCEPT_WHY`, `_RULE_VERSION`) rather
than on the wording printed beside them, so the packet layout can change without breaking intake. If a
reviewer's Word could not drive a dropdown and they typed the option beside the field instead, the typed
text in the same paragraph is read. Cover fields are recognised and deliberately skipped.

It does not adjudicate, correct or fill anything. A blank field stays blank and is counted as not answered.
A missing file, an unreadable file, a packet with no answer fields, an unexpected field tag, and an answer
typed in wording that is not on the list are each reported as a named problem and do not stop the run. An
answer that is not one of the listed options is kept verbatim in the CSV and flagged.

Each packet is identified by its file name. The reviewer's typed name is **not** copied into the CSV.

## How disagreements will be handled and reported

1. Every challenged criterion is recorded. A criterion marked anything other than "Correct", a locator
   marked anything other than "Yes", an overall answer other than "Yes", and every free-text comment go into
   the CSV and into the report, whether or not the key changes.
2. The two returns are preserved as returned, before any discussion between reviewers or with the
   researcher. The original files are kept; the CSV is derived from them.
3. Disagreement between the two reviewers is reported as a count and a list, not resolved by the researcher
   picking a side. Where they disagree, both readings are stated.
4. **No silent edits.** A key is changed only by an explicit dated note in
   [`docs/deviations.md`](../../docs/deviations.md) that names the case, the criterion, the reviewer
   concern, the change and the reason. A key changed after the fact is a new version with its own hash; the
   frozen primary-study files are not edited, so the freeze record stays verifiable.
5. Any change to a key that would move a primary-study score is reported as a sensitivity, separately from the
   locked primary-study results. Round-1 scores are not rewritten in place.
6. Reviewers who consent are named in the acknowledgements. Consent is recorded on the packet cover. No name
   and no identifiable comment is published without it.

## Files

| Path | What it is |
|---|---|
| [`REVIEWER_INSTRUCTIONS.md`](REVIEWER_INSTRUCTIONS.md) | The text sent to reviewers |
| [`../../code/extensions/review/key_review_packets.py`](../../code/extensions/review/key_review_packets.py) | Builds the packets |
| [`../../code/extensions/review/key_review_intake.py`](../../code/extensions/review/key_review_intake.py) | Reads the returns, writes the CSVs |

## Status

**29 November 2026.** Recorded under the reporting rules of 5 November 2026
([`../../docs/revision-2026-11/`](../../docs/revision-2026-11/)); deviations D2-19 to D2-22 in
[`../../docs/extension-deviations.md`](../../docs/extension-deviations.md).

- **Packets.** Built on 12 November 2026 with `key_review_packets.py --cases ... --packet-label ...`, using the
  four sets in [PACKETS.md](PACKETS.md) (6 cases each, 2 per workflow group). Each reviewer received four parts
  covering all 24 cases and 90 criteria once: Reviewer 1 in the order A, B, C, D and Reviewer 2 in the order
  D, C, B, A, so that a reviewer who stopped early would leave different cases unread.
- **Coverage.** Key reviewer 1 returned all four parts. Key reviewer 2 returned nothing by the stop date of
  27 November 2026. With one return, there is no reviewer-to-reviewer agreement to report.
- **Result.** All 90 criteria judged Correct and all 90 locators judged supporting. In the returned files, one
  criterion (W1-08, criterion 3) was left blank; the author asked by email and the reviewer replied Correct and
  Yes on 29 November 2026. The returned file was not edited. Overall, 21 reference answers were judged acceptable,
  1 "Yes with changes" (W1-06; the comment explains why the answer is sound and proposes no specific change) and
  2 left blank (W3-03, W3-07). Ten comments suggest clearer wording or checking current rules; none marks a
  criterion wrong. Counts: [`answer_key_review_summary.csv`](../../results/aggregate/answer_key_review_summary.csv).
- **Keys.** Unchanged. The frozen keys and all scores stand as locked.
- **Consent.** The reviewer consented in writing to being named in the paper. In this repository the reviewers
  are identified only as Key reviewer 1 and Key reviewer 2, and the returned files are not published.
- **What it does not show.** One reviewer is one reading. The review validates the keys against the supplied
  excerpts, not any scoring decision made with them.

SHA-256 of the eight part files as built on 12 November 2026:

| Part | Reviewer 1 | Reviewer 2 |
|---|---|---|
| 1 of 4 | `f921e80f403397502141817d6945981a90b1fdcf70f5f57aed3c007abf9b1481` | `65d16de3ea375b1f38099a34c44ce2fc3aa38bb8e3ff8ec7fa3b90553132645d` |
| 2 of 4 | `2c7a1e10a36cb9c00a779241964fb0d070a88ca18a0ec676ba2200ae3acbe744` | `15903fe042560beba1c8a23812f8e40af01e4376e85304cea622d137dad4d02d` |
| 3 of 4 | `3635260a081ffdb3194ad0b4f9ddbf278d0b0b37ffc3df99183f7b550a4f4c4e` | `94ffb608f1b5f374217891293917b3aac451f7e19632738068ea017b638f3a32` |
| 4 of 4 | `215ffc33872fce71a779f6ff12f1fbd1afefa3e381afd5766f7858d66494c604` | `26442f338b17d9e037a205fa1dbbe1f639b72bdadb962b205d3d718ed969fb6b` |

*Earlier status (20 September 2026), kept for the record:* no packet had been generated for sending, no
reviewer had been approached, and no return existed.
