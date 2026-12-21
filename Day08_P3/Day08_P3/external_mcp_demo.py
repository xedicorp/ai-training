import asyncio
from mcp import Client

async def check_remote_mcp():
   async with Client("https://mcp.deepwiki.com/mcp") as client:
        tools = await client.list_tools()
        print("Available tools:", [t.name for t in tools.tools])

asyncio.run(check_remote_mcp())
