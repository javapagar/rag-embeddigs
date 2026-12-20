from typing import Any

from src.vector_database.domain.vector_db_repository import VectorDBRepository


class VectorSearcher:
    def __init__(self, vector_db_repository: VectorDBRepository):
        self.repository = vector_db_repository

    def search(self, query:str, criteria:dict[str,str]) -> list[Any]:
        return self.repository.query(query, criteria)
