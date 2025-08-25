from acp_sdk.server import Server
import sys
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add the parent directory to the path so we can import from agents
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the agent registration functions
from agents.structured_agent import structured
from agents.unstructured_agent import unstructured

# Initialize the ACP server
server = Server()

# Register the agents using their registration functions
structured(server)
unstructured(server)

if __name__ == "__main__":
    print("Starting React Agent ACP Server...")
    print("Available agents:")
    print("1. structured - Structured data agent for database queries and data analysis")
    print("2. unstructured - Unstructured data agent for document retrieval and analysis")
    print("\nServer starting on port 8003...")
    server.run(port=8003)

