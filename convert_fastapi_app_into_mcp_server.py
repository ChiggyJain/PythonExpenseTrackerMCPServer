
from fastmcp import FastMCP
from fastapi_app_server import app

# fastmcp server instances created
mcp = FastMCP.from_fastapi(
    app=app,
    name="Converted FastAPI app into MCP Server"
)

if __name__ == "__main__":
    # running the mpc server
    mcp.run()