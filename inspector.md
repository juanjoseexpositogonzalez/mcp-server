# MCP Inspector Config

Use this document to run and connect your local MCP server with the Model Context Protocol Inspector.

## Start Inspector

```bash
npx -y @modelcontextprotocol/inspector
```

## Preferred Stdio Configuration

Set these fields in Inspector:

- Transport: `stdio`
- Command: `uv`
- Arguments: `run python /home/juanjo/code/mcp-server mcp-server.py`
- Working Directory: `/home/juanjo/code/mcp-server`

## Expected Tool

After connection, the tool list should include:

- `get_documentation_from_database`

You can test with:

- `{}`
- `{"topic":"mcp"}`

## Troubleshooting

- `Error: write EPIPE`
  - Meaning: server process exited/crashed.
  - Fix: verify dependencies in the venv and correct command/args.

- `can't find '__main__' module in '/home/juanjo/code/mcp-server'`
  - Meaning: Python was run with a folder path but no executable module.
  - Fix: use the preferred config above, or keep directory execution with the included `__main__.py`.

- Server not found / no tools listed
  - Ensure venv is valid and package is installed:

```bash
source /home/juanjo/code/mcp-server/.venv/bin/activate
python -c "import mcp; print('ok')"
```
