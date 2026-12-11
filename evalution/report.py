
import pandas as pd
from pathlib import Path


INPUT_FILE = Path("evaluation/evaluation_results.csv")
OUTPUT_DIR = Path("evaluation")


def generate_report():

    df = pd.read_csv(INPUT_FILE)

    total = len(df)

    answered = len(df[df["status"] == "Answered"])

    unanswered = len(df[df["status"] == "Unanswered"])

    errors = len(df[df["status"] == "Error"])

    answer_rate = (
        (answered / total) * 100 if total > 0 else 0
    )

    unanswered_questions = df[
        df["status"] == "Unanswered"
    ]

    # Save unanswered questions
    unanswered_questions.to_csv(
        OUTPUT_DIR / "unanswered_questions.csv",
        index=False
    )

    # Save summary report
    with open(
        OUTPUT_DIR / "summary_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("HELP CENTRE ANSWER BOT - EVALUATION REPORT\n")
        file.write("=" * 45 + "\n\n")

        file.write(f"Total Questions: {total}\n")
        file.write(f"Answered: {answered}\n")
        file.write(f"Unanswered: {unanswered}\n")
        file.write(f"Errors: {errors}\n")
        file.write(f"Answer Rate: {answer_rate:.2f}%\n")

    print("\nREPORT GENERATED")
    print("=" * 35)
    print("Total Questions:", total)
    print("Answered:", answered)
    print("Unanswered:", unanswered)
    print("Errors:", errors)
    print(f"Answer Rate: {answer_rate:.2f}%")


if __name__ == "__main__":

    generate_report()
