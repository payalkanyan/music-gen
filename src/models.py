from pydantic import BaseModel, Field
from typing import Optional, List

class ThemeSongRequest(BaseModel):
    task_id: Optional[str] = None
    theme_title: str
    hook_lyrics: str
    genre: str
    emotion: str
    language: str = "en"
    vocal_style: Optional[str] = None
    tempo_bpm_hint: Optional[int] = None
    duration_ms: int = Field(default=20000, ge=18000, le=22000)

class ThemeSongResponse(BaseModel):
    task_id: str
    status: str
    duration_ms: int
    full_mix_path: str
    full_mix_mp3_path: str
    instrumental_stem_path: str
    instrumental_stem_mp3_path: str
    vocal_stem_path: str
    vocal_stem_mp3_path: str
    metadata_path: str
    warnings: List[str] = []
