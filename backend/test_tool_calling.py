from backend.llm import get_llm
from backend.tools.employee_tools import (
    employee_by_id,
    employees_by_department,
    employees_above_salary,
)
from langchain_core.messages import ToolMessage


tools = [
    employee_by_id,
    employees_by_department,
    employees_above_salary,
]

llm = get_llm()
llm_with_tools = llm.bind_tools(tools)

question = "What is the information of employee E101?"

# --------------------------------------------------
# 1. Ask the LLM
# --------------------------------------------------

response = llm_with_tools.invoke(question)

print("=" * 60)
print("LLM TOOL CALL")
print("=" * 60)

print(response.tool_calls)


# --------------------------------------------------
# 2. Execute the requested tool
# --------------------------------------------------

tool_call = response.tool_calls[0]

tool_name = tool_call["name"]
tool_args = tool_call["args"]
tool_call_id = tool_call["id"]

tool_map = {
    tool.name: tool
    for tool in tools
}

tool = tool_map[tool_name]

tool_result = tool.invoke(tool_args)

print("\n" + "=" * 60)
print("TOOL RESULT")
print("=" * 60)

print(tool_result)


# --------------------------------------------------
# 3. Send tool result back to the LLM
# --------------------------------------------------

tool_message = ToolMessage(
    content=str(tool_result),
    tool_call_id=tool_call_id,
)

final_response = llm_with_tools.invoke(
    [
        ("human", question),
        response,
        tool_message,
    ]
)


# --------------------------------------------------
# 4. Final answer
# --------------------------------------------------

print("\n" + "=" * 60)
print("FINAL ANSWER")
print("=" * 60)

print(final_response.content)