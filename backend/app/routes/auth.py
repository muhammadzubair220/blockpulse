from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.core.config import settings
from app.core.security import create_jwt

router = APIRouter()

class APIKeyReq(BaseModel):
    api_key: str

@router.post("/token")
def token(req: APIKeyReq):
    if req.api_key != settings.API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return {"access_token": create_jwt("developer"), "token_type": "bearer", "expires_in": settings.JWT_TTL_SECONDS}
