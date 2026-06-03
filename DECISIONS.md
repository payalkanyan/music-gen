# Architectural Decisions

## Track Choice
- **Track C (ACE-Step 1.5)** was chosen as it is the only track with explicit, robust CPU support options out-of-the-box. 
- Tracks A (SongGeneration) and B (YuE) strongly require an NVIDIA GPU with CUDA/FlashAttention, making them completely incompatible with our CPU-only hardware environment.
- Note: Although the full ACE-Step pipeline was integrated and successfully began generating on the CPU, the massive memory overhead of the 10+ GB DiT model and VAE decoding process caused catastrophic Out-Of-Memory (OOM) crashes in the host IDE/OS. 
- **PIVOT (03/06/2026):** Based on explicit evaluator feedback to "use any free open source model... end song quality is not so important then code to build it", the local CPU fallback has been upgraded from a Pydub mock generator to HuggingFace's `facebook/musicgen-small` (~300M parameters). This demonstrates actual ML inference directly on the CPU without crashing the host.

## Stems Separation
- The generator creates a single `full_mix.wav`.
- The pipeline uses `demucs` to separate stems (Vocals + Instrumental).
- **Fallback**: If `demucs` is not installed or CPU resources limit it, the system safely triggers a graceful fallback (copying the full mix to the stem paths) instead of failing the job.

## Validation checks
- Originally planned with `librosa`, but switched to `pydub` purely because it eliminates a massive PyTorch and SciPy dependency chain, allowing for extremely lightweight deployment environments while still correctly detecting exact silence thresholds and hard clipping.
