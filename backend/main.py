from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from ollama_service import explain_code
from database import engine
from models import Base, CodeHistory
from sqlalchemy.orm import Session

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
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Unable to get response from Ollama."
        )

    try:
        with Session(engine) as db:
            history = CodeHistory(
                code=request.code,
                explanation=explanation
            )

            db.add(history)
            db.commit()
            db.refresh(history)

            return {
                "id": history.id,
                "code": history.code,
                "explanation": history.explanation,
                "created_at": history.created_at
            }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to save history in MySQL."
        )


@app.get("/api/code/history")
def get_history():
    with Session(engine) as db:
        records = db.query(CodeHistory).order_by(
            CodeHistory.id.desc()
        ).all()

        return [
            {
                "id": record.id,
                "code": record.code,
                "explanation": record.explanation,
                "created_at": record.created_at
            }
            for record in records
        ]

@app.delete("/api/code/history/{history_id}")
def delete_history(history_id: int):
    with Session(engine) as db:
        record = db.get(CodeHistory, history_id)

        if not record:
            raise HTTPException(
                status_code=404,
                detail="History not found"
            )

        db.delete(record)
        db.commit()

        return {
            "message": "History deleted successfully",
            "deleted_id": history_id
        }