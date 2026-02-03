from typing import Annotated, TypedDict

from langchain_core.messages import BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

from tools import get_current_city, multiply


class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def _agent_node(state: AgentState) -> AgentState:
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
    tools = [multiply, get_current_city]
    model = model.bind_tools(tools)
    response = model.invoke(state["messages"])
    return {"messages": [response]}


def run_agent_graph() -> None:
    builder = StateGraph(AgentState)
    builder.add_node("agent", _agent_node)
    builder.add_node("tools", ToolNode([multiply, get_current_city]))
    builder.set_entry_point("agent")

    builder.add_conditional_edges("agent", tools_condition)
    builder.add_edge("tools", "agent")
    builder.add_edge("agent", END)

    graph = builder.compile()
    result = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=(
                        "请先告诉我当前城市，然后计算 7 * 9。"
                    )
                )
            ]
        }
    )
    print(result["messages"][-1].content)
