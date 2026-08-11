from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from backend.database import initialize_database
from backend.rag_service import answer_question


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(
    title="Basketball RAG Assistant",
    description="A local retrieval-augmented basketball statistics application.",
    version="1.0.0",
)


class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=500)


@app.on_event("startup")
def startup() -> None:
    initialize_database()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/api/chat")
def chat(request: ChatRequest) -> dict:
    try:
        return answer_question(request.question)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")
