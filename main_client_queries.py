import os

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai.embeddings import OpenAIEmbeddings

import src.vector_database.infrastructure.repository_factory as Factory
from src.vector_database.application.vector_searcher import VectorSearcher

load_dotenv()

COLLECTION_NAME = os.getenv("COLLECTION_NAME")
QDRANT_URL = os.getenv("QDRANT_URL")
EMBED_MODEL = os.getenv("EMBED_MODEL")
DISTANCE_TYPE = os.getenv("DISTANCE_TYPE")
VECTOR_DATABASE = os.getenv("VECTOR_DATABASE")


def print_query_response(response: list[tuple[Document, float]]):
    print("****************************************************)")
    for item in response:
        print("Score: ", item[1])
        print(item[0])

    print("****************************************************)")


if __name__ == "__main__":
    questions = [
            {"question": "¿Cómo puedo llevar habitos de vida saludable?", "filter": None},
            {"question": "¿por qué el clima a aumentado su temperatura?", "filter": None},
            {"question": "¿Qúe puedo comer hoy?", "filter": {"category": "cocina"}},
            {"question": "¿cómo puedo crear una clave segura?", "filter": None},
            {"question": "¿qué es el ritmo", "filter": {"category": "musica"}},
        ]
    
    embed_model = OpenAIEmbeddings(model=EMBED_MODEL)

    repository = Factory.get_repository(
        repo_type=VECTOR_DATABASE, dimension=1024, embed_model=embed_model
    )

    vector_searcher = VectorSearcher(repository)

    for question in questions:
        response = vector_searcher.search(query=question["question"], criteria=question["filter"])
        print(question)
        print_query_response(response)
