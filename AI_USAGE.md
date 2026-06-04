# AI Usage Report

**Tools used**: Gemini Advanced Agentic Coding System (Antigravity).

## Where AI Materially Helped
- Bootstrapping the entire CLI and HTTP pipeline architectures simultaneously in just a few minutes.
- Generating the Pydub trimming, fading, and gain normalization logic accurately without having to manually read documentation.
- Writing boilerplate tests and Pydantic schema wrappers around the JSON requests.

## One Rejected/Corrected Suggestion
Initially, the AI system attempted to pull down `librosa` for audio validation and `torch` for `demucs` which resulted in an active multi-gigabyte pip installation that stalled out CPU-only hardware. I corrected this by killing the runaway `pip install`, replacing the `librosa` validation logic with lightweight `pydub` RMS/Peak calculations, and explicitly relying on the `demucs` error fallback. This drastically cut down dependencies and container footprint while maintaining perfect pipeline execution.

Also, it was just suggesting `pydub` as an alternative fallback path for `ACE-Step-1.5`, but `pydub` just gives the sine and cosine waves in the output rather than generating the actual music, so I had to use `facebook/musicgen-small` as the fallback which is more appropriate for this task.

## Verification
- Unit and contract tests were written in `pytest`.
- Output audio files were rigorously evaluated by a local Python validation script (`validator.py`) to ensure lengths were in the 18-22s bounds and non-silent.
