
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


def get_gemini_model():

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in .env")

    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-2.5-flash"
    )

    llm = ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0
    )

    return llm


def generate_answer(question, context):

    llm = get_gemini_model()

    prompt = ChatPromptTemplate.from_template("""
    You are a helpful customer support assistant.

    Answer the customer's question using ONLY the
    information provided in the context.

    Rules:
    1. Do not make up information.
    2. Do not use outside knowledge.
    3. If the answer is not available in the context,
       respond exactly:
       I could not find the answer in the document.
    4. Give clear and simple answers.

    Context:
    {context}

    Customer Question:
    {question}

    Answer:
    """)

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response.content


if __name__ == "__main__":

    question = "How can I reset my password?"

    context = """
    Customers can reset their password by visiting
    the login page and clicking Forgot Password.
    They will receive a password reset link by email.
    """

    answer = generate_answer(question, context)

    print("\nGenerated Answer:")
    print(answer)
