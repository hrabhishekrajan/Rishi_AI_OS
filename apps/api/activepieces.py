import os
from dataclasses import dataclass


@dataclass(frozen=True)
class GatewayConfig:
    name: str
    url: str


def metamcp_gateway() -> GatewayConfig:
    return GatewayConfig(
        name="metamcp",
        url=os.environ.get("METAMCP_URL", "http://127.0.0.1:3000"),
    )


def activepieces_gateway() -> GatewayConfig | None:
    url = os.environ.get("ACTIVEPIECES_MCP_URL")
    if not url:
        return None
    return GatewayConfig(name="activepieces", url=url)


def configured_gateways() -> list[dict]:
    gateways = [metamcp_gateway()]
    activepieces = activepieces_gateway()
    if activepieces:
        gateways.append(activepieces)
    return [{"name": gateway.name, "url": gateway.url} for gateway in gateways]
