from typing import Annotated, TypedDict, Optional
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    is_input_blocked: bool
    input_block_reason: Optional[str]
    final_response: Optional[str]