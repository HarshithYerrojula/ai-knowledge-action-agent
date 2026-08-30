from langchain_core.messages import HumanMessage

from backend.agent import agent


question = "What programming languages does Harshith know?"

response = agent.invoke(
    {
        "messages": [
            HumanMessage(content=question)
        ]
    }
)


print("=" * 60)
print("QUESTION")
print("=" * 60)
print(question)


print("\n" + "=" * 60)
print("MESSAGE FLOW")
print("=" * 60)


for i, message in enumerate(response["messages"], start=1):

    print(f"\nMESSAGE {i}")
    print("-" * 60)

    print("TYPE:", type(message).__name__)
    print("CONTENT:")
    print(repr(message.content))

    if getattr(message, "tool_calls", None):
        print("TOOL CALLS:")
        print(message.tool_calls)

    if hasattr(message, "tool_call_id"):
        print("TOOL CALL ID:")
        print(message.tool_call_id)