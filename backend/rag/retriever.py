from backend.rag.vectorstore import get_vectorstore


def retrieve_documents(
    query: str,
    k: int = 5,
    max_distance: float = 1.5,
):
    """Retrieve relevant documents using semantic similarity."""

    vectorstore = get_vectorstore()

    results = vectorstore.similarity_search_with_score(
        query,
        k=k,
    )

    filtered_documents = [
        document
        for document, distance in results
        if distance <= max_distance
    ]

    return filtered_documents