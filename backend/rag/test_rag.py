from backend.rag.rag_chain import answer_question


question = "What programming languages does Harshith know?"

answer = answer_question(question)

print("\nQuestion:")
print(question)

print("\nAnswer:")
print(answer)