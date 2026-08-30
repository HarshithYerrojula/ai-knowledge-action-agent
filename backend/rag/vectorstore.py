from langchain_core.documents import Document
from langchain_chroma import Chroma

from backend.rag.embeddings import get_embeddings


def create_vectorstore(documents: list[Document]) -> Chroma:
    """Create a local ChromaDB vector store from documents."""

    embeddings = get_embeddings()

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory="chroma_db",
        collection_name="knowledge_base",
    )

    return vectorstore


def get_vectorstore() -> Chroma:
    """Load the existing local ChromaDB vector store."""

    embeddings = get_embeddings()

    vectorstore = Chroma(
        collection_name="knowledge_base",
        persist_directory="chroma_db",
        embedding_function=embeddings,
    )

    return vectorstore