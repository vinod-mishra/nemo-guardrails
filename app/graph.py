from langgraph.graph import StateGraph, START, END
from app.state import AgentState
from app.nodes import input_guardrail_node, agent_node, output_guardrail_node

def build_graph():
    workflow = StateGraph(AgentState)

    # Add Nodes
    workflow.add_node("input_guardrail", input_guardrail_node)
    workflow.add_node("agent", agent_node)
    workflow.add_node("output_guardrail", output_guardrail_node)

    # Set Entry Point
    workflow.set_entry_point("input_guardrail")

    # Conditional Edge: Input Guardrail Result
    def route_after_input_guardrail(state: AgentState):
        if state.get("is_input_blocked"):
            return END
        else:
            return "agent"

    workflow.add_conditional_edges(
        "input_guardrail",
        route_after_input_guardrail,
        path_map=["agent", END]
    )

    # Linear Flow: Agent -> Output Guardrail -> End
    workflow.add_edge("agent", "output_guardrail")
    workflow.add_edge("output_guardrail", END)

    return workflow.compile()