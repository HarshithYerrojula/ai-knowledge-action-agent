def build_rag_prompt(question: str, context: str) -> str:
    """Build a grounded prompt using retrieved context."""

    return f"""
You are a helpful AI assistant.

Answer the user's question using ONLY the information provided in the context below.

If the answer cannot be found in the context, say:
"I couldn't find that information in the provided documents."

Do not invent or assume information that is not present in the context.

--- CONTEXT ---
{context}
--- END CONTEXT ---

USER QUESTION:
{question}

ANSWER:
""".strip()