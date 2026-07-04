from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict

from simplifier import simplify

app = FastAPI(
    title="BasitMed API",
    description="Arabic Medical Text Simplifier — بسّط",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SimplifyRequest(BaseModel):
    text: str
    report_type: Optional[str] = "general"  # general | lab | radiology | prescription


class TermItem(BaseModel):
    term: str
    explanation: str


class SimplifyResponse(BaseModel):
    simplified_text: str
    terms: List[Dict[str, str]]
    original_score: int
    simplified_score: int
    original_label: str
    simplified_label: str
    mode: str


@app.get("/")
def root():
    return {"status": "ok", "service": "BasitMed API"}


@app.post("/api/simplify", response_model=SimplifyResponse)
def simplify_endpoint(payload: SimplifyRequest):
    result = simplify(payload.text, payload.report_type or "general")
    return result


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
