from src.models import ThemeSongRequest

def build_style_prompt(request: ThemeSongRequest) -> str:
    """Build a comprehensive style string from the request parameters."""
    components = [request.genre, request.emotion]
    if request.vocal_style:
        components.append(request.vocal_style)
    if request.tempo_bpm_hint:
        components.append(f"{request.tempo_bpm_hint} bpm")
    return ", ".join(components)

def format_lyrics(hook_lyrics: str) -> str:
    """Format lyrics with structural tags (e.g., [Verse], [Chorus]).
    The prompt lyrics are often separated by / for line breaks.
    """
    lines = hook_lyrics.split('/')
    lines = [line.strip() for line in lines if line.strip()]
    formatted_lyrics = "[Verse]\n" + "\n".join(lines)
    return formatted_lyrics

def build_ace_step_prompt(request: ThemeSongRequest) -> dict:
    """Build the dictionary of prompt arguments for ACE-Step generation."""
    return {
        "text": format_lyrics(request.hook_lyrics),
        "style": build_style_prompt(request),
        "duration": 22, # target a bit longer to allow post-processing trim to 20s
    }
