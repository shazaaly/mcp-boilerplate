"""Command line interface for MCP Server Boilerplate."""

from .server import mcp

def main():
    """Entry point for the MCP server."""
    print("Starting MCP Server Boilerplate...")
    mcp.run()

if __name__ == "__main__":
    main()