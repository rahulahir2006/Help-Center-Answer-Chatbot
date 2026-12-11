
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Total documents: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")

    return chunks


if __name__ == "__main__":

    from src.documents_loader import load_documents

    documents = load_documents()

    chunks = split_documents(documents)

    for i, chunk in enumerate(chunks[:5]):

        print(f"\n--- Chunk {i + 1} ---")
        print("Source:", chunk.metadata["source"])
        print("Content:", chunk.page_content)
