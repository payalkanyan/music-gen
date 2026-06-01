import subprocess
import os
import shutil

def separate_stems(input_mix_path: str, output_dir: str) -> tuple[str, str]:
    """Run demucs to separate stems, return (vocals_path, instrumental_path)."""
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
        
        return vocals_dest, instrumental_dest
    except Exception as e:
        print(f"Demucs separation failed: {e}")
        # Fallback: just copy full mix as both stems
        vocals_dest = os.path.join(output_dir, "vocals.wav")
        instrumental_dest = os.path.join(output_dir, "instrumental.wav")
        shutil.copy(input_mix_path, vocals_dest)
        shutil.copy(input_mix_path, instrumental_dest)
        return vocals_dest, instrumental_dest
