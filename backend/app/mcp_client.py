
import json
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def review_with_mcp(
    language: str,
    code: str,
    filename: str
) -> list[dict]:

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_server.server"],
        env=os.environ.copy()
    )

    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            if language == "python":
                result = await session.call_tool(
                    "review_python",
                    {"code": code}
                )
            elif language == "cpp":
                result = await session.call_tool(
                    "review_cpp",
                    {
                        "code": code,
                        "filename": filename
                    }
                )
            else:
                raise ValueError("Unsupported programming language")

            if getattr(result, "isError", False):
                raise RuntimeError("MCP tool execution failed")

            structured = getattr(result, "structuredContent", None)

            if isinstance(structured, dict):
                findings = structured.get("result")
                if isinstance(findings, list):
                    return findings

            if isinstance(structured, list):
                return structured

            for item in result.content:
                if hasattr(item, "text"):
                    try:
                        data = json.loads(item.text)

                        if isinstance(data, dict):
                            data = data.get("result", data)

                        if isinstance(data, list):
                            return data

                    except (json.JSONDecodeError, TypeError):
                        continue

            return []
