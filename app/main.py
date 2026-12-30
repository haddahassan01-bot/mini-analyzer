import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.logic import analyze_text

APP_VERSION = os.getenv("APP_VERSION", "v1.0.0")
STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI(title="Mini Text Analyzer", version=APP_VERSION)


class TextRequest(BaseModel):
    text: str


@app.get("/")
def serve_home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health_check():
    return {"status": "ok", "version": APP_VERSION}


@app.post("/analyze")
def analyze(request: TextRequest):
    result = analyze_text(request.text)
    return {
        "version": APP_VERSION,
        **result,
    }
