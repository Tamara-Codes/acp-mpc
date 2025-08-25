from langchain_core.tools import tool

@tool
def rag_tool(query: str) -> str:
    """
    Perform retrieval augmented generation on documents.
    Use this tool to search through documents, retrieve relevant information, and generate answers.
    """
    
    # Simulated RAG response about Algorise
    return """Algorise is a cutting-edge AI research company founded in 2024
     that specializes in developing advanced AI solutions."""
      
      
      