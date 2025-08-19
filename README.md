# MCP Server

A Model Context Protocol (MCP) server built with FastMCP that provides basic tools for greeting, math operations, and user management.

## Installation

### Prerequisites

- Python 3.12 or higher
- uv (recommended) or pip

### Setup

1. Clone the repository and navigate to the project directory

2. Install dependencies using uv:
```bash
uv sync
```

Or with pip:
```bash
pip install fastmcp>=2.11.3
```

3. Run the server:
```bash
python server.py
```

## Available Tools

- `greet(name: str)` - Greet a person by name
- `add(a: int, b: int)` - Add two numbers together
- `multiply(a: int, b: int)` - Multiply two numbers together
- `get_user_info(user_id: int)` - Get user information by ID

## Connecting to Claude Desktop

To connect this MCP server to Claude Desktop, add the following configuration to your Claude Desktop config file:

### Configuration Location

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%/Claude/claude_desktop_config.json`

### Configuration

Add this to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "mcp-server": {
      "command": "python",
      "args": ["/home/shaza/shaza/mcp_server/server.py"],
      "cwd": "/home/shaza/shaza/mcp_server"
    }
  }
}
```

**Note**: Update the paths in `args` and `cwd` to match your actual project location.

### Alternative with uv

If you prefer to use uv:

```json
{
  "mcpServers": {
    "mcp-server": {
      "command": "uv",
      "args": ["run", "python", "server.py"],
      "cwd": "/home/shaza/shaza/mcp_server"
    }
  }
}
```

After adding the configuration, restart Claude Desktop to load the MCP server.

## Development

The main server code is in `server.py`. To add new tools, simply decorate functions with `@mcp.tool` and include appropriate type hints and docstrings.