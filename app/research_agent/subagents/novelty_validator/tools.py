from langchain_community.tools import DuckDuckGoSearchRun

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
