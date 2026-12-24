from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from ollama_service import explain_code
from database import engine
from models import Base

app = FastAPI(title="Code Explainer Bot API")
Base.metadata.create_all(bind=engine)


class CodeRequest(BaseModel):
    code: str = Field(min_length=1)


@app.get("/")
def home():
    return {"message": "Code Explainer Bot API is running"}


@app.post("/api/code/explain")
def explain(request: CodeRequest):
    try:
        explanation = explain_code(request.code)

        return {
            "code": request.code,
            "explanation": explanation
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Unable to get response from Ollama."
        )