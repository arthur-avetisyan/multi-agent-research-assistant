
from app.state.research_state import ResearchState
from app.tools.web_search import web_search
from app.tools.arxiv_search import arxiv_search
from app.utils.llm_output import normalize_llm_output
from app.prompts.researcher_prompt import RESEARCHER_PROMPT
from config.settings import LLM

def researcher_agent(state: ResearchState) -> ResearchState:
    research_notes = {}
    # Use state.get() or state["sub_questions"]
    sub_questions = state.get("sub_questions", [])

    for question in sub_questions:
        # 1. Gather raw data
        web_results = web_search(question)
        arxiv_results = arxiv_search(question)

        # Combine results into a single string for the prompt
        combined_results = f"Web Search:{web_results}\n\nArxiv Search:\n{arxiv_results}"

        # 2. Use the LLM to extract facts based on your prompt
        chain = RESEARCHER_PROMPT | LLM
        response = chain.invoke({
            "question": question,
            "results": combined_results
        })

        # 3. Process and store the LLM's output
        raw_content = response.content
        normalized_notes = normalize_llm_output(raw_content).split("\n")
        research_notes[question] = [n.strip() for n in normalized_notes if n.strip()]

    state["research_notes"] = research_notes
    return state


