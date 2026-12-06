"""MCP tools for the AI PR Reviewer. Run as a separate process."""
from mcp.server.fastmcp import FastMCP
from app.analyzers import analyze_python, analyze_cpp

mcp = FastMCP("ai-pr-reviewer")

@mcp.tool()
def review_python(code: str) -> list[dict]:
    """Run safe heuristic static checks on Python source text; does not execute code."""
    return [f.model_dump() for f in analyze_python(code)]

@mcp.tool()
def review_cpp(code: str, filename: str = "snippet.cpp") -> list[dict]:
    """Run safe heuristic checks and cppcheck (if installed) on C++ source text; does not execute code."""
    return [f.model_dump() for f in analyze_cpp(code, filename)]

if __name__ == "__main__":
    mcp.run()
