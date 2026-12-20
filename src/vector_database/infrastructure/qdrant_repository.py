from typing import Any, Literal

from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import FieldCondition, Filter, MatchValue, VectorParams

from src.vector_database.domain.vector_db_repository import VectorDBRepository


class QdrantRepository(VectorDBRepository):
    def __init__(
        self,
        url: str,
        collection_name: str,
        embed_model: Any,
        embed_size: int,
        distance_type: Literal["Cosine", "Euclid", "Dot", "Manhattan"],
    ):
        self.client = QdrantClient(url)
        self.embed_size = embed_size
        self.distance_type = distance_type
        self.embed_model = embed_model
        self.collection_name = collection_name
        self.vector_store = None

    def __get_vector_store(self) -> QdrantVectorStore:
        if not self.vector_store:
            self.vector_store = QdrantVectorStore(
                client=self.client,
                collection_name=self.collection_name,
                embedding=self.embed_model,
                distance=self.distance_type,
            )

        return self.vector_store

    def create(self) -> None:
        vectors_config = VectorParams(size=self.embed_size, distance=self.distance_type)
        self.client.create_collection(
            collection_name=self.collection_name, vectors_config=vectors_config
        )

    def save(self, embeddings: list[Document]) -> None:

        vector_store = self.__get_vector_store()

        vector_store.add_documents(embeddings)

    def query(
        self, query: str, criteria: dict[str, str] | None
    ) -> list[tuple[Document, float]]:

        vector_store = self.__get_vector_store()
        if criteria:
            field_conditions = []
            for key in criteria:
                condition =FieldCondition(
                    key=f"metadata.{key}",  #"metadata." only for LangChain
                    match=MatchValue(value=criteria[key]),
                )
                field_conditions.append(condition)

            filter = Filter(
                must= field_conditions
            )
        else:
            filter = criteria

        return vector_store.similarity_search_with_score(
            query=query, filter=filter, k=3
        )
