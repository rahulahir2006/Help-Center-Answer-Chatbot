
from langchain_chroma import Chroma

from src.embeddings import get_embedding_model


def get_retriever():

    # Load embedding model
    embedding_model = get_embedding_model()

    # Load existing ChromaDB
    vector_store = Chroma(
        collection_name="help_centre_articles",
        persist_directory="./chroma_db",
        embedding_function=embedding_model
    )

    # Create retriever
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": 4
        }
    )

    return retriever


def retrieve_documents(question):

    retriever = get_retriever()

    results = retriever.invoke(question)

    print(f"\nQuestion: {question}")
    print(f"Retrieved chunks: {len(results)}")

    for i, doc in enumerate(results):

        print(f"\n--- Result {i + 1} ---")
        print("Source:", doc.metadata.get("source"))
        print("Content:", doc.page_content)

    return results


if __name__ == "__main__":

    question = "How can I reset my password?"

    retrieve_documents(question)
