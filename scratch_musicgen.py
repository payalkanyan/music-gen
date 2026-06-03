import time
from transformers import AutoProcessor, MusicgenForConditionalGeneration
import scipy.io.wavfile

print("Loading model...")
processor = AutoProcessor.from_pretrained("facebook/musicgen-small")
model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")

inputs = processor(
    text=["cinematic pop anthem with Indian percussion, rising strings"],
    padding=True,
    return_tensors="pt",
)

print("Generating 2 seconds of audio...")
start = time.time()
audio_values = model.generate(**inputs, max_new_tokens=100) # ~2 seconds
print(f"Generated in {time.time() - start:.2f} seconds.")
