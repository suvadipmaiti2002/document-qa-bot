from google import genai
from google.genai import types
from src.config import AppConfig


class EmbeddingService:
    def __init__(self):
        self.client = genai.Client(api_key=AppConfig.GEMINI_API_KEY)
        self.model = "gemini-embedding-001"
        self.dimensions = 768

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        response = self.client.models.embed_content(
            model=self.model,
            contents=texts,
            config=types.EmbedContentConfig(output_dimensionality=self.dimensions)
        )
        print("Embedding length:", len(response.embeddings[0].values))
        return [emb.values for emb in response.embeddings]

    def embed_query(self, query: str) -> list[float]:
        response = self.client.models.embed_content(
            model=self.model,
            contents=query,
            config=types.EmbedContentConfig(output_dimensionality=self.dimensions)
        )
        emb = response.embeddings[0].values
        print("Embedding length:", len(emb))
        return emb
