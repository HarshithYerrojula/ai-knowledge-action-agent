from backend.llm import get_llm


llm = get_llm()

response = llm.invoke(
    "Explain RAG in one simple sentence."
)

print("LLM response:")
print(response.content)