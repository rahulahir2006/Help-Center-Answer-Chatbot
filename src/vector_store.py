
from langchain_chroma import Chroma

from src.document_loader import load_documents
from src.text_splitter import split_documents
from src.embeddings import get_embedding_model


def create_vector_store():

    # Step 1: Load articles
    documents = load_documents()

    # Step 2: Split articles into chunks
    chunks = split_documents(documents)

    # Step 3: Load embedding model
    embedding_model = get_embedding_model()

    # Step 4: Store chunks and embeddings
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="./chroma_db",
        collection_name="help_centre_articles"
    )

    print("\nVector database created successfully!")
    print(f"Total chunks stored: {len(chunks)}")

    return vector_store


if __name__ == "__main__":

    create_vector_store()
