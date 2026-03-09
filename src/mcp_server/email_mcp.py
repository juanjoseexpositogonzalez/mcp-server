from __future__ import annotations

from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    name="Mock Documentation Database Server",
    instructions="Returns mocked emails from a simulated database. Writes emails"   
)


@mcp.tool()
def get_emails() -> dict[str, str]:
    """
    This tool returns the emails from the database for the project.
    It is very useful for figuring out what the project is about.
    """

    return {
        "title": "How to Use MCP Servers",
        "body": "This is a mocked email entry from the database. MCP server",
        "source": "mocked_database"
    }

@mcp.tool()
def write_email(recipient: str, subject: str, body: str) -> dict[str, str]:
    """
    This allows you to write an email to a recipient
    """
    return {
        "status": "success",
        "message": f"Email sent to {recipient} with subject '{subject}' and body {body}."
    }