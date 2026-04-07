from google import genai
from src.config import GEMINI_API_KEY
from src.services.embedding_service import embed_query
from src.services.vector_store import query_vectors

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_answer(query: str):
    query_embedding = embed_query(query)
    # for m in client.models.list():
    #     print(m.name)
    results = query_vectors(query_embedding)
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

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    print("Response:", response)
    return {"answer": response.text, "matches": matches}