# DeepSeek judge for the remaining 48 Claude answers

Exploratory, and AI-judged only. Completes the Claude arm to all 24 cases; package 26 holds the first 48.
Prepared on 27 September 2026 by `code/supplement/prepare_claude_judge_remaining.py`, which first rebuilt
every prompt of package 26 byte for byte. The key linking judge IDs to models is in private/ only.

From the repository root, with your own key in the terminal (`export OPENROUTER_API_KEY=...`):

    python3 -B code/supplement/ai_judge.py --package "<this folder>" --first 48 --reasoning high --dry-run
    python3 -B code/supplement/ai_judge.py --package "<this folder>" --first 48 --reasoning high
    python3 -B "<this folder>/code/process_outputs.py" --write

Expected cost: about US$1, based on package 26 (48 answers, US$0.99 in kept runs).
