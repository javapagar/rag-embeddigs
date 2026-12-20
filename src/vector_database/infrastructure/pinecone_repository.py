from typing import Any, Literal

from langchain_core.documents import Document
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec

from src.vector_database.domain.vector_db_repository import VectorDBRepository


class PineconeRepository(VectorDBRepository):
    def __init__(
        self,
        api_key: str,
        index_name: str,
        embed_model: Any,
        dimension: int,
        metric: Literal["Cosine", "Euclid", "Dot", "Manhattan"],
    ):
        self.client = Pinecone(api_key=api_key)
        self.dimension = dimension
        self.metric = self.__translate_metric(metric)
        self.embed_model = embed_model
        self.index_name = index_name
        self.vector_store = None

    def __get_vector_store(self) -> PineconeVectorStore:
        if not self.vector_store:
            self.vector_store = PineconeVectorStore(
                embedding=self.embed_model, index=self.client.Index(self.index_name)
            )

        return self.vector_store

    def __translate_metric(self, metric:str) -> str:
        if metric == "Cosine":
            return "cosine"
        elif metric == "Euclid":
            return "euclidean"
        elif metric == "Dot":
            return "dotproduct"
        else:
            raise ValueError(f"Metric {metric} not implemented")

    def create(self) -> None:
        spec_serverless = ServerlessSpec(cloud="aws", region="us-east-1")
        self.client.create_index(
            name=self.index_name,
            spec=spec_serverless,
            dimension=self.dimension,
            metric=self.metric,
        )

    def save(self, embeddings: list[Document]) -> None:

        vector_store = self.__get_vector_store()

        vector_store.add_documents(embeddings)

    def query(
        self, query: str, criteria: dict[str, str] | None
    ) -> list[tuple[Document, float]]:

        vector_store = self.__get_vector_store()
        if criteria:
            filter = {}
            for key in criteria:
                filter.update(
                    {
                        key: {"$eq": criteria[key]}
                    }
                )
               
        else:
            filter = criteria

        return vector_store.similarity_search_with_score(
            query=query, filter=filter, k=3
        )
