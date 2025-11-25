from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .chatbot import ask_question
import os

os.environ["LANGSMITH_TRACING"] = "true"

app = FastAPI(title="RAG Chatbot API")

class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str

@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    try:
        result = ask_question((request.question))
        return AskResponse(answer=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))