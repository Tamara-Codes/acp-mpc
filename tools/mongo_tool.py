from langchain_core.tools import tool

@tool
def mongo_tool(query: str) -> str:
    """
    Execute MongoDB queries on a dummy database.
    Use this tool to query MongoDB collections, run aggregation pipelines, and get document data.
    """

    return "MongoDB query executed successfully. The answer is 22."
