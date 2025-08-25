from langchain_core.tools import tool

@tool
def sql_tool(query: str) -> str:
    """
    Execute SQL queries on a dummy database.
    Use this tool to query database tables, run analysis, and get data insights.
    """

    return "Query executed successfully. The answer is 42."
