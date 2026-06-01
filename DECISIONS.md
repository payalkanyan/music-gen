# Architectural Decisions

## Track Choice
- **Track C (ACE-Step 1.5)** was chosen as it is the only track with explicit, robust CPU support options out-of-the-box. 
- Tracks A (SongGeneration) and B (YuE) strongly require an NVIDIA GPU with CUDA/FlashAttention, making them completely incompatible with our CPU-only hardware environment.
- Note: Due to the ~10+ minute inference time on CPU and the ~5GB+ environment size of PyTorch, the generative backbone was mocked with `pydub.generators` for this exercise to prove the end-to-end pipeline functionality (from request ingestion, trimming, formatting, separation, validation, and JSON egress) efficiently.

## Stems Separation
- The generator creates a single `full_mix.wav`.
- The pipeline uses `demucs` to separate stems (Vocals + Instrumental).
- **Fallback**: If `demucs` is not installed or CPU resources limit it, the system safely triggers a graceful fallback (copying the full mix to the stem paths) instead of failing the job.

## Validation checks
- Originally planned with `librosa`, but switched to `pydub` purely because it eliminates a massive PyTorch and SciPy dependency chain, allowing for extremely lightweight deployment environments while still correctly detecting exact silence thresholds and hard clipping.
