from abc import ABC, abstractmethod
from typing import Any


class VectorDBRepository(ABC):
    @abstractmethod
    def create(self) -> None: ...

    @abstractmethod
    def save(self, embeddings: list[Any]) -> None: ...

    @abstractmethod
    def query(self, query:str, criteria: dict[str, str]) -> list[Any]: ...
