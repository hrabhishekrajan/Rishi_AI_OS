import contextlib

from fastapi import FastAPI
from mcp.server.mcpserver import MCPServer

from .activepieces import configured_gateways
from .autonomous import run_autonomous

mcp_server = MCPServer(name="RishiAIO")


@mcp_server.tool()
def echo(message: str) -> str:
    return f"Echo: {message}"


@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    async with mcp_server.session_manager.run():
        yield


app = FastAPI(title="Rishi AI OS API", lifespan=lifespan)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/autonomous")
def autonomous(request: dict) -> dict:
    return run_autonomous(
        request.get("intent", ""), bool(request.get("approved", False))
    )


@app.get("/gateways")
def gateways() -> list[dict]:
    return configured_gateways()


app.mount(
    "/mcp",
    mcp_server.streamable_http_app(stateless_http=True, json_response=True),
)
