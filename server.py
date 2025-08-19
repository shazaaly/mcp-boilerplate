from fastmcp import FastMCP

mcp = FastMCP("Demo MCP Server")

@mcp.tool
def greet(name: str) -> str:
    """Greet a person by name"""
    return f"Hello, {name}!"

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b

@mcp.tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers together"""
    return a * b

@mcp.tool
def get_user_info(user_id: int) -> dict:
    """Get user information by ID"""
    mock_users = {
        1: {"name": "Alice", "email": "alice@example.com", "role": "admin"},
        2: {"name": "Bob", "email": "bob@example.com", "role": "user"},
        3: {"name": "Charlie", "email": "charlie@example.com", "role": "user"}
    }
    return mock_users.get(user_id, {"error": "User not found"})

if __name__ == "__main__":
    mcp.run()