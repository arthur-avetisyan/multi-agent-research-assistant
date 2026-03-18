
from app.state.research_state import ResearchState
from app.prompts.planner_prompt import PLANNER_PROMPT
from config.settings import LLM
from app.utils.llm_output import normalize_llm_output

def planner_agent(state: ResearchState) -> ResearchState:
    chain = PLANNER_PROMPT | LLM
    result = chain.invoke({"topic": state["topic"]})

    text = normalize_llm_output(result.content)

    state["sub_questions"] = [
        q.strip("-• ").strip()
        for q in text.split("\n")
        if q.strip()
    ]

    return state


