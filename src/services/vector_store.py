import uuid
from src.utils.pinecone_client import index

def upsert_vectors(chunks, embeddings, filename):
    vectors = []

    for chunk, emb in zip(chunks, embeddings):
        vectors.append({
            "id": str(uuid.uuid4()),
            "values": emb,
            "metadata": {
                "text": chunk,
                "source": filename
            }
        })

    index.upsert(vectors=vectors)


def query_vectors(query_embedding, top_k=2):
    print("Query embedding:", query_embedding)
    return index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )