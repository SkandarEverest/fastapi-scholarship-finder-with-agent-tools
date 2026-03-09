from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from app.routes.chat import router as chat_router

BASE_DIR = Path(__file__).resolve().parent
CHAT_HTML_PATH = BASE_DIR / "chat.html"

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router, prefix="/chat", tags=["chat"])


@app.get("/")
def root():
    return FileResponse(CHAT_HTML_PATH)


@app.get("/health")
def health():
    return {"status": "ok"}