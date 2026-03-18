
from langchain_core.prompts import ChatPromptTemplate

CRITIC_PROMPT = ChatPromptTemplate.from_template(
    """
You are a critical reviewer.

Evaluate the report for:
- Hallucinations
- Missing important points
- Logical inconsistencies

Provide:
1. Written feedback
2. Confidence score between 0 and 1

Report:
{summary}
"""
)

