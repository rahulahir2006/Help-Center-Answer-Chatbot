
import pandas as pd
from pathlib import Path

from src.rag_pipeline import ask_question


# File paths
INPUT_FILE = "data/questions.csv"
OUTPUT_DIR = Path("evaluation")

OUTPUT_DIR.mkdir(exist_ok=True)


def evaluate_questions():

    # Read questions
    df = pd.read_csv(INPUT_FILE)

    results = []

    print(f"Total questions: {len(df)}")

    for index, row in df.iterrows():

        question_id = row["id"]
        question = row["question"]

        print(f"\nProcessing {question_id}: {question}")

        try:

            # Generate RAG answer
            response = ask_question(question)

            answer = response["answer"]
            sources = response["sources"]

            # Classify response
            if (
                answer.strip()
                == "I could not find the answer in the document."
            ):
                status = "Unanswered"
            else:
                status = "Answered"

            results.append({
                "id": question_id,
                "question": question,
                "answer": answer,
                "sources": ", ".join(sources),
                "status": status
            })

            print("Status:", status)

        except Exception as e:

            results.append({
                "id": question_id,
                "question": question,
                "answer": str(e),
                "sources": "",
                "status": "Error"
            })

            print("Error:", e)

    # Create results dataframe
    results_df = pd.DataFrame(results)

    # Save complete results
    results_df.to_csv(
        OUTPUT_DIR / "evaluation_results.csv",
        index=False
    )

    print("\nEvaluation completed!")

    print("\nSummary:")
    print(results_df["status"].value_counts())

    return results_df


if __name__ == "__main__":

    evaluate_questions()
