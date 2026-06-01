import os
import json

def validate_output(output_dir: str, task_id: str) -> list[str]:
    """Validate the outputs and return a list of warnings."""
    warnings = []
    
    full_mix = os.path.join(output_dir, "full_mix.wav")
    vocals = os.path.join(output_dir, "vocals.wav")
    instrumental = os.path.join(output_dir, "instrumental.wav")
    metadata = os.path.join(output_dir, "metadata.json")
    
    if not os.path.exists(full_mix):
        warnings.append("full_mix.wav is missing")
        return warnings
        
    # Check duration and silence
    try:
        from pydub import AudioSegment
        audio = AudioSegment.from_file(full_mix)
        duration_ms = len(audio)
        
        if duration_ms < 18000 or duration_ms > 22000:
            warnings.append(f"Duration {duration_ms}ms is outside 18-22s range.")
            
        peak = audio.max_dBFS
        if peak < -50.0:
            warnings.append("Audio appears to be silent.")
            
        if peak >= -0.1:
            warnings.append("Audio might be clipped.")
    except Exception as e:
        warnings.append(f"Failed to analyze full_mix.wav: {e}")
        
    if not os.path.exists(vocals):
        warnings.append("vocals.wav is missing")
    if not os.path.exists(instrumental):
        warnings.append("instrumental.wav is missing")
        
    if not os.path.exists(metadata):
        warnings.append("metadata.json is missing")
    else:
        try:
            with open(metadata, 'r') as f:
                data = json.load(f)
                if "task_id" not in data or data["task_id"] != task_id:
                    warnings.append("metadata.json has invalid task_id")
        except:
            warnings.append("metadata.json is invalid JSON")
            
    return warnings
