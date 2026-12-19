import os

from dotenv import load_dotenv
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.vector_database.application.metadata_getter import MetadataGetter
from src.vector_database.infrastructure.qdrant_repository import QdrantRepository

load_dotenv()

COLLECTION_NAME = os.getenv("COLLECTION_NAME")
QDRANT_URL = os.getenv("QDRANT_URL")
EMBED_MODEL = os.getenv("EMBED_MODEL")
DISTANCE_TYPE = os.getenv("DISTANCE_TYPE")

def read_file(path: str) -> str:
    with open(path, "r") as file:
        text = file.read()

    return text


if __name__ == "__main__":
    txt_documents = MetadataGetter.get("./data")
    embed_model = OpenAIEmbeddings(model=EMBED_MODEL)

    repository = QdrantRepository(
        url=QDRANT_URL,
        collection_name=COLLECTION_NAME,
        embed_model=embed_model,
        embed_size=1024,
        distance_type=DISTANCE_TYPE,
    )

    repository.create()

    for item in txt_documents:
        text = read_file(item["source"])
        print("Total Characters:", len(text))

        splitter = RecursiveCharacterTextSplitter(chunk_size=350, chunk_overlap=28)
        metadata = item
        chunks_list = splitter.create_documents([text], [metadata])
        print("chunks genereated ", len(chunks_list))

        repository.save(embeddings=chunks_list)
