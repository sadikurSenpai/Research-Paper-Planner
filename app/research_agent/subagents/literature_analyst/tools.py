from langchain_community.tools import DuckDuckGoSearchRun
import arxiv

def SearchTool(query: str) -> str:
    """
    Performs a web search using DuckDuckGo.
    
    Args:
        query: The search query.
        
    Returns:
        The search results as a string.
    """
    search = DuckDuckGoSearchRun()
    return search.invoke(query)

def arxiv_search(query: str, max_results: int = 5) -> str:
    """
    Searches arXiv for academic papers associated with the query.
    
    Args:
        query: The search topic or keywords.
        max_results: The maximum number of papers to retrieve (default: 5).
        
    Returns:
        A formatted string containing titles, authors, summaries, and links of the found papers.
    """
    client = arxiv.Client()
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )
    
    results = []
    try:
        for r in client.results(search):
            results.append(f"Title: {r.title}\nAuthors: {', '.join([a.name for a in r.authors])}\nSummary: {r.summary}\nLink: {r.entry_id}\n")
    except Exception as e:
        return f"Error searching arXiv: {str(e)}"
        
    if not results:
        return "No papers found on arXiv for this query."
        
    return "\n---\n".join(results)
