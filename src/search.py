import os
from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector


load_dotenv()

COLLECTION_NAME = "pdf_documents"
DATABASE_URL = os.getenv("DATABASE_URL")


def get_vector_store():
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    return PGVector(
        embeddings=embeddings,
        collection_name=COLLECTION_NAME,
        connection=DATABASE_URL
    )


def search_documents(question: str, k: int = 10):
    vector_store = get_vector_store()

    return vector_store.similarity_search_with_score(
        question,
        k=k
    )