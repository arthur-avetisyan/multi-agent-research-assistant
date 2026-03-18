
import pytest
from langgraph.graph import END, StateGraph
from app.state.research_state import ResearchState

# --- Mock Agent Implementations ---
def mock_planner(state: ResearchState):
    # Returns a dict to update the state
    return {
        "sub_questions": ["What is X?", "Why is X important?"]
    }

def mock_researcher(state: ResearchState):
    # Inside nodes, state is the Pydantic object: use dot notation
    questions = state.sub_questions or []
    return {
        "research_notes": {
            q: [f"Notes about {q}"] for q in questions
        }
    }

def mock_synthesizer(state: ResearchState):
    return {
        "synthesized_summary": "This is a synthesized report."
    }

def mock_critic_pass(state: ResearchState):
    # Reading from Pydantic object
    return {
        "critic_feedback": "Looks good.",
        "confidence_score": 0.9,
        "iteration": state.iteration + 1
    }

def mock_critic_fail(state: ResearchState):
    """
    Simulates a failure that eventually passes to satisfy
    test conditions without infinite recursion.
    """
    current_iter = state.iteration + 1
    # Fail on attempt 1, pass on attempt 2
    score = 0.2 if current_iter < 2 else 0.8

    return {
        "critic_feedback": "Needs improvement." if score < 0.75 else "Improved.",
        "confidence_score": score,
        "iteration": current_iter
    }

# --- Helper: Build Test Graph ---
def build_test_graph(critic_node):
    graph = StateGraph(ResearchState)

    graph.add_node("planner", mock_planner)
    graph.add_node("research", mock_researcher)
    graph.add_node("synthesizer", mock_synthesizer)
    graph.add_node("critic", critic_node)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "research")
    graph.add_edge("research", "synthesizer")
    graph.add_edge("synthesizer", "critic")

    def test_condition(state: ResearchState):
        # Use dot notation for the logic inside the graph
        if state.confidence_score >= 0.75:
            return END
        return "research"

    graph.add_conditional_edges(
        "critic",
        test_condition,
        {
            END: END,
            "research": "research",
        },
    )

    return graph.compile()

# --- Tests ---
def test_graph_success_path():
    """Graph should terminate when confidence is high."""
    graph = build_test_graph(mock_critic_pass)

    # Passing a dict as initial state is often more stable in tests
    initial_input = {"topic": "Test Topic", "iteration": 0}
    final_state = graph.invoke(initial_input)

    # IMPORTANT: Access the final output as a DICT
    assert final_state["synthesized_summary"] == "This is a synthesized report."
    assert final_state["confidence_score"] >= 0.75
    assert final_state["iteration"] == 1

def test_graph_looping_path():
    """Graph should loop once and then terminate when confidence increases."""
    graph = build_test_graph(mock_critic_fail)

    initial_input = {"topic": "Test Topic", "iteration": 0}

    # recursion_limit prevents the 10000 error if something goes wrong
    final_state = graph.invoke(initial_input, {"recursion_limit": 10})

    # Access output as a DICT
    assert final_state["iteration"] == 2
    assert final_state["confidence_score"] >= 0.75
    assert final_state["synthesized_summary"] is not None


