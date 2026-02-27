#!/usr/bin/env python3
"""Manual MCP server test script."""
import asyncio
import json
import sys
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters

async def test_server():
    """Test MCP server manually."""
    # Create stdio client
    server_params = StdioServerParameters(
        command="/app/auto-mcp-upload/.venv/bin/bangumi-mcp",
        args=["--mode", "stdio"])
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize
            await session.initialize()
            print("✅ Server initialized")
            
            # List tools
            tools = await session.list_tools()
            print(f"✅ Found {len(tools.tools)} tools")
            
            # Print first few tool names
            for i, tool in enumerate(tools.tools[:5]):
                print(f"  - {tool.name}: {tool.description[:50]}...")
            
            if len(tools.tools) > 5:
                print(f"  ... and {len(tools.tools) - 5} more tools")
            
            return len(tools.tools)

if __name__ == "__main__":
    count = asyncio.run(test_server())
    sys.exit(0 if count > 0 else 1)