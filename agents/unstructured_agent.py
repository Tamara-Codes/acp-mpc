from collections.abc import AsyncGenerator
from acp_sdk.models import Message, MessagePart
from acp_sdk.server import RunYield, RunYieldResume, Server
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

def unstructured(server: Server):
    """Register the unstructured data agent with the ACP server."""
    
    @server.agent()
    async def unstructured(input: list[Message]) -> AsyncGenerator[RunYield, RunYieldResume]:
        "This is an unstructured data agent which can answer questions using retrieval augmented generation with MCP tools."
        
        client = MultiServerMCPClient(
            {
                "unstructured_data_server": {
                    "command": "uv",
                    "args": ["run", "servers/unstructured_mcp_server.py"],
                    "transport": "stdio",
                }
            }
        )
        
        tools = await client.get_tools()
        
        model = ChatOpenAI(
            model="gpt-4",
            max_tokens=2048,
            temperature=0
        )
        
        agent = create_react_agent(model, tools)
        prompt = input[0].parts[0].content
        response = await agent.ainvoke({"messages": [{"role": "user", "content": prompt}]})
        final_message = response["messages"][-1]
        response_content = final_message.content if hasattr(final_message, 'content') else str(final_message)
        
        yield Message(parts=[MessagePart(content=str(response_content))])
    
    return unstructured
