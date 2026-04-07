from fastapi import APIRouter
from pydantic import BaseModel
from src.services.rag_service import RAGService


class QueryRequest(BaseModel):
    query: str


class QueryRouter:
    def __init__(self):
        self.router = APIRouter()
        self.rag_service = RAGService()
        self.router.add_api_route("/ask", self.ask, methods=["POST"])

    def ask(self, req: QueryRequest):
        return {"data": self.rag_service.generate_answer(req.query)}
