
from src.retriever import get_retriever
from src.gemini_llm import generate_answer


FALLBACK_MESSAGE = "I could not find the answer in the document."


def ask_question(question):

    # Step 1: Retrieve relevant documents
    retriever = get_retriever()

    retrieved_docs = retriever.invoke(question)

    # Step 2: Check retrieval results
    if not retrieved_docs:
        return {
            "question": question,
            "answer": FALLBACK_MESSAGE,
            "sources": []
        }

    # Step 3: Prepare context
    context_parts = []

    for doc in retrieved_docs:

        source = doc.metadata.get("source", "Unknown")

        context_parts.append(
            f"Source: {source}\n"
            f"Content: {doc.page_content}"
        )

    context = "\n\n".join(context_parts)

    # Step 4: Generate Gemini answer
    answer = generate_answer(
        question=question,
        context=context
    )

    # Step 5: Collect source citations
    sources = list(set(
        doc.metadata.get("source", "Unknown")
        for doc in retrieved_docs
    ))

    # Step 6: Return result
    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = input("Ask your question: ")

    result = ask_question(question)

    print("\nQuestion:", result["question"])

    print("\nAnswer:")
    print(result["answer"])

    print("\nSources:")

    for source in result["sources"]:
        print("-", source)
