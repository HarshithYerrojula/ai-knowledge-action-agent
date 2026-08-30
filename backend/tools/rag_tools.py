from langchain_core.tools import tool

from backend.rag.retriever import retrieve_documents


@tool
def search_documents(query: str) -> str:
    """
    Search uploaded documents such as resumes, PDFs, and reports.

    Use this tool for questions about:
    - a person's skills
    - education
    - projects
    - experience
    - resume information
    - information contained in uploaded documents

    Use this when the answer is likely to be in the uploaded documents.
    """

    documents = retrieve_documents(
        query=query,
        k=5,
    )

    if not documents:
        return "No relevant information was found in the provided documents."

    results = []

    for i, document in enumerate(documents, start=1):

        source = document.metadata.get(
            "source",
            "Unknown source",
        )

        page = document.metadata.get(
            "page",
            "Unknown page",
        )

        results.append(
            f"""
Document {i}
Source: {source}
Page: {page}

Content:
{document.page_content}
"""
        )

    return "\n".join(results)