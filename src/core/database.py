import os
from qdrant_client import QdrantClient
from dotenv import load_dotenv

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")

def get_qdrant_client() -> QdrantClient:
    """
    Initializes and returns a Qdrant client.
    """
    client = QdrantClient(url=QDRANT_URL)
    return client
