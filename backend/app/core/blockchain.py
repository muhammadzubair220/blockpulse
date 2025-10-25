from web3 import Web3
from web3.middleware import geth_poa_middleware
from app.core.config import settings
from typing import Optional

_w3_http: Optional[Web3] = None
_w3_ws: Optional[Web3] = None

def w3_http() -> Web3:
    global _w3_http
    if _w3_http is None:
        _w3_http = Web3(Web3.HTTPProvider(settings.RPC_HTTP_URL, request_kwargs={"timeout": 15}))
        # For POA chains like Polygon, inject middleware if needed
        _w3_http.middleware_onion.inject(geth_poa_middleware, layer=0)
    return _w3_http

def w3_ws() -> Optional[Web3]:
    global _w3_ws
    if not settings.RPC_WS_URL:
        return None
    if _w3_ws is None:
        _w3_ws = Web3(Web3.WebsocketProvider(settings.RPC_WS_URL))
        _w3_ws.middleware_onion.inject(geth_poa_middleware, layer=0)
    return _w3_ws
