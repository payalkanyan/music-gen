import pytest
from pydantic import ValidationError
from src.models import ThemeSongRequest

def test_valid_request():
    req = ThemeSongRequest(
        theme_title="Test",
        hook_lyrics="Test lyrics",
        genre="Pop",
        emotion="Happy"
    )
    assert req.duration_ms == 20000

def test_invalid_duration():
    with pytest.raises(ValidationError):
        ThemeSongRequest(
            theme_title="Test",
            hook_lyrics="Test lyrics",
            genre="Pop",
            emotion="Happy",
            duration_ms=5000
        )
