from typing import Annotated, TypedDict

from langchain_core.messages import (
    BaseMessage,
    SystemMessage,
)

from langgraph.graph import StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

from backend.llm import get_llm

from backend.tools.employee_tools import (
    employee_by_id,
    employees_by_department,
    employees_above_salary,
)
from backend.tools.rag_tools import search_documents


# ============================================================
# 1. DEFINE TOOLS
# ============================================================

tools = [
    search_documents,
    employee_by_id,
    employees_by_department,
    employees_above_salary,
]

# ============================================================
# 2. DEFINE AGENT STATE
# ============================================================

class AgentState(TypedDict):
    """
    Shared state of the LangGraph agent.

    add_messages tells LangGraph to append new messages
    instead of replacing the existing conversation.
    """

    messages: Annotated[list[BaseMessage], add_messages]


# ============================================================
# 3. CREATE LLM WITH TOOLS
# ============================================================

llm = get_llm()

llm_with_tools = llm.bind_tools(tools)


# ============================================================
# 4. AGENT NODE
# ============================================================

def agent_node(state: AgentState):
    """
    Ask the LLM what to do next.

    The LLM can either:
    1. Call a tool
    2. Give a final answer
    """

    system_message = SystemMessage(
        content="""
    You are an AI knowledge and action assistant.

    You have access to uploaded documents and structured employee
    information stored in PostgreSQL.

    IMPORTANT TOOL SELECTION RULES:

    1. search_documents
    Use this for information contained in uploaded documents,
    resumes, PDFs, reports, skills, education, projects,
    experience, certifications, or other document content.

    2. employee_by_id
    Use this ONLY when the user provides an employee ID such
    as E101, E102, E103, etc.
    Never use a person's name as the employee_id.

    3. employees_by_department
    Use this when the user asks for employees belonging to
    a particular department.

    4. employees_above_salary
    Use this when the user asks for employees above a
    particular salary.

    Choose the tool based on the actual information requested.

    If the question is about Harshith's resume, skills, education,
    projects, or other personal document information, use
    search_documents.

    Do not invent information.

    After receiving a tool result, answer the user's question
    clearly and accurately.
    """
    )
    

    messages = [
        system_message,
        *state["messages"],
    ]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response]
    }


# ============================================================
# 5. CREATE STATE GRAPH
# ============================================================

graph = StateGraph(AgentState)


# ============================================================
# 6. ADD NODES
# ============================================================

graph.add_node(
    "agent",
    agent_node,
)

graph.add_node(
    "tools",
    ToolNode(tools),
)


# ============================================================
# 7. SET ENTRY POINT
# ============================================================

graph.set_entry_point("agent")


# ============================================================
# 8. AGENT → TOOLS OR END
# ============================================================

graph.add_conditional_edges(
    "agent",
    tools_condition,
)


# ============================================================
# 9. TOOLS → AGENT
# ============================================================

graph.add_edge(
    "tools",
    "agent",
)


# ============================================================
# 10. COMPILE GRAPH
# ============================================================

agent = graph.compile()