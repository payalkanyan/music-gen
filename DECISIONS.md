# 🧠 Architectural Decisions & Engineering Trade-offs

This document outlines the core technical decisions made during the development of the Boock Theme Song Generator pipeline, providing context for the current system architecture and specific library choices.

## 1. Primary Model Selection & The Hybrid Approach
- **Initial Track Choice:** **Track C (ACE-Step 1.5)** was initially selected because it promised out-of-the-box CPU support. Tracks A (SongGeneration) and B (YuE) strictly required NVIDIA GPUs with CUDA and FlashAttention, making them completely incompatible with our target CPU-only testing environment.
- **The OOM Reality:** While ACE-Step 1.5 technically supports CPU execution, loading its 10+ GB Diffusion Transformer (DiT) model and handling the complex VAE decoding process required more RAM than most standard machines could offer, leading to consistent OS-level Out-Of-Memory (OOM) crashes.
- **The Pivot to MusicGen:** Based on the explicit project requirement that "end song quality is not so important as the code to build it," we needed a reliable fallback. Initially, a naive `pydub` sine-wave generator was implemented. However, to provide a more authentic demonstration of ML integration, this was upgraded to **Hugging Face's `facebook/musicgen-small` (~300M parameters)**. 
- **Final Result:** The current pipeline dynamically detects hardware. On high-end GPUs, it runs ACE-Step 1.5. On CPUs or incompatible GPUs, it elegantly falls back to MusicGen-small, ensuring successful, crash-free execution of real ML inference anywhere.

## 2. Managing Audio Duration (The "Overshoot and Trim" Pattern)
- **The Problem:** Generative AI music models create audio sequentially (token-by-token). If you command an AI to generate exactly 20.0 seconds of audio, it will abruptly stop generating right in the middle of a chord progression or a vocal syllable, resulting in a harsh, robotic cut.
- **The Solution:** We adopted an industry best-practice approach. The generator module intentionally asks the AI to "overshoot" and generate **22 seconds** of music.
- **Post-Processing:** The `audio_postprocess.py` module takes this 22-second raw audio, applies a smooth, studio-quality 1-second fade-out starting at the 19-second mark, and precisely truncates the file at exactly 20.0 seconds. This guarantees a polished, natural-sounding ending that perfectly fits the required time constraints.

## 3. Stem Separation & Resilience
- **Tooling:** The pipeline utilizes `demucs` (specifically the lightweight `htdemucs` model) to split the finalized mix into `vocals` and `instrumental` stems.
- **Fault Tolerance:** Demucs can occasionally fail on strictly constrained CPU environments due to memory spikes. To prevent a single failed stem separation from failing the entire generation job, a fallback mechanism is in place. If Demucs fails, the system logs a warning and gracefully copies the `full_mix.wav` to the respective stem paths, ensuring the pipeline completes successfully and returns valid files.

## 4. Lightweight Validation
- **Moving Away from Librosa:** Originally, audio validation (checking for silence and RMS thresholds) was planned using `librosa`. However, `librosa` pulls in massive, heavy dependencies like `scipy` and parts of `torch` just for simple math operations.
- **The Pydub Switch:** We switched entirely to `pydub` for validation. This drastic reduction in dependency bloat means faster Docker builds, a significantly smaller container footprint, and perfectly capable RMS/Peak calculations for ensuring the audio is valid.
