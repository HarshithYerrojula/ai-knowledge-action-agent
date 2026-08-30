from backend.rag.retriever import retrieve_documents
from backend.rag.context import build_context


query = "What programming languages does Harshith know?"

documents = retrieve_documents(
    query,
    k=5,
    max_distance=1.5,
)

context = build_context(documents)

print("=" * 60)
print("GENERATED CONTEXT")
print("=" * 60)

print(context)