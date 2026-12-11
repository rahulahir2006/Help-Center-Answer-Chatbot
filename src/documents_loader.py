
from pathlib import Path
from langchain_core.documents import Document


def load_documents(data_path="data/articles"):

    documents = []

    folder_path = Path(data_path)

    if not folder_path.exists():
        raise FileNotFoundError(
            f"Articles folder not found: {folder_path}"
        )

    # Read all TXT and Markdown files
    files = list(folder_path.glob("*.txt"))
    files += list(folder_path.glob("*.md"))

    for file_path in files:

        try:
            content = file_path.read_text(
                encoding="utf-8"
            ).strip()

            if not content:
                print(f"Skipping empty file: {file_path.name}")
                continue

            document = Document(
                page_content=content,
                metadata={
                    "source": file_path.name,
                    "file_path": str(file_path)
                }
            )

            documents.append(document)

        except Exception as e:
            print(f"Error loading {file_path.name}: {e}")

    print(f"Total documents loaded: {len(documents)}")

    return documents


if __name__ == "__main__":

    docs = load_documents()

    for doc in docs[:3]:
        print("\nSource:", doc.metadata["source"])
        print("Content:", doc.page_content[:200])
