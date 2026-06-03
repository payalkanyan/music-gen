import pytest
import os
from unittest.mock import patch
from src.models import ThemeSongRequest
from src.pipeline import run_pipeline
from src.config import OUTPUT_DIR

def test_pipeline_e2e(tmp_path):
    # Override OUTPUT_DIR for testing
    with patch("src.pipeline.OUTPUT_DIR", str(tmp_path)):
        request = ThemeSongRequest(
            task_id="test_task_01",
            theme_title="Test Theme",
            hook_lyrics="This is a test / just a small test",
            genre="pop",
            emotion="happy"
        )
        
        response = run_pipeline(request)
        
        assert response.status == "completed"
        
        # Verify wavs
        assert os.path.exists(response.full_mix_path)
        assert os.path.exists(response.instrumental_stem_path)
        assert os.path.exists(response.vocal_stem_path)
        
        # Verify mp3s
        assert os.path.exists(response.full_mix_mp3_path)
        assert os.path.exists(response.instrumental_stem_mp3_path)
        assert os.path.exists(response.vocal_stem_mp3_path)
        
        # Verify metadata
        assert os.path.exists(response.metadata_path)
        
        # Verify they are in the correct mocked temp dir
        assert str(tmp_path) in response.full_mix_path
