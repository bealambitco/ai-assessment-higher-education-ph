# First attempts kept

Collected on 27 September 2026 with the runner's default output cap of 6,000 tokens and reasoning set to high.

- K158, K159, K164 and K173 returned replies cut off at exactly 6,000 output tokens, 5,242 to 5,959 of them
  reasoning, so the JSON was incomplete. The replies and their run records are kept here unchanged; the raw
  files in `raw_outputs/` were emptied so the runner could collect them again.
- K151, K157, K165, K167 and K172 returned no content in three attempts each, consistent with the same cap.
  Their run records are kept here.
- The remaining 9 were not attempted because the API key expired during the run.

All 18 (the 4 cut off, the 5 empty and the 9 not attempted) were collected again with a higher output cap (`--max-tokens 16000`), the same fix recorded for the other
collections in docs/extension-deviations.md, D2-01.
