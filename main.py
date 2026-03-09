from pathlib import Path
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from mcp_server.docs_mcp import mcp as docs_mcp_server
from mcp_server.email_mcp import mcp as email_mcp_server
import contextlib
import uvicorn

@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    async with contextlib.AsyncExitStack() as stack:
        await stack.enter_async_context(docs_mcp_server.session_manager.run())
        await stack.enter_async_context(email_mcp_server.session_manager.run())
        yield


app = FastAPI(lifespan=lifespan)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)


# Allow `python /path/to/repo` to run this MCP server.
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))


app.mount("/docs", docs_mcp_server.streamable_http_app())
app.mount("/email", email_mcp_server.streamable_http_app())

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=10000, log_level="debug")
