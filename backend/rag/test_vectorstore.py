from backend.ingestion.loader import load_pdf
from backend.ingestion.chunker import chunk_documents
from backend.rag.vectorstore import create_vectorstore


pdf_path = "data/documents/Yerrojula Harshith_Resume.pdf"


# 1. Load PDF
documents = load_pdf(pdf_path)

print(f"Loaded pages: {len(documents)}")


# 2. Chunk documents
chunks = chunk_documents(documents)

print(f"Created chunks: {len(chunks)}")


# 3. Create vector store
vectorstore = create_vectorstore(chunks)

print("ChromaDB vector store created successfully!")