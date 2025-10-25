from fastapi import APIRouter, Depends
from app.core.security import require_bearer
from app.core.blockchain import w3_ws

router = APIRouter()

@router.get("/status")
def status(user=Depends(require_bearer)):
    ws = w3_ws()
    return {
        "websocket_enabled": bool(ws),
        "rpc_ws_url": "configured" if ws else "not_configured"
    }
