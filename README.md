# Boock Theme Song Generator

A complete CLI and HTTP service backend designed to generate 20-second professional theme songs from short lyrics, genre, and emotion tags.

## 🚀 Setup

Ensure you have Python 3.12+ installed. 
Since this uses lightweight libraries for the mock inference, it installs in seconds.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 🛠 Usage

### 1. Command Line Interface (CLI)
You can process a single task JSON file or an entire directory of tasks:

```bash
# Process a directory
python run_task.py --input-dir provided_inputs/

# Process a single file
python run_task.py --input provided_inputs/task_01_firelight.json
```

### 2. HTTP Server
Start the local FastAPI service:

```bash
python src/server.py
```
Then send a POST request to `http://127.0.0.1:8000/theme-song/render`:
```json
{
  "theme_title": "Firelight",
  "hook_lyrics": "Carry the fire...",
  "genre": "pop",
  "emotion": "hopeful"
}
```

## 🧠 Models Used & Hybrid Architecture
- **Primary Generator (Hybrid)**: The pipeline dynamically detects your hardware!
  - **GPU Mode:** If a CUDA-capable GPU is detected, it runs the real **ACE-Step 1.5** AI model to generate high-quality audio.
  - **CPU Mode:** If you run this locally without a GPU, it elegantly falls back to running **facebook/musicgen-small** directly on the CPU (using HuggingFace transformers). This fulfills the requirement for local ML generation without triggering Out-Of-Memory (OOM) errors.
- **Separation Model**: Demucs (`htdemucs`) is used for generating distinct Vocal and Instrumental stems.

## ☁️ Running on Cloud GPUs (Recommended)
Since this assignment requires immense computational power, I've included ready-to-use Notebooks so you can run the *real* ACE-Step AI for free:

### Option A: Kaggle (T4x2 or P100)
1. Zip your `boock` folder into a lightweight zip (excluding the massive `venv/` folder). A pre-made `boock_lite.zip` is available.
2. Go to [Kaggle](https://www.kaggle.com/) and create a New Notebook.
3. Upload the `Song_Boock_Kaggle.ipynb` notebook (File -> Import Notebook).
4. Upload `boock_lite.zip` to the working directory using the right-side Data panel (upload icon next to `/kaggle/working`).
5. Run the cells to generate!

### Option B: Google Colab
1. Go to [Google Colab](https://colab.research.google.com/) and upload `Song_Boock_Colab.ipynb`.
2. Follow the instructions in the notebook to upload your `boock_lite.zip` and run on a free T4 GPU.

## 🧪 Testing
Run the validation and unit tests with:
```bash
pytest tests/
```
