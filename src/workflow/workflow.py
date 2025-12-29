from pydantic import HttpUrl
from typing import TypedDict
from langgraph.graph import StateGraph, START, END, MessagesState

from workflow.prep_steps.extract_image import extract_inmate_info
from workflow.prep_steps.image_to_base64 import image_to_base64
from workflow.prep_steps.prison_lookup import prison_lookup
from workflow.verifier_agent import verify_inmate


class InputState(TypedDict):
    """Input state schema for the IV Verifier workflow."""

    img_url: HttpUrl
    user_input: str


class OutputState(TypedDict):
    """Output state schema for the IV Verifier workflow."""

    graph_output: str


class OverallState(TypedDict):
    """Overall state schema for the IV Verifier workflow."""

    inmate_info: dict
    prison_info: dict
    img_url: HttpUrl
    img_base64: str
    user_input: str
    messages: MessagesState


builder = StateGraph(OverallState, input_schema=InputState, output_schema=OutputState)

# -- Nodes --
builder.add_node("image_to_base64", image_to_base64)
builder.add_node("image_to_info", extract_inmate_info)
builder.add_node("prison_lookup", prison_lookup)
builder.add_node("verifier_agent", verify_inmate)

# -- Edges --
builder.add_edge(START, "image_to_base64")
builder.add_edge("image_to_base64", "image_to_info")
builder.add_edge("image_to_info", "prison_lookup")
builder.add_edge("prison_lookup", "verifier_agent")
builder.add_edge("verifier_agent", END)

iv_verifier_workflow = builder.compile()
