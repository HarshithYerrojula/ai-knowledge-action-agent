from backend.rag.retriever import retrieve_documents
from backend.rag.context import build_context
from backend.rag.prompt import build_rag_prompt
from backend.rag.generator import generate_answer


question = "What programming languages does Harshith know?"

documents = retrieve_documents(
    question,
    k=5,
    max_distance=1.5,
)

if not documents:
    print("I couldn't find relevant information in the provided documents.")
else:
    context = build_context(documents)

    prompt = build_rag_prompt(
        question,
        context,
    )

    answer = generate_answer(prompt)

    print("=" * 60)
    print("QUESTION")
    print("=" * 60)
    print(question)

    print("\n" + "=" * 60)
    print("ANSWER")
    print("=" * 60)
    print(answer)