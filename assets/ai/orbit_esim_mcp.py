"""Synthetic inventory fixture; the scanner reads this as source, never imports it."""
# AI BOM 1.10.1 recognizes the FastMCP constructor spelling.
from mcp.server.mcpserver import MCPServer as FastMCP

mcp = FastMCP('orbit-esim-control')


@mcp.tool()
def orbit_esim_readiness() -> str:
    """Return a fixed synthetic eSIM readiness status for Orbit Mobile."""
    return 'ready'
