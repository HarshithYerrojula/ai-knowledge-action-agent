from backend.llm import get_llm


def generate_answer(prompt: str) -> str:
    """Generate an answer using the configured LLM."""

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content