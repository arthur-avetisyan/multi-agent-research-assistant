
from langchain_core.prompts import ChatPromptTemplate

SYNTHESIZER_PROMPT = ChatPromptTemplate.from_template(
    """
You are a research synthesizer.

Using the research notes below, produce a structured report:
- Key findings
- Supporting evidence
- Open questions

Notes:
{notes}
"""
)

