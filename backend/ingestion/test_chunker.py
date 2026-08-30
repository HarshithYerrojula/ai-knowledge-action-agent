from loader import load_pdf
from chunker import chunk_documents


pdf_path = "data/documents/Yerrojula Harshith_Resume.pdf"

documents = load_pdf(pdf_path)
chunks = chunk_documents(documents)

print("Chunking successful!")
print(f"Original pages: {len(documents)}")
print(f"Total chunks: {len(chunks)}")

for i, chunk in enumerate(chunks[:5]):
    print(f"\n--- Chunk {i + 1} ---")
    print("Metadata:", chunk.metadata)
    print("Characters:", len(chunk.page_content))
    print("Preview:")
    print(chunk.page_content[:300])