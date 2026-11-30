from fastmcp import Client

async def connect_to_mcp():
    client = Client('mcp_server.py')
    await client.__aenter__()
    return client;


async def disconnect_from_mcp(client):
    await client.__aexit__(None, None, None)
    
async def discover_tools(client):
    tools = await client.list_tools()
    return tools;

async def execute_tool(client, tool_name, *args):
    result = await client.call_tool(tool_name, *args)
    return result;  

 