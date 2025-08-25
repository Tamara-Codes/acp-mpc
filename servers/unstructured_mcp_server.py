from mcp.server.fastmcp import FastMCP
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.rag_tool import rag_tool

mcp = FastMCP("unstructured_data_server")

@mcp.tool()
def rag_tool_wrapper(query: str) -> str:
    """Perform retrieval augmented generation to answer questions using external knowledge.
    
    Args:
        query: The question or query to answer using RAG
        
    Returns:
        An answer generated using retrieval augmented generation
    """
    return rag_tool(query)

if __name__ == "__main__":
    print("🚀 Starting Unstructured Data MCP Server...")
    print("📁 Available tools:")
    print("   - rag_tool: Perform retrieval augmented generation")
    print("🔧 Server running on stdio transport...")
    print("⏳ Waiting for connections...")
    
    mcp.run(transport="stdio")
