from fastapi import APIRouter, UploadFile

from src.services.document_service import extract_text
from src.utils.chunking import chunk_text
from src.services.embedding_service import embed_texts
from src.services.vector_store import upsert_vectors

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile):
    print(file.filename)
    file_content = await file.read()
    text = extract_text(file_content)
    chunks = chunk_text(text)

    embeddings = embed_texts(chunks)

    upsert_vectors(chunks, embeddings, file.filename)

    return {"message": "Uploaded successfully"}