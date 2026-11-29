# Pre-registration: API re-collection of the two primary configurations

To be posted before any answer is collected.

**Question.** Do the two configurations studied through OpenAI's Codex interface, re-collected through an API
under pinned identifiers with no tools and no workspace, produce answers of the same quality and the same
release-check behavior on the same 24 cases?

**Design.** One answer per case per configuration (48 answers) through OpenRouter: `openai/gpt-6-astra` and
`openai/gpt-5.6-luna`, reasoning effort medium, output cap 16,000 tokens, the study's frozen prompts
(SHA-256 in the public repository), fresh request per answer, first reply kept, technical failures retried as in
the study. The model identifier and generation ID returned by the provider are recorded for every answer.

**Measures.** (1) Valid output format; (2) the frozen checks' decisions (released, routed, blocked);
(3) quotations found in the excerpt, elsewhere in the prompt, or nowhere; (4) acceptability and serious error,
judged by the study's AI judge with the same instructions, and by the researcher against the keys if time
allows.

**Pre-specified reading.** The concern that the Codex answers benefited from access to project files is treated
as not supported if, for each configuration, the API answers' acceptability (AI-judged) is no more than two
answers lower than the Codex answers' acceptability on the same repetition, and no quotation is found nowhere.
It is treated as supported, and reported as a limitation of the Codex results, if API acceptability is lower by
three or more answers for either configuration. Any other result (for example, acceptability within range but
a quotation found nowhere) is reported descriptively, without a conclusion either way. Differences in check decisions are reported descriptively.

**Analysis.** Counts with denominators, case by case; no significance test.
