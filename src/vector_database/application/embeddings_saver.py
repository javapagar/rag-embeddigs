from typing import Any

from src.vector_database.domain.vector_db_repository import VectorDBRepository


class EmbeddingsSaver:
    def __init__(self, vector_db_repository: VectorDBRepository):
        self.repository = vector_db_repository

    def save(self, embeddings:list[Any]) -> None:
        self.repository.save(embeddings)
