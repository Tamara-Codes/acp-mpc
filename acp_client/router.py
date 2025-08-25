import asyncio 
import nest_asyncio
from acp_sdk.client import Client
from smolagents import LiteLLMModel
from fastacp import AgentCollection, ACPCallingAgent
from colorama import Fore
from dotenv import load_dotenv
import os

load_dotenv()

nest_asyncio.apply()

model = LiteLLMModel(
    model_id="openai/gpt-4"
)

async def run_agent_workflow() -> None:
    async with Client(base_url="http://localhost:8003") as acp_server:
        # agents discovery from your single server
        agent_collection = await AgentCollection.from_acp(acp_server)
        agents_list = agent_collection.agents
        
        # Check if agents have names or if we need to create them
        if agents_list and hasattr(agents_list[0], 'name'):
            acp_agents = {agent.name: {'agent': agent, 'client': acp_server} for agent in agents_list}
        else:
            # Handle tuple structure: (client, AgentManifest)
            acp_agents = {}
            for i, (client, agent_manifest) in enumerate(agents_list):
                agent_name = agent_manifest.name if hasattr(agent_manifest, 'name') else f"agent_{i}"
                acp_agents[agent_name] = {
                    'agent': agent_manifest, 
                    'client': client
                }
      
        print(f"Discovered agents: {list(acp_agents.keys())}")

        acpagent = ACPCallingAgent(acp_agents=acp_agents, model=model)
        result = await acpagent.run("Please run this SQL query: SELECT * FROM users, and then search the docs for Algorise, when was it founded?")

if __name__ == "__main__":
    asyncio.run(run_agent_workflow())
