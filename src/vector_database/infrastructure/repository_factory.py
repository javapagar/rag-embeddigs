import os
from typing import Any, Literal

from dotenv import load_dotenv

from src.vector_database.infrastructure.pinecone_repository import PineconeRepository
from src.vector_database.infrastructure.qdrant_repository import QdrantRepository

load_dotenv()

COLLECTION_NAME = os.getenv("COLLECTION_NAME")
QDRANT_URL = os.getenv("QDRANT_URL")
EMBED_MODEL = os.getenv("EMBED_MODEL")
DISTANCE_TYPE = os.getenv("DISTANCE_TYPE")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")


def get_repository(
    repo_type: Literal["pinecone", "qdrant"], dimension: int, embed_model: Any
):

    if repo_type == "pinecone":
        return PineconeRepository(
            api_key=PINECONE_API_KEY,
            index_name=COLLECTION_NAME,
            embed_model=embed_model,
            dimension=dimension,
            metric=DISTANCE_TYPE,
        )
    elif repo_type == "qdrant":
        return QdrantRepository(
            url=QDRANT_URL,
            collection_name=COLLECTION_NAME,
            embed_model=embed_model,
            embed_size=dimension,
            distance_type=DISTANCE_TYPE,
        )

    else:
        raise ValueError(f"Vector database {repo_type} not implemented")
