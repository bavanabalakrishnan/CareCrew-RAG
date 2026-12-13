from crewai.tools import tool

from .rag import retrieve


@tool("Diagnostic knowledge search")
def diagnostic_search(query: str) -> str:
    """Search the diagnostic-test knowledge base for tests relevant to the query."""
    return retrieve(query)
