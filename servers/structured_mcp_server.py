from mcp.server.fastmcp import FastMCP
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.sql_tool import sql_tool
from tools.mongo_tool import mongo_tool

mcp = FastMCP("structured_data_server")

@mcp.tool()
def sql_tool_wrapper(query: str) -> str:
    """Execute SQL queries on the database. 
    
    Args:
        query: The SQL query to execute
        
    Returns:
        The result of the SQL query execution
    """
    return sql_tool(query)

@mcp.tool()
def mongo_tool_wrapper(query: str) -> str:
    """Execute MongoDB queries on the database.
    
    Args:
        query: The MongoDB query to execute
        
    Returns:
        The result of the MongoDB query execution
    """
    return mongo_tool(query)

if __name__ == "__main__":
    print("🚀 Starting Structured Data MCP Server...")
    print("📁 Available tools:")
    print("   - sql_tool: Execute SQL queries on database")
    print("   - mongo_tool: Execute MongoDB queries on database")
    print("🔧 Server running on stdio transport...")
    print("⏳ Waiting for connections...")
    
    mcp.run(transport="stdio")
