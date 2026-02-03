from typing import TypedDict

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import END, StateGraph


class GraphState(TypedDict):
    topic: str
    summary: str


def _summarize(state: GraphState) -> GraphState:
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "你是一个简洁的助理。"),
            ("human", "用一句话总结这个主题：{topic}"),
        ]
    )
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
    chain = prompt | model | StrOutputParser()
    summary = chain.invoke({"topic": state["topic"]})
    return {"topic": state["topic"], "summary": summary}


def run_simple_graph() -> None:
    builder = StateGraph(GraphState)
    builder.add_node("summarize", _summarize)
    builder.set_entry_point("summarize")
    builder.add_edge("summarize", END)

    graph = builder.compile()
    result = graph.invoke({"topic": "LangGraph 的核心能力"})
    print(result["summary"])
