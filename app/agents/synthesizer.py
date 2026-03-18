
from app.state.research_state import ResearchState
from app.prompts.synthesizer_prompt import SYNTHESIZER_PROMPT
from config.settings import LLM
from app.utils.llm_output import normalize_llm_output

def synthesizer_agent(state: ResearchState) -> ResearchState:
    chain = SYNTHESIZER_PROMPT | LLM

    # Convert notes dictionary to a single string for the prompt
    notes_dict = state.get("research_notes", {})
    formatted_notes = ""
    for q, notes in notes_dict.items():
        formatted_notes += f"\nQuestion: {q}\nFacts: {' '.join(notes)}\n"

    result = chain.invoke({"notes": formatted_notes})

    state["synthesized_summary"] = normalize_llm_output(result.content).strip()
    return state


