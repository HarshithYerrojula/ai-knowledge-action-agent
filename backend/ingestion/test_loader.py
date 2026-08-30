from loader import load_pdf


pdf_path = "data/documents/Yerrojula Harshith_Resume.pdf"

documents = load_pdf(pdf_path)

print("PDF loaded successfully!")
print(f"Pages loaded: {len(documents)}")

for document in documents:
    print("\n--- Document ---")
    print("Metadata:", document.metadata)
    print("Characters:", len(document.page_content))
    print("Preview:", document.page_content[:200])