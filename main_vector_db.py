import os
from typing import Any, Literal

from dotenv import load_dotenv
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

import src.vector_database.infrastructure.repository_factory as Factory
from src.vector_database.application.collection_creator import CollectionCreator
from src.vector_database.application.embeddings_saver import EmbeddingsSaver
from src.vector_database.application.metadata_getter import MetadataGetter

load_dotenv()

COLLECTION_NAME = os.getenv("COLLECTION_NAME")
QDRANT_URL = os.getenv("QDRANT_URL")
EMBED_MODEL = os.getenv("EMBED_MODEL")
DISTANCE_TYPE = os.getenv("DISTANCE_TYPE")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
VECTOR_DATABASE = os.getenv("VECTOR_DATABASE")

def read_file(path: str) -> str:
    with open(path, "r") as file:
        text = file.read()

    return text


if __name__ == "__main__":
    txt_documents = MetadataGetter.get("./data")
    embed_model = OpenAIEmbeddings(model=EMBED_MODEL)

    repository = Factory.get_repository(
        repo_type=VECTOR_DATABASE, dimension=1024, embed_model=embed_model
    )
    
    collection_creator = CollectionCreator(repository)
    collection_creator.create()

    embedding_saver = EmbeddingsSaver(repository)
    for item in txt_documents:
        text = read_file(item["source"])
        print("Total Characters:", len(text))

        splitter = RecursiveCharacterTextSplitter(chunk_size=350, chunk_overlap=28)
        metadata = item
        chunks_list = splitter.create_documents([text], [metadata])
        print("chunks genereated ", len(chunks_list))

        embedding_saver.save(embeddings=chunks_list)
