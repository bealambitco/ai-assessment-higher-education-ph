# Round-2 deviations

Every departure from [PROTOCOL.md](extension-protocol.md) or from a primary-study procedure, dated, with what was done and
what it costs the reader. Entries are appended, never edited.

## D2-01. Output token cap raised after the first collection run (20 September 2026)

**What happened.** The extension runner was written with a 4,000-token output cap. In the whole-document arm,
six of Gemini 3.1 Pro Preview's 24 replies stopped at the cap (`finish_reason: length`), and one of eight in
the rule-discovery arm did the same. A reply cut off mid-JSON cannot be parsed, so the parse step recorded
them as format failures.

**Why it matters.** Those are failures of my collection setting, not of the model's ability to return the
required format. Counting them as format failures would misstate a result the paper reports.

**What was done.** The runner gained `--redo-unusable`, which re-sends only runs whose saved reply is
missing, empty, truncated at the cap or unparseable, and the affected runs were re-sent with a 16,000-token
cap. The superseded reply is kept beside the new one as
`<run_id>_raw_superseded_<timestamp>.txt`, and both run records are retained, so the truncation is still
visible in the record rather than erased.

**How it is reported.** The results tables count the re-sent reply. The count of truncated first attempts is
reported alongside, and the paper states that the cap, not the model, produced them. No answer is replaced
because of what it said; only because it was cut off, empty or never arrived.

## D2-02. Kimi K3 replies with no visible content (20 September 2026)

**What happened.** In the whole-document arm, Kimi K3 returned replies with no visible content on several
cases, three attempts each, while still being billed. The billing export shows why: no call returned zero
completion tokens, and 14 of the 20 superseded Kimi calls spent their whole output allowance on reasoning
tokens, leaving nothing for the answer. It is exhaustion of the output allowance, not an empty response from
the provider. The primary study recorded the same behaviour on its longest document run (paper, Appendix H) and
described it as an empty reply; this entry is the better description.

**What was done.** The empty replies are recorded as such, with their cost, and the affected runs are
included in `--redo-unusable`. A case that stays empty after the redo is reported as no reply, never as a
failure of the checks and never as an answer.

**How it is reported.** Counts of empty replies, their cost, and the number of cases with no reply at all
are reported per configuration. Kimi's coverage is therefore stated as answers received over answers
scheduled, not as a rate over answers received.

## D2-03. Quotation check applied against the evidence actually supplied (20 September 2026)

**What happened.** The first parse of the whole-document and rule-discovery arms compared every quotation
with the short policy excerpt used in the primary comparison. In those arms the model is given an entire
document, so a passage quoted from elsewhere in that document was being counted as an unmatched quotation,
and answers were blocked for it.

**What was done.** The parser now applies the checks against the evidence the model was actually given: the
excerpt in the low-resource arm, the attached document or bundle in the other two. Both counts are kept per
run, so the effect of the change is visible. Re-parsing is free and used no new answers.

**How it is reported.** Quotation counts are reported against the evidence supplied and are not compared
across arms, because the retained document text and the transcribed excerpt differ in places.

## D2-04. One whole-document reply is cut off, not missing (20 September 2026)

Kimi K3's reply for one of the 24 whole-document cases (W1-01) arrived and was saved: 9,043 characters,
stopped at the raised 16,000-token cap, of which 13,912 tokens went to reasoning. A reply cut off mid-JSON
cannot be parsed, so it counts as a format failure, not as a missing answer.

An earlier version of the parse counted any unparseable reply as "not received", and the first write-up
repeated that as "no reply". Both are corrected: the tables now report replies received, replies cut off at
the cap, and replies parsed as three separate counts. Kimi K3's coverage is 24 replies of 24 scheduled, 1
cut off, 23 parsed.

The case can be re-sent with a larger output allowance; until it is, it is reported as a format failure with
its cause named.

## D2-05. The low-resource arm was run in two prompt conditions (21 September 2026)

**What happened.** The prompt written for the extension arms is about 77 percent similar to the one the
primary configurations received: the same case, excerpt and schema, but its own wording and an added
instruction to answer only from the evidence given. A format comparison with the primary configurations
would therefore have confounded the model with the wording.

**What was done.** The same 24 cases were sent again to the same three open-weight models with the study's
frozen prompt, byte for byte unchanged, at a cost of about two US cents. Nothing else differed, and no answer
from the first condition was discarded.

**How it is reported.** Both conditions are published side by side, with the counts for each. The difference
between them is reported as a result about prompt sensitivity, and no claim rests on one configuration's
count in one condition.

## D2-06. The four flagged timing items were clarified on the record (21 September 2026)

**What happened.** Four of the 24 timed items carried unexplained intervals and were left out of the main
timing figures: an unrecorded 53 minutes (T02), an unrecorded 12 minutes (T16), an unknown prior-exposure
answer (T04), and a pause whose start was never established (T24).

**What was done.** The researcher stated on the record what each interval was: away from the task for T02 and
T16, no prior exposure for T04, and, for T24, an interruption that began about a minute before the pause was
pressed. The statements are dated and recorded in [timing-clarifications.md](timing-clarifications.md).
Nothing in the timing file was edited.

**How it is reported.** T02, T16 and T04 rejoin the main figures, flagged as explained after the fact; T24
stays out of the point estimates and its correction time is reported as a range. Both the earlier figures,
which excluded all four, and the recomputed ones are published. Recalling an interval days later is weaker
evidence than a clock, and the paper says so wherever these items are used.

## D2-07. Reading of the answers stopped on 22 September 2026, before the cutoff (22 September 2026)

*Superseded in part on 27 September 2026: scoring of the primary answers resumed in the same order and was completed. See D2-11. The record below is left as written.*

**What happened.** [scoring-plan.md](scoring-plan.md) fixed a cutoff of 30 November 2026 and an order in four
parts. Reading stopped on 22 September 2026 with 12 of the 144 scheduled answers read: all 10 of Part A, the
answers the frozen checks had withheld and nobody had ever read, and the 2 answers of Part B that complete
those three cases. Parts C and D were not begun.

**Why it matters.** The stop was decided after 12 answers had been read, so it is not a rule fixed in
advance, and a reader is entitled to ask whether what those answers showed is why the reading stopped. The
decision was the researcher's, on the ground that the remaining 132 answers were some fourteen hours of work
against a fixed publication date, and it was taken knowing that Part A had come out uniformly one way. That
cannot be unknown, and it is not presented as an independent stopping rule.

**What protects the result.** Part A was not a sample of convenience. It was defined before any answer was
read, in a published order, as exactly the answers the checks withheld and the study never scored, on the
argument that a hold on an answer nobody read is neither a catch nor a false alarm but an unpaid bill. That
part is now complete: every answer the checks withheld across the 96 has been read, in both configurations,
in all three workflow groups. The question the part was written to settle is settled, and no further reading
could change which answers the checks withheld.

**How it is reported.** Coverage is reported per part, so a reader can see that the part bearing on the
checks is complete while the rest is not. The 36 answers still unread stay in every denominator, and the
bounding sensitivities resolve them both ways. The paper reports the stop, its date and the reason, with the
order of events stated plainly: the answers were read, then the reading stopped.

## D2-08. One returned reviewer packet had lost its form controls (22 September 2026)

**What happened.** A third independent reviewer returned a Core packet in which the Word content controls
had been flattened into ordinary text, most likely by saving through another editor. The frozen extractor
reads controls by tag and found none, so the return was recorded as six responses with nothing in them.

**What was done.** A fallback reader (`code/supplement/reviewer_flat_extract.py`) recovers the answers from
the document text in the packet's own fixed layout, verbatim, and produces the same fields the controls
would have produced. It is required to reproduce the controls exactly on every return that still carries
them; on the three such returns it agrees on all 121 fields, with no differences
(`code/tests/test_reviewer_flat_extract.py`). Which reader was used is recorded per return and published in
`results/aggregate/reviewer_agreement_by_packet.csv`.

**How it is reported.** The return is analysed with every other return, and the extraction route is stated
rather than hidden. Nothing in the returned file was edited.

## D2-09. A post-hoc diagnostic on the quotation check (22 September 2026)

**What happened.** Reading the withheld answers showed that three acceptable answers were blocked by the
quotation check on the same case. The diagnostic that followed, searching for each unmatched quotation in
the whole prompt rather than in the policy excerpt alone, was chosen after that result was known.

**What was done.** `code/extensions/revised_checks/quotation_scope.py` reports, for all 96 primary answers,
how many quotations were in the excerpt, elsewhere in the prompt, or nowhere. It changes no decision and is
not part of the revised checks.

**How it is reported.** As a diagnosis of a known result, labelled as post-hoc wherever it appears, and never
as a validated improvement. A check revised in the light of the answers it got wrong has to be tested on
answers it has not seen before anything can be claimed for it.

## D2-10. The clarified timing figures were derived from the published aggregates (22 September 2026)

**What happened.** [timing-clarifications.md](timing-clarifications.md) described recomputing the timing
figures from the private file that maps each timed item to its condition.

**What was done.** The recomputation did not need that file. Each of the four flagged items is already
published against its own condition in the study's supplementary results, so including the three explained
items and excluding the fourth is a matter of reading the figures already computed for each condition. The
recomputation was done that way, and `recompute_timing.py` remains in the repository for anyone who wants to
re-derive the same figures from the item-level record.

**How it is reported.** Both sets of figures appear side by side in
`results/aggregate/timing_summary.csv` and in the paper: the earlier ones, which left out all four items,
and the clarified ones, which include the three explained items and still leave out the fourth.

## D2-11. Scoring of the primary answers completed; the Claude answers left to the AI judge (27 September 2026)

**What happened.** After the stop recorded in D2-07, the researcher resumed scoring in the published order
and completed Part B on 27 September 2026 (last judgment 00:52 +08:00). All 48 primary answers of Parts A and
B are scored, so all 96 primary answers now have a human score; none was marked Cannot judge. Parts C and D,
the 96 Claude answers, were not scored by a person: by the researcher's decision on the same date, the Claude
configurations remain exploratory and are reported through the AI judge only, as they already were.

**Why it matters.** The last 36 primary answers were scored after results from the first 60 had been
published, in which no serious error had been found. The scorer therefore knew the published pattern. Two
of those 36 answers were rated Major, which runs against that pattern, but prior knowledge cannot be ruled
out by assertion and is reported as a limitation. Eight of the answers compared with independent reviewers
were scored after the reviewer returns had been opened; the paper separates those comparisons from the
fourteen made against judgments locked before any return was opened.

**What protects the result.** The order was fixed and published before the second stage began, so which
answers were scored, and when, was not chosen in the light of their content. The locked 48 were not revised.
The completed score files are fixed by the SHA-256 hashes in
[results/scoring-completion-record.json](../results/scoring-completion-record.json), written on 27 September
2026 and verified against the lock record for the first 48; any later change to a judgment would change the
hash. The records were hashed rather than flagged with the scoring tool's `--lock` option, and the hash
serves the same purpose.

**How it is reported.** The paper, slides and tables report all 96 answers, date the completion and state the
limitation above. D2-07's bounds for unscored answers no longer change any figure.

**The pre-specified test of a changed conclusion is met.** [extension-protocol.md](extension-protocol.md) fixed,
before any extension result existed, that a primary-study conclusion counts as changed if, on the full 96
answers, any serious released failure appears in the primary comparison. Two do. The conclusion published on
18 and 22 September, that the answers held up and the checks had no error to stop, is therefore reported as
changed, not refined: the checks released both serious errors. The direction of the direct-versus-checked
comparison did not reverse for either configuration.

## D2-12. Six judgments were revised within the sitting in which they were made (27 September 2026)

**What happened.** The scoring tool keeps every earlier record when a judgment is revised. Six second-stage
records carry such a revision, each made within minutes and within the same sitting. One changed an answer's
acceptability: a W1-08 answer was first recorded as Minor and changed to Major about three minutes later, after
another answer to the same case had been scored and before the case's last two answers were scored. One moved from Cannot judge to
Minor. Four moved between None and Minor, or were re-entered without a change of label.

**How it is reported.** The final records are used, the earlier ones are kept in the score file, and the
paper states the count and the one change of acceptability (Appendix J).

## D2-13. The "route every judgment case to a person" baseline used the wrong case set (27 September 2026)

**What happened.** The recomputed baseline in `analyze_supplement.py` (S17) and `analyze_scoring.py` treated
every W1 and W2 case as a judgment case, sixteen cases in all. The frozen `analyze.py` uses the stratum in the
control profiles, under which nineteen cases are judgment-dominant (every case except W2-07, W3-01, W3-02,
W3-04 and W3-08). The paper of 22 September reported "10 of 48 per configuration" for this baseline; under
the frozen definition the figure at that date was 8.

**What was done.** Both scripts now read the stratum from `benchmark/controls/control_profiles.json`, exactly
as the frozen code does. Over all 96 answers the baseline releases 10 useful answers of 48 per configuration
and contains both serious errors.

**How it is reported.** The corrected figures appear in the paper, the tables and the workbook; the tables of
22 September are kept in `results/aggregate/superseded_2026-09-22/`.

## D2-14. A per-answer score file was withdrawn from the public tree (27 September 2026)

**What happened.** `extensions/withheld-answers/answers_scored.csv`, published on 22 September, listed the
score of every answer read at that date with its case, configuration and repetition. That contradicts the
data statement, under which per-answer scores stay local, and it would let the independent key reviewers and
the second marker still to come see the researcher's judgments.

**What was done.** The file is no longer written to the public tree, and the 22 September copy was removed.
It remains in the repository's history. The sixteen withheld answers, which are the finding itself, are still
published in `scoring_results.json`.

## D2-15. A case-paired model contrast was added after all answers were scored (27 September 2026)

**What happened.** RQ1 asks how the two configurations differ in correctness. The frozen code compares them
case by case on useful and serious release only. With every answer scored, the configurations differ on
completeness, so the supplementary analysis (S18) adds the same case-paired comparison, with the frozen
bootstrap and seed, for criterion correctness, answers with no error, acceptability and serious error.

**How it is reported.** As a post-lock addition answering a pre-specified question, in
`results/aggregate/model_contrast.csv` and the paper (Section 4 and Table G1), with its intervals labelled
approximate.

## D2-16. The AI judge on the other 48 Claude answers needed a higher output cap (27 September 2026)

**What happened.** The judge's first pass over the 48 Claude answers not judged on 18 September used the
runner's default cap of 6,000 output tokens with reasoning set to high. Four replies were cut off at exactly
6,000 tokens, 5,242 to 5,959 of them reasoning, so their JSON was incomplete; five returned no content in
three attempts each, consistent with the same cap; nine were not attempted because the API key expired.

**What was done.** The four cut-off replies and all nine run records were kept unchanged in
`raw_outputs_first_attempts/` of the package, and the 18 answers were collected again with a cap of 16,000
tokens, as for the other collections (D2-01). Nothing else changed: same model identifier, instructions,
prompts and reasoning setting. All 48 replies then validated. The billing export of 27 September shows 75
requests and US$0.35 in all, of which the 48 kept replies account for US$0.21.

**How it is reported.** The judge results cover all 96 Claude answers and stay AI-judged. The four answers the
judge newly rated serious have not been rescored by a person.

## D2-17. A planted-error test of the checks was added after the natural errors were known (27 September 2026)

**What happened.** With every primary answer scored, all confirmed serious errors were of kinds the checks do
not examine, so the natural answers could not show what the checks catch. A planted-error test was specified,
and hashed with its code, before any planted answer was run
([../extensions/planted-errors/SPECIFICATION.md](../extensions/planted-errors/SPECIFICATION.md)).

**How it is reported.** As a test of the checks' design on mechanically planted errors, not as a rate in use,
and as designed after the natural errors were known. Every result matched the reading stated beforehand.

## D2-18. An API re-collection was added for the conference revision (12 November 2026)

**What happened.** A peer reviewer of EDUNINE 2027 paper 142 asked whether the primary answers, collected by
hand through the Codex interface, could have drawn on tools or project files. The re-collection prepared on
27 September 2026 was registered on OSF on 12 November 2026 (<https://osf.io/krmjc>, DOI 10.17605/OSF.IO/KRMJC; embargoed
until 31 December 2027, then made public early by the author on 29 November 2026) and collected the same day: 48 answers, one per case per configuration, under pinned
identifiers, with no tools.

**Departures noted during the run.** OpenRouter routed all 48 judgments through the host Relace, where the
earlier judge runs mostly used Baidu; model and settings were the same. The first Luna judge run stopped after 18
of 24 on a malformed reply and was resumed for the 6 missing answers only. The researcher did not score the 48
answers, which the registration allowed.

**How it is reported.** Under the registered reading: one quotation found nowhere, so no conclusion either way
([../extensions/api-rerun/](../extensions/api-rerun/)).

## D2-19. Reporting rules for the revision; packets replace the single second scorer (5 to 6 November 2026)

**What happened.** The rules of 5 November 2026 planned two key reviewers and one second scorer on a fixed sample
of 36 answers. Amendment 1 (6 November) replaced the single second scorer with the unused September packets,
offered in a fixed order. Correction 1 (6 November) recorded that three of those packets (A2, C2, D2) had
already been sent in September 2026, which the rules had wrongly denied. All three files are hashed in
[revision-2026-11/](revision-2026-11/).

**Departure from Amendment 1.** The 36-answer reserve packet was to be used if the packets holding case W1-08
were not back by 20 November 2026. Returns were unopened until the stop date, so this could not be known in
time, and the reserve was not sent.

## D2-20. Packet F1 was rebuilt, and one reviewer was moved from C2 to F1 (6 to 12 November 2026)

**What happened.** On the author's instruction, F1 was first rebuilt as Main and Extra files, then, before
anything was sent, as Core v2 (6 answers, with the priority answer in case W1-08 and the two shared answers) and
Optional v2 (4). The earlier files were set aside unsent. The reviewer who held C2 since September was asked to
score F1 Core v2 instead. Neither file was returned.

## D2-21. The key review was split into four parts per reviewer (12 November 2026)

**What happened.** The 24-case packet was about 150 pages. It was split into four parts of six cases per
reviewer, using the sets in [../extensions/answer-key-review/PACKETS.md](../extensions/answer-key-review/PACKETS.md),
with the two reviewers given the parts in opposite orders. The case text and form fields are identical to the
full packet.

## D2-22. Key review returned by one reviewer; one blank criterion confirmed by email (29 November 2026)

**What happened.** The rules planned two key reviewers. Key reviewer 1 returned all four parts; Key reviewer 2
did not return. In the returned files one criterion (W1-08, criterion 3) was left blank. The author asked by
email, and the reviewer replied Correct, with the locator supporting. The returned file was not edited; the
reply is held by the author.

**How it is reported.** All 90 criteria correct and all 90 locators supporting, with the email confirmation
stated, and no reviewer-to-reviewer agreement, because there is one return.

## D2-23. Further scoring returns, coverage as it turned out (29 November 2026)

**What happened.** Of the packets out, A2 Core, F2 Core and Optional, and E1 Core were returned by the stop date:
22 responses on 18 answers, from three reviewers (an instructor, a certified public accountant and a K-12 basic
education teacher; which packet each held is not published, so results cannot be tied to a person).
D2, C2 and F1 Core v2 were not returned by the stop date of 27 November 2026; B1, B2 and E2 were never sent. The E1
return was missed at the first intake (D2-27). Returns were opened after the stop date, at intake on 29 November 2026.

**How it is reported.** Separately from the 22 September responses, as counts with kappa, in
[../results/aggregate/further_reviewer_agreement.csv](../results/aggregate/further_reviewer_agreement.csv).
The sample is whatever returned, so it is not an estimate for all 96 answers. Of the two answers the researcher
rated serious, one was reviewed and was rated Minor, with the omitted provision marked Incomplete; no serious
rating is shared by two raters.

**Departures from the rules.** The rules said fees were fixed and paid on return. No reviewer was paid (the
author's report), so the paper's acknowledgment mentions no payment. The rules asked for a signed declaration;
instead, each reviewer gave written consent by email, chat or within the returned document, and each confirmed
that they had not seen the study's results or the repository (the author's report).

## D2-24. Per-answer scores are published (29 November 2026)

**What happened.** D2-14 withdrew a per-answer score file so that the key reviewers and the second marker could
not see the researcher's judgments. With every blind review ended at the stop date, the author decided to publish
all 96 locked scores and their 360 criterion judgments.

**What was done.** [../results/per-answer/](../results/per-answer/) holds them, keyed by case, configuration and
repetition, with a script that rebuilds Table 3 of the working paper (Table II of the EDUNINE version) from them. The masking keys, the researcher's written
evidence for each criterion and the returned reviewer files stay unpublished. A file returned after this date
would no longer be blind and would be reported as such.

## D2-25. The repository was briefly public during the revision (5 to 6 November 2026)

**What happened.** The author made the repository public on 5 November 2026 and private again by 6 November,
before any November packet was sent. The September packets A2, C2 and D2 were already out; every reviewer whose
return is reported confirmed in writing that they had not seen the results or the repository (D2-23). At that
time the repository held aggregate results only, though its history held the 60 per-answer scores withdrawn
under D2-14.

**How it is reported.** Here, so that a reader can weigh whether a reviewer could have seen results. It does not
change any result.

## D2-26. The 96 primary answers are published by run (29 November 2026)

**What happened.** The answers were already public inside the AI-judge prompts, but only under judge aliases, so
nobody outside could re-run the checks on them. With every blind review ended, the author decided to publish them
by case, configuration and repetition, with their collection receipts.

**What was done.** [../results/primary-answers/](../results/primary-answers/) holds the 96 raw replies (each
matching the SHA-256 recorded at the score lock) and receipts. Re-run through `code/rerun/benchmark.py`, they give
96 of 96 recorded check decisions and the published quotation counts. The judge aliases can now be matched to runs
by their text; the masking key files stay unpublished.

## D2-27. A return received on the stop date was missed at the first intake (29 November 2026)

**What happened.** The E1 Core return arrived on 27 November 2026, the stop date, but was saved outside the returns
folder, so the first intake on 29 November read only A2 and F2 and reported two further reviewers (16 responses on 14
answers). The author pointed it out the same day. It was then read with the same reader and compared with the same
locked scores.

**How it is reported.** Included, because it arrived within the stop date: three further reviewers, 22 responses on
18 answers. The paper was corrected (v9) for the revision upload due 30 November 2026. One further reviewer rated one
of the two answers shared by every packet Minor, where the researcher had rated it None; agreement on acceptability rose from 12 of 16 to 18 of 22,
and no reviewer rated any answer serious.
