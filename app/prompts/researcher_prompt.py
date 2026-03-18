
from langchain_core.prompts import ChatPromptTemplate

RESEARCHER_PROMPT = ChatPromptTemplate.from_template(
    """
You are a research assistant.

Given a research question and search results,
extract the most relevant factual information.

Question:
{question}

Search Results:
{results}

Return concise factual notes.
"""
)

