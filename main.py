from assistant import ask_assistant,create_embedding
from helper import fetch_documents,generate_embedding_documents, planner,generate_response
from mcp_client import *
import asyncio


async def main():
    client = await connect_to_mcp()

    tools = await discover_tools(client)
    user_input = input("ME: ")
    
    tool_name = planner(user_input, tools)
    print(f"Planned tool to use: {tool_name}")
    
    tool_result = await execute_tool(client, tool_name)
    response = generate_response(user_input, tool_result.content[0].text)
    print(f"AI: {response}")

    # Disconnect from the MCP server
    await disconnect_from_mcp(client)
    
if __name__ == "__main__":
    asyncio.run(main())    