from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from app.core.security import require_bearer
from app.core.blockchain import w3_http

router = APIRouter()

class SendTxReq(BaseModel):
    signed_tx: str = Field(..., description="0x-prefixed signed tx hex")

class SendTxRes(BaseModel):
    tx_hash: str

@router.post("/send", response_model=SendTxRes)
def send_tx(req: SendTxReq, user=Depends(require_bearer)):
    try:
        raw = bytes.fromhex(req.signed_tx[2:] if req.signed_tx.startswith("0x") else req.signed_tx)
        tx_hash = w3_http().eth.send_raw_transaction(raw)
        return {"tx_hash": tx_hash.hex()}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Broadcast failed: {e}")
