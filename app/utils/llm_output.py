
def normalize_llm_output(content) -> str:
    """
    Normalize Gemini / LangChain LLM output to plain string.
    """
    if isinstance(content, list):
        return "\n".join(
            part.get("text", str(part)) if isinstance(part, dict) else str(part)
            for part in content
        )
    return str(content)


