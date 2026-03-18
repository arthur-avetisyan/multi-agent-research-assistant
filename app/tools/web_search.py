
from duckduckgo_search import DDGS
from typing import List

def web_search(
    query: str,
    max_results: int = 5
) -> List[str]:
    """
    Perform a web search using DuckDuckGo.
    Returns a list of short textual summaries with source URLs.
    """

    results = []

    try:
        with DDGS() as ddgs:
            search_results = ddgs.text(
                query,
                max_results=max_results
            )

            for r in search_results:
                title = r.get("title", "")
                snippet = r.get("body", "")
                url = r.get("href", "")

                results.append(
                    f"[WEB] {title}\n{snippet}\nSource: {url}"
                )

    except Exception as e:
        results.append(f"[WEB ERROR] {str(e)}")

    return results

