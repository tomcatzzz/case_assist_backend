# graph.py
from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from mistral_llm import call_mistral

class ChatState(TypedDict):
    messages: List[dict]
    response: str


def llm_node(state: ChatState) -> ChatState:
    answer = call_mistral(state["messages"])
    state["response"] = answer
    return state


def build_graph():
    graph = StateGraph(ChatState)

    graph.add_node("mistral_llm", llm_node)
    graph.set_entry_point("mistral_llm")
    graph.add_edge("mistral_llm", END)

    return graph.compile()

