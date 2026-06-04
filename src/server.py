import os
import sys

# Add project root to sys.path so 'from src.xxx' works when running directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import ValidationError

from src.models import ThemeSongRequest, ThemeSongResponse
from src.pipeline import run_pipeline
from src.config import OUTPUT_DIR
import os

app = FastAPI(title="Boock Theme Song Generator")

# Create output dir if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Mount outputs dir for static file serving
app.mount("/outputs", StaticFiles(directory=OUTPUT_DIR), name="outputs")

@app.post("/theme-song/render", response_model=ThemeSongResponse)
def render_theme_song(request: ThemeSongRequest):
    """
    Generate a 20-second original theme song from text and style hints.
    """
    response = run_pipeline(request)
    
    if response.status == "failed":
        raise HTTPException(status_code=500, detail=response.warnings)
        
    return response

@app.get("/health")
def health_check():
    return {"status": "ok"}
    
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.server:app", host="0.0.0.0", port=8000, reload=True)
