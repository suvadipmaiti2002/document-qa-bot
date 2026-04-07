from google import genai
from src.config import AppConfig
from src.services.embedding_service import EmbeddingService
from src.services.vector_store import VectorStore


class RAGService:
    def __init__(self):
        self.client = genai.Client(api_key=AppConfig.GEMINI_API_KEY)
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()
        self.model = "gemini-2.5-flash"

    def generate_answer(self, query: str) -> dict:
        query_embedding = self.embedding_service.embed_query(query)
        results = self.vector_store.query_vectors(query_embedding)
        print("Results:", results)

        matches = [
            {
                "score": match.get("score"),
                "source": (match.get("metadata") or {}).get("source"),
                "text": (match.get("metadata") or {}).get("text"),
            }
            for match in (results.get("matches") or [])
        ]
        context = "\n".join(
            match["metadata"]["text"] for match in results["matches"]
        )
        print("Context:", context)

        prompt = f"""
    You are a helpful assistant.

    Use ONLY relevant information from the context.
    Ignore unrelated or conflicting data.
    If the context does not contain the answer, say:
    "I couldn't find relevant information."

    Context:
    {context}

    Question:
    {query}
    """
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )
        print("Response:", response)
        return {"answer": response.text, "matches": matches}
