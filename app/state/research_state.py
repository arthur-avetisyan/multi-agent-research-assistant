
from typing import TypedDict, List, Dict, Optional

class ResearchState(TypedDict):
    topic: str
    sub_questions: List[str]
    research_notes: Dict[str, List[str]]
    synthesized_summary: Optional[str]
    critic_feedback: Optional[str]
    confidence_score: float
    iteration: int

