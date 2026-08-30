from backend.rag.retriever import retrieve_documents
from backend.rag.context import build_context
from backend.rag.prompt import build_rag_prompt


question = "What programming languages does Harshith know?"

documents = retrieve_documents(
    question,
    k=5,
    max_distance=1.5,
)

context = build_context(documents)

prompt = build_rag_prompt(
    question,
    context,
)

print("=" * 60)
print("GENERATED RAG PROMPT")
print("=" * 60)

print(prompt)