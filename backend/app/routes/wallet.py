from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from eth_account import Account
from app.core.security import require_bearer

router = APIRouter()

class WalletCreateReq(BaseModel):
    passphrase: str = Field(..., min_length=8, description="Passphrase to encrypt keystore")

class WalletCreateRes(BaseModel):
    address: str
    keystore_json: dict

@router.post("/new", response_model=WalletCreateRes)
def create_wallet(req: WalletCreateReq, user=Depends(require_bearer)):
    # Create a new account and return encrypted keystore JSON (V3)
    acct = Account.create()
    # Do not return raw private key
    keystore = Account.encrypt(acct.key, req.passphrase)
    return {"address": acct.address, "keystore_json": keystore}
