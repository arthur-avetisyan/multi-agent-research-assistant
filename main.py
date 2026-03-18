
from app.graph.graph import build_graph
from app.state.research_state import ResearchState

def main():
    graph = build_graph()

    # Pass as a dictionary
    initial_input = {"topic": "Impact of Transformer Architectures on Modern AI"}

    final_state = graph.invoke(initial_input)

    print("\nFINAL REPORT\n")
    # Access using dictionary keys
    print(final_state.get("synthesized_summary", "No summary generated."))

    print("\nCRITIC FEEDBACK\n")
    # Access using dictionary keys
    print(final_state.get("critic_feedback", "No feedback provided."))

if __name__ == "__main__":
    main()


