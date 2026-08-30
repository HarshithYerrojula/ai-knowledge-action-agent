from backend.rag.retriever import retrieve_documents
from backend.llm import get_llm


def answer_question(question: str) -> str:
    """
    Retrieve relevant documents and generate
    an answer grounded in those documents.
    """

    # Step 1: Retrieve relevant documents
    documents = retrieve_documents(question, k=3)

    # Step 2: Build context from retrieved documents
    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    # Step 3: Create the prompt
    prompt = f"""
You are a helpful AI assistant.

Answer the user's question using ONLY the information
provided in the context below.

If the answer cannot be found in the context,
say: "I don't know based on the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""

    # Step 4: Get the LLM
    llm = get_llm()

    # Step 5: Generate answer
    response = llm.invoke(prompt)

    return response.content