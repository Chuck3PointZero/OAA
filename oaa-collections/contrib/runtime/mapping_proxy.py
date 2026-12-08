#!/usr/bin/env python3
"""
mapping_proxy.py - serve a generic tool's functions from a server kept as it is.

binding.json, beside this file and written at deploy, names the generic tool, the server to start ("wraps": command and
args) and which of its functions each generic function is. Only mapped functions exist, under their generic names, and
each is offered and run only when authority_gate allows it to the running agent (OAA_AGENT). Needs mcp and pyyaml.
"""
import asyncio
import importlib.util
import json
import os
import shutil
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import CallToolResult, TextContent, Tool

HERE = Path(__file__).resolve()
TOOL_DIR = HERE.parents[2]
OAA_DIR = HERE.parents[4]  # proxy -> server -> <tool> -> tools -> oaa
BINDING = json.loads((HERE.parent / "binding.json").read_text(encoding="utf-8"))
FUNCTIONS = tuple(BINDING["functions"])
_spec = importlib.util.spec_from_file_location("authority_gate", HERE.parent / "authority_gate.py")
gate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gate)


def allowed():
    return gate.allowed(OAA_DIR, TOOL_DIR, os.environ.get("OAA_AGENT", "").strip().lower(), FUNCTIONS)


def refused(text):
    return CallToolResult(content=[TextContent(type="text", text=f"BLOCKED by oaa/tools/{BINDING['tool']}: {text}")], isError=True)


async def main():
    wraps = BINDING["wraps"]
    command = shutil.which(wraps["command"]) or wraps["command"]
    child = StdioServerParameters(command=command, args=wraps["args"], env=dict(os.environ))
    async with stdio_client(child) as (child_read, child_write):
        async with ClientSession(child_read, child_write) as inner:
            await inner.initialize()
            theirs = {t.name: t for t in (await inner.list_tools()).tools}
            server = Server(BINDING["tool"])

            @server.list_tools()
            async def list_tools():
                return [Tool(name=f, description=BINDING["functions"][f]["description"], inputSchema=theirs[BINDING["functions"][f]["server"]].inputSchema)
                        for f in allowed() if BINDING["functions"][f]["server"] in theirs]

            @server.call_tool()
            async def call_tool(name, arguments):
                if name not in FUNCTIONS:
                    return refused(f"function-not-on-allowlist:{name}").content
                if name not in allowed():
                    return refused(f"not-yours-to-decide: your authority does not allow {name}; ask the agent that has it").content
                result = await inner.call_tool(BINDING["functions"][name]["server"], arguments or {})
                if result.isError:
                    raise RuntimeError("; ".join(getattr(c, "text", "") for c in result.content))
                return result.content

            async with stdio_server() as (read, write):
                await server.run(read, write, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
