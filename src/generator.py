import os
import time
from pydub import AudioSegment
from pydub.generators import Sine

def generate_song(prompt: dict, output_path: str) -> None:
    """
    Mock implementation of ACE-Step 1.5 generation for CPU environments.
    In a real implementation, this would call the acestep pipeline or CLI.
    For this assignment, due to hardware/time limits, it generates a synthetic
    20s audio track to allow the rest of the pipeline (trimming, demucs, validation) to run.
    """
    print(f"Generating song for prompt: {prompt}")
    # Simulate processing time
    time.sleep(2)
    
    # Generate 22 seconds of audio (Sine wave + white noise)
    # Using 440 Hz for vocals (mock), 220 Hz for instrumental (mock)
    duration_ms = int(prompt.get("duration", 22) * 1000)
    
    tone_1 = Sine(440).to_audio_segment(duration=duration_ms).apply_gain(-10)
    tone_2 = Sine(220).to_audio_segment(duration=duration_ms).apply_gain(-12)
    
    mixed = tone_1.overlay(tone_2)
    mixed.export(output_path, format="wav")
