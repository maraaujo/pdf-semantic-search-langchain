import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector


load_dotenv()

PDF_PATH = "document.pdf"
COLLECTION_NAME = "pdf_documents"
DATABASE_URL = os.getenv("DATABASE_URL")


def main():
    print("Lendo PDF...")

    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    print(f"Páginas carregadas: {len(documents)}")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    print(f"Chunks criados: {len(chunks)}")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    print("Salvando no PostgreSQL com pgVector...")

    PGVector.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        connection=DATABASE_URL,
        pre_delete_collection=True
    )

    print("Ingestão finalizada!")


if __name__ == "__main__":
    main()