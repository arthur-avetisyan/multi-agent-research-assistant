
from langchain_core.prompts import ChatPromptTemplate

PLANNER_PROMPT = ChatPromptTemplate.from_template(
    """
You are a research planner.

Given a topic, break it down into 5–7 precise,
non-overlapping research questions.

Topic:
{topic}

Return only a bullet list of questions.
"""
)

