import os

# Base Directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

# Audio Settings
TARGET_DURATION_MS = 20000
ACCEPTABLE_DURATION_MIN_MS = 18000
ACCEPTABLE_DURATION_MAX_MS = 22000
SAMPLE_RATE = 44100
CHANNELS = 2

# Model Generation Settings
DEVICE = "cpu"
LM_BACKEND = "pt"
DEFAULT_LANGUAGE = "en"
