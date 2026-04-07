from google import genai
from src.config import GEMINI_API_KEY
from google.genai import types
client = genai.Client(api_key=GEMINI_API_KEY)

def embed_texts(texts: list[str]):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
        config=types.EmbedContentConfig(output_dimensionality=768)
    )
    emb = response.embeddings[0].values
    print("Embedding length:", len(emb)) 
    return [emb.values for emb in response.embeddings]

def embed_query(query: str):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=query,
        config=types.EmbedContentConfig(output_dimensionality=768)
    )
    emb = response.embeddings[0].values
    print("Embedding length:", len(emb)) 
    return emb