from src.vector_database.domain.vector_db_repository import VectorDBRepository


class CollectionCreator:
    def __init__(self, vector_db_repository: VectorDBRepository):
        self.repository = vector_db_repository

    def create(self) -> None:
        self.repository.create()
