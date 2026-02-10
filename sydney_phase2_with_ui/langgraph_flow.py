from langgraph.graph import StateGraph, END
from typing import TypedDict
from post_generator import generate_post


class PostState(TypedDict):
    topic: str
    platform: str
    length: str
    content: str


def generate_node(state: PostState):
    content = generate_post(
        topic=state["topic"],
        platform=state["platform"],
        length=state["length"]
    )

    return {
        "content": content
    }


def build_graph():
    workflow = StateGraph(PostState)

    workflow.add_node("generate", generate_node)
    workflow.set_entry_point("generate")
    workflow.add_edge("generate", END)

    return workflow.compile()
