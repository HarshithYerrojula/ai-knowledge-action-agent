import pymupdf
from langchain_core.documents import Document


def load_pdf(file_path: str) -> list[Document]:
    """Load a PDF and return one Document per page."""

    pdf = pymupdf.open(file_path)

    documents = []

    for page_number, page in enumerate(pdf):
        text = page.get_text()

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": file_path,
                        "page": page_number + 1,
                    },
                )
            )

    pdf.close()

    return documents