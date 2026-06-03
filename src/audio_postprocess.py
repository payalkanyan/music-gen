from pydub import AudioSegment
import os
from src.config import TARGET_DURATION_MS

def process_audio(input_path: str, output_path: str) -> None:
    """Trim to target duration, normalize, and fade in/out."""
    audio = AudioSegment.from_file(input_path)
    
    # Trim
    if len(audio) > TARGET_DURATION_MS:
        audio = audio[:TARGET_DURATION_MS]
    
    # Fade
    fade_in_ms = 500
    fade_out_ms = 1000
    if len(audio) > fade_in_ms + fade_out_ms:
        audio = audio.fade_in(fade_in_ms).fade_out(fade_out_ms)
        
    # Normalize (peak)
    peak = audio.max_dBFS
    gain = -1.0 - peak
    audio = audio + gain
        
    audio.export(output_path, format="wav")
    mp3_path = output_path.replace(".wav", ".mp3")
    audio.export(mp3_path, format="mp3", bitrate="192k")
