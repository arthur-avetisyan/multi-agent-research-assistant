
from langgraph.graph import StateGraph, END
from app.state.research_state import ResearchState
from app.agents.planner import planner_agent
from app.agents.researcher import researcher_agent
from app.agents.synthesizer import synthesizer_agent
from app.agents.critic import critic_agent
from config.settings import CONFIDENCE_THRESHOLD, MAX_ITERATIONS

def confidence_check(state: ResearchState):
    if state.get("confidence_score", 0) >= CONFIDENCE_THRESHOLD:
        return END
    if state.get("iteration", 0) >= MAX_ITERATIONS:
        return END
    return "research"

def build_graph():
    graph = StateGraph(ResearchState)
    graph.add_node("planner", planner_agent)
    graph.add_node("research", researcher_agent)
    graph.add_node("synthesizer", synthesizer_agent)
    graph.add_node("critic", critic_agent)
    graph.set_entry_point("planner")

    graph.add_edge("planner", "research")
    graph.add_edge("research", "synthesizer")
    graph.add_edge("synthesizer", "critic")

    graph.add_conditional_edges(
        "critic",
        confidence_check,
        {
            END: END,
            "research": "research",
        },
    )

    return graph.compile()


