import os
import json
import traceback
from src.models import ThemeSongRequest, ThemeSongResponse
from src.config import OUTPUT_DIR
from src.prompt_builder import build_ace_step_prompt
from src.generator import generate_song
from src.audio_postprocess import process_audio
from src.stem_separator import separate_stems
from src.validator import validate_output

def run_pipeline(request: ThemeSongRequest) -> ThemeSongResponse:
    task_id = request.task_id or "default_task"
    task_dir = os.path.join(OUTPUT_DIR, task_id)
    os.makedirs(task_dir, exist_ok=True)
    
    full_mix_path = os.path.join(task_dir, "full_mix.wav")
    metadata_path = os.path.join(task_dir, "metadata.json")
    
    warnings = []
    
    try:
        # 1. Build prompt
        prompt = build_ace_step_prompt(request)
        
        # 2. Generate initial full mix
        raw_mix_path = os.path.join(task_dir, "raw_mix.wav")
        generate_song(prompt, raw_mix_path)
        
        # 3. Post-process (trim, fade, normalize)
        process_audio(raw_mix_path, full_mix_path)
        
        # 4. Separate stems
        vocals_path, instrumental_path, vocals_mp3_path, instrumental_mp3_path = separate_stems(full_mix_path, task_dir)
        
        # Cleanup raw mix
        if os.path.exists(raw_mix_path):
            os.remove(raw_mix_path)
            
        # 5. Write metadata
        metadata = {
            "task_id": task_id,
            "theme_title": request.theme_title,
            "prompt": prompt,
            "duration_ms": request.duration_ms
        }
        with open(metadata_path, "w") as f:
            json.dump(metadata, f, indent=2)
            
        # 6. Validate outputs
        warnings = validate_output(task_dir, task_id)
        
        return ThemeSongResponse(
            task_id=task_id,
            status="completed",
            duration_ms=request.duration_ms,
            full_mix_path=full_mix_path,
            full_mix_mp3_path=full_mix_path.replace(".wav", ".mp3"),
            instrumental_stem_path=instrumental_path,
            instrumental_stem_mp3_path=instrumental_mp3_path,
            vocal_stem_path=vocals_path,
            vocal_stem_mp3_path=vocals_mp3_path,
            metadata_path=metadata_path,
            warnings=warnings
        )
    except Exception as e:
        print(f"Pipeline failed: {traceback.format_exc()}")
        return ThemeSongResponse(
            task_id=task_id,
            status="failed",
            duration_ms=0,
            full_mix_path="",
            full_mix_mp3_path="",
            instrumental_stem_path="",
            instrumental_stem_mp3_path="",
            vocal_stem_path="",
            vocal_stem_mp3_path="",
            metadata_path="",
            warnings=[f"Pipeline failed: {str(e)}"]
        )
