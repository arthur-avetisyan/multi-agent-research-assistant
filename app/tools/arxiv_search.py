
import arxiv
from typing import List

def arxiv_search(
    query: str,
    max_results: int = 3
) -> List[str]:
    """
    Search arXiv for academic papers.
    Returns summarized paper metadata suitable for LLM ingestion.
    """

    results = []

    try:
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance
        )

        for paper in search.results():
            results.append(
                f"[ARXIV] {paper.title}\n"
                f"Authors: {', '.join(a.name for a in paper.authors)}\n"
                f"Summary: {paper.summary}\n"
                f"URL: {paper.entry_id}"
            )

    except Exception as e:
        results.append(f"[ARXIV ERROR] {str(e)}")

    return results

