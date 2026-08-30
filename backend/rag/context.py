from langchain_core.documents import Document


def build_context(documents: list[Document]) -> str:
    """Build a text context from retrieved documents."""

    if not documents:
        return ""

    context_parts = []

    for i, document in enumerate(documents, start=1):
        source = document.metadata.get("source", "Unknown source")
        page = document.metadata.get("page", "Unknown page")

        context_parts.append(
            f"""Document {i}
Source: {source}
Page: {page}

{document.page_content}
"""
        )

    return "\n\n".join(context_parts)