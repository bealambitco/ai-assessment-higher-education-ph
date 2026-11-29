# AI judge for run astra_api_rep1

24 prompts prepared; not judged:

- none

    python3 -B code/supplement/ai_judge.py --package "<this folder>" --first 24 --reasoning high --max-tokens 16000 --workers 4
    python3 -B "<this folder>/code/process_outputs.py" --write
