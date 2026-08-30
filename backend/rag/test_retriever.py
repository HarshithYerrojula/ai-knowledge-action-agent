from backend.rag.retriever import retrieve_documents


query = "What is Harshith's favorite cricket team?"

documents = retrieve_documents(
    query,
    k=5,
    max_distance=1.5,
)

print(f"Retrieved documents after filtering: {len(documents)}")

for i, document in enumerate(documents, start=1):

    print("\n" + "=" * 60)
    print(f"RESULT {i}")
    print("=" * 60)

    print(f"Source: {document.metadata.get('source')}")
    print(f"Page: {document.metadata.get('page')}")

    print("\nContent:")
    print(document.page_content)