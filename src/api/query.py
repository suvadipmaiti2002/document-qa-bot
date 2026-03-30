from fastapi import APIRouter
from pydantic import BaseModel
from src.services.rag_service import generate_answer

router = APIRouter()

class QueryRequest(BaseModel):
    query: str

@router.post("/ask")
def ask(req: QueryRequest):
    return {"answer": generate_answer(req.query)}