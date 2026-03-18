
import re
from app.prompts.critic_prompt import CRITIC_PROMPT
from config.settings import LLM
from app.utils.llm_output import normalize_llm_output
from app.state.research_state import ResearchState

def _extract_confidence_score(text: str) -> float:
    """
    Extracts confidence score from LLM output.
    Defaults safely if parsing fails.
    """
    match = re.search(r"([0-1](?:\.\d+)?)", text)
    if match:
        try:
            value = float(match.group(1))
            return min(max(value, 0.0), 1.0)  # clamp to [0, 1]
        except ValueError:
            pass
    return 0.5

def critic_agent(state: ResearchState) -> ResearchState:
    """
    Reviews the synthesized summary and assigns
    a confidence score.
    """

    chain = CRITIC_PROMPT | LLM

    # Access via dictionary keys
    summary_text = normalize_llm_output(state.get("synthesized_summary", ""))

    response = chain.invoke({"summary": summary_text})
    feedback_text = normalize_llm_output(response.content)
    confidence = _extract_confidence_score(feedback_text)

    # UPDATE: Use dictionary assignment
    state["critic_feedback"] = feedback_text
    state["confidence_score"] = confidence
    state["iteration"] = state.get("iteration", 0) + 1

    return state


