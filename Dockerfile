FROM python:3.12-slim

WORKDIR /app

# Install system dependencies required for audio processing (pydub, demucs)
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

# Install python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose the API port
EXPOSE 8000

# Set the default command to run the web server
CMD ["uvicorn", "src.server:app", "--host", "0.0.0.0", "--port", "8000"]
