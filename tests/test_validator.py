from src.validator import validate_output
import os

def test_validate_missing_files(tmp_path):
    # Pass an empty directory
    warnings = validate_output(str(tmp_path), "test_id")
    assert "full_mix.wav is missing" in warnings
