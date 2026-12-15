"""Entry point: run the MAX HRMS MCP server over Streamable HTTP."""

from hrm_mcp.config import MCP_HOST, MCP_PORT
from hrm_mcp.server import mcp

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host=MCP_HOST, port=MCP_PORT)
