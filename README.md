# 🎵 Boock Theme Song Generator

Welcome to the Boock Theme Song Generator! This project provides a complete, production-ready pipeline featuring both a **Command Line Interface (CLI)** and a **RESTful HTTP Web Service**. It is designed to generate professional-grade, 20-second theme songs based on user-provided lyrics, genre, and emotional metadata.

## 🏗️ Architecture & Technology Stack

The project is built with scalability, resilience, and hardware adaptability in mind:
- **Framework:** FastAPI (for the HTTP service) and standard Python `argparse` (for the CLI).
- **Core ML Generation:** A hybrid dynamic architecture that assesses the host hardware at runtime to select the most appropriate generation model.
- **Audio Processing:** `pydub` for lightweight, dependency-free audio trimming, fading, and validation.
- **Stem Separation:** `demucs` (`htdemucs` model) to split the final mix into distinct Vocal and Instrumental tracks.

### The Hybrid Model Architecture
One of the core features of this project is its ability to run on virtually any hardware without crashing. 
1. **GPU Mode (Primary):** If a modern CUDA-capable NVIDIA GPU is detected (Ampere architecture or newer), the pipeline leverages **ACE-Step 1.5**—a state-of-the-art Diffusion Transformer (DiT) model—to generate exceptionally high-quality, complex musical arrangements.
2. **CPU Mode (Graceful Fallback):** If the system lacks a compatible GPU, attempting to load a massive 10GB+ model into RAM often causes catastrophic Out-Of-Memory (OOM) failures. To solve this, the pipeline intelligently falls back to **`facebook/musicgen-small`** via Hugging Face `transformers`. This provides real, on-device Machine Learning inference directly on the CPU, generating actual music rather than resorting to synthesized sine-wave mocks.

## 🚀 Getting Started

You can run this project either natively on your machine or via Docker.

### Option A: Running via Docker (Recommended)
The project is fully Dockerized, ensuring you don't have to worry about system-level dependencies like `ffmpeg`.

1. **Build the image:**
   ```bash
   docker build -t boock-music-gen .
   ```
2. **Run the container:**
   ```bash
   docker run -p 8000:8000 boock-music-gen
   ```
   The API will now be accessible at `http://localhost:8000`.

### Option B: Local Native Installation
Ensure you have Python 3.12+ and system-level `ffmpeg` installed.

```bash
# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 🛠️ Usage Guide

### 1. Command Line Interface (CLI)
The CLI is perfect for batch processing multiple generation tasks at once.

```bash
# Process an entire directory of task JSON files
python3 run_task.py --input-dir provided_inputs/

# Process a single specific task file
python3 run_task.py --input provided_inputs/task_01_firelight.json
```

### 2. HTTP Server
If running locally (without Docker), start the FastAPI service:
```bash
python3 src/server.py
```

Send a `POST` request to the `/theme-song/render` endpoint:
```bash
curl -X POST "http://127.0.0.1:8000/theme-song/render" \
     -H "Content-Type: application/json" \
     -d '{
           "theme_title": "Firelight",
           "hook_lyrics": "Carry the fire, carry the light...",
           "genre": "pop",
           "emotion": "hopeful"
         }'
```

## 🧪 Testing and Validation
The project includes a suite of automated unit tests and strict output validation to ensure the generated audio meets the 20-second requirement without clipping or pure silence.

Run the test suite with:
```bash
PYTHONPATH=. pytest tests/
```
