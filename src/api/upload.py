from fastapi import APIRouter, UploadFile
from src.services.document_service import DocumentService
from src.utils.chunking import TextChunker
from src.services.embedding_service import EmbeddingService
from src.services.vector_store import VectorStore


class UploadRouter:
    def __init__(self):
        self.router = APIRouter()
        self.document_service = DocumentService()
        self.chunker = TextChunker()
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()
        self.router.add_api_route("/upload", self.upload_file, methods=["POST"])
        self.router.add_api_route("/health", self.health_check, methods=["GET"])

    async def upload_file(self, file: UploadFile):
        print(file.filename)
        file_content = await file.read()
        text = self.document_service.extract_text(file_content)
        chunks = self.chunker.chunk(text)
        embeddings = self.embedding_service.embed_texts(chunks)
        self.vector_store.upsert_vectors(chunks, embeddings, file.filename)
        return {"message": "Uploaded successfully"}

    def health_check(self):
        return {"message": "Health check successful"}
