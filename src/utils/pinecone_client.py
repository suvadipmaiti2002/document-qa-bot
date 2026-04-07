from pinecone import Pinecone
from src.config import AppConfig


class PineconeClient:
    def __init__(self):
        pc = Pinecone(api_key=AppConfig.PINECONE_API_KEY)
        self.index = pc.Index(AppConfig.INDEX_NAME)
