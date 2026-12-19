import os

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai.embeddings import OpenAIEmbeddings

from src.vector_database.infrastructure.qdrant_repository import QdrantRepository

load_dotenv()

COLLECTION_NAME = os.getenv("COLLECTION_NAME")
QDRANT_URL = os.getenv("QDRANT_URL")
EMBED_MODEL = os.getenv("EMBED_MODEL")
DISTANCE_TYPE = os.getenv("DISTANCE_TYPE")


def print_query_response(response: list[tuple[Document, float]]):
    print("****************************************************)")
    for item in response:
        print("Score: ", item[1])
        print(item[0])

    print("****************************************************)")


if __name__ == "__main__":
    embed_model = OpenAIEmbeddings(model=EMBED_MODEL)

    repository = QdrantRepository(
        url=QDRANT_URL,
        collection_name=COLLECTION_NAME,
        embed_model=embed_model,
        embed_size=1024,
        distance_type=DISTANCE_TYPE,
    )

    questions = [
        {"question": "¿Cómo puedo llevar habitos de vida saludable?", "filter": None},
        {"question": "¿por qué el clima a aumentado su temperatura?", "filter": None},
        {"question": "¿Qúe puedo comer hoy?", "filter": {"category": "cocina"}},
        {"question": "¿cómo puedo crear una clave segura?", "filter": None},
        {"question": "¿qué es el ritmo", "filter": {"category": "musica"}},
    ]

    for question in questions:
        response = repository.query(query=question["question"], criteria=question["filter"])
        print(question)
        print_query_response(response)
