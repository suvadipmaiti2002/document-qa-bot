import uuid
from src.utils.pinecone_client import PineconeClient


class VectorStore:
    def __init__(self):
        self.index = PineconeClient().index

    def upsert_vectors(self, chunks: list[str], embeddings: list[list[float]], filename: str) -> None:
        vectors = [
            {
                "id": str(uuid.uuid4()),
                "values": emb,
                "metadata": {"text": chunk, "source": filename}
            }
            for chunk, emb in zip(chunks, embeddings)
        ]
        self.index.upsert(vectors=vectors)

    def query_vectors(self, query_embedding: list[float], top_k: int = 5):
        print("Query embedding:", query_embedding)
        return self.index.query(
            vector=query_embedding,
            top_k=top_k,
            include_metadata=True
        )
