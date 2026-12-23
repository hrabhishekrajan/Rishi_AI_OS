import contextlib
import os

from fastapi import Depends, FastAPI, Header, HTTPException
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
AUTONOMOUS_REQUESTS = 0


def require_auth(authorization: str | None = Header(default=None)) -> None:
    token = os.environ.get("RISHI_API_TOKEN")
    if token and authorization != f"Bearer {token}":
        raise HTTPException(status_code=401, detail="unauthorized")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/autonomous", dependencies=[Depends(require_auth)])
def autonomous(request: dict) -> dict:
    global AUTONOMOUS_REQUESTS
    AUTONOMOUS_REQUESTS += 1
    return run_autonomous(
        request.get("intent", ""), bool(request.get("approved", False))
    )


@app.get("/gateways", dependencies=[Depends(require_auth)])
def gateways() -> list[dict]:
    return configured_gateways()


@app.get("/metrics", dependencies=[Depends(require_auth)])
def metrics() -> dict:
    return {"autonomous_requests": AUTONOMOUS_REQUESTS}


app.mount(
    "/mcp",
    mcp_server.streamable_http_app(stateless_http=True, json_response=True),
)
