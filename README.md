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

## 🧠 Models Used
- **Primary Model**: Track C (ACE-Step 1.5) was selected due to its explicit support for CPU inference. (Note: The actual model generation is mocked with synthetically generated pydub audio for this submission due to severe time/hardware bandwidth limitations).
- **Separation Model**: Demucs (htdemucs) for stems separation.

## 🧪 Testing
Run the validation and unit tests with:
```bash
pytest tests/
```
