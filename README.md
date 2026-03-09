# MCP Server

A FastAPI-based MCP server that exposes two sub-servers over HTTP (Streamable HTTP transport), each mounted at its own path.

| Sub-server | Mount path | Description |
|---|---|---|
| Docs | `/docs` | Mock documentation database |
| Email | `/email` | Mock email read/write |

## Architecture

```
FastAPI app (localhost:10000)
├── /docs   → Mock Documentation Database MCP server
└── /email  → Mock Email MCP server
```

Both sub-servers run concurrently via `AsyncExitStack` inside the FastAPI lifespan.

## Tools

### Docs server — `/docs`

#### `get_documentation_from_database(topic: str | None = None)`

Returns documentation records from an in-memory store, optionally filtered by a topic substring (matched against title, content, and tags).

Response shape:

```json
{
  "source": "mock-database",
  "query": "<topic or null>",
  "count": 3,
  "documents": [
    {
      "id": "doc-001",
      "title": "...",
      "content": "...",
      "source": "internal_kb",
      "tags": ["..."]
    }
  ]
}
```

### Email server — `/email`

#### `get_emails()`

Returns a mocked email entry from the simulated database.

#### `write_email(recipient: str, subject: str, body: str)`

Simulates sending an email. Returns a success status with the provided details.

## Setup & Run

Install dependencies:

```bash
uv sync
```

Run the server:

```bash
uv run main.py
```

The server starts at `http://localhost:10000`. Connect any MCP-compatible client to:

- `http://localhost:10000/docs/mcp` — documentation tools
- `http://localhost:10000/email/mcp` — email tools

## Project structure

```
.
├── main.py                     # FastAPI app + server mounting
├── pyproject.toml
├── src/
│   └── mcp_server/
│       ├── docs_mcp.py         # Docs MCP server & mock database
│       └── email_mcp.py        # Email MCP server
└── README.md
```

## Requirements

- Python >= 3.14
- `fastapi`, `mcp[cli]`, `uvicorn`, `python-decouple`
