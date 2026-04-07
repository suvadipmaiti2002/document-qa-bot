import os
from dotenv import load_dotenv

load_dotenv()


class AppConfig:
    PINECONE_API_KEY: str = os.getenv("PINECONE_API_KEY")
    INDEX_NAME: str = os.getenv("PINECONE_INDEX")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY")
