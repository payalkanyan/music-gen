import subprocess
import os
import shutil
from pydub import AudioSegment

def convert_to_mp3(wav_path: str) -> str:
    mp3_path = wav_path.replace(".wav", ".mp3")
    try:
        audio = AudioSegment.from_file(wav_path)
        audio.export(mp3_path, format="mp3", bitrate="192k")
    except Exception as e:
        print(f"Failed to convert {wav_path} to mp3: {e}")
    return mp3_path

def separate_stems(input_mix_path: str, output_dir: str) -> tuple[str, str, str, str]:
    """Run demucs to separate stems, return (vocals_wav, instrumental_wav, vocals_mp3, instrumental_mp3)."""
    # We'll use the two-stems option of demucs to just get vocals and no-vocals (instrumental)
    
    cmd = [
        "demucs",
        "--two-stems", "vocals",
        "-n", "htdemucs",
        "-d", "cpu",
        "-o", output_dir,
        input_mix_path
    ]
    
    try:
        subprocess.run(cmd, check=True, capture_output=True)
        base_name = os.path.splitext(os.path.basename(input_mix_path))[0]
        demucs_out_dir = os.path.join(output_dir, "htdemucs", base_name)
        
        # Demucs two-stems puts them in vocals.wav and no_vocals.wav
        vocals_src = os.path.join(demucs_out_dir, "vocals.wav")
        instrumental_src = os.path.join(demucs_out_dir, "no_vocals.wav")
        
        vocals_dest = os.path.join(output_dir, "vocals.wav")
        instrumental_dest = os.path.join(output_dir, "instrumental.wav")
        
        shutil.move(vocals_src, vocals_dest)
        shutil.move(instrumental_src, instrumental_dest)
        
        # Cleanup demucs intermediate folder
        shutil.rmtree(os.path.join(output_dir, "htdemucs"), ignore_errors=True)
        
        vocals_mp3 = convert_to_mp3(vocals_dest)
        instrumental_mp3 = convert_to_mp3(instrumental_dest)
        
        return vocals_dest, instrumental_dest, vocals_mp3, instrumental_mp3
    except Exception as e:
        print(f"Demucs separation failed: {e}")
        # Fallback: just copy full mix as both stems
        vocals_dest = os.path.join(output_dir, "vocals.wav")
        instrumental_dest = os.path.join(output_dir, "instrumental.wav")
        shutil.copy(input_mix_path, vocals_dest)
        shutil.copy(input_mix_path, instrumental_dest)
        
        vocals_mp3 = convert_to_mp3(vocals_dest)
        instrumental_mp3 = convert_to_mp3(instrumental_dest)
        
        return vocals_dest, instrumental_dest, vocals_mp3, instrumental_mp3
